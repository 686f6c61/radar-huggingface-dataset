# ggufvault/Qwen3.8-4B-Distill-GGUF

## Resumen

Qwen3.8-4B-Distill-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen3.8-4B-Distill, desarrollado por empero-ai y publicada por el repositorio ggufvault. El modelo resuelve el problema de desplegar localmente un modelo vision-lenguaje de aproximadamente 4.660 millones de parametros en hardware de consumo, ofreciendo cuantizaciones estaticas K-quant (Q6_K, Q5_K_M y Q4_K_M) compatibles con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Se trata de un derivado por destilacion de Qwen/Qwen3.5-4B con arquitectura Qwen3_5ForConditionalGeneration, orientado a razonamiento (etiquetas think), function calling y comprension de imagenes y video. El repositorio tiene 10,4 GB, 2.749 descargas y licencia Apache 2.0, lo que lo hace viable para uso comercial.

Su relevancia actual radica en combinar capacidades multimodales y de razonamiento en un tamano manejable para inferencia local, con soporte nativo de plantilla ChatML y un formato de tool calling documentado, sin necesidad de depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision, tipo Qwen3.5) |
| Parametros totales | 4,66B segun model card; 4.326.350.848 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes iMatrix en repo separado (IQ4_NL, IQ4_XS, IQ3_M) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Modelo base | empero-ai/Qwen3.8-4B-Distill |
| Linea upstream | Qwen/Qwen3.5-4B |
| Metodo de cuantizacion | Conversion K-quant estatica via llama.cpp |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + codigo + CoT) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repositorio | 10,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-4B-Distill deriva de Qwen/Qwen3.5-4B y emplea la arquitectura Qwen3_5ForConditionalGeneration, que integra procesamiento de texto e imagen/video con tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). El nombre y los tags indican un proceso de destilacion sobre el modelo Qwen3.5-4B original, con capacidades de razonamiento (etiquetas think) y function calling habilitadas mediante la plantilla ChatML.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-quant, calibrada sobre un corpus hibrido bartowski_v6 que combina Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla busca preservar el comportamiento en chat multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y generacion de codigo tras la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de destilacion ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML.
- Razonamiento explicito mediante etiquetas think (modo thinking).
- Comprension de imagenes (image-text-to-text) y soporte de entrada de video en la plantilla.
- Soporte de function calling / tool calling con formato `<tool_call>` y bloque `<tools>`.
- Razonamiento matematico con cadena de pensamiento (evaluado en GSM8K CoT).
- Generacion de codigo, segun el corpus de calibracion (Python y codigo general).
- Conocimiento multidisciplinar en 57 materias (evaluado en MMLU CoT).
- Capacidad de agentes y razonamiento multi-paso derivada del soporte de tool calling.
- Multilingue: no disponible; la model card solo declara ingles.

## Casos de uso

- Asistente local multimodal en escritorio: el modelo procesa imagenes y texto en una sola llamada gracias al formato image-text-to-text, integrándose en LM Studio o Jan para consultas sobre capturas de pantalla, documentos escaneados o fotografias sin enviar datos a la nube.
- Atencion al cliente con tool calling: la plantilla ChatML incluye bloque `<tools>` y respuesta `<tool_call>`, lo que permite conectar el modelo a APIs internas (consultas de pedidos, estado de tickets) en despliegues con Ollama o llama.cpp y latencia baja en GPU de consumo.
- Generacion de codigo asistida en el IDE: las cuantizaciones Q4_K_M y Q5_K_M caben en GPU de 8 a 12 GB, lo que habilita autocompletado y explicacion de codigo en local; el corpus de calibracion incluye instrucciones de codigo Python, lo que reduce la degradacion tras cuantizar.
- Razonamiento matematico paso a paso: el modelo soporta cadena de pensamiento y fue evaluado en GSM8K CoT; es adecuado para tutoria o resolucion de problemas escolares en local, con la advertencia de que su exact-match es inferior al del base Qwen3.5-4B.
- Agentes autonomos de bajo coste: con function calling documentado y think mode, puede orquestar tareas multi-paso (buscar, calcular, invocar herramientas) en entornos donde no es viable enviar datos a APIs comerciales.
- Procesamiento de video en edge: la plantilla admite tokens `<|video_pad|>`; combinada con una cuantizacion Q4_K_M, permite analisis de fotogramas en servidores pequenos o mini-PCs con GPU.
- Clasificacion y extraccion de informacion sobre imagenes: el pipeline image-text-to-text permite transcribir facturas, resumir graficas o describir escenas para pipelines de indexacion documental local.

## Benchmarks y rendimiento

Datos copiados del modelo base empero-ai/Qwen3.8-4B-Distill (cifras previas a la cuantizacion):

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu (CoT, 57 materias) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 materias) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible. Las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 3,0-3,5 GB de pesos; con overhead de contexto y proyeccion multimodal (mmproj), entre 4,5 y 6 GB.
- VRAM estimada para Q5_K_M: aproximadamente 3,7-4,2 GB de pesos; entre 5,5 y 7 GB con overhead.
- VRAM estimada para Q6_K: aproximadamente 4,5-5,0 GB de pesos; entre 6,5 y 8 GB con overhead.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas para Q4_K_M; 8 GB para Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidor compatible con la API de OpenAI mediante llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.8-4B-Distill-GGUF | 4,66B (4.326.350.848 segun Hub) | no disponible | Si (imagen y video) | Apache 2.0 | GGUF Q4/Q5/Q6 y variantes iMatrix |
| empero-ai/Qwen3.8-4B-Distill | 4,66B | no disponible | Si | Apache 2.0 | safetensors en Hugging Face |
| Qwen/Qwen3.5-4B | 4B (aprox.) | no disponible | Si | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B en GGUF (terceros) | 4B (aprox.) | no disponible | Si | Apache 2.0 | Repos GGUF comunitarios |

Los datos de benchmarks del modelo base indican que Qwen3.8-4B-Distill mejora el MMLU CoT (+0,199 en flexible-extract) pero empeora el GSM8K CoT (-0,065) frente a Qwen3.5-4B. No hay datos comparativos del impacto de las cuantizaciones GGUF especificas.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`language: en`); no hay evidencia de calidad en castellano ni en otros idiomas.
- La destilacion degrada el rendimiento en GSM8K CoT un 6,5% respecto a Qwen3.5-4B, segun las cifras del propio autor.
- Riesgo de alucinacion inherente a un modelo de 4,66B, agravado por cuantizaciones agresivas (Q4_K_M).
- Contexto largo: la longitud de contexto no esta documentada en la ficha; no debe asumirse un tamano especifico sin verificar la configuracion de llama.cpp.
- Las cuantizaciones K-quant estaticas pierden precision respecto a safetensors; para tareas sensibles (matematicas estrictas, codigo critico) se recomienda Q6_K o el modelo sin cuantizar.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero el modelo base proviene de Qwen3.5 y debe verificarse que la cadena de licencias se mantiene en Apache 2.0.
- La arquitectura multimodal exige cargar tambien el archivo mmproj correspondiente; sin el, el modelo no procesa imagenes.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Repositorio iMatrix (variantes IQ): https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
