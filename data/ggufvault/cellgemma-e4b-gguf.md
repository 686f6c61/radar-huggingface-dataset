# ggufvault/cellgemma-e4b-GGUF

## Resumen

cellgemma-e4b-GGUF es la versión cuantizada en formato GGUF del modelo google/cellgemma-e4b, una especialización de la familia Gemma 4 de Google orientada a biología computacional: transcriptómica de célula única, predicción de expresión génica y análisis de perturbaciones. La cuantización la publica ggufvault, un tercero no oficial, y genera ficheros K-Quant estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo cuenta con 7.730.531.626 parámetros (7,73 B) según los metadatos del Hub, arquitectura `Gemma4ForCausalLM` (`gemma4_text`) y una ventana de contexto máxima de 131.072 tokens (128 K). Su linaje ascendente es google/gemma-4-E4B-it, del que hereda la plantilla de chat «Gemma 4 Turn Format» y los valores por defecto de muestreo (temperature=1.0, top_p=0.95, top_k=64). Se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite desplegar localmente un modelo de dominio científico con contexto muy largo sin depender de infraestructura en la nube, algo útil para equipos de bioinformática que trabajan con datos sensibles de expresión génica y necesitan inferencia reproducible en hardware propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (`gemma4_text`) |
| Parametros totales | 7.730.531.626 (7,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repo hermano i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión estática K-Quant vía llama.cpp) |

Datos adicionales del repositorio: tamaño total del repo 28,8 GB, 2.042 descargas, 0 likes, creado el 14 de diciembre de 2026 y actualizado el 21 de diciembre de 2026. Etiquetas de dominio declaradas: biology, single-cell, transcriptomics, perturbation-prediction, gene-expression.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de la familia Gemma 4 (`Gemma4ForCausalLM`, variante de texto `gemma4_text`), con 7,73 B de parámetros y soporte de contexto de 128 K tokens. El modelo base es google/cellgemma-e4b, que a su vez deriva de google/gemma-4-E4B-it; no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original, ya que la model card de esta cuantización no las detalla.

La innovación técnica que aporta esta publicación concreta no está en el entrenamiento sino en el proceso de cuantización: conversión estática K-Quant con llama.cpp empleando el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat multi-turno, llamadas a funciones, matemáticas de tipo cadena de pensamiento y código). La composición del dataset de calibración combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros de calibración `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). La plantilla de chat embebida en `tokenizer.chat_template` es la canónica de Gemma 4, con gestión de bucles de tool calling, cierres de turno y ordenación de contenido de razonamiento; los tokens de parada son `<turn|>` y `<eos>`. El formato de prompt esperado es `<bos><|turn>system ... <turn|><|turn>user ... <turn|><|turn>model`.

## Capacidades

- Generación de texto con ventana de contexto de hasta 131.072 tokens, adecuada para documentos largos y series de datos extensas.
- Especialización declarada en biología computacional: transcriptómica de célula única, expresión génica y predicción de perturbaciones.
- Soporte de tool calling / function calling mediante la plantilla Jinja2 canónica de Gemma 4, con formato de parámetros y argumentos tipados.
- Soporte de bucles de llamadas a herramientas y razonamiento multi-paso (la plantilla contempla cierres de turno y ordenación de contenido de razonamiento).
- Formato de chat con roles system, user y model, con tokens de parada `<turn|>` y `<eos>`.
- Compatibilidad con `--jinja` en llama.cpp para aplicar la plantilla embebida.
- Capacidades multilingües: no disponibles (el Hub no declara lista de idiomas).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Análisis de datos de célula única en local: el modelo puede procesar matrices de expresión génica serializadas en texto y resumir patrones de expresión por tipo celular, beneficiándose de la ventana de 128 K para incluir metadatos experimentales completos.
- Predicción de efectos de perturbación génica: dado un conjunto de genes modificados y un contexto experimental, generar hipótesis sobre cambios de expresión, integrándolo en pipelines de priorización de experimentos CRISPR.
- Asistente de bioinformática con tool calling: conectar el modelo a funciones que consulten bases de datos genómicas o ejecuten scripts de análisis, aprovechando la plantilla de llamadas a herramientas de Gemma 4.
- Revisión de literatura científica: resumir y extraer relaciones gen-fenotipo de artículos extensos dentro de la ventana de 128 K tokens, sin fragmentar el documento.
- Generación y depuración de código de análisis: escribir scripts de Python para Scanpy, Seurat o Bioconductor, apoyándose en la calibración con instrucciones de código Python del corpus de cuantización.
- Despliegue en estaciones de trabajo sin GPU dedicada: la versión Q4_K_M permite ejecutar el modelo en CPU con llama.cpp u Ollama para prototipado y validación de hipótesis biológicas.
- Integración en interfaces de chat locales (Open WebUI, LM Studio, Jan) para equipos que no pueden enviar datos de expresión génica a servicios externos por motivos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta los parámetros del proceso de cuantización (corpus de calibración, número de chunks y tamaño de chunk), sin métricas de evaluación del modelo base ni de las versiones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia (7,73 B de parámetros): aproximadamente 8,5 GB en Q8_0, 6,5 GB en Q6_K, 5,5 GB en Q5_K_M y 4,8 GB en Q4_K_M, sin contar la caché KV, que crece de forma proporcional al contexto utilizado (hasta 128 K tokens).
- GPU recomendadas: A100 40/80 GB, H100 y L40S para contextos largos completos; RTX 4090 (24 GB) y RTX 3090 (24 GB) para contexto medio-alto con Q8_0 o Q6_K.
- Cabe en GPU de consumo: sí. Con Q4_K_M o Q5_K_M es viable en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) si se limita el contexto; en 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti) se puede ampliar el contexto de forma notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card). El repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo en la información proporcionada.
- Tamaño del repositorio completo: 28,8 GB, lo que incluye todas las variantes de cuantización publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/cellgemma-e4b-GGUF | 7,73 B | 131.072 | Biología / célula única | Apache 2.0 | GGUF en Hugging Face |
| google/cellgemma-e4b | 7,73 B (según metadatos del modelo base) | no disponible en esta ficha | Biología / célula única | Apache 2.0 | Pesos originales en Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible en esta ficha | Generalista | Apache 2.0 | Pesos originales en Hugging Face |

La comparación con alternativas de la misma categoría (otros modelos de 7-8 B especializados en biología o modelos generalistas de la familia Gemma 4) no está disponible con datos verificables en la información proporcionada; no se han encontrado cifras de rendimiento ni de contexto para los modelos base en esta búsqueda.

## Limitaciones y advertencias

- Cuantización de terceros: el repositorio lo publica ggufvault, no Google; no hay garantía de equivalencia numérica con el modelo original google/cellgemma-e4b.
- Riesgo de alucinación en predicciones biológicas: el modelo genera texto plausible, no resultados experimentales; cualquier predicción de expresión génica o efecto de perturbación debe validarse empíricamente.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe más allá del inglés sin verificación.
- La cuantización K-Quant introduce pérdida de precisión respecto a los pesos originales, especialmente en Q4_K_M; para tareas sensibles a matices numéricos conviene usar Q8_0 o los pesos sin cuantizar.
- La caché KV para contextos cercanos a 128 K puede consumir varios GB adicionales de VRAM, lo que reduce el margen en GPU de consumo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base google/cellgemma-e4b y de google/gemma-4-E4B-it por si imponen condiciones adicionales de atribución o uso aceptable.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantización en el rendimiento del modelo en tareas de biología computacional.
- La model card no detalla sesgos conocidos ni limitaciones específicas de dominio del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje ascendente: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de iQuants ponderados: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
