# ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF

## Resumen
`Qwen4-27B-A3B-Coder-Ternary-GGUF` es una familia de cuantizaciones ternarias en formato GGUF del modelo `ManniX-ITA/Qwen4-27B-A3B-Coder`, un derivado de Qwen4-35B-A3B al que se le han eliminado 64 de los 256 expertos enrutados de cada capa (27B activables por token a partir de un total de 48,12B pesos). El autor es ManniX-ITA y la ficha se publica el 24 de diciembre de 2026. La particularidad es que los expertos enrutados no se cuantizaron a posteriori: se redondearon a ternario mediante K-FAC y luego se entrenaron en ese formato con destilacion con conocimiento de cuantizacion (QAD) frente al modelo BF16.

El modelo resuelve un problema concreto: llevar un MoE de codigo y agentes a un rango de 13,78-20,70 GB de memoria con una perdida de fidelidad medida (KL 0,2269 y top-1 del 85,86 % frente a BF16), en lugar de los 70,6 GB del repositorio completo. Los pesos ternarios usan tipos de bloque propietarios (`PTQ1_0` y `PQ2_0`) y una tabla de n-gramas `Q2_0` o `IQ4_NL`, lo que limita su carga a motores especificos: `xOllama` y `opencoti`. No es un modelo nuevo de capacidades, sino una optimizacion de despliegue de un modelo ya existente.

La informacion de la model card es parcial: el autor indica expresamente que la ficha sigue en construccion y que los benchmarks de tarea (HumanEval+, MBPP+, LiveCodeBench, MultiPL-E, IFEval, cyber) estan en ejecucion y aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa, atencion lineal, modulos SSM (`ssm_alpha`/`ssm_beta`) y cabeza predictiva multi-token (MTP) |
| Parametros totales | 48.116.926.336 (48,12B) segun metadatos del Hub |
| Parametros activos | No disponible de forma explicita en la ficha del repositorio; el nombre indica una configuracion "A3B" (rama derivada de Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados ternarios en `PTQ1_0` (1,75 bpw) o `PQ2_0` (2,125 bpw); atencion y atencion lineal en Q6_K; expertos compartidos, proyecciones `hc_*`, `ssm_alpha`/`ssm_beta` y clave/valor de n-gramas en Q8_0; `ple_conv1d` y `eh_proj` de MTP en F16; tabla de n-gramas en Q2_0 o IQ4_NL |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes `PTQ1_0`, `PQ2_0`, con y sin tabla `IQ4_NL`), `mmproj` para vision e `imatrix` |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE con capas de atencion completa intercaladas con atencion lineal, terminos de mezcla de flujo (`hc_*`) y parametros propios de un bloque SSM. De los 256 expertos enrutados por capa se eliminaron 64, dejando 123 tensores ternarios que suman 24,8B pesos. Cada peso ternario toma valores en {-1, 0, +1} con una escala por cada 128 pesos. La tabla de n-gramas (20,48B pesos) es el componente individual mas grande de cada fichero: 5,76 GB en Q2_0 y 11,5 GB en la variante IQ4_NL. El tokenizer declara `qwen35` como preprocesador y produce los mismos IDs que el tokenizer de Qwen4, comprobado sobre 142.000 tokens de codigo, JSON, Markdown y ocho idiomas.

El proceso de construccion tuvo tres fases. Primero, redondeo ternario capa por capa con curvatura K-FAC, tomando las activaciones de las capas ya ternarias inferiores; ese punto de partida puntua KL 0,5362 y top-1 76,96 %. Despues, QAD: solo se entrenaron los expertos enrutados y la cabeza MTP (24,8B parametros modificables, 2,8B congelados en sus tipos de exportacion), con perdida KL frente a la distribucion top-k del profesor BF16 precalculada una vez. El corpus (Razor) combina sesiones de codificacion agentica, codigo en ocho idiomas, conversacion instructiva, matematicas, ciencia y texto multilingue, en ventanas de 16.384 tokens, durante 5.318 pasos (dos epocas), lr 1e-5 con coseno hasta 1e-7, sobre dos RTX PRO 6000. La evaluacion de retencion usa 305 ventanas y 1.202.514 posiciones puntuadas nunca vistas en entrenamiento. La curva de entrenamiento pasa de KL 0,4148 / top-1 80,24 % en el paso 0 a KL 0,2283 / top-1 85,92 % en el paso 5.318. Por ultimo, los latentes entrenados se exportaron en su formato exacto, con verificacion tensor a tensor sin discrepancias.

