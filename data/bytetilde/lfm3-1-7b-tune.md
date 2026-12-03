# bytetilde/lfm3-1.7b-tune

## Resumen

bytetilde/lfm3-1.7b-tune es un ajuste fino supervisado (SFT) del modelo LFM3-1.7B de Liquid AI, distribuido por el usuario independiente bytetilde. Parte del checkpoint intermedio saidutta69/LFM3-1.7B-heretic, que a su vez deriva del modelo oficial de Liquid AI. El objetivo declarado del ajuste es mejorar la correccion de las respuestas reduciendo el numero total de tokens de tarea generados, con enfasis en generacion de codigo y seguimiento de instrucciones.

El modelo conserva la arquitectura LFM3 con aproximadamente 1.728 millones de parametros (1,73B) y una ventana de contexto heredada del modelo base de 262.144 tokens. Los pesos se publican en safetensors FP16 en dos shards (repositorio de 3,5 GB), con la tokenizer y la plantilla de chat nativas de LFM3. Requiere `trust_remote_code=True` para cargar la implementacion Python incluida en el repositorio.

Es relevante porque demuestra un ajuste fino de bajo coste (LoRA fusionado, entrenamiento en Colab) que mejora de forma medible el rendimiento en tareas de instruccion y codigo respecto al modelo base, con un 16,15 % menos de tokens generados. No obstante, los propios benchmarks del autor son de escala reducida (32 o 64 ejemplos por tarea) y las cifras absolutas siguen siendo modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, implementacion custom en el repositorio) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (heredada del base) |
| Tipos de cuantizacion | FP16 safetensors publicado; versiones GGUF en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (no es Apache-2.0 ni MIT) |
| Formato de pesos | safetensors FP16 (dos shards); GGUF en bytetilde/lfm3-1.7b-tune-gguf |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de Liquid AI, un transformer con implementacion propia incluida en el repositorio (`configuration_lfm3.py`, `modeling_lfm3.py`, `lfm3_conv.py`), lo que obliga a usar `trust_remote_code=True`. El ajuste fino se realizo mediante LoRA con rango 32 y alpha 64, tasa de aprendizaje 1e-4 y acumulacion de gradiente 8, sobre secuencias de hasta 1.536 tokens. Las actualizaciones LoRA se fusionaron en el modelo completo para producir los pesos FP16 publicados.

El conjunto de datos de entrenamiento es un dataset pequeno revisado y asistido por profesor que cubre codigo, tareas de agente, STEM y asistencia general. El checkpoint publicado corresponde a la mejor validacion en la epoca 3, paso 27. Se evaluo un candidato posterior con DPO, pero no se publico. El entrenamiento se realizo en Google Colab, lo que limita el volumen de datos y la escala de la evaluacion. La version de Transformers verificada es la 5.23.0.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa LFM3.
- Generacion de codigo, especialmente Python, con mejora medida en MBPP (de 31,25 % a 50,00 %).
- Seguimiento de instrucciones, con mejora medida en IFEval (de 21,88 % a 46,88 %).
- Razonamiento matematico basico (GSM8K, sin cambio respecto al base: 81,25 %).
- Conocimiento general (MMLU, de 37,50 % a 60,94 % en la muestra evaluada).
- Modo thinking opcional: la plantilla admite `enable_thinking=False` para desactivar el razonamiento extendido.
- Soporte de contexto largo de hasta 262.144 tokens (heredado, no reentrenado a esa longitud).
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible, aunque el dataset incluye tareas de agente.

## Casos de uso

- Generacion de codigo en pipelines de desarrollo: el modelo puede producir funciones y fragmentos Python con mayor tasa de acierto que su base (50 % en MBPP), adecuado para autocompletado o borradores que luego revisa un desarrollador.
- Asistencia en tareas de instruccion estructurada: con una mejora de mas del doble en IFEval, es util para transformar, resumir o reformatear texto siguiendo especificaciones concretas.
- Prototipado rapido en local: al pesar 1,73B parametros en FP16 (unos 3,5 GB), cabe en GPU de consumo y permite experimentar sin infraestructura dedicada.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite ingerir contratos, informes o bases de codigo extensas en una sola pasada, aunque la calidad a esa longitud no esta validada por el autor.
- Educacion y tutoria basica: puede resolver problemas aritmeticos de nivel escolar (GSM8K 81,25 %) y explicar conceptos STEM del dataset de entrenamiento.
- Evaluacion de tecnicas de ajuste fino: sirve como caso de referencia de un SFT LoRA de bajo coste con medicion de tokens, util para investigadores que comparen metodologias.
- Chat conversacional ligero: con la plantilla nativa y el modo thinking desactivable, encaja en asistentes de bajo consumo que priorizan respuestas directas.

