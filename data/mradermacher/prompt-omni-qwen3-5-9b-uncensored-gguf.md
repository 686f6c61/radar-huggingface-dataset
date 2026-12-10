# mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, desarrollado originalmente por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parametros (8,95 B) orientado a la ingenieria de prompts y al uso multimodal, construido sobre una base de la familia Qwen3.5 y sometido a un post-entrenamiento de tipo SFT con un enfoque "uncensored" (sin filtros de contenido). El repositorio incluye tanto los pesos cuantizados en distintos niveles como los ficheros mmproj necesarios para el procesamiento de imagenes.

La relevancia de este lanzamiento radica en que pone a disposicion de la comunidad una version cuantizada y ligera (hasta 4 GB en Q2_K) de un modelo multimodal de 9 B, ejecutable en hardware de consumo mediante llama.cpp u Ollama. La model card original esta orientada a la ingenieria de prompts y menciona etiquetas asociadas a generadores de imagen como moss-image, novelai-v5, anima o krea-2, lo que sugiere un uso especializado en la generacion y optimizacion de prompts para modelos de difusion. La licencia es Apache 2.0.

Conviene senalar que la informacion publica disponible es escasa: la model card del cuantizador se limita a listar los ficheros GGUF y no detalla arquitectura interna, datos de entrenamiento ni resultados de evaluacion. Gran parte de las especificaciones tecnicas de esta ficha se marcan como "no disponible" por ese motivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 8,95 B de parametros derivado de la familia Qwen3.5, segun indican las etiquetas del repositorio. El autor original (master-is-six) lo describe como "post-trained" y "SFT", es decir, sometido a un ajuste supervisado adicional sobre la base, con un caracter "uncensored". La presencia de ficheros mmproj confirma que incorpora una torre de vision para el procesamiento de imagenes, lo que lo convierte en un modelo multimodal (texto e imagen).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). La model card del cuantizador no aporta estos datos y se limita a describir el proceso de cuantizacion estatica con imatrix disponible en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes (entrada multimodal) gracias a los ficheros mmproj incluidos.
- Ingenieria de prompts: el modelo esta etiquetado explicitamente para esta tarea y para la generacion de prompts destinados a modelos de difusion (moss-image, novelai-v5, anima, krea-2).
- Modo "uncensored": menor rechazo de contenido sensible, orientado a usos creativos sin filtros.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades matematicas o de codigo especificas: no disponible.

## Casos de uso

- Generacion de prompts para modelos de difusion: el modelo esta etiquetado para ingenieria de prompts y menciona generadores como novelai-v5, anima o krea-2, por lo que puede emplearse para redactar y refinar descripciones detalladas a partir de una idea o de una imagen de referencia.
- Descripcion de imagenes a texto (image captioning): con la torre de vision (mmproj) puede analizar una imagen y producir descripciones textuales utiles para catalogacion o accesibilidad.
- Asistente creativo sin filtros: su caracter "uncensored" lo hace adecuado para escritura de ficcion, guiones o narrativa que requiera libertad de contenido, siempre con las cautelas legales correspondientes.
- Prototipado local en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) o Q2_K (4,0 GB) permiten ejecutarlo en GPU de gama media o incluso en CPU, ideal para experimentacion sin infraestructura cloud.
- Traduccion y conversacion bilingue ingles-chino: los dos idiomas declarados cubren casos de atencion o documentacion en esos mercados.
- Fine-tuning posterior: al ser Apache 2.0 y estar disponible el modelo base en safetensors, puede servir como punto de partida para ajustes especificos sobre tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,0 GB
  - Q4_K_M: ~5,8 GB
  - Q5_K_M: ~6,6 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
  - Anadir ~0,7-1,0 GB si se usa la torre de vision (mmproj).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; A100/H100 solo necesarias para f16 o despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores; Q2_K puede ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; para el modelo base en safetensors, vLLM o TGI (no verificado para esta variante).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored (este) | 8,95 B | no disponible | Si (mmproj) | Apache 2.0 | GGUF + safetensors |
| Qwen2.5-VL-7B | 7 B | 128 K | Si | Apache 2.0 | safetensors, GGUF comunitario |
| Llama 3.2 11B Vision | 11 B | 128 K | Si | Llama 3.2 Community | safetensors, GGUF |
| MiniCPM-V 2.6 | 8 B | 32 K | Si | Apache 2.0 | safetensors, GGUF |

Nota: los datos de contexto y rendimiento de los modelos comparables son de referencia general; para este modelo concreto no se dispone de cifras publicadas que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas establecidas.
- Caracter "uncensored": el modelo puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion adicional en produccion.
- Riesgo de alucinacion: no cuantificado, pero esperable en modelos de este tamano sin evaluacion publica.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta verificado.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin confirmacion.
- Procedencia del modelo base poco documentada (autor individual, sin paper asociado).
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo "uncensored" puede implicar riesgos legales y reputacionales que deben evaluarse caso por caso.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la fidelidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
