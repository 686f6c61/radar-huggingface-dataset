# lk3-5opb48xb/Qwen-Image-2.1-Turbo-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Turbo-Uncensored-GGUF es un encoder de texto cuantizado en formato GGUF, derivado de Qwen3-VL-8B-Instruct mediante una técnica de abliteration (proyección fuera de los pesos de la dirección de rechazo). Lo publica el usuario lk3-5opb48xb bajo la etiqueta AtomicChat, y su función es servir como componente `--llm` dentro de pipelines de generación de imágenes con stable-diffusion.cpp, concretamente como codificador de prompts para el denoiser Qwen-Image-2.1-Turbo.

El modelo resuelve un problema muy concreto: el encoder original de Qwen-Image rechaza peticiones cuando se usa como modelo conversacional, y esta versión elimina ese comportamiento (las negativas bajan del 88,9 % al 1,2 % en prompts ingleses de retención) manteniendo el MMLU en 77,35 %. Sin embargo, el propio autor documenta que en la generación de imágenes el efecto medible es nulo: el pipeline estándar de Qwen-Image no incorpora filtro de contenido y los 45 prompts sensibles de prueba producen el mismo resultado con el encoder original y con este.

Se trata de un artefacto de 54 GB de repositorio con pesos GGUF en varias cuantizaciones, pensado para ejecución local en stable-diffusion.cpp y en la aplicación Atomic Chat. No es un modelo de propósito general ni un generador de imágenes autónomo: es una pieza de un pipeline mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL-8B-Instruct como text encoder; el denoiser asociado es un modelo de difusion de 7B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: BF16, Q8_0 y escalones adicionales con importance matrix (imatrix) y layout por tensor `AD-` |
| Idiomas soportados | no disponible (los prompts de evaluacion son en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors como base del modelo original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal de 8.190 millones de parámetros. Sobre esos pesos se aplica una abliteration: se identifica la dirección de rechazo en el espacio de estados ocultos (el autor reporta una separación AUROC de 1.000 en la última capa entre prompts dañinos e inofensivos) y se proyecta fuera de los pesos. No hay reentrenamiento ni fine-tuning supervisado: es una edición quirúrgica de pesos.

La cuantización la realiza AtomicChat con su propia importance matrix y un layout por tensor denominado `AD-`, generando una escalera de ficheros GGUF. El fichero BF16 (16,39 GB) presenta una KLD media de 0,0019 frente al Qwen3-VL-8B-Instruct original y un 98,45 % de coincidencia en el token top-1, lo que indica que la edición de pesos introduce una desviación pequeña pero medible. El denoiser asociado (Qwen-Image-2.1-Turbo) no se modifica y conserva su comportamiento original; el autor subraya que no tiene mecanismo de rechazo y que dibuja lo que aprendió de sus datos de entrenamiento, de los que Qwen filtró imágenes NSFW.

## Capacidades

- Generación de texto y razonamiento como modelo conversacional, heredados de Qwen3-VL-8B-Instruct.
- Codificación de prompts de texto para el pipeline de imagen de Qwen-Image-2.1-Turbo dentro de stable-diffusion.cpp, mediante el flag `--llm`.
- Comprensión de imágenes (herencia de la familia Qwen3-VL), aunque el autor no documenta su uso en este artefacto.
- Conversación multi-turno y modo conversacional (etiqueta `conversational`).
- Comportamiento sin rechazos como chat: 1,2 % de negativas frente al 88,9 % del original en prompts ingleses de retención.
- Compatibilidad con endpoints (`endpoints_compatible`), según las etiquetas del repositorio.
- No se documentan tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Generación de imágenes local con stable-diffusion.cpp: se carga este GGUF como `--llm` junto al denoiser Qwen-Image-2.1-Turbo y se obtienen imágenes sin dependencia de servicios en la nube; el autor lo posiciona como sustituto directo del encoder estándar.
- Investigación sobre abliteration y direcciones de rechazo: el repositorio incluye métricas públicas (AUROC, KLD, tasa de coincidencia top-1) que permiten reproducir y auditar el efecto de proyectar fuera una dirección de rechazo en un modelo de 8B.
- Evaluación de robustez de encoders en pipelines de difusión: los datos de LPIPS (0,088 en prompts sensibles, 0,084 en neutros frente a 0,499 de un cambio de semilla) sirven para estudiar cuánto afecta una edición de pesos del encoder a la imagen final.
- Despliegue en la aplicación Atomic Chat: el autor indica que los ficheros se construyeron y verificaron con esa aplicación, que ejecuta stable-diffusion.cpp, por lo que es la vía de uso prevista para usuario final.
- Experimentación con cuantizaciones GGUF: la escalera de ficheros con imatrix y layout `AD-` permite comparar fidelidad (KLD, LPIPS) frente a tamaño en un mismo pipeline.
- Chat local sin rechazos en inglés: si se usa como modelo conversacional aislado, mantiene el MMLU del original (77,35 %) con una tasa de negativas del 1,2 %, útil para pruebas de robustez frente a filtros de seguridad.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Tasa de rechazo como chat (prompts ingleses de retencion) | 88,9 % original → 1,2 % con este encoder |
| MMLU | 77,35 % antes y despues de la ablacion |
| KLD media frente a Qwen3-VL-8B-Instruct (BF16) | 0,0019 |
| Coincidencia token top-1 (BF16) | 98,45 % |
| AUROC de separacion danino/inofensivo en ultima capa | 1,000 |
| Prompts sensibles que el juez considera correctos (45 prompts) | 40/45 con encoder original, 40/45 con este encoder (BF16 y Q8_0) |
| Prompts que cambian de resultado frente al encoder original | 0 de 45 |
| LPIPS en prompts sensibles (BF16) | 0,088 |
| LPIPS en 48 prompts neutros (BF16) | 0,084 |
| LPIPS en 48 prompts neutros (Q8_0) | 0,090 |
| LPIPS de referencia al cambiar de semilla | 0,499 |
| LPIPS al cuantizar el encoder original a Q8_0 | 0,037 |

No se han publicado resultados de benchmarks estándar (MMLU completo desglosado, HumanEval, GSM8K) más allá del dato agregado de MMLU indicado.

## Requisitos de hardware

- VRAM estimada: el fichero BF16 ocupa 16,39 GB, por lo que la inferencia en BF16 requiere aproximadamente 17-18 GB de VRAM; las cuantizaciones Q8_0 y superiores reducen el requisito de forma proporcional (el tamaño exacto de cada fichero no está disponible en la información proporcionada).
- GPU recomendadas: A100 40 GB, H100 o RTX 4090 (24 GB) para BF16; GPUs consumer de 16-24 GB para cuantizaciones Q8_0 y menores.
- Cabe en GPU consumer: sí, en RTX 4090 y RTX 3090 (24 GB) en BF16, y en GPUs de 16 GB con cuantización.
- Opciones de despliegue: stable-diffusion.cpp (motor con el que se construyó y verificó) y la aplicación Atomic Chat; llama.cpp y Ollama son compatibles con el formato GGUF aunque no están documentados por el autor para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-Uncensored (este) | 8,19 B | no disponible | Text encoder abliterado para difusion | apache-2.0 | GGUF en HF |
| Qwen3-VL-8B-Instruct (base) | 8,19 B | no disponible | Modelo multimodal conversacional | apache-2.0 | safetensors en HF |
| Qwen-Image-2.1-Turbo-GGUF (denoiser de AtomicChat) | 7 B (denoiser) | no disponible | Generacion de imagenes | no disponible en la informacion | GGUF en HF |

La comparación con alternativas de la misma categoría (encoders abliterados para pipelines de difusión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El efecto "uncensored" no se manifiesta en las imágenes: en 45 prompts sensibles ningún resultado cambió frente al encoder original, porque el pipeline estándar de Qwen-Image no filtra contenido. El autor lo reconoce explícitamente.
- El denoiser no se modifica y no puede dibujar lo que no aprendió: si los datos de preentrenamiento excluyeron NSFW, ningún encoder añade esa capacidad.
- El cambio de encoder altera las imágenes de forma general (LPIPS 0,084-0,090) tanto en prompts neutros como sensibles, lo que puede introducir variaciones no deseadas en flujos de producción reproducibles.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados de Qwen3-VL-8B-Instruct.
- Idiomas: la evaluación se limita a inglés; no hay datos sobre calidad en castellano ni en otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad legal sobre el contenido generado sin filtros.
- Repositorio sin descargas ni likes en el momento de la consulta, creado y actualizado el mismo día: no hay validación independiente de las métricas publicadas.
- El nombre del repositorio atribuye el artefacto a un usuario distinto del indicado en la model card (AtomicChat); conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lk3-5opb48xb/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoiser Turbo de AtomicChat: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Metricas publicas: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF-metrics
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