## Capacidades
- Generacion de texto y codigo orientada a programacion y flujos agenticos, segun la declaracion del autor (tags `coding` y `agentic-coding`).
- Capacidades de razonamiento y matematicas presentes en el corpus de destilacion (matematicas, ciencia e instrucciones conversacionales).
- Entrada de imagen mediante `mmproj` (`Q8_0` de 0,61 GB o `BF16` de 0,90 GB). La torre de vision no se entreno; los proyectores son los mismos del repositorio clasico.
- Decodificacion especulativa mediante cabeza MTP incluida en todos los ficheros del modelo.
- Soporte multilingue limitado a ingles y chino de forma declarada, con codigo en ocho idiomas en el corpus de entrenamiento.
- Tool calling y function calling: no se detallan de forma explicita en la informacion disponible, aunque la naturaleza agentica del modelo base y el tag `agentic-coding` apuntan a soporte; no se puede confirmar con datos de la ficha.
- Modo de etiquetas think: no disponible.

## Casos de uso
- Asistente de codigo en estacion de trabajo local: con 13,78 GB (PTQ1_0) o 14,94 GB (PQ2_0), el modelo cabe en GPU de consumo de 24 GB y permite autocompletado y refactorizacion sin enviar el codigo a un servicio externo.
- Agente de programacion multi-paso: la cabeza MTP integrada acelera la decodificacion en sesiones largas con muchas iteraciones cortas, tipico de bucles de edicion y ejecucion de tests.
- Generacion de codigo en pipelines de CI/CD: si el modelo base expone tool calling, puede llamarse a herramientas y runners dentro de una tarea automatizada; la cuantizacion ternaria reduce el coste de memoria por instancia frente a un BF16 de 70,6 GB.
- Despliegue en servidores con multiples instancias: frente a la version BF16, la variante ternaria multiplica el numero de copias servibles por GPU, util para atencion en lote de peticiones de codigo o chat.
- Revision de codigo y analisis de imagenes tecnicas: la entrada de imagen mediante `mmproj` permite interpretar diagramas, capturas de errores o esquemas junto al codigo, desplegando conjuntamente el GGUF y el proyector.
- Integracion en entornos aislados o sin red: el formato GGUF con motor local `xOllama` o `opencoti` es adecuado para entornos de desarrollo con requisitos de confidencialidad, aunque restringidos a esos dos motores.
- Extraccion estructurada y generacion de JSON, dado que el tokenizer se valido sobre JSON y Markdown con los mismos IDs que Qwen4.

## Benchmarks y rendimiento
La ficha del autor publica cifras de fidelidad frente al BF16 (KL menor y top-1 mayor son mejores), medidas sobre 305 ventanas y 1.202.514 posiciones con el motor `opencoti` c14-r32:

| Version | Tamano | KL | top-1 |
|---|---:|---:|---:|
| Paso 0 (redondeo ternario K-FAC, antes de QAD) | 13,78 GB | 0,5362 | 76,96 % |
| Ternary PTQ1_0 (este repositorio) | 13,78 GB | 0,2269 | 85,86 % |

Curva de entrenamiento en evaluacion de retencion:

| Paso | 0 | 2000 | 3000 | 4000 | 5318 (final) |
|---|---:|---:|---:|---:|---:|
| KL | 0,4148 | 0,2353 | 0,2321 | 0,2292 | 0,2283 |
| top-1 | 80,24 % | 85,48 % | 85,70 % | 85,84 % | 85,92 % |

No se han publicado resultados de benchmarks de tarea (HumanEval+, MBPP+, LiveCodeBench, MultiPL-E, IFEval, cyber): el autor indica que estan en ejecucion. Tampoco hay datos publicados para `PQ2_0` ni para las variantes `-IQ4NL` en la informacion disponible.

