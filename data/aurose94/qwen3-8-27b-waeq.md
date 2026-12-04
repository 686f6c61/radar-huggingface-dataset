# auRose94/Qwen3.8-27B-waeq

## Resumen

Qwen3.8-27B-waeq es una representación cuantizada del modelo Qwen3.8-27B de Qwen, publicada por el desarrollador independiente auRose94 bajo el formato propietario waeq (weights-as-equations). En lugar de almacenar las matrices de pesos como números, cada página de 512 pesos se codifica como una curva monótona PCHIP de 8 nudos más coordenadas empaquetadas en bits, junto con una trayectoria de profundidad continua por grupo de capas. El checkpoint completo (27,78 mil millones de parámetros) se distribuye en dos anchuras: 4,25 bits por parámetro (13,78 GiB) y 6,25 bits por parámetro (20,24 GiB), frente a los 51,77 GiB del checkpoint BF16 original.

El modelo base es un transformer híbrido de atención con 64 capas (48 de atención lineal y 16 de atención completa), tamaño oculto de 5120 y un vocabulario de 248.320 entradas, además de una torre de visión de 333 tensores y una cabeza de predicción de una capa. Es relevante porque demuestra una vía de compresión alternativa a GPTQ o AWQ: sin datos de calibración ni compensación de error, logra una pérdida de perplejidad de solo ×1,028 a 4 bits y ×1,011 a 6 bits sobre el original en BF16.

