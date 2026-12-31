# eloperadorcosmico/Gemma4-E4B-IT-AB-IMX-QD.gguf

## Resumen

Gemma4-E4B-IT-AB-IMX-QD.gguf es una redistribución comunitaria del modelo google/gemma-4-E4B-it, un modelo multimodal de Google de la familia Gemma 4 con arquitectura de "4B efectivos" (E4B). El autor, eloperadorcosmico, lo publica en formato GGUF con cuantización dinámica guiada por matriz de importancia (imatrix), pensada para maximizar la calidad de razonamiento y de extracción visual en español e inglés.

El paquete incluye varias variantes: una cuantización dinámica híbrida (QD, 4,26 GB), una cuantización extrema (QE, 3,83 GB) con destilación padre-hijo y una variante QE podada de vocabulario a español e inglés (QE-PR, 2,81 GB) con LoRA r=16 fusionada. También distribuye el proyector multimodal mmproj (992 MB), la matriz de importancia empleada en la calibración y una plantilla Jinja canónica para formateo de turnos y llamada a herramientas.

Además, el modelo está "abliterado": se han neutralizado direcciones de rechazo mediante proyección de activaciones, lo que reduce negativas innecesarias a cambio de renunciar a las salvaguardas de contenido del modelo base. Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 4B efectivos en GPUs de consumo (4–8 GB de VRAM) con llama.cpp y kernels CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E4B, con Per-Layer Embeddings (PLE) y proyector visual (mmproj) |
| Parametros totales | ~8B tensores almacenados; ~4.5B efectivos por token según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF: QD (dinamica hibrida, atencion en Q8_0 y FFN en K-quants/Q4), QE (extrema mixta: Q2_P4/Q2_K + anclas Q4_K + atencion Q8_0), QE-PR (vocabulario podado + LoRA r=16 fusionada sobre Q8_K_P) |
| Idiomas soportados | espanol e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-E4B-it, es un transformer multimodal (entrada de texto e imagen) con Per-Layer Embeddings (PLE), una técnica que escala el almacenamiento de embeddings por capa sin incrementar proporcionalmente el coste por token: de ahí que la variante E4B trabaje con ~4,5B parámetros efectivos y un total almacenado de ~8B. La variante comunitaria añade un proyector visual de 992 MB para entrada de imágenes, lectura de documentos y OCR.

Sobre el entrenamiento del modelo base no hay información detallada en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO: no disponible). El autor sí documenta el proceso de compresión: calibración con una matriz de importancia bilingüe (español/inglés) para proteger pesos críticos, cuantización dinámica por tipo de capa (atención en alta precisión y FFN comprimido), destilación padre-hijo de logits y estados ocultos para recuperar coherencia en la variante QE, y poda del vocabulario de 262.144 a 114.688 tokens (cierre transitivo BPE sincronizado con token_embd y per_layer_token_embd) más LoRA r=16 fusionada en la variante QE-PR para reducir repeticiones (Rep3 a 1,89%). El proceso de abliteración se realizó mediante proyección de activaciones para eliminar direcciones de rechazo.

## Capacidades

- Generación de texto y razonamiento en español e inglés.
- Entrada multimodal de imagen a texto (pipeline image-text-to-text) mediante proyector mmproj: descripción de imágenes, análisis visual técnico y OCR de documentos densos.
- Seguimiento de instrucciones conversacionales del modelo instruct, reforzado con plantilla Jinja canónica para formateo de roles y turnos.
- Soporte de llamada a herramientas (function calling) vía la plantilla Jinja canónica incluida.
- Compatibilidad con endpoints OpenAI-compatibles y llama.cpp (llama-cli, llama-mtmd-cli).
- Ejecución íntegra en GPU con CUDA (`-ngl 99`) y Flash Attention (`-fa`).
- Variante abliterada: menor tasa de respuestas negativas por defecto, a cambio de perder las salvaguardas del modelo original.

## Casos de uso