## Requisitos de hardware
- Memoria para los pesos: 13,78 GB (PTQ1_0), 14,94 GB (PQ2_0), 19,54 GB (PTQ1_0-IQ4NL) y 20,70 GB (PQ2_0-IQ4NL), sin contar el contexto KV ni los buffers del motor.
- GPU de consumo: las variantes PTQ1_0 y PQ2_0 caben en tarjetas de 16 GB en escenarios de contexto corto y en cualquier tarjeta de 24 GB (RTX 3090, RTX 4090 o equivalentes) con holgura para contexto y overhead. Las variantes `-IQ4NL`, con 19,54-20,70 GB, quedan muy justas en 24 GB y requieren vigilar el contexto.
- GPU de datacenter: A100 40/80 GB, H100, L40S y RTX PRO 6000 admiten las cuatro variantes con contexto amplio; no hay cifras de latencia ni throughput publicadas en la informacion disponible.
- Motores de despliegue: exclusivamente `xOllama` (0.40.24-xollama.2 o superior) y `opencoti` (c14 r32 o superior). `llama.cpp` estandar, `Ollama` estandar y, segun el autor, el fork de llama.cpp de PrismML no cargan estos ficheros. Para motores estandar hay que usar los cuantizados clasicos del repositorio `Qwen4-27B-A3B-Coder-GGUF`.
- Vision: sumar 0,61 GB (`mmproj` Q8_0) o 0,90 GB (`mmproj` BF16) si se usa entrada de imagen.
- Decodificacion especulativa: la cabeza MTP ya esta incluida en los pesos, sin memoria adicional relevante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Coder-Ternary-GGUF (PTQ1_0) | 48,12B totales, 24,8B en expertos ternarios | No disponible | 13,78 GB, 2,29 bpw | Apache 2.0 | GGUF; requiere `xOllama` u `opencoti` |
| Qwen4-27B-A3B-Coder-Ternary-GGUF (-IQ4NL) | 48,12B totales | No disponible | 19,54-20,70 GB, 3,25-3,44 bpw | Apache 2.0 | GGUF; requiere `xOllama` u `opencoti` |
| Qwen4-27B-A3B-Coder-GGUF (cuantizacion clasica del mismo autor) | 48,12B totales | No disponible | Cuantizaciones clasicas sin dato de tamano en la informacion | Apache 2.0 | GGUF; compatible con motores estandar |
| Qwen4-27B-A3B-Coder (modelo base en BF16) | 48,12B totales | No disponible | ~70,6 GB de repositorio | Apache 2.0 | Pesos originales del autor |

La comparativa con modelos de otras familias no se puede completar: la informacion disponible no incluye datos de modelos alternativos de terceros con los que medir parametros, contexto o rendimiento. Tampoco hay valores de benchmark de tarea para ninguno de los formatos de este repositorio que permitan situarlos frente a otras cuantizaciones.

## Limitaciones y advertencias
- Compatibilidad de motores muy restringida: los tipos `PTQ1_0`/`PQ2_0` y la tabla `Q2_0` solo funcionan en `xOllama` y `opencoti`; los motores habituales (`llama.cpp`, `Ollama`, `vLLM`, `TGI`) no cargan estos ficheros.
- Ficha en construccion: los benchmarks de tarea no se han publicado, por lo que no hay evidencia publica del impacto real de la cuantizacion en HumanEval+, MBPP+, LiveCodeBench, MultiPL-E o IFEval.
- Fidelidad medida solo en evaluacion interna del autor (305 ventanas, 1,2M de posiciones) y solo publicada para `PTQ1_0`; no hay datos de `PQ2_0` ni de las variantes `-IQ4NL`.
- Riesgo de alucinacion: no hay mediciones publicadas; al ser un modelo destilado y cuantizado a ternario, la deriva respecto al BF16 (KL 0,2269) puede acumularse en tareas de razonamiento o generacion larga sin validar.
- Idiomas: solo se declaran ingles y chino; no hay garantia de calidad en castellano ni en el resto de idiomas del corpus, mas alla del codigo en ocho lenguajes usado durante el entrenamiento.
- Vision no entrenada: los proyectores de imagen provienen del modelo base y no se reentrenaron durante la QAD, por lo que la interfaz multimodal no se beneficia de la destilacion ternaria.
- Longitud de contexto no especificada: el entrenamiento uso ventanas de 16.384 tokens, pero la ficha no declara el contexto maximo desplegable.
- Uso comercial: la licencia Apache 2.0 lo permite; la restriccion practica es tecnica (motores no estandar), no legal. Debe verificarse ademas que el modelo base `Qwen4-27B-A3B-Coder` mantenga la misma licencia y terminos.
- Estado del repositorio: se creo el mismo dia de la ficha, con 0 descargas y 0 likes, sin validacion independiente por parte de terceros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Cuantizaciones clasicas (motores estandar): https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF
- Motor xOllama: https://github.com/mann1x/xollama
- Receta de QAD de este modelo: https://github.com/mann1x/omk-model-optimizer/tree/omk-main/omk_qad/recipes/qwen4_27b_ternary_qad
- Corpus Razor de agentic-coding: https://github.com/mann1x/omnimergekit/tree/main/recipes/qwen4_35b_a3b_prune/qad_corpus_27b_razor
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
