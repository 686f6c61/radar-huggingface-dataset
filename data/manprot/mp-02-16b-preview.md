# Manprot/MP-02-16B-Preview

## Resumen

MP-02 16B Preview es un modelo de lenguaje conversacional con capacidades de vision desarrollado por el equipo Manprot, obtenido mediante poda agresiva de expertos sobre zai-org/GLM-5.3-Flash. La arquitectura original `glm5_next` (MoE) se recorta de 288 a 8 expertos enrutados por capa en las 42 capas MoE, conservando el experto compartido, la atencion, las 3 capas densas, la cabeza MTP y el codificador de vision. El modelo resultante tiene 16,06B de parametros en las capas del transformer y 18,28B en total, incluyendo embeddings, LM head, cabeza MTP y vision encoder.

El modelo se presenta explicitamente como un experimento fallido archivado por el propio autor: la poda del 97% de los expertos degradó la memoria factual, la aritmetica y el razonamiento del modelo base. Se distribuye como preview para reproducibilidad, con la advertencia de que no sustituye a GLM-5.3-Flash. El entrenamiento de "curacion" (healing) se limitó a 22,9M de tokens en dos etapas con LoRA, sin preentrenamiento propio.

Es relevante ahora como caso de estudio tecnico sobre los limites de las tecnicas de poda de expertos (REAP) y sobre la viabilidad de recuperar capacidades mediante ajuste fino ligero tras una reduccion drastica de parametros. Su licencia MIT y sus formatos safetensors y GGUF facilitan la experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `glm5_next` (GLM-5.3-Flash podado de 288 a 8 expertos enrutados por capa) |
| Parametros totales | 18.277.182.550 (18,28B); 16,06B en capas del transformer |
| Parametros activos | No disponible (el autor no publica el numero de parametros activos tras la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (tags del repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (se conserva el aviso de copyright de Z.ai en LICENSE) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de GLM-5.3-Flash en FP8 y aplica una poda estilo REAP: en cada una de las 42 capas MoE se conservan los 8 expertos enrutados con mayor norma de salida ponderada por el router (gate x norma de salida del experto), medida sobre un conjunto de calibracion de 102k tokens. Las filas del router se recortan en consecuencia. El experto compartido, la atencion, las 3 capas densas, la cabeza MTP y el codificador de vision permanecen intactos. La perdida en validacion justo despues de la poda fue de 3,725.

La curacion se realizo en dos etapas con LoRA (rango 64, alpha 128, sobre todas las proyecciones de atencion y MLP, incluidos los expertos enrutados) y routers entrenados por completo, con AdamW, learning rate 1e-4 y 8e-5 respectivamente, calentamiento y decaimiento coseno, fragmentos de 2.048 tokens y perdida solo en turnos del asistente. La etapa 1 uso 10,9M de tokens en 174 pasos (perdida de 3,725 a 2,105); la etapa 2 uso 12,1M de tokens nuevos en 193 pasos (perdida de 2,449 a 2,218 en un conjunto de validacion distinto). En total, 22,9M de tokens de curacion y 13 conjuntos de datos de healing mas 3 de calibracion, compuestos casi exclusivamente por texto generado por GLM-5.3 o GLM-5.3-Flash (prosa, chat multi-turno, razonamiento, codigo, salida estructurada, trazas de agentes y function calling).

## Capacidades

- Generacion de texto conversacional y roleplay, ambito en el que el autor lo describe como "razonablemente decente".
- Modo de razonamiento (thinking), con tendencia a producir cadenas de pensamiento excesivamente largas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision heredado del modelo base (0,56B de parametros).
- Soporte de function calling y tool calling, reflejado en los conjuntos de datos de entrenamiento especificos de function calling.
- Razonamiento agéntico multi-paso y ejecucion en terminal, a partir de trazas de SWE-smith y ejecuciones de agentes.
- Generacion de codigo y correccion de errores, con datos de destilacion de coding.
- Salida estructurada y seguimiento de instrucciones.
- Capacidades multilingues limitadas al ingles.
- Memoria factual, aritmetica y razonamiento general severamente degradados respecto al modelo base.

## Casos de uso

- Investigacion sobre poda de expertos: sirve como referencia reproducible para medir el impacto de reducir de 288 a 8 expertos enrutados y evaluar estrategias de curacion con LoRA.
- Prototipado de chat y roleplay de bajo coste: el modelo mantiene fluidez conversacional con 18,28B de parametros totales y licencia MIT, adecuado para demos internas donde no se exige precision factual.
- Experimentacion con despliegue GGUF: los pesos GGUF permiten probar inferencia cuantizada en hardware consumer y comparar latencia frente al modelo base.
- Generacion de codigo en entornos controlados: los datos de destilacion de coding y las trazas de agentes permiten evaluar el comportamiento en tareas de autocompletado y correccion, siempre con revision humana.
- Evaluacion de pipelines de tool calling: util para validar integraciones de function calling en frameworks de agentes antes de migrar a un modelo base con capacidades intactas.
- Docencia y divulgacion: ejemplo practico de las limitaciones de la poda agresiva y de la diferencia entre perdida de validacion y capacidades reales.
- Pruebas de vision-lenguaje basicas: el vision encoder heredado permite experimentar con tareas image-text-to-text en prototipos sin requisitos de precision.

## Benchmarks y rendimiento

El autor solo publica una media de 7 tareas de 51,29, aproximadamente 3 puntos por encima de MP-01 100M Preview. No se detallan las tareas individuales ni se ofrecen resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

| Metrica | MP-02 16B Preview | Referencia |
|---|---|---|
| Media de 7 tareas | 51,29 | MP-01 100M Preview: ~48,29 (3 puntos menos) |
| Perdida en validacion tras poda | 3,725 | No disponible |
| Perdida en validacion tras etapa 1 | 2,105 | No disponible |
| Perdida en validacion tras etapa 2 | 2,218 (conjunto distinto) | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 36,6 GB solo para pesos (18,28B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 48 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 18-20 GB; en 4 bits: en torno a 10-12 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 80GB, H100 80GB o L40S 48GB para precision completa; RTX 4090 24GB viable en cuantizacion de 8 o 4 bits.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y GPUs con 24 GB o mas usando GGUF cuantizado.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante los pesos GGUF; vLLM y TGI no confirmados para esta arquitectura podada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MP-02 16B Preview | 18,28B totales (16,06B transformer) | No disponible | MIT | Poda agresiva de GLM-5.3-Flash; capacidades degradadas |
| zai-org/GLM-5.3-Flash | No disponible | No disponible | MIT | Modelo base sin podar; referencia de calidad |
| MP-01 100M Preview | ~100M | No disponible | No disponible | Otro preview de Manprot; media de 7 tareas ~3 puntos inferior |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Experimento fallido reconocido por el autor: la poda del 97% de los expertos degradó la memoria factual, la aritmetica y el razonamiento; se esperan hechos erroneos y calculos rotos.
- Alucinacion elevada y tendencia a bucles ocasionales en la generacion.
- Cadenas de razonamiento (thinking) excesivamente largas que incrementan el coste de inferencia.
- Solo soporta ingles; no hay capacidades multilingues verificadas.
- Longitud de contexto no documentada, lo que impide garantizar ventanas largas en produccion.
- No es sustituto de GLM-5.3-Flash; no debe usarse en produccion donde se requiera precision factual o razonamiento fiable.
- Licencia MIT: permite uso comercial, pero se conserva el aviso de copyright de Z.ai y conviene revisar las condiciones del modelo base.
- Los conjuntos de datos de entrenamiento no se redistribuyen; la reproducibilidad completa no esta garantizada.
- Los pesos publicados corresponden a la version original restaurada; no hay garantia de soporte o actualizaciones futuras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manprot/MP-02-16B-Preview
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- MP-01 100M Preview: https://huggingface.co/Manprot/MP-01-100M-Preview
- Dataset Zek-Takai/glm53-flash-harvest: https://huggingface.co/datasets/Zek-Takai/glm53-flash-harvest
- Dataset shanjiaz/glm-5.3-flash-open-perfectblend-regen-25pct: https://huggingface.co/datasets/shanjiaz/glm-5.3-flash-open-perfectblend-regen-25pct
- Dataset best-distill/glm-5.3-flash-distillation-chat: https://huggingface.co/datasets/best-distill/glm-5.3-flash-distillation-chat
- Dataset open-athena/GLM-5.3-RLVR1-Training-Rollouts-2026.09.25: https://huggingface.co/datasets/open-athena/GLM-5.3-RLVR1-Training-Rollouts-2026.09.25
- Dataset sollamon/ox-alpha-glm-5.3-flash-distillation-coding-17k-raw: https://huggingface.co/datasets/sollamon/ox-alpha-glm-5.3-flash-distillation-coding-17k-raw
- Dataset open-athena/GLM-5.3-tmax-swesmith-k8-traces-2026.10: https://huggingface.co/datasets/open-athena/GLM-5.3-tmax-swesmith-k8-traces-2026.10
- Dataset liangzhidanta/claude-code-glm53-swesmith-trajectories: https://huggingface.co/datasets/liangzhidanta/claude-code-glm53-swesmith-trajectories
