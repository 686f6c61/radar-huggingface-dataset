# mudler/Qwen4-35B-A3B-Uncensored-APEX-v3-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored APEX v3 GGUF es un paquete de cuatro cuantizaciones GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por mudler, autor vinculado al equipo de LocalAI. El modelo base es un Mixture-of-Experts de 35B de parametros totales con 3B activos por token, segun indica la nomenclatura del identificador, y ha sido abladado (uncensored) para eliminar los filtros de rechazo tipicos de los modelos alineados. El objetivo de esta publicacion es ofrecer versiones cuantizadas en formatos nativos de llama.cpp listas para ejecucion local.

La relevancia tecnica esta en el metodo de cuantizacion APEX: asigna un tipo de bloque distinto a cada tensor segun su importancia (con matriz de importancia, imatrix) y, ademas, aplica un codificador con realimentacion de error de covarianza completa de estilo GPTQ sobre los 120 tensores de expertos enrutados para reajustar enteros y escalas sin cambiar el formato GGUF. Los archivos ocupan entre 27,22 GB (Mini) y 36,03 GB (Quality), e incluyen todos los 912 tensores del modelo, incluido el bloque 40 de prediccion multi-token.

El repositorio mide la perdida frente a BF16 con divergencia KL en texto publico, pero no aporta evaluaciones de tareas ni referencias de velocidad. Es una publicacion reciente (creada el 29 de diciembre de 2026) con 0 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); variante Qwen4, con bloques de atencion, atencion lineal, expertos compartidos y bloque de prediccion multi-token (`nextn`) |
| Parametros totales | 56 376 690 560 segun metadatos del Hub (etiquetado comercialmente como 35B-A3B) |
| Parametros activos | No disponible de forma explicita; la nomenclatura 35B-A3B sugiere aproximadamente 3B activos por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con tipos de bloque de llama.cpp: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q4_K, Q5_K, Q6_K, Q8_0; token_embd en Q5_K; tabla n-gram por capa en IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), cuatro variantes en un mismo repositorio |

Tamanos de los archivos (en GB decimales):

| Variante | Archivo | Tamano (GB) | Uso segun el autor |
|---|---|---:|---|
| Mini | Qwen4-35B-A3B-Uncensored-APEX-v3-Mini-MFD.gguf | 27,22 | El mas pequeno y con mayor perdida frente a BF16 |
| Compact | Qwen4-35B-A3B-Uncensored-APEX-v3-Compact-KTD.gguf | 29,51 | Intermedio entre Mini y Balanced |
| Balanced | Qwen4-35B-A3B-Uncensored-APEX-v3-Balanced-BC.gguf | 32,79 | Calidad similar al mejor archivo de terceros de su tamano |
| Quality | Qwen4-35B-A3B-Uncensored-APEX-v3-Quality-Q4f.gguf | 36,03 | El mas cercano a BF16 de los cuatro |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia Qwen4 con capas de atencion y de atencion lineal, expertos compartidos, un bloque adicional de prediccion multi-token (`nextn`, bloque 40) y una tabla de n-gramas por capa (`per_layer_token_embd`, 11,52 GB) que ocupa una parte muy significativa de cada archivo. Los archivos contienen los 912 tensores completos, a diferencia de los GGUF oficiales y de algunos de terceros, que solo incluyen 882 y omiten el bloque 40. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; tampoco hay proyector de vision en el repositorio.

La cuantizacion APEX combina dos pasos. Primero se elige un tipo de bloque estandar de llama.cpp por tensor y por bloque segun una receta, con ponderacion mediante matriz de importancia. Despues, un codificador de estilo GPTQ con realimentacion de error de covarianza completa reescribe los 120 tensores de expertos enrutados (gate, up y down, bloques 0 a 39) para ajustar la salida de la capa a BF16 en lugar de ajustar los pesos; en la variante Mini tambien se re-codifican atencion, atencion lineal y expertos compartidos. Las variantes Mini y Compact incorporan ademas un plegado de temperatura en las escalas fp16 de `output.weight` (T = 1,0299 y T = 1,0172), ajustado sobre texto de calibracion reservado; Balanced no lo aplica porque la ganancia medida quedaba por debajo del umbral del 0,3 %.

## Capacidades

- Generacion de texto conversacional en ingles, en formato compatible con endpoints y con plantilla de chat (`--jinja` en llama-server).
- Modelo abladado (uncensored): no incorpora los mecanismos habituales de rechazo del modelo alineado de origen, lo que permite respuestas sobre temas que otros modelos filtran.
- Modo de razonamiento tipo MoE con expertos compartidos y bloque de prediccion multi-token; el repositorio no documenta si el modo de pensamiento esta activo ni como se invoca.
- Soporte de tool calling y de flujos agenticos no confirmado empiricamente, aunque el autor menciona conjuntos de evaluacion de texto agentico en la medicion de KL.
- Capacidades multilingues: no disponibles.
- Vision y audio: no soportados; no hay proyector de vision y no se probo entrada de imagen.
- Decodificacion especulativa: el bloque 40 esta presente, pero el autor indica que no se ha probado decodificacion especulativa con el.

## Casos de uso