## Benchmarks y rendimiento

Datos medidos por el autor sobre muestras reducidas (32 o 64 ejemplos por tarea):

| Benchmark | Base | Este fine-tune |
|---|---:|---:|
| GSM8K (math) | 26/32, 81,25 % | 26/32, 81,25 % |
| MBPP (Python) | 10/32, 31,25 % | 16/32, 50,00 % |
| IFEval (instrucciones) | 7/32, 21,88 % | 15/32, 46,88 % |
| MMLU (conocimiento) | 24/64, 37,50 % | 39/64, 60,94 % |
| Total combinado | 67/160, 41,88 % | 96/160, 60,00 % |

| Uso de tokens (160 tareas) | Base | Este fine-tune |
|---|---:|---:|
| Tokens de entrada | 12.435 | 12.435 |
| Tokens generados (incl. thinking) | 64.923 | 54.441 |
| Entrada + generados | 77.358 | 66.876 |

El ajuste supone un 16,15 % menos de tokens generados y un 13,55 % menos de tokens totales, con 29 respuestas correctas adicionales. El propio autor advierte que la evaluacion es de escala reducida y realizada en Colab.

## Requisitos de hardware

- VRAM estimada en FP16: unos 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 5-8 GB para secuencias cortas.
- Cuantizaciones GGUF disponibles en repositorio aparte, lo que permite ejecucion en CPU y GPU modestas (Q4 en torno a 1 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para FP16 en secuencias cortas; A100/H100 solo necesarias para contexto muy largo.
- Cabe en GPU de consumo: si, con cuantizacion GGUF o FP16 en tarjetas de 8 GB o mas.
- Despliegue: Transformers 5.23.0 con Accelerate y `trust_remote_code=True`; llama.cpp u Ollama mediante los GGUF publicados; vLLM y TGI no confirmados por la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bytetilde/lfm3-1.7b-tune | 1,73B | 262.144 | 60 % combinado (muestra propia) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (base oficial) | 1,73B | 262.144 | no disponible en esta ficha | LFM Open License v1.0 | Hugging Face |
| saidutta69/LFM3-1.7B-heretic (base inmediato) | 1,73B | 262.144 | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos base en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Evaluacion de escala muy reducida (32-64 ejemplos por benchmark) realizada en Colab; las cifras tienen alta varianza y no deben extrapolarse a produccion.
- El propio autor califica el resultado como mejorable; los porcentajes absolutos (MBPP 50 %, IFEval 46,88 %) siguen siendo bajos para uso critico.
- El contexto de 262.144 tokens es heredado, pero el ajuste fino uso secuencias de solo 1.536 tokens; la calidad en contextos largos no esta validada.
- Idiomas soportados no declarados; probablemente centrado en ingles, sin garantias para castellano.
- Requiere `trust_remote_code=True` con codigo Python propio en el repositorio; debe revisarse antes de ejecutar por implicaciones de seguridad.
- Licencia LFM Open License v1.0 con umbrales de ingresos para uso comercial; no es Apache-2.0 ni MIT. Es obligatorio conservar el fichero NOTICE.
- Riesgo de alucinacion inherente a un modelo de 1,73B; el MMLU de 60,94 % en muestra pequena no garantiza fiabilidad factual.
- No es una release oficial de Liquid AI; el soporte y mantenimiento dependen del autor independiente.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bytetilde/lfm3-1.7b-tune
- GGUF: https://huggingface.co/bytetilde/lfm3-1.7b-tune-gguf
- Modelo base inmediato: https://huggingface.co/saidutta69/LFM3-1.7B-heretic
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
