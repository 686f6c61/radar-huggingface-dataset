# mradermacher/hinglish-translator-0.6b-GGUF

## Resumen
hinglish-translator-0.6b-GGUF es la colección de cuantizaciones GGUF del modelo altslate/hinglish-translator-0.6b, un modelo de traducción especializado en hinglish (mezcla de inglés y hindi con escritura en alfabeto latino) y en fenómenos de code-mixing. Lo distribuye mradermacher como repositorio derivado, manteniendo la licencia Apache 2.0 del modelo original. El modelo tiene 596.049.920 parámetros (~0,6 B) y está etiquetado como qwen3, por lo que apunta a la familia Qwen3 como arquitectura de base.

Es relevante porque la mayoría de los modelos multilingües generalistas rinden de forma irregular ante texto code-mixed informal, muy habitual en redes sociales y atención al cliente en India. Este modelo se orienta a esa tarea concreta y se publica en GGUF, lo que permite ejecutarlo en CPU o GPU de gama baja con llama.cpp u Ollama. El repo pesa 5,7 GB e incluye 12 cuantizaciones estáticas (de Q2_K a f16).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen3 según tag del autor; detalles no disponibles) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, hi (con foco en hinglish y escriba romanizada del hindi) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); original en transformers/safetensors |

## Arquitectura y entrenamiento
El autor no publica detalles de arquitectura en esta ficha; el tag qwen3 sugiere un transformer decoder de la familia Qwen3 con ~0,6 B de parámetros. mradermacher indica que las cuantizaciones son estáticas (convert_type: hf, quantize_version 2) y que no ha generado versiones con imatrix ponderada.

Los datasets declarados en la model card son LingoIITGN/PHINC, LingoIITGN/COMI-LINGUA, allenai/nllb, AmazonScience/massive y clinc/clinc_oos. No se documenta el número de tokens, la composición exacta del dataset, ni si hubo ajuste con RLHF o DPO.

## Capacidades
- Traducción entre inglés, hindi y texto hinglish/code-mixed.
- Manejo de hindi romanizado (texto hindi escrito en alfabeto latino) y alternancia de idiomas dentro de una misma frase.
- Pipeline de transformers declarado como translation.
- Etiquetas tipo chat (conversational) y endpoints_compatible.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso
- Traducción de conversaciones de atención al cliente en India: el modelo puede normalizar mensajes hinglish (mezcla inglés-hindi romanizada) a inglés o hindi estándar para su registro o posterior análisis.
- Moderación y clasificación de contenido multilingüe: al apoyarse en clinc/clinc_oos en el entrenamiento, apunta a tareas de intención/clasificación sobre texto code-mixed.
- Análisis de redes sociales: transcripción y traducción de publicaciones y comentarios en hinglish a idiomas de negocio, útil para monitorización de marca.
- Localización de interfaz y mensajes cortos: generación y revisión de textos de producto en hinglish para aplicaciones dirigidas a usuarios indios.
- Preparación de datos para entrenamiento: el modelo puede usarse para reetiquetar o traducir corpus romanizados y enriquecer datasets de modelos mayores.
- Despliegue en borde o servidores ligeros: al ser GGUF de ~0,6 B, cabe en portátiles y CPUs sin GPU y sirve como servicio de traducción local sin salida a internet.
- Evaluación de code-mixing en pipelines de NLP: banco de pruebas asequible para validar técnicas de tokenización o postprocesado sobre texto hinglish.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~0,5 GB con Q4_K_M y ~0,7 GB con Q8_0; el f16 ocupa ~1,3 GB en disco.
- GPU recomendadas: cualquier GPU consumer con ≥1 GB de VRAM libre (GTX/RTX antiguas y modernas, iGPU recientes); A100/H100 son innecesarias y sobredimensionadas.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU (con llama.cpp).
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), servidores compatibles con GGUF; el original en transformers admite vLLM o TGI si se despliega en bf16.
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo de ~0,6 B se espera decenas de tokens/s en CPU moderna y cientos en GPU, pero es una estimación no verificada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| hinglish-translator-0.6b (este) | 0,6 B | no disponible | Apache 2.0 | GGUF y transformers | Especializado en hinglish y code-mixing |
| altslate/hinglish-translator-0.6b | 0,6 B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar del que deriva este repo |
| NLLB-200 distribuido (200M-600M) | 0,2-0,6 B | hasta 512 tokens aprox. | CC-BY-NC-4.0 | transformers, GGUF comunitario | Multilingüe generalista; no cubre bien hinglish y su licencia limita uso comercial |
| M2M-100 (418M) | 0,4 B | 1024 tokens aprox. | MIT | transformers | Traduce hindi/inglés, pero no está ajustado a code-mixing |

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos, pero los corpus de redes sociales y datasets como PHINC pueden incorporar sesgos de dominio y de registro informal.
- Alucinación: en modelo de 0,6 B hay riesgo de traducciones inventadas o de mezclar idiomas en salidas largas; conviene validar con muestras.
- Contexto e idioma: fuera de en/hi y de hinglish el rendimiento será pobre; no se documenta la ventana de contexto.
- Licencia: Apache 2.0 permite uso comercial siempre que se conserve la atribución y los avisos; revisar también las licencias de los datasets originales (PHINC, COMI-LINGUA, MASSIVE, CLINC) antes de reentrenar o redistribuir.
- Producción: el repo contiene cuantizaciones estáticas; las versiones Q2_K y Q3_K_M pueden degradar la calidad de traducción. Se recomienda Q4_K_M o Q8_0 para calidad y usar f16 solo si la memoria sobra.
- No consta soporte de tool calling ni capacidades multimodales; no es adecuado para tareas de razonamiento complejo o agentes.

## Enlaces
- Repo GGUF: https://huggingface.co/mradermacher/hinglish-translator-0.6b-GGUF
- Modelo base: https://huggingface.co/altslate/hinglish-translator-0.6b
- Página de descargas del autor: https://hf.tst.eu/model#hinglish-translator-0.6b-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Datasets: https://huggingface.co/datasets/LingoIITGN/PHINC, https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA, https://huggingface.co/datasets/allenai/nllb, https://huggingface.co/datasets/AmazonScience/massive, https://huggingface.co/datasets/clinc/clinc_oos
