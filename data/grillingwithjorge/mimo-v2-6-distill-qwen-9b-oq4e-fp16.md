# GrillingWithJorge/MiMo-V2.6-Distill-Qwen-9B-oQ4e-fp16

## Resumen

MiMo-V2.6-Distill-Qwen-9B-oQ4e-fp16 es una cuantización mixta de 4 bits del modelo MiMo-V2.6-Distill-Qwen-9B, un modelo destilado de 9.400 millones de parámetros construido sobre la arquitectura Qwen 3.5. La cuantización la ha publicado el usuario GrillingWithJorge mediante la herramienta oQ (oMLX v0.7.0), que aplica precisión mixta con grupo de 64 y mantiene los pesos en formato MLX safetensors con float16 como tipo base. El resultado ocupa aproximadamente 7 GB en disco, lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada moderada.

El interés de esta ficha reside en que es una distribución de cuantización, no un modelo entrenado desde cero: el autor no documenta el proceso de entrenamiento del modelo original, sino únicamente los detalles de la compresión. La model card confirma que se conservaron las capacidades de visión y MTP (multi-token prediction) del modelo base, y ofrece mediciones de rendimiento del motor oMLX que resultan útiles para estimar latencia y throughput en hardware Apple.

La relevancia práctica es doble: por un lado, demuestra que un modelo de ~9B con visión puede caber en un portátil con 16 GB de memoria unificada; por otro, la ausencia de licencia, idiomas y benchmarks del modelo base obliga a tratar esta ficha como una referencia de despliegue más que como una evaluación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen 3.5 (tipo de modelo declarado: `qwen3_5`) |
| Parametros totales | 9.409.813.744 (~9,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks del autor llegan a probar prefill de 65.536 tokens |
| Tipos de cuantizacion | 4 bits con precision mixta, grupo de 64, base float16 (oQ / oMLX v0.7.0) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (formato nativo de MLX, no GGUF ni safetensors estandar de PyTorch) |
| Tamano del repositorio | 7,0 GB |
| Libreria de inferencia | MLX |
| Capacidades conservadas | Vision y MTP (multi-token prediction) segun la model card |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen 3.5, segun el campo `model_type: qwen3_5` que declara la model card. Se trata por tanto de un transformer denso de aproximadamente 9,4 mil millones de parametros, con atencion por cabezas agrupadas (GQA) y las innovaciones habituales de la serie Qwen 3.5, aunque la informacion proporcionada no detalla la composicion exacta de las capas ni el esquema de atencion. El sufijo "Distill" del nombre indica que el modelo original se obtuvo por destilacion, presumiblemente a partir de un modelo mayor de la misma familia, pero no se especifican el profesor, el numero de tokens de entrenamiento, la mezcla del dataset ni si hubo fases de RLHF o DPO.

La contribucion tecnica de esta publicacion concreta es la cuantizacion. oQ aplica precision mixta por capas y por tensores con un tamano de grupo de 64, manteniendo float16 como tipo de almacenamiento base. Segun el autor, float16 ofrece un prefill aproximadamente un 20 % mas rapido en Apple Silicon M1 y M2, mientras que recomienda usar la variante no-fp16 en Macs M3 o posteriores. La model card indica explicitamente que se conservaron los pesos de vision y de MTP, lo que implica que la cuantizacion no elimino cabezas auxiliares ni el codificador visual. No se documenta ninguna innovacion de decodificacion especulativa mas alla de la propia MTP.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen 3.5 destilado.
- Procesamiento de vision: la model card confirma que los pesos visuales se conservaron en la cuantizacion, por lo que el modelo acepta entradas de imagen ademas de texto.
- Multi-token prediction (MTP): se mantiene la cabeza auxiliar de prediccion multi-token, util para decodificacion especulativa y para acelerar la generacion.
- Codigo: los benchmarks del autor usan un contexto de codigo mixto, lo que sugiere uso previsto en tareas de programacion, aunque no se aportan resultados de HumanEval ni similares.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo cabe en 7 GB de disco y ronda los 6-10 GB de memoria en inferencia segun la longitud de contexto, por lo que se puede ejecutar con MLX en un MacBook con 16 GB de memoria unificada para autocompletado, explicacion de codigo y refactorizacion en el editor.
- Procesamiento de documentos con imagenes: al conservar los pesos de vision, sirve para extraer informacion de capturas, diagramas o formularios escaneados en un flujo local sin enviar datos a la nube.
- Resumen de conversaciones largas: los benchmarks del autor muestran prefill estable hasta 65.536 tokens (177 tok/s de prefill y 21,7 tok/s de generacion), lo que permite resumir hilos de correo o transcripciones extensas en una sola pasada.
- Prototipado rapido de aplicaciones MLX: al estar en formato MLX safetensors, se integra directamente en el ecosistema `mlx-lm` y `mlx-examples`, lo que acelera la creacion de demos nativas para Apple Silicon.
- Servicio multiusuario ligero con continuous batching: la model card reporta un speedup de 5,32x al pasar de lote 1 a lote 8 en generacion, lo que hace viable atender a varios usuarios concurrentes en un solo equipo Apple de gama alta.
- Evaluacion de tecnicas de cuantizacion: como ejemplo publicado de oQ con precision mixta, resulta util para comparar calidad y velocidad frente a cuantizaciones GGUF equivalentes en el mismo hardware.
- Generacion aumentada por recuperacion (RAG) en local: con contexto de decenas de miles de tokens y latencia de prefill de ~250 tok/s en secuencias de 4-8k, es adecuado para inyectar varios documentos como contexto en cada consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de rendimiento del motor oMLX en Apple Silicon, que se reproducen a continuacion.

Rendimiento de inferencia con oMLX (peticion unica, contexto de codigo mixto):

| Prueba | TTFT (ms) | TPOT (ms) | Prefill (tok/s) | Generacion (tok/s) | E2E (s) | Memoria pico |
|---|---|---|---|---|---|---|
| pp1024 / tg128 | 4.482,3 | 29,74 | 228,5 | 33,9 | 8,278 | 6,04 GB |
| pp4096 / tg128 | 16.565,3 | 30,79 | 247,3 | 32,7 | 20,503 | 6,46 GB |
| pp8192 / tg128 | 32.922,7 | 31,23 | 248,8 | 32,3 | 36,925 | 6,70 GB |
| pp16384 / tg128 | 68.870,5 | 33,54 | 237,9 | 30,1 | 73,157 | 7,15 GB |
| pp32768 / tg128 | 159.461,8 | 41,50 | 205,5 | 24,3 | 164,756 | 8,08 GB |
| pp65536 / tg128 | 369.806,3 | 46,44 | 177,2 | 21,7 | 375,732 | 9,92 GB |

Continuous batching (pp1024 / tg128):

| Lote | Generacion (tok/s) | Speedup | Prefill (tok/s) | Prefill por peticion | TTFT (ms) | E2E (s) |
|---|---|---|---|---|---|---|
| 1x | 33,9 | 1,00x | 228,5 | 228,5 | 4.482,3 | 8,278 |
| 2x | 50,5 | 1,49x | 192,4 | 96,2 | 8.645,4 | 15,714 |
| 4x | 73,4 | 2,17x | 166,9 | 41,7 | 17.123,7 | 31,523 |
| 8x | 180,4 | 5,32x | 144,7 | 18,1 | 31.890,6 | 62,307 |

## Requisitos de hardware

- Memoria en inferencia: entre 6,04 GB (contexto de 1.024 tokens) y 9,92 GB (contexto de 65.536 tokens) de memoria pico, segun las mediciones del autor en oMLX.
- Disco: 7,0 GB para los pesos en formato MLX safetensors.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor recomienda fp16 en M1 y M2 por el prefill mas rapido, y la variante no-fp16 en M3 o posteriores.
- Cabe en GPU de consumo: si, en Macs con 16 GB de memoria unificada o mas. No esta pensado para GPUs NVIDIA, ya que el formato MLX no es compatible con CUDA.
- Opciones de despliegue: `mlx-lm` y el motor oMLX; no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama, que requieren pesos en safetensors estandar o GGUF.
- Latencia y throughput estimados: TTFT de 4,5 s para 1.024 tokens de prefill, TPOT de ~30 ms por token, generacion de 33,9 tok/s en peticion unica y 180,4 tok/s con lote de 8 en el hardware de referencia del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-oQ4e-fp16 | 9,4 B | No disponible (probado hasta 65.536) | MLX safetensors, Apple Silicon | No disponible | Hugging Face (26 descargas) |
| Qwen3 8B (familia base de referencia) | ~8 B | No disponible en esta ficha | safetensors, GGUF, MLX | Apache 2.0 (segun publicaciones habituales de Qwen) | Amplia en Hugging Face |
| Llama 3.1 8B Instruct | ~8 B | 128.000 tokens | safetensors, GGUF, MLX | Llama 3.1 Community License | Amplia en Hugging Face |

La comparacion con Qwen3 8B y Llama 3.1 8B es orientativa por tamano y categoria de despliegue local. No se dispone de datos de calidad comparables para este modelo concreto, por lo que la comparativa se limita a parametros, formato y licencia. Cualquier afirmacion sobre rendimiento relativo requeriria benchmarks que la informacion proporcionada no incluye.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar la licencia del modelo base MiMo-V2.6-Distill-Qwen-9B antes de usarlo en produccion.
- Idiomas no documentados: se desconoce que lenguas cubre el modelo base; no se debe asumir un rendimiento multilingue sin evaluacion previa.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de vision, de modo que la calidad real del modelo destilado y cuantizado es desconocida.
- Riesgo de alucinacion: inherente a los modelos de 9B destilados, especialmente en dominios especializados y con contexto largo; conviene validar las salidas en aplicaciones criticas.
- Cuantizacion de 4 bits: la precision mixta con grupo de 64 puede degradar tareas sensibles a la precision numerica (matematicas, codigo de bajo nivel) respecto al modelo original en bf16/fp16.
- Formato exclusivo MLX: no se puede ejecutar en GPUs NVIDIA ni en servidores x86 sin conversion previa, lo que limita su uso en produccion fuera de Apple Silicon.
- Repositorio con muy poca traccion: 26 descargas y 0 likes en la fecha de consulta, sin mantenimiento documentado ni comunidad de validacion.
- Aviso de re-descarga: la model card advierte que la version actual reemplaza a una anterior subida el 2026-10-13; los pesos descargados antes de esa fecha no son validos.
- Nota del autor sobre fp16: en Macs M3 o posteriores, la variante fp16 puede ser mas lenta que una no-fp16; elegir la variante adecuada segun el chip.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrillingWithJorge/MiMo-V2.6-Distill-Qwen-9B-oQ4e-fp16
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Repositorio MLX (framework): https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Modelo base MiMo-V2.6-Distill-Qwen-9B: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