- Ejecucion local de un MoE de gran tamano en una sola GPU de gama alta: las variantes Balanced (32,79 GB) y Quality (36,03 GB) caben en GPU con 48 GB o mas y permiten servir el modelo con llama-server sin infraestructura en la nube.
- Asistentes conversacionales sin filtros de rechazo: para investigacion sobre comportamiento de modelos abladados, analisis de seguridad y evaluacion de riesgos de contenido, donde se necesita comparar respuestas con y sin alineacion.
- Generacion de texto en entornos sin conectividad: al ser GGUF nativo de llama.cpp, se puede distribuir en equipos de escritorio o portatiles con 32 a 48 GB de VRAM y ejecutar con llama-cli o llama-server.
- Prototipado de pipelines agenticos: el modelo se carga con `--jinja` y la plantilla de chat, lo que permite probar flujos multi-paso y llamadas a herramientas, aunque sin evaluaciones publicadas que lo respalden.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta divergencia KL frente a BF16 para cada variante, por lo que sirve como caso de estudio para medir el impacto de IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K y Q5_K en un MoE grande.
- Redaccion de texto largo con presupuesto de memoria ajustado: la variante Mini (27,22 GB) es la opcion mas ligera del conjunto, adecuada cuando la VRAM disponible ronda los 32 GB incluyendo contexto y buffers.
- Investigacion academica sobre modelos abiertos: la licencia Apache 2.0 permite uso comercial y modificacion con atribucion, lo que facilita su inclusion en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion frente a BF16 medidas con divergencia KL en texto publico:

| Afirmacion del autor | Resultado |
|---|---|
| Mini vs. mejores archivos de terceros de su tamano | 33 % mas cercano a BF16 |
| Compact vs. mejores archivos de terceros de su tamano | 20 % mas cercano a BF16 |
| Balanced vs. mejor archivo de terceros de su tamano | Empatado, no superior |
| Quality vs. mejor archivo de terceros de su tamano | 3 % mas cercano; empate en texto agentico |
| Todas las variantes vs. Q8_0 simple del mismo modelo | Mas alejadas de BF16 que Q8_0 |

No hay referencias de velocidad ni de evaluacion de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 27,22 GB (Mini), 29,51 GB (Compact), 32,79 GB (Balanced) y 36,03 GB (Quality) solo para los pesos; el uso real es mayor porque incluye el contexto y los buffers.
- Precision recomendada por el modelo: no disponible; el autor recomienda mantener la tabla n-gram por capa en memoria del sistema con `-ot per_layer_token_embd=CPU` durante la evaluacion, aunque no es obligatorio.
- GPU recomendadas: A100 40 GB o H100 80 GB para todas las variantes; para las mas ligeras, tarjetas consumer de 32 GB o 48 GB como RTX 5090 o RTX 4090 48 GB.
- Cabe en GPU consumer: si, en modelos con 32 GB o 48 GB de VRAM; en GPUs de 16 GB o 24 GB habria que recurrir a offloading parcial, opcion no documentada.
- Opciones de despliegue: llama.cpp (commit `cbe12fce` o posterior, obligatorio por el soporte de la arquitectura Qwen4), `llama-cli` y `llama-server --jinja`; otros backends como Metal, Vulkan, ROCm o CPU pura no se han probado.
- Latencia y throughput estimados: no disponibles; el autor no ha publicado mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored APEX v3 (este) | 56,4B totales segun Hub, ~3B activos | No disponible | Apache 2.0 | Cuantizacion APEX con GPTQ en expertos y bloque 40 incluido |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | Mismo modelo base | No disponible | Apache 2.0 | Modelo BF16 de origen, sin cuantizar |
| GGUF oficiales de Qwen4-35B-A3B | Mismo modelo base | No disponible | Apache 2.0 | 882 tensores, sin bloque 40 |
| GGUF de terceros del mismo tamano | Mismo modelo base | No disponible | Apache 2.0 | Segun el autor, Mini y Compact tienen 33 % y 20 % mas de divergencia KL |

## Limitaciones y advertencias

- Modelo abladado (uncensored): se han retirado los mecanismos de rechazo, por lo que puede generar contenido sensible, ofensivo o peligroso; el autor remite explicitamente a una seccion de uso responsable.
- Riesgo de alucinacion: no hay evaluaciones de tareas publicadas que cuantifiquen la fiabilidad del modelo base ni el impacto de la cuantizacion en tareas de razonamiento.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del ingles.
- Licencia Apache 2.0 con atribucion y aviso de cambios; no se documentan restricciones adicionales para uso comercial.
- Soporte de backend limitado: solo se probo con llama.cpp commit `cbe12fce` o posterior; no se probaron Metal, Vulkan, ROCm, CPU pura ni decodificacion especulativa con el bloque 40.
- La perdida frente a BF16 es mayor que la de un Q8_0 simple del mismo modelo, como es esperable en cuantizaciones de 3 y 4 bits.
- La divergencia KL se midio en texto publico y agentico; no hay garantias extensibles a otros dominios.
- El repositorio ocupa 125,6 GB: se debe descargar solo uno de los cuatro archivos.
- El uso de memoria real supera el tamano del archivo por el contexto y los buffers.
- No hay proyector de vision y no se probo entrada de imagen.
- El modelo es muy reciente en el Hub (0 descargas, 0 me gusta), sin validacion cruzada de terceros.

## Enlaces

- Modelo GGUF: https://huggingface.co/mudler/Qwen4-35B-A3B-Uncensored-APEX-v3-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Equipo LocalAI: https://github.com/mudler/LocalAI
- Commit de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/commit/cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4
