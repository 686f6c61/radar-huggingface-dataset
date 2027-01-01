# ggufvault/LightOnOCR-3-4B-i1-GGUF

## Resumen

LightOnOCR-3-4B-i1-GGUF es la cuantización GGUF del modelo multimodal lightonai/LightOnOCR-3-4B, publicada por el usuario ggufvault el 29 de diciembre de 2026. El modelo base es un vision-language de 4,5 mil millones de parámetros orientado a OCR, comprensión de documentos, tablas, formularios y grounding visual, con arquitectura Qwen3_5ForConditionalGeneration y pipeline image-text-to-text.

Esta edición i1-GGUF aplica cuantización de pesos con matrices de importancia (iMatrix) mediante llama.cpp y un perfil `kaggle_27b_q8` con corpus de calibración `vlm_multimodal`, compuesto por sondas de OCR/GUI/gráficos, Bartowski v5 y OpenHermes-2.5. El resultado son ficheros IQ4_XS más un proyector multimodal (`mmproj`) pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

Su relevancia radica en que permite ejecutar un modelo de OCR y comprensión documental de 4,5B parámetros en hardware de consumo con una huella de aproximadamente 2,7 GB en disco, manteniendo soporte de chat multi-turno, tool calling y plantilla ChatML con etiquetas think. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 4.205.751.296 (~4,2B segun metadatos del Hub; la model card indica 4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS con iMatrix (esta edicion); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/LightOnOCR-3-4B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF + mmproj (proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-language que procesa imágenes y texto en un único espacio de tokens. La plantilla Jinja2 incrustada en el GGUF (`tokenizer.chat_template`, 7.759 caracteres) confirma el manejo de contenidos multimodales mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y sus equivalentes de vídeo, con soporte para múltiples imágenes numeradas (`Picture N:`) y mensajes de rol sistema, usuario y asistente.

El proceso de cuantización de esta edición combina llama.cpp con matrices de importancia ponderadas (iMatrix) y un corpus de calibración multmodal denominado `vlm_multimodal`, que integra sondas de OCR, GUI y gráficos junto con Bartowski v5 y teknium/OpenHermes-2.5. El perfil aplicado es `kaggle_27b_q8` de protección de tensores, orientado a preservar la calidad en tareas de grounding de coordenadas, análisis de gráficos y diálogo multimodal. No se detallan en la información disponible datos sobre la composición exacta del entrenamiento del modelo base (número de tokens, uso de RLHF o DPO, innovaciones de decodificación) más allá de las referencias a OCR, document understanding y visual grounding en las etiquetas del repositorio.

## Capacidades

- OCR de documentos: extracción de texto de imágenes con soporte de prompts de layout.
- Comprensión de documentos: interpretación de estructuras documentales complejas.
- Tablas y formularios: reconocimiento y extracción de contenido tabular y de formularios.
- Grounding visual: análisis de gráficos y localización de coordenadas de elementos en la imagen.
- Diálogo multimodal conversacional: interacción multi-turno con contenido de imagen intercalado en la conversación.
- Tool calling / function calling: la plantilla chat soporta un bloque `<tools>` con definición JSON de funciones y formato de llamada `<tool_call>` con parámetros.
- Etiquetas think: la plantilla se presenta como "Thinking-Ready", con soporte de razonamiento según el autor de la cuantización.
- Idiomas: no disponible (la model card no especifica cobertura lingüística).

## Casos de uso

- Digitalización de facturas y formularios: el modelo procesa una imagen de documento y devuelve campo a campo el contenido estructurado, gracias a su entrenamiento orientado a OCR y formularios; adecuado para pipelines de contabilidad automatizada donde se ejecuta en local sin enviar datos a la nube.
- Extracción de tablas en informes financieros: con prompts de layout explícitos se obtiene la estructura de filas y columnas; adecuado para analistas que necesitan convertir PDFs o capturas en CSV.
- Análisis de gráficos en monitorización operativa: el modelo puede responder preguntas sobre una gráfica e indicar coordenadas de puntos mediante grounding visual, integrándose en cuadros de mando para alertas sobre capturas de paneles.
- Atención al cliente con lectura de documentos: el soporte de diálogo multimodal y ChatML permite construir asistentes que reciben una imagen (una carta, un recibo) y responden en conversación multi-turno.
- Automatización de QC en líneas de producción: combinado con tool calling, el modelo puede devolver en formato estructurado el resultado de la lectura de etiquetas o códigos legibles de una imagen y disparar funciones de corrección.
- Asistentes de escritorio para accesibilidad: al ejecutarse con llama.cpp u Ollama en un portátil, el modelo puede describir contenido de capturas o leer texto en pantalla en tiempo real sin conectividad.
- Agente de escritorio GUI: la calibración incluye sondas de GUI, de modo que el modelo puede localizar controles mediante grounding de coordenadas y emitir llamadas de función que ejecuten clics o entradas en un agente automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card proporcionada no detalla puntuaciones numéricas (MMLU, HumanEval, GSM8K ni métricas de OCR como WER o CER).

## Requisitos de hardware

- VRAM estimada: con IQ4_XS de aproximadamente 4 bits y 4,2B parámetros, se estiman entre 2,5 y 3,5 GB de VRAM para los pesos, más la memoria del proyector multimodal (`mmproj`) y el caché KV de la imagen, lo que sitúa el consumo realista en torno a 4-6 GB.
- GPU recomendadas: con esta cuantización basta una GPU de consumo de 8 GB (RTX 3060, RTX 4060, RTX 2070) para inferencia en local; para mayor throughput se recomiendan RTX 4090, L40S, A100 o H100, aunque el modelo es pequeño y no requiere hardware de datacenter.
- Consumer GPU: sí es viable en GPUs de consumo de 8 GB y superiores gracias a la cuantización IQ4_XS.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI y servidores compatibles con la plantilla ChatML (despliegue en la nube vía endpoints_compatible segun las etiquetas del repositorio). Es necesario cargar el fichero `mmproj` para habilitar la visión.
- Latencia y throughput estimados: no disponible en la documentación. El tamaño del repositorio es de 2,7 GB, condicionado por los pesos cuantizados y el proyector.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos alternativos comparables de OCR o vision-language. Como referencia dentro del mismo autor, existe el repositorio hermano `ggufvault/LightOnOCR-3-4B-GGUF` con cuantizaciones estáticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo modelo base, mientras la presente edición es IQ4_XS con iMatrix y ofrece menor tamaño a cambio de una cuantización específica calibrada.

## Limitaciones y advertencias

- Calidad de OCR condicionada por la cuantización: IQ4_XS es una cuantización de 4 bits con pérdida, por lo que tareas de precisión en texto pequeño o tablas densas pueden degradarse respecto al modelo base; para casos críticos se recomienda Q6_K o Q8_0 del repositorio hermano.
- Riesgo de alucinación: al tratarse de un modelo generativo de visión-lenguaje, puede producir texto o coordenadas inexistentes en imágenes ambiguas o de baja resolución; conviene validar la salida estructurada.
- Cobertura lingüística: no se especifican los idiomas soportados, por lo que no hay garantía documentada de rendimiento en castellano u otros idiomas distintos del entrenado originalmente.
- Longitud de contexto: no disponible, lo que limita el dimensionado del caché KV para documentos extensos o conversaciones largas.
- Restricciones de licencia: apache-2.0 permite uso comercial, aunque deben verificarse las condiciones del modelo base `lightonai/LightOnOCR-3-4B` por si el autor original impusiera términos adicionales.
- Enrutamiento de herramientas: el formato de tool calling depende de que el runtime respete la plantilla ChatML y los tokens de parada `<|im_end|>` y `<|im_start|>`; una mala configuración provoca salida mal formada.
- Configuración de visión obligatoria: sin el fichero `mmproj` correspondiente el modelo perderá la capacidad multimodal.
- Etiquetas think: la plantilla es "Thinking-Ready", por lo que el runtime debe gestionar correctamente las etiquetas think cuando el modelo las emita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/LightOnOCR-3-4B-i1-GGUF
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Cuantizaciones K-Quants estáticas del mismo modelo: https://huggingface.co/ggufvault/LightOnOCR-3-4B-GGUF
- Perfil del autor de las cuantizaciones: https://huggingface.co/ggufvault
- Recursos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
