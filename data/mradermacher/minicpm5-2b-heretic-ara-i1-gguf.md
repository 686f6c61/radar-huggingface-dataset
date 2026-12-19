# mradermacher/MiniCPM5-2B-heretic-ara-i1-GGUF

## Resumen

MiniCPM5-2B-heretic-ara-i1-GGUF es una recopilacion de cuantizaciones GGUF generadas por mradermacher a partir del modelo MiniCPM5-2B-heretic-ara de fesfes1, que a su vez deriva de la familia MiniCPM5 de OpenBMB. Se trata de un modelo de generacion de texto de aproximadamente 2.516 millones de parametros (2.516.756.480 segun los metadatos del Hub), orientado a despliegue en dispositivo y edge AI, con soporte declarado de contexto largo y tool calling.

La variante "heretic-ara" se presenta como una version "abliterated" o "decensored", es decir, con las capas de rechazo del modelo original atenuadas o eliminadas, lo que permite respuestas sin filtros de seguridad conversacionales. El repositorio incluye cuantizaciones con imatrix en un rango muy amplio de precisiones (desde IQ1_S de 0,8 GB hasta Q6_K de 2,2 GB), lo que facilita ejecutarlo en CPU, GPUs de consumo y dispositivos con memoria limitada mediante llama.cpp u Ollama.

Su relevancia actual reside en la combinacion de tamano reducido, licencia Apache 2.0 y una bateria de cuantizaciones listas para usar, lo que lo hace atractivo para prototipado rapido, entornos sin GPU dedicada y experimentos sobre comportamiento de modelos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama/MiniCPM (familia MiniCPM5); detalles de capas y atencion no disponibles |
| Parametros totales | 2.516.756.480 (~2,52 mil millones) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (etiquetado como long-context, sin cifra concreta) |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones derivadas); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizaciones no describe la arquitectura interna mas alla de las etiquetas "minicpm", "minicpm5" y "llama", que apuntan a un transformer autorregresivo de la familia MiniCPM5 con tokenizador y convenciones compatibles con el ecosistema Llama. No se dispone de datos sobre numero de capas, dimension de hidden, tipo de atencion (estandar o lineal) ni mecanismos de decodificacion especulativa.

Los datasets listados en los metadatos del modelo base incluyen openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605, openbmb/UltraData-SFT-Agent-2609 y openbmb/UltraData-RL-2609. Esto sugiere un pipeline de preentrenamiento sobre corpus web y de dominio (matematicas, codigo) seguido de fases de SFT y RL, con datos especificos para agentes. No se especifican el numero de tokens de entrenamiento ni la composicion exacta de las mezclas. La modificacion "heretic/abliterated" implica un post-procesado de edicion de pesos para reducir la tendencia al rechazo, aunque no se documenta la tecnica concreta empleada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en ingles y chino.
- Soporte declarado de tool calling / function calling (etiqueta "tool-calling").
- Capacidad de contexto largo (etiqueta "long-context", sin longitud concreta publicada).
- Orientado a despliegue on-device y edge AI (etiquetas "on-device", "edge-ai").
- Comportamiento "uncensored" / "decensored" / "abliterated": menor tasa de rechazos en consultas sensibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatil o mini-PC: con cuantizaciones Q4_K_M (1,7 GB) o Q5_K_M (1,9 GB) el modelo cabe en memoria RAM y se ejecuta con llama.cpp u Ollama, ofreciendo respuestas de calidad razonable sin conexion ni GPU dedicada.
- Prototipado de agentes con tool calling: la etiqueta "tool-calling" y los datos UltraData-SFT-Agent-2609 indican soporte para invocar funciones; puede usarse en pipelines de agentes sencillos (consulta de APIs, ejecucion de comandos) en entornos de desarrollo.
- Generacion de codigo asistida en IDE con recursos limitados: al ser un modelo de ~2,5B, puede servir como autocompletado o generador de snippets en maquinas sin GPU, aunque su calidad sera inferior a modelos mayores.
- Experimentos de investigacion sobre alineacion y censura: la variante abliterated permite estudiar como cambia el comportamiento del modelo al eliminar capas de rechazo, comparando con el MiniCPM5 original.
- Chatbot de dominio especifico en chino o ingles: con fine-tuning ligero (LoRA) sobre el modelo base y posterior cuantizacion GGUF, se puede desplegar un asistente vertical en un servidor modesto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes GGUF con imatrix, lo que permite medir el trade-off calidad/velocidad/tamano en un mismo modelo para elegir la optima en produccion.
- Despliegue en Raspberry Pi o dispositivos ARM: las cuantizaciones IQ2/IQ3 (0,9-1,5 GB) permiten ejecucion en hardware de 4-8 GB de RAM, util para asistentes embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun cuantizacion): ~0,8-1,1 GB para IQ1/IQ2, ~1,2-1,5 GB para IQ3, ~1,6-1,7 GB para Q4, ~1,9 GB para Q5 y ~2,2 GB para Q6_K, mas overhead de contexto KV cache (no cuantificado en la informacion).
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) puede ejecutar las cuantizaciones Q4/Q5; A100, H100 o RTX 4090 no son necesarias y estarian infrautilizadas.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 4 GB o mas; tambien en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base (no cuantizado) puede servirse con vLLM o TGI si se dispone del repositorio transformers original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de ~2,5B en Q4, en CPU moderna se espera del orden de decenas de tokens por segundo y en GPU de consumo cientos, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-heretic-ara-i1-GGUF (este) | ~2,52B | no disponible | Apache 2.0 | GGUF (24 cuants) | Variante abliterated, en/zh |
| MiniCPM5-2B (original OpenBMB) | ~2,5B | no disponible | Apache 2.0 (segun familia) | HF/GGUF | Modelo base sin modificacion heretic |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (segun documentacion publica) | Apache 2.0 | HF/GGUF | Alternativa multilingue mas pequena |
| Llama-3.2-3B-Instruct | ~3,2B | 128K (segun documentacion publica) | Llama 3.2 Community License | HF/GGUF | Mayor contexto, licencia no Apache |

La comparativa con modelos de terceros se basa en datos publicos generales y no en evaluaciones directas contra este modelo; no hay benchmarks disponibles para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Al ser una variante "abliterated/decensored", el modelo puede generar contenido sensible, ofensivo o inseguro con mayor facilidad que el original; no es adecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion propio de modelos de ~2,5B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto etiquetada como "long-context" no se concreta; no asumir ventanas superiores a las del MiniCPM5 original sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion heretic puede tener implicaciones legales o de responsabilidad segun la jurisdiccion y el caso de uso.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la model card las etiqueta como "for the desperate" o "very low quality".
- El repositorio ocupa 30,2 GB por incluir todas las variantes; descargar solo el archivo GGUF deseado.
- No se documenta el proceso de cuantizacion mas alla de "i1/imatrix" ni se ofrecen evaluaciones de perplexidad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-2B-heretic-ara-i1-GGUF
- Modelo base: https://huggingface.co/fesfes1/MiniCPM5-2B-heretic-ara
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/MiniCPM5-2B-heretic-ara-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#MiniCPM5-2B-heretic-ara-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Datasets referenciados: openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605, openbmb/UltraData-SFT-Agent-2609, openbmb/UltraData-RL-2609 (todos en https://huggingface.co/openbmb)
