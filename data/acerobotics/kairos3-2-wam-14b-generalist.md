# ACERobotics/Kairos3.2-WAM-14B-Generalist

## Resumen

Kairos3.2-WAM-14B-Generalist es un modelo de mundo y accion (world-action model, WAM) para robotica encarnada desarrollado por ACERobotics, disenado bajo el principio de "steerability": un agente de alto nivel emite instrucciones a cualquier granularidad (movimientos atomicos, subtareas o metas de largo horizonte) y el modelo las ejecuta sobre distintas morfologias de robot. Este repositorio contiene el checkpoint "generalista" de evaluacion, un unico conjunto de pesos post-entrenado a partir de Kairos3.2-WAM-14B-Base que se evalua en LIBERO, LIBERO-Plus, RoboTwin 2.0 y RoboCasa50 sin ajuste fino por benchmark.

El modelo combina un transformer de difusion (DiT) como nucleo generador de acciones con dos componentes congelados descargados de sus autores: el codificador de texto Qwen3.5-9B y el VAE de video Wan2.2-TI2V-5B. Aunque la nomenclatura comercial lo denomina "14B", el fichero safetensors real contiene 5.403.452.192 parametros (unos 5,4 mil millones) en 1.981 tensores en FP32, con pesos EMA 0.999 en el paso de entrenamiento 449.000.

Es relevante ahora porque propone un paradigma de control robotico guiado por lenguaje natural a multiples escalas temporales, con licencia Apache 2.0 (permisiva para uso comercial) y un protocolo de evaluacion reproducible que verifica por SHA-256 las estadisticas de normalizacion de acciones esperadas por cada benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) basado en DiT (diffusion transformer) con codificador de texto Qwen3.5-9B y VAE de video Wan2.2-TI2V-5B congelados |
| Parametros totales | 5.403.452.192 (segun safetensors); la nomenclatura del modelo indica "14B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, 1.981 tensores, 21.614.051.064 bytes) |

## Arquitectura y entrenamiento

El nucleo del modelo es un diffusion transformer (DiT) que genera acciones condicionadas por representaciones de texto e imagen/video. El pipeline de inferencia emplea un codificador de texto Qwen3.5-9B y un VAE de video Wan2.2-TI2V-5B, ambos congelados y descargados de sus autores originales, lo que sugiere que el modelo aprende a mapear instrucciones en lenguaje natural y observaciones visuales hacia secuencias de acciones motoras mediante difusion.

El checkpoint publicado corresponde al paso de entrenamiento 449.000 con pesos EMA (exponential moving average) de factor 0,999, post-entrenado desde Kairos3.2-WAM-14B-Base. El fichero registra los conmutadores de modelo usados en el entrenamiento y, por benchmark, el SHA-256 de las estadisticas de normalizacion de acciones que espera; el codigo de evaluacion verifica esas estadisticas antes de ejecutar. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El informe tecnico asociado es arXiv:2612.00978.

## Capacidades

- Generacion de acciones roboticas condicionadas por instrucciones en lenguaje natural a multiples granularidades: movimientos atomicos, subtareas y metas de largo horizonte.
- Control entre morfologias (embodiments) distintas, segun el diseno "agent-native" del modelo.
- Evaluacion generalista sin ajuste fino por benchmark en LIBERO, LIBERO-Plus, RoboTwin 2.0 y RoboCasa50.
- Procesamiento conjunto de lenguaje e imagen/video mediante los codificadores Qwen3.5-9B y Wan2.2.
- Soporte de post-entrenamiento sobre robots propios partiendo del modelo base con el repositorio kairos-pt.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: el modelo esta disenado para recibir instrucciones de un agente de alto nivel, pero no se detalla el mecanismo interno.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica guiada por lenguaje en entornos simulados: usar el checkpoint para reproducir los resultados de LIBERO y LIBERO-Plus y validar pipelines de control antes de trasladarlos a hardware real.
- Benchmarking de agentes encarnados: comparar el rendimiento de un agente de alto nivel sobre un conjunto fijo de pesos generalista, sin contaminacion por ajuste fino por tarea.
- Investigacion en world-action models: servir como referencia reproducible (con verificacion SHA-256 de estadisticas de normalizacion) para estudios sobre difusion aplicada a acciones.
- Post-entrenamiento en robots propios: partir de Kairos3.2-WAM-14B-Base con kairos-pt para adaptar el modelo a una morfologia concreta y reutilizar el codificador de texto y el VAE congelados.
- Evaluacion de generalizacion entre tareas: al no requerir ajuste por benchmark, permite medir cuanto generaliza un unico conjunto de pesos en RoboTwin 2.0 y RoboCasa50.
- Desarrollo de agentes jerarquicos: integrar el modelo como capa de ejecucion que recibe subtareas o metas de largo horizonte desde un planificador de alto nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que el checkpoint se evalua en LIBERO, LIBERO-Plus, RoboTwin 2.0 y RoboCasa50, y que la reproduccion se realiza con `examples/libero/run.sh` y scripts equivalentes, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP32 ocupa aproximadamente 21,6 GB solo en pesos; sumando el codificador de texto Qwen3.5-9B y el VAE Wan2.2 (congelados, descargados aparte), el requisito agregado es considerablemente mayor. No se dispone de cifras oficiales de VRAM total.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint y los componentes auxiliares, se requiere una GPU de clase profesional con memoria amplia (A100/H100 o similar).
- Cabe en GPU de consumo: no confirmado; el peso en FP32 de 21,6 GB ya supera la VRAM de muchas GPU de consumo, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: el modelo usa la libreria `kairos` y los repositorios `kairos-model` (inferencia y evaluacion) y `kairos-pt` (post-entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models o vision-language-action) con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El checkpoint esta pensado para evaluacion en simulacion (LIBERO, LIBERO-Plus, RoboTwin 2.0, RoboCasa50); no se documenta su robustez en hardware real.
- La inferencia exige estadisticas de normalizacion de acciones con un SHA-256 concreto por benchmark; usar otras estadisticas invalida la reproducibilidad de los resultados.
- La discrepancia entre el nombre "14B" y los 5.403.452.192 parametros reales del safetensors debe tenerse en cuenta al planificar recursos.
- No se detallan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los componentes congelados (Qwen3.5-9B y Wan2.2) por separado.
- El modelo depende de descargas externas de terceros (codificador de texto y VAE), lo que anade requisitos de version y disponibilidad en produccion.
- No se documentan cuantizaciones; el despliegue en FP32 puede ser inviable en entornos con memoria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ACERobotics/Kairos3.2-WAM-14B-Generalist
- Modelo base: https://huggingface.co/ACERobotics/Kairos3.2-WAM-14B-Base
- Informe tecnico: https://arxiv.org/abs/2612.00978
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-9B
- VAE de video: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