La ficha corresponde a un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, validado únicamente en CPU y con un conjunto de evaluación muy reducido (1.040 tokens). No debe confundirse con una cuantización de producción: el propio autor lo presenta como una prueba de concepto de su códec.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 de atención lineal, 16 de atención completa), tamaño oculto 5120; torre de visión (333 tensores) y cabeza de predicción de 1 capa almacenadas pero no ejecutadas |
| Parametros totales | 27,78 mil millones (26,9B en el modelo de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | waeq PCHIP a 4,25 bits/parámetro y 6,25 bits/parámetro (curva monótona de 8 nudos por página de 512 pesos, redondeo al más cercano, sin calibración) |
| Idiomas soportados | No disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivos `.waeq` (payload con SHA-256 en el manifiesto); requiere la librería `waeq` v0.6.0 y transformers 5.15 o 5.25.1 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de atención: de sus 64 capas, 48 usan atención lineal y 16 atención completa, con un tamaño oculto de 5120 y un vocabulario de 248.320 entradas. Incluye además una torre de visión y una cabeza de predicción de una capa, lo que convierte al modelo original en un modelo visión-lenguaje. El artefacto waeq conserva esos componentes en el archivo (aproximadamente 0,5 GiB del archivo de 4 bits y 0,7 GiB del de 6 bits) pero nunca los lee, ya que la librería no soporta entrada de imagen.

La innovación reside en el codificador, no en el entrenamiento: waeq no reentrena ni ajusta el modelo. Cada página de 512 pesos se sustituye por una curva cuantil monótona PCHIP de 8 nudos más coordenadas empaquetadas en bits, y cada grupo de capas incorpora una trayectoria de profundidad continua (17 grupos de trayectoria y 547 tensores independientes en total). No se usaron datos de calibración ni compensación de error tipo GPTQ/AWQ; el único ajuste es el redondeo al más cercano. Los pesos se materializan en bf16 capa a capa en tiempo de ejecución, con el payload leído desde disco, de modo que el ahorro es de almacenamiento y de huella en carga, no de ancho de banda por token.

## Capacidades

- Generación de texto autoregresiva con el tokenizador y la plantilla de chat originales de Qwen3.8-27B, incluidos en el archivo (`chat_template.jinja`, `tokenizer.json`, `vocab.json`, `merges.txt`).
- Razonamiento y explicación técnica: la model card muestra una continuación greedy correcta sobre splines cúbicos y oscilaciones de Runge.
- Capacidades heredadas del modelo base (código, matemáticas, multilingüismo): no verificadas en la información disponible para este artefacto.
- Tool calling y function calling: no disponible; no se documenta soporte en la model card.
- Modo agente o razonamiento multi-paso: no disponible.
- Visión: no soportada. La torre de visión está almacenada pero waeq no acepta imágenes.
- Modo thinking con etiquetas think: no documentado para este artefacto.
- Verificación de integridad: `waeq inspect FILE --verify` recalcula el SHA-256 del payload y del archivo.

## Casos de uso

- Archivado y distribución de checkpoints con huella reducida: el archivo de 4 bits ocupa 13,78 GiB frente a 51,77 GiB en BF16 (×3,76), lo que facilita el almacenamiento a largo plazo y la transferencia del modelo completo con tokenizador y plantilla incluidos.
- Evaluación de códecs de cuantización: sirve como referencia reproducible para comparar la pérdida de nats por token de waeq frente a GPTQ o AWQ en un transformer híbrido de 27B, usando `metrics.json` como base.
- Inferencia en CPU sin GPU dedicada: el autor valida el artefacto en CPU en bf16 con `residency="disk_stream"`, adecuado para entornos donde no hay acelerador disponible.
- Pruebas de regresión de transformers: al reproducir el NLL por token exacto bajo transformers 5.15, permite detectar cambios de comportamiento entre versiones de la librería (bajo 5.25.1 la fuente y el archivo se desvían hasta 0,18 nats por token).
- Investigación sobre representación de pesos: la codificación pesos-como-ecuaciones abre líneas de trabajo sobre curvas monótonas y trayectorias de profundidad como alternativa a la cuantización escalar por bloques.
- Generación de texto técnico de baja latencia crítica: no recomendado para producción por la materialización capa a capa y la ausencia de benchmarks de GPU; útil solo en experimentación controlada.

## Benchmarks y rendimiento

| Metrica | BF16 (fuente) | waeq 4 bits | waeq 6 bits |
|---|---:|---:|---:|
| Tamaño | 51,77 GiB | 13,78 GiB | 20,24 GiB |
| Bits por parametro | 16 | 4,25 | 6,25 |
| Factor vs BF16 | 1x | 3,76x | 2,56x |
| Perplejidad | 2,5889 | 2,6610 | 2,6179 |
| Ratio de perplejidad | 1,000x | 1,028x | 1,011x |
| dNLL vs fuente | — | +0,0275 ± 0,0122 | +0,0111 ± 0,0047 |
| Coseno de logits | — | 0,9737 | 0,9962 |
| Acuerdo top-1 | — | 88,1% | 94,7% |

Medición teacher-forced sobre 8 pasajes fijos (1.040 tokens con este tokenizador), emparejada por token contra la fuente BF16, en CPU y con redondeo al más cercano. El autor advierte que las diferencias por debajo de dos errores estándar deben leerse como "sin diferencia medida" y que la perplejidad no es comparable entre modelos con tokenizadores distintos. Comparación pareada 6 bits frente a 4 bits: −0,0163 ± 0,0118 nats. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el estado actual; los pesos se materializan en bf16 capa a capa, unos 50 GiB con caché de pesos activada, con el payload en streaming desde disco.
- Almacenamiento: 13,78 GiB (4 bits) o 20,24 GiB (6 bits) para el archivo; se recomienda espacio adicional para la caché de pesos materializados.
- GPU recomendadas: no disponibles. La validación es solo en CPU; la ruta de síntesis en GPU tiene una prueba unitaria pero ningún benchmark publicado. Por el tamaño materializado, requeriría GPUs de clase A100/H100 de 80 GB o particionado, sin datos que lo confirmen.
- ¿Cabe en GPU de consumo? No hay datos; 50 GiB de pesos materializados exceden cualquier GPU de consumo actual.
- Opciones de despliegue: únicamente la librería `waeq` v0.6.0 con `EquationCausalLM.from_waeq(...)`, `device="cpu"`, `dtype=torch.bfloat16` y `residency="disk_stream"`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala que el formato ahorra almacenamiento y huella de carga, no ancho de banda de memoria por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-waeq (4 bits) | 27,78B | No disponible | `.waeq` 4,25 bits/param | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.8-27B (BF16, fuente) | 27,78B | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.5-9B híbrido cuantizado con waeq | 9B (aprox.) | No disponible | `.waeq` | No disponible | Referencia en la model card: +0,080 ± 0,020 nats a 4 bits |
| Qwen2.5-32B denso cuantizado con waeq | 32B | No disponible | `.waeq` | No disponible | Referencia en la model card: +0,066 ± 0,015 nats a 4 bits |

La comparación con GPTQ, AWQ o GGUF no está disponible en la información proporcionada; la model card solo contrasta contra otras cuantizaciones del mismo codificador.

## Limitaciones y advertencias

- Solo redondeo al más cercano: sin compensación de error estilo GPTQ/AWQ y sin datos de calibración, lo que limita la calidad frente a métodos calibrados.
- No es un archivo de modelo visión-lenguaje: waeq no acepta imágenes; la torre de visión y la cabeza de predicción se almacenan pero nunca se leen (0,5 GiB en 4 bits, 0,7 GiB en 6 bits).
- Validación exclusivamente en CPU: la pila ROCm de la máquina de desarrollo era inestable; la ruta GPU carece de números de rendimiento.
- La materialización por capas ahorra almacenamiento y carga, no memoria por token ni ancho de banda; el consumo en ejecución ronda los 50 GiB en bf16.
- Conjunto de evaluación pequeño y fijo (1.040 tokens), que no constituye un benchmark de tareas; las diferencias menores a dos errores estándar no deben interpretarse como mejora o degradación.
- Dependencia de versiones concretas: funciona con transformers 5.15 y 5.25.1, pero el comportamiento computacional difiere entre ambas (hasta 0,18 nats por token en tokens sueltos).
- Licencia Apache 2.0 heredada del modelo base, sin restricciones comerciales adicionales declaradas por el autor de la cuantización; conviene verificar los términos del modelo Qwen original.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan los del modelo base sin medición específica.
- Idiomas soportados no declarados; no se puede confirmar cobertura multilingüe del artefacto.
- Artefacto con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/Qwen3.8-27B-waeq
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la librería waeq: https://github.com/auRose94/waeq
- Versión de la librería: https://github.com/auRose94/waeq.git@v0.6.0
