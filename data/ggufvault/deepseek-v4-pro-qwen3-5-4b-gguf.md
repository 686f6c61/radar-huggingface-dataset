# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-GGUF es un repositorio de cuantizaciones GGUF estáticas (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp por el usuario ggufvault a partir del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, cuyo linaje aguas arriba es unsloth/Qwen3.5-4B. El modelo base es multimodal (image-text-to-text) con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 4,66 mil millones de parámetros (4.326.350.848 según los metadatos del Hub), lo que lo sitúa en la categoría de modelos pequeños con capacidad de visión y razonamiento.

El propósito de este repositorio no es entrenar un modelo nuevo, sino ofrecer pesos listos para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con una plantilla de chat ChatML compatible con modo thinking y con tool calling. La cuantización se realizó con un corpus de calibración híbrido (bartowski_v6) que mezcla chat multiturno, llamadas a herramientas, código y razonamiento matemático, lo que busca preservar el comportamiento en esas cuatro áreas tras la compresión.

Es relevante ahora porque permite desplegar un modelo multimodal de ~4,3B parámetros con licencia Apache 2.0 en hardware de consumo, algo poco habitual en modelos con soporte de visión y etiquetas think. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con visión) |
| Parametros totales | 4,66B en la model card; 4.326.350.848 según metadatos del Hub (dato discrepante) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); variantes iMatrix en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, una familia de transformers multimodales de Qwen que admite entradas de texto, imagen y vídeo, según se desprende de la plantilla Jinja2 incluida en el GGUF (con etiquetas vision_start, image_pad, video_pad y vision_end). El modelo base Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B se presenta como una destilación con SFT sobre Qwen3.5-4B, con etiquetas que indican reasoning, distillation y sft, además de deepseek como referencia de linaje. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

La innovación técnica del repositorio es la cuantización: K-Quants estáticas generadas con llama.cpp sobre un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca mantener la calidad en chat multiturno, function calling, razonamiento matemático y código. Existe también un repositorio hermano con cuantizaciones iMatrix ponderadas (IQ4_NL, IQ4_XS, IQ3_M, etc.). La plantilla de chat embebida es ChatML con soporte de thinking y de tool calling, con tokens de parada im_end e im_start.

## Capacidades

- Generación de texto conversacional en inglés y chino con plantilla ChatML.
- Razonamiento con etiquetas think (modo thinking-ready según la plantilla).
- Procesamiento de imágenes y vídeo (pipeline image-text-to-text, con mmproj para el proyector visual).
- Tool calling / function calling mediante bloques tool_call con nombre y argumentos en JSON.
- Capacidad de destilación de razonamiento heredada del linaje DeepSeek-V4-Pro sobre Qwen3.5-4B.
- Soporte de agentes multi-paso limitado por la ventana de contexto, que no está documentada.
- Multilingüismo restringido a inglés y chino; no se declaran otros idiomas.
- Compatibilidad con servidores compatibles con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp/Ollama/LM Studio.

## Casos de uso

- Asistente local multimodal en escritorio: el modelo puede recibir capturas de pantalla o fotografías junto con texto en LM Studio o Ollama, y responder con análisis de la imagen, aprovechando el proyector mmproj y la cuantización Q4_K_M para caber en GPU de consumo.
- Automatización de atención al cliente en inglés o chino: la plantilla ChatML con tokens de parada definidos permite integrarlo en un backend conversacional; la ventana de contexto no está documentada, por lo que habría que medirla antes de asumir conversaciones largas.
- Generación de código asistida en local: el corpus de calibración incluye python_code_instructions_18k_alpaca, lo que sugiere preservación de calidad en código; puede usarse como autocompletado o generación de funciones en IDE mediante llama.cpp.
- Razonamiento matemático paso a paso: el modo thinking y la calibración con gsm8k lo hacen adecuado para resolver problemas aritméticos escolares en un asistente educativo offline, con la salvedad de que no hay benchmarks publicados para este checkpoint.
- Agentes con llamadas a herramientas: el formato tool_call documentado permite conectar el modelo a APIs externas (búsqueda, calculadora, calendario) en flujos de dos o tres pasos, aunque la ausencia de datos de contexto limita la planificación larga.
- Prototipado de pipelines de visión en investigación: al ser un GGUF de 4,3B con visión y licencia Apache 2.0, sirve para experimentar con image-text-to-text en una sola GPU de 16-24 GB sin depender de APIs.
- Despliegue en entornos sin conexión: al ejecutarse en llama.cpp, Ollama o Jan, es apto para escenarios air-gapped donde no se puede enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de referencia de Qwen3.5 de tamaño pequeño copiada de unsloth/Qwen3.5-4B, pero sin cifras textuales ni evaluación específica de este checkpoint cuantizado ni del modelo destilado Jackrong.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en Q4_K_M, 5-6 GB en Q5_K_M y 6-7 GB en Q6_K, sumando el proyector visual mmproj (estimación basada en el tamaño de 4,3B parámetros; no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4; en Q4_K_M cabe en GPUs de 8 GB con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070 y superiores con cuantización Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 10,4 GB, lo que indica que contiene varias cuantizaciones y el mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-GGUF (este) | ~4,3-4,66B | no disponible | sí | apache-2.0 | GGUF en HF (0 descargas) |
| Qwen3.5-4B (unsloth) | ~4B | no disponible | sí (linaje Qwen3.5) | no disponible en la información | safetensors en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | ~4,3-4,66B | no disponible | sí | apache-2.0 | safetensors en HF |

No se dispone de datos suficientes para comparar rendimiento numérico ni contexto con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia pública de que las cuantizaciones funcionen correctamente.
- Discrepancia en el recuento de parámetros: la model card indica 4,66B y los metadatos del Hub 4.326.350.848; conviene verificar antes de dimensionar hardware.
- Longitud de contexto no documentada: no se puede planificar su uso en conversaciones largas o agentes multi-paso sin medirla.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación propio de un modelo de 4B destilado con SFT; no hay benchmarks que cuantifiquen su fiabilidad.
- El modelo base es una destilación no oficial con nombre comercial "DeepSeek-V4-Pro"; no procede de DeepSeek ni está respaldado por ellos, por lo que la calidad del destilado depende del autor Jackrong.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el linaje Qwen3.5 deben verificarse por si arrastran términos adicionales.
- La cuantización K-Quant con Q4_K_M puede degradar el razonamiento matemático y el tool calling; el corpus de calibración mitiga pero no garantiza la preservación.
- El soporte de vídeo aparece en la plantilla Jinja2, pero no hay documentación de que el proyector mmproj incluido lo soporte en la práctica.
- No se especifica la versión de llama.cpp mínima requerida para cargar la arquitectura Qwen3_5ForConditionalGeneration en GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Linaje upstream: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio iMatrix: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks de referencia: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
