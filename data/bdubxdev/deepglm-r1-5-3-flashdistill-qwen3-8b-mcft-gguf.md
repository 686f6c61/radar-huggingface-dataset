# bdubxdev/DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT-GGUF

## Resumen

DeepGLM R1-5.3-FlashDistill Qwen3-8B MCFT es un ajuste fino (fine-tune) del modelo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, desarrollado por el usuario bdubxdev. Se trata de una destilacion de un conjunto de datos propietario denominado GLM-5.3-Flash-Distill-MCFT, aplicada mediante LoRA con rango 32 y alpha 64, posteriormente fusionada en los pesos base. El modelo resultante conserva la arquitectura y el tamano del Qwen3-8B original, con 8.190.735.360 parametros totales.

El modelo se distribuye exclusivamente en formato GGUF, con una escalera de cuantizaciones que va desde 2 bits (3,28 GB) hasta 16 bits (16,39 GB), lo que lo hace desplegable en hardware de consumo. El entrenamiento se realizo sobre 4324 filas durante 2 epocas con tasa de aprendizaje 2e-4, scheduler coseno y longitud de contexto de 4096 tokens, con un holdout de evaluacion de 50 filas que arrojo una perdida final de 1,3795.

La relevancia de este modelo es limitada y experimental: no cuenta con descargas ni likes, no se han publicado benchmarks y la licencia es "other" sin aclarar los terminos. Su interes radica en ser un ejemplo de destilacion de razonamiento sobre una base R1-Qwen3-8B con cuantizaciones listas para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | GGUF (repo de 50,1 GB); libreria declarada transformers |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-0528-Qwen3-8B, un transformer decoder-only de 8B parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 y alpha 64, que posteriormente se fusiono en los pesos del modelo. El entrenamiento utilizo el dataset bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset, compuesto por 4324 filas, durante 2 epocas con tasa de aprendizaje 2e-4 y scheduler coseno, a una longitud de contexto de 4096 tokens. Se reservaron 50 filas como holdout de evaluacion.

La perdida de evaluacion final registrada fue de 1,3795, con un tiempo de evaluacion de 3,08 segundos y un rendimiento de 4,216 muestras por segundo. No se detalla la composicion del dataset de destilacion, el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion tecnica declarada se limita al pipeline de destilacion MCFT y a la publicacion de una escalera completa de cuantizaciones GGUF.

## Capacidades

- Generacion de texto conversacional multiturno, segun el tag "conversational".
- Razonamiento derivado de la base DeepSeek-R1-0528-Qwen3-8B (herencia no verificada en la informacion).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Prototipado de razonamiento en local: el modelo puede desplegarse con llama.cpp u Ollama en una GPU de consumo usando la cuantizacion Q4_K_M (5,03 GB), lo que permite experimentar con un fine-tune de razonamiento sin infraestructura dedicada.
- Evaluacion de pipelines de destilacion: util para investigadores que quieran reproducir o comparar el efecto de un LoRA r=32 sobre una base R1-Qwen3-8B frente al modelo original.
- Chat conversacional de contexto corto: con 4096 tokens de contexto de entrenamiento, encaja en asistentes de conversacion acotada donde no se requiere memoria larga.
- Despliegue en estaciones de trabajo con 16-24 GB de VRAM: la cuantizacion Q4_K_M o Q5_K_M permite servir el modelo en una RTX 4090 o similar para tareas de generacion de texto.
- Pruebas de integracion con LM Studio: al estar en GGUF, se puede cargar directamente en LM Studio para evaluacion cualitativa rapida por parte de desarrolladores.
- Referencia para comparativas de cuantizacion: la escalera completa (Q2_K a F16) permite medir la degradacion de calidad segun el nivel de cuantizacion en un mismo fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de evaluacion del entrenamiento (eval_loss = 1,3795 sobre 50 muestras de holdout), que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia segun la model card: 2 bits ~16 GB con contexto corto, 3 bits ~16 GB, 4 bits ~16-24 GB, 5 bits ~24 GB, 6 bits ~32 GB, 8 bits ~48 GB, F16 como referencia de precision completa.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 o H100 para Q8_0 y F16.
- Cabe en GPU de consumo: si, al menos hasta Q5_K_M en una GPU de 24 GB; Q2_K y Q3_K_M en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (segun la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepGLM R1-5.3-FlashDistill Qwen3-8B MCFT | 8,19B | 4096 (entrenamiento) | GGUF | other | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (base) | 8B aprox. | no disponible en la informacion | safetensors | no disponible | Hugging Face (modelo base) |
| Qwen3-8B (familia original) | 8B aprox. | no disponible en la informacion | safetensors, GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; al ser un fine-tune sobre un dataset de destilacion no documentado, los sesgos del dataset original son desconocidos.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Limitaciones de contexto: el contexto de entrenamiento es de 4096 tokens, lo que restringe tareas que requieran ventanas largas.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Licencia: la licencia "other" no aclara los terminos de uso comercial; es necesario contactar con el autor o revisar el modelo base antes de un uso en produccion.
- Madurez: 0 descargas y 0 likes, sin benchmarks publicados; no se recomienda para produccion sin una evaluacion propia previa.
- El dataset de destilacion (4324 filas) es pequeno, lo que puede limitar la generalizacion del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdubxdev/DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