- Extracción de información de documentos escaneados: el modelo recibe imágenes con OCR implícito y puede resumir facturas, contratos o informes; el proyector de alta precisión está orientado a lectura de documentos densos.
- Asistente de análisis visual técnico en local: con ~4 GB de VRAM y el mmproj, se pueden describir diagramas, capturas de pantalla o fotografías sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Chat bilingüe español-inglés en producción: la calibración imatrix bilingüe y la variante podada de vocabulario a es+en reducen el tamaño de pesos manteniendo cobertura de ambos idiomas.
- Integración en pipelines de agentes con tool calling: la plantilla Jinja canónica permite conectar el modelo a herramientas externas vía servidores OpenAI-compatibles o llama.cpp para flujos multi-paso.
- Prototipado en GPU de consumo: la variante QE (3,83 GB) entra en GPUs de 4–6 GB de VRAM, adecuada para pruebas de concepto en portátiles con RTX con 4 GB o superiores.
- Generación y resumen de contenido en un entorno controlado donde las políticas restrictivas del modelo base generan falsos positivos (la versión abliterada evita negativas innecesarias en tareas legítimas como análisis de seguridad o literatura).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica interna de repetición (Rep3 a 1,89%) para la variante QE-PR, sin valores comparativos de MMLU, HumanEval, GSM8K ni otros.

## Requisitos de hardware

- VRAM estimada para inferencia (según variante): QD ~4,3 GB de pesos (el autor recomienda GPUs de 6–8 GB); QE ~3,8 GB (GPUs de 4–6 GB); QE-PR ~2,8 GB más contexto KV.
- Además, hay que sumar el proyector multimodal mmproj (992 MB) cuando se usa entrada de imagen.
- Producción: A100, H100, L40S, o GPUs de consumo RTX 4090/4080/4070 con 12–24 GB; cabe en GPUs de consumo desde ~6 GB para QD y ~4 GB para QE.
- Despliegue: llama.cpp (llama-cli y llama-mtmd-cli para multimodal), servidores OpenAI-compatibles basados en llama.cpp; etiquetas del repositorio mencionan CUDA y llama-cpp. vLLM, TGI, Ollama: no confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card recomienda `-ngl 99 -fa` para descarga total en GPU y Flash Attention.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma4-E4B-IT-AB-IMX-QD (este) | ~4.5B efectivos / ~8B totales | no disponible (ejemplo con `-c 8192`) | apache-2.0 | GGUF (3 variantes + mmproj) | Abliterado, imatrix bilingue, multimodal |
| google/gemma-4-E4B-it (base) | ~4.5B efectivos / ~8B totales | no disponible | apache-2.0 según este repo (no confirmado) | safetensors | Sin abliterar; pesos originales de Google |
| Gemma 3 4B IT (generación anterior) | ~4B | no disponible | Gemma terms (no confirmado) | safetensors, GGUF | Comparativa orientativa; menos variantes multimodales en GGUF |
| Otros GGUF 4B multimodal (p. ej. Qwen2.5-VL-3B) | ~3B | no disponible | depende del autor | GGUF | No disponible en la información; sin cifras comparativas |

## Limitaciones y advertencias

- La abliteración elimina salvaguardas de contenido: el modelo puede generar respuestas que le modelo base rechazaría; hay que añadir filtros propios en producción.
- Riesgo de alucinación en OCR y análisis visual, especialmente en la variante QE con bloques FFN a 2 bits; validar extracciones críticas.
- La variante QE-PR solo cubre español e inglés: cualquier texto en otro idioma se tokenizará de forma degradada al haber podado el vocabulario.
- La cuantización QE (2 bits en FFN) puede degradar razonamiento y consistencia frente a QD; la model card lo compensa con destilación y anclas Q4_K, pero no hay benchmark público que lo verifique.
- No hay datos publicados de longitud de contexto del modelo base ni de benchmarks; la única referencia operativa es el ejemplo con `-c 8192`.
- La licencia declarada es apache-2.0, pero conviene verificar los términos originales de Gemma 4 de Google antes de uso comercial, ya que el repositorio es una redistribución comunitaria.
- Archivos GGUF con vocabulario podado (QE-PR) pueden requerir una versión reciente de llama.cpp y la plantilla Jinja canónica incluida; otras herramientas pueden no compatibilizar.
- La insignia del Hub muestra ~8B parámetros por el conteo bruto de tensores (PLE); no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-E4B-IT-AB-IMX-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio llama.cpp (referenciado en la model card): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
