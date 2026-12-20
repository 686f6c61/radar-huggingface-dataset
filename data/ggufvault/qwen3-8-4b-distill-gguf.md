# ggufvault/Qwen3.8-4B-Distill-GGUF

## Resumen

Qwen3.8-4B-Distill-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/Qwen3.8-4B-Distill, un modelo multimodal de 4,66B de parametros derivado de Qwen/Qwen3.5-4B mediante destilacion. Lo publica el usuario ggufvault, que genera conversiones estaticas K-Quant con llama.cpp para su uso en entornos locales como Ollama, LM Studio o llama.cpp.

El modelo resuelve el despliegue local de un modelo multimodal (image-text-to-text) con capacidades de razonamiento y function calling en hardware de consumo, ofreciendo cuantizaciones Q6_K, Q5_K_M y Q4_K_M. Su relevancia radica en que combina vision, tool calling y modo de razonamiento en un tamano de 4B, con licencia Apache 2.0 y plantilla ChatML compatible con el formato de Qwen.

La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 4.326.350.848 parametros en los metadatos del Hub (la model card indica 4,66B). El repositorio ocupa 10,4 GB e incluye ficheros mmproj para el componente de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 4,66B segun model card; 4.326.350.848 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es empero-ai/Qwen3.8-4B-Distill, derivado de Qwen/Qwen3.5-4B mediante destilacion. La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagenes (pipeline image-text-to-text). La plantilla de chat es ChatML de Qwen, con soporte de etiquetas think para modo de razonamiento y de bloques tool_call para function calling. El chat template embebido en el GGUF gestiona contenido multimodal con marcadores vision_start, image_pad, vision_end y video_pad, lo que indica soporte de imagenes y video en la plantilla.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento con modo think (etiquetas think en la plantilla).
- Function calling y tool calling mediante bloques tool_call con argumentos JSON.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) y soporte de video en la plantilla.
- Razonamiento matematico con chain-of-thought (evaluado en gsm8k_cot).
- Conocimiento general multitematico (evaluado en MMLU de 57 asignaturas).
- Compatibilidad con endpoints y flujos conversacionales.
- Multilingue: solo ingles declarado.

## Casos de uso

- Asistente conversacional local en ingles: el modelo gestiona dialogos multi-turno con plantilla ChatML y etiquetas think, adecuado para despliegue en estaciones de trabajo sin conexion.
- Analisis de imagenes en local: al ser image-text-to-text con ficheros mmproj, permite describir imagenes o extraer informacion de capturas en aplicaciones de escritorio.
- Automatizacion con function calling: los bloques tool_call permiten integrar el modelo en agentes que invocan APIs externas desde entornos como Ollama o llama.cpp.
- Resolucion de problemas matematicos paso a paso: el modo chain-of-thought y los resultados en gsm8k_cot lo hacen util para tutoria o verificacion de calculos.
- Generacion de codigo asistida: el corpus de calibracion incluye instrucciones de Python, y el modelo puede usarse en editores con integracion de llama.cpp.
- Prototipado de agentes multi-paso: la combinacion de razonamiento y tool calling permite construir pipelines de agentes en local con LM Studio o Open WebUI.
- Evaluacion de modelos en investigacion: las cuantizaciones Q4_K_M a Q6_K permiten comparar el impacto de la cuantizacion en tareas de razonamiento y vision.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras previas a la cuantizacion):

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu (CoT, 57 asignaturas) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 asignaturas) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 10,4 GB en total, por lo que cada cuantizacion individual sera menor (Q4_K_M aproximadamente 2,5-3 GB, Q6_K aproximadamente 4 GB, estimacion orientativa).
- GPU recomendadas: no disponibles en la informacion; por tamano de 4B, cabria en GPUs consumer de 8 GB o mas.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 8 GB, RTX 4060, RTX 4070 y superiores con cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-GGUF | 4,66B | no disponible | apache-2.0 | GGUF | Multimodal, tool calling, modo think |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible | safetensors | Modelo base upstream, sin destilar |
| empero-ai/Qwen3.8-4B-Distill | 4,66B | no disponible | apache-2.0 | safetensors | Version sin cuantizar del mismo modelo |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- La destilacion degrada gsm8k_cot respecto al modelo base (-0,065), aunque mejora MMLU de forma notable.
- Riesgo de alucinacion propio de modelos de 4B, especialmente en tareas de conocimiento abierto.
- La longitud de contexto no esta documentada; conviene verificarla antes de usos con ventanas largas.
- Las cuantizaciones Q4_K_M pueden introducir perdida adicional de precision en tareas de razonamiento y vision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base upstream.
- El soporte de video en la plantilla no implica necesariamente capacidad entrenada para video; verificar antes de usar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
