# Ahm3d40004/mmbu-track3-joint-v5-grpo

## Resumen

mmbu-track3-joint-v5-grpo es un modelo de visión-lenguaje (VLM) médico especializado, desarrollado por el usuario Ahm3d40004 como participación en el desafío MMBU (track 2 y track 3). Se construye mediante ajuste fino supervisado y aprendizaje por refuerzo (GRPO) sobre Qwen/Qwen3-VL-4B-Instruct, un modelo público de aproximadamente 4.440 millones de parámetros con licencia Apache 2.0. El modelo resuelve tareas de pregunta-respuesta visual biomédica en once modalidades de imagen, incluyendo fondo de ojo, OCT, ecografía, microscopía de fluorescencia y microscopía electrónica.

La relevancia del modelo radica en su enfoque de entrenamiento en dos etapas: una primera fase de SFT con 8.000 ejemplos abiertos y equilibrados (denominada "zero-boilerplate" porque elimina prefijos plantilla que degradan el razonamiento visual de la base) y una segunda fase de GRPO multi-tarea con recompensas verificables en cuatro habilidades (detección de objetos con cajas en píxeles, conteo exacto, metadatos multimodales y VQA abierto). Según la model card, el autor declara contaminación cero de los datos públicos del desafío.

El modelo es de tamaño compacto (4.44B parámetros, BF16), lo que lo hace desplegable en GPUs de consumo con cuantización, y no requiere código remoto ni herramientas externas: es un VLM de extremo a extremo con arquitectura Qwen3-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLM (Qwen3-VL), `AutoModelForImageTextToText` |
| Parametros totales | 4.437.815.808 (4,44B) |
| Parametros activos | no disponible (no es MoE; denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, fusionados tras SFT y GRPO) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un VLM denso de arquitectura transformer con torre de visión y proyector multimodal conectado al modelo de lenguaje. El ajuste se realiza en dos etapas. La etapa 1 es un SFT de 500 pasos con 16 ejemplos por paso (8.000 ejemplos biomédicos abiertos y equilibrados), usando LoRA (r=16, alpha=32) sobre el LLM y la torre de visión, con el proyector multimodal descongelado, learning rate coseno de 1e-5 (2e-6 para visión) y `max_pixels=512*512`. Los pesos se fusionan en BF16. Esta etapa elimina prefijos plantilla ("boilerplate") y cierra brechas de rendimiento en cinco modalidades adicionales (fondo de ojo, OCT, ecografía, microscopía de fluorescencia y microscopía electrónica).

La etapa 2 aplica GRPO multi-tarea con anclaje KL (`kl_coef=0.04`, `lr=5e-6`) durante 60 pasos con 4 rollouts por prompt, sobre cuatro habilidades con recompensas verificables: detección de objetos con cajas en píxeles, conteo con coincidencia exacta, metadatos multimodales (11 modalidades) y VQA abierto (8 modalidades). Los pesos también se fusionan en BF16. El autor declara que ningún dato del conjunto `mmbu-challenge/mmbu-public` se usó para entrenamiento, ajuste ni selección de checkpoint; los 10.887 ejemplos de SFT y 2.000 prompts de GRPO provienen de datasets biomédicos públicos externos (Omni-Med-VQA, BBBC039, Electron Microscopy, PMC-VQA, VQA-RAD, Path-VQA, ChestX-Det, Kvasir-SEG, BCCD, HAM10000, MedMNIST).

## Capacidades

- Generación de texto y razonamiento visual en el dominio biomédico, incluyendo cadena de pensamiento visual preservada de la base.
- Respuesta a preguntas visuales (VQA) abiertas sobre once modalidades de imagen médica.
- Detección de objetos con salida de cajas en coordenadas de píxeles.
- Conteo exacto de estructuras u objetos en imágenes.
- Extracción y razonamiento sobre metadatos multimodales de las once modalidades.
- Procesamiento de imágenes de fondo de ojo, OCT, ecografía, resonancia magnética, tomografía computarizada, dermatoscopia, microscopía óptica, rayos X, microscopía de fluorescencia y microscopía electrónica.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta modo de razonamiento extendido (thinking mode) ni capacidades de audio en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de imágenes de fondo de ojo en cribado de retinopatía diabética: el modelo responde preguntas abiertas sobre lesiones y estructuras en imágenes de fondo de ojo, aprovechando el ajuste específico de esa modalidad para generar descripciones clínicas estructuradas.
- Análisis de OCT en oftalmología: permite formular preguntas sobre capas retinianas y hallazgos en tomografía de coherencia óptica, adecuado por el entrenamiento equilibrado en esa modalidad.
- Apoyo a lectura de ecografías: el modelo puede responder consultas sobre estructuras visibles en ecografías, útil como segunda lectura o herramienta de formación para residentes.
- Conteo y detección en microscopía de fluorescencia: gracias a la habilidad de conteo exacto y detección con cajas en píxeles, puede cuantificar células o núcleos (por ejemplo, en ensayos con Hoechst 33342) en flujos de análisis de laboratorio.
- Análisis de microscopía electrónica: el ajuste específico en esta modalidad permite responder preguntas sobre ultraestructura celular en imágenes de electrones, un nicho poco cubierto por VLMs generalistas.
- Extracción de metadatos y preguntas de VQA en radiología (rayos X, TC, RM): el modelo puede responder consultas sobre hallazgos y metadatos de estudios, integrable en pipelines de anotación asistida.
- Evaluación comparativa en desafíos MMBU (tracks 2 y 3): sirve como referencia reproducible para investigadores que compiten en las mismas pistas, con métricas declaradas sobre `mmbu-public`.

