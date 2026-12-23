# ggufvault/Qwen3.8-4B-Distill-GGUF

## Resumen

Qwen3.8-4B-Distill-GGUF es la version cuantizada en formato GGUF del modelo multimodal empero-ai/Qwen3.8-4B-Distill, un modelo de 4,66 mil millones de parametros derivado por destilacion de Qwen/Qwen3.5-4B. Lo publica el repositorio ggufvault, que genera conversiones estaticas K-Quant mediante llama.cpp para su uso en entornos locales como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration y admite entrada de imagen y texto (pipeline image-text-to-text), con soporte de vision mediante ficheros mmproj. La destilacion respecto al Qwen3.5-4B original mejora de forma notable el razonamiento en MMLU (de 0,354 a 0,553 en extraccion flexible) a costa de un ligero retroceso en GSM8K (de 0,850 a 0,785), lo que lo orienta a tareas de conocimiento general, conversacion y llamada a funciones mas que a aritmetica pura.

Su relevancia actual reside en que ofrece capacidades multimodales y de razonamiento en un tamano de 4B ejecutable en GPU de consumo, con licencia Apache 2.0 y pesos listos para inferencia local sin necesidad de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 4,66B (4.326.350.848 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5, con codificador de vision acoplado y plantilla de chat ChatML con soporte de etiquetas think (modo razonamiento). La variante Qwen3.8-4B-Distill se obtiene por destilacion de Qwen/Qwen3.5-4B; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion se realiza con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, llamada a funciones, razonamiento matematico con cadena de pensamiento y codigo. La plantilla de chat Jinja2 se copia del modelo base e incluye manejo de imagenes y video mediante tokens de vision.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think) y cadena de pensamiento.
- Comprension de imagenes y video (pipeline image-text-to-text, tokens de vision).
- Llamada a funciones y herramientas (function calling) con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Razonamiento multi-paso y uso en agentes.
- Generacion de codigo y resolucion de problemas matematicos (con menor rendimiento en GSM8K que el modelo original).
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML y puede invocar herramientas para consultar pedidos o incidencias mediante function calling.
- Asistente local con vision: analisis de capturas de pantalla, documentos escaneados o fotos en aplicaciones de escritorio con LM Studio u Ollama, usando el fichero mmproj para el codificador visual.
- Generacion de codigo asistida en IDE: integracion via llama.cpp u Ollama para autocompletado y explicacion de codigo, aprovechando el entrenamiento de calibracion con instrucciones de Python.
- Agentes de automatizacion de escritorio: el soporte de tool calling y razonamiento multi-paso permite orquestar llamadas a APIs locales en flujos de trabajo.
- Clasificacion y extraccion de informacion de imagenes: etiquetado de contenido visual o extraccion de texto de imagenes en pipelines de datos.
- Chatbot de conocimiento general en ingles: su mejora en MMLU (0,553 frente a 0,354 del Qwen3.5-4B) lo hace adecuado para preguntas de cultura general y soporte tecnico.
- Prototipado de investigacion en destilacion y cuantizacion: comparacion de calidad entre Q4_K_M, Q5_K_M y Q6_K en tareas de razonamiento.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras previas a la cuantizacion):

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu (CoT, 57 materias) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu (CoT, 57 materias) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M, 4-5 GB con Q5_K_M y 5-6 GB con Q6_K, mas el overhead del codificador visual (mmproj) si se usa vision.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4070 y superiores para Q5_K_M/Q6_K; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (flexible) | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-4B-Distill (GGUF) | 4,66B | no disponible | 0,553 | 0,785 | apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4B aprox. | no disponible | 0,354 | 0,850 | no disponible | Hugging Face |
| Qwen3.8-4B-Distill (original) | 4,66B | no disponible | 0,553 | 0,785 | apache-2.0 | Hugging Face (safetensors) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles, puede presentar sesgos propios de los corpus en ese idioma.
- Riesgo de alucinacion: presente como en cualquier modelo de 4B; el modo razonamiento no elimina este riesgo.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base empero-ai/Qwen3.8-4B-Distill y del linaje Qwen3.5-4B.
- Caveats para produccion: las cifras de benchmarks corresponden al modelo sin cuantizar; las versiones Q4_K_M y menores pueden degradar el rendimiento. El soporte de vision requiere cargar el fichero mmproj y un runtime compatible con multimodalidad en GGUF. La plantilla de chat debe usarse con `--jinja` en llama.cpp para el manejo correcto de herramientas e imagenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones iMatrix (i1-GGUF): https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
