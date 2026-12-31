# ggufvault/cellgemma-e4b-GGUF

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google, orientado a tareas de análisis de célula única (single-cell), transcriptómica, predicción de expresión génica y modelado de perturbaciones. Se construye sobre la arquitectura Gemma 4 (`Gemma4ForCausalLM`, variante `gemma4_text`) y cuenta con 7.730.531.626 parámetros según los metadatos del Hub, con una ventana de contexto máxima de 131.072 tokens.

Esta ficha corresponde a la reedición cuantizada en formato GGUF publicada por el usuario ggufvault, con el identificador `ggufvault/cellgemma-e4b-GGUF`. El repositorio ofrece cuantizaciones estáticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) generadas con llama.cpp a partir de `google/cellgemma-e4b`, listas para ejecutarse en entornos locales como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta publicación radica en que permite ejecutar en hardware de consumo un modelo de dominio científico con contexto de 128K tokens, sin depender de infraestructura en la nube. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (variante gemma4_text) |
| Parametros totales | 7.730.531.626 (7,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers/safetensors en el modelo base) |
| Modelo base | google/cellgemma-e4b |
| Linaje upstream | google/gemma-4-E4B-it |
| Tamano del repositorio | 28,8 GB |
| Plantilla de chat | Gemma 4 Turn Format (18.566 caracteres, compatible con `--jinja`) |
| Tokens de parada / EOS | `<turn|>`, `<eos>` |
| Valores de muestreo por defecto | temperature=1.0, top_p=0.95, top_k=64 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Gemma4ForCausalLM` en su variante de texto (`gemma4_text`), un transformer causal de 7,73B parámetros con una ventana de contexto de 131.072 tokens. La plantilla de conversación es el Gemma 4 Turn Format, con soporte de llamadas a herramientas (tool calling) y ordenación de contenido de razonamiento mediante etiquetas think, según se desprende de la plantilla Jinja embebida en el GGUF.

No se dispone de información sobre el corpus de preentrenamiento, el número de tokens, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO en la información proporcionada. Lo que sí se documenta es el proceso de cuantización: la conversión a GGUF se realizó mediante llama.cpp con cuantizaciones K-Quant estáticas y una calibración con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y chain-of-thought), compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración).

## Capacidades

- Generación de texto en el dominio biológico: análisis de célula única, transcriptómica y expresión génica.
- Predicción de perturbaciones (perturbation-prediction) sobre datos de expresión.
- Razonamiento de múltiples pasos y chain-of-thought (la plantilla de chat contempla contenido de razonamiento con etiquetas think).
- Soporte de tool calling / function calling, según la plantilla Jinja del Gemma 4 Turn Format.
- Conversaciones multi-turno con contexto de hasta 131.072 tokens, adecuado para instrucciones largas o lotes de datos biológicos.
- Capacidades de código y matemáticas heredadas del linaje Gemma 4 (el corpus de calibración incluye GSM8K y Python).
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de datos de célula única en local: el modelo puede recibir descripciones largas de matrices de expresión o anotaciones de clusters y generar interpretaciones en un contexto de hasta 131K tokens, sin enviar datos sensibles a la nube.
- Predicción de perturbaciones génicas: dado un conjunto de genes y condiciones de perturbación descritas en texto, el modelo genera hipótesis sobre cambios de expresión, útil como asistente en diseño experimental.
- Asistente de bioinformática en pipelines de análisis: integrado vía llama.cpp u Ollama, puede generar y comentar scripts de Python/R para procesamiento de datos transcriptómicos y conectarse a herramientas mediante tool calling.
- Revisión y resumen de literatura científica: con 128K tokens de contexto, permite cargar artículos completos o múltiples resúmenes y extraer relaciones gen-fenotipo de forma estructurada.
- Anotación asistida de datasets biológicos: el modelo puede etiquetar o describir experimentos en formato tabular-textual, acelerando la curación de metadatos en repositorios como GEO.
- Docencia e investigación exploratoria: ejecutable en una estación de trabajo con GPU de consumo (Q4_K_M), sirve para prototipar preguntas biológicas y validar hipótesis antes de recurrir a modelos mayores.
- Integración en asistentes de laboratorio vía Open WebUI: despliegue como chatbot interno para consultas sobre protocolos, genes y perturbaciones, con registro local y sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (7,73B parámetros):
  - Q8_0: aproximadamente 8,5–9 GB de VRAM.
  - Q6_K: aproximadamente 6,5–7 GB.
  - Q5_K_M: aproximadamente 5,5–6 GB.
  - Q4_K_M: aproximadamente 4,5–5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput; RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3090/4080 (16–24 GB) para Q6_K y Q5_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando Q4_K_M; con 6 GB es posible con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también transformers con los pesos originales del modelo base.
- Latencia y throughput estimados: no disponible (no se publican mediciones en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/cellgemma-e4b-GGUF (esta ficha) | 7,73B | 131.072 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantización de google/cellgemma-e4b, dominio biológico |
| google/cellgemma-e4b | 7,73B | 131.072 | apache-2.0 | transformers (safetensors) | Modelo base sin cuantizar, requiere más VRAM |
| google/gemma-4-E4B-it | no disponible en la información | 131.072 (heredado) | apache-2.0 (según linaje) | transformers | Modelo generalista del que deriva cellgemma-e4b |
| ggufvault/cellgemma-e4b-i1-GGUF | 7,73B | 131.072 | apache-2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | Variantes de menor precisión del mismo modelo |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de dominio biológico, puede reflejar sesgos de los datasets de entrenamiento (por ejemplo, sobrerrepresentación de organismos modelo como humano o ratón).
- Riesgo de alucinación: presente como en cualquier LLM; en contextos científicos, las predicciones génicas o interpretaciones de datos deben validarse experimentalmente y no tratarse como resultados definitivos.
- Limitaciones de contexto o idioma: el contexto de 131K tokens es amplio, pero los idiomas soportados no están documentados; se recomienda precaución con idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar avisos de licencia y verificar la licencia del modelo base ante redistribuciones.
- Caveats de producción: esta es una cuantización de terceros (ggufvault); la calidad puede variar respecto al modelo original y la calibración se realizó con un corpus generalista (chat, código, matemáticas), no específicamente biológico, lo que puede afectar ligeramente a la precisión en tareas de dominio.
- El repositorio ocupa 28,8 GB, por lo que la descarga completa requiere espacio en disco considerable; para uso local, descargar solo el archivo de la cuantización deseada.
- La plantilla de chat debe aplicarse correctamente (Gemma 4 Turn Format con tokens `<turn|>` y `<eos>`); no hacerlo produce degradación de la calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje upstream: https://huggingface.co/google/gemma-4-E4B-it
- Variantes iQuant: https://huggingface.co/ggufvault/cellgemma-e4b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