## Benchmarks y rendimiento

Resultados declarados por el autor en validación `mmbu-public` (n = 200 estratificado, seed = 42, juez Qwen3-4B):

| Modelo | Tarea (T) | Contexto (C) | Micro-F1 | Track 2 (S_Adapt) | Track 3 (S_Efficient) |
|---|---:|---:|---:|---:|---:|
| Base Qwen3-VL-4B-Instruct | 0,3600 | 0,4342 | 0,3627 | +0,0000 | 0,3767 |
| Joint v2 (200st + 8-Mod P2) | 0,3850 | 0,7223 | 0,3889 | +0,0113 | 0,4547 |
| Joint v4 + GRPO (21,6k + GRPO) | 0,3800 | 0,7381 | 0,3800 | +0,0090 | 0,4538 |
| Joint v5 + MT-GRPO (este checkpoint) | 0,3950 | 0,7560 | 0,3950 | +0,0164 | 0,4695 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB para imágenes de resolución moderada.
- Cuantización a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se documentan cuantizaciones oficiales en la información disponible.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para BF16 sin problemas; RTX 3090/4080 (16-24 GB) viables; GPUs de 8-12 GB solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 en BF16; en RTX 4060 Ti 16 GB o RTX 4070 con cuantización.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), vLLM (soporte de Qwen3-VL), TGI y llama.cpp/Ollama si se generan GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| mmbu-track3-joint-v5-grpo | 4,44B | no disponible | Apache 2.0 | VLM médico, 11 modalidades | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4,44B | no disponible | Apache 2.0 | VLM generalista | Hugging Face |
| LLaVA-Med (referencia) | ~7B | no disponible | no disponible | VLM biomédico general | Hugging Face |
| Med-Flamingo (referencia) | ~9B | no disponible | no disponible | VLM médico few-shot | Hugging Face |

La comparación con alternativas se limita a la categoría (VLM médico de tamaño pequeño-medio); los datos de rendimiento de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta: no ha sido validado por la comunidad.
- Entrenado exclusivamente con datos biomédicos públicos; puede degradar su rendimiento en dominios generales fuera de la medicina.
- Riesgo de alucinación clínica: como todo VLM, puede generar hallazgos inexistentes; no debe usarse como dispositivo médico sin validación regulatoria.
- Sesgos potenciales heredados de los datasets de origen (Omni-Med-VQA, PMC-VQA, VQA-RAD, etc.), con posible infrarrepresentación de poblaciones y equipos.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada; las imágenes se procesan con `max_pixels=512*512` durante el entrenamiento, lo que puede limitar el rendimiento en imágenes de alta resolución.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad clínica recae en el implementador.
- El autor declara contaminación cero del conjunto público del desafío, pero esta afirmación no ha sido auditada de forma independiente.
- Los benchmarks presentados usan un juez automático (Qwen3-4B) y un subconjunto de 200 ejemplos, lo que limita la solidez estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahm3d40004/mmbu-track3-joint-v5-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Desafío MMBU (referencia): https://huggingface.co/mmbu-challenge
- Dataset Omni-Med-VQA: https://huggingface.co/datasets/simwit/omni-med-vqa-mini
- Dataset BBBC039: https://huggingface.co/datasets/niccogreek/bbbc039-cellpose
- Dataset Electron Microscopy: https://huggingface.co/datasets/hasangoni/Electron_microscopy_dataset
- Dataset PMC-VQA: https://huggingface.co/datasets/OctoMed/PMC-VQA
- Dataset VQA-RAD: https://huggingface.co/datasets/flaviagiammarino/vqa-rad
- Dataset Path-VQA: https://huggingface.co/datasets/flaviagiammarino/path-vqa
