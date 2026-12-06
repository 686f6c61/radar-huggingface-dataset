# AmplifiedAccess/Swahili-gemma-1b-it

## Resumen

Swahili-gemma-1b-it es un ajuste fino del modelo google/gemma-3-1b-it, desarrollado por AmplifiedAccess, orientado a la traduccion ingles-swahili y al seguimiento de instrucciones generales en swahili. El modelo parte de la arquitectura Gemma 3 (transformer decoder-only) con aproximadamente 1.000 millones de parametros y una ventana de contexto heredada del modelo base. Su relevancia radica en que demuestra que un ajuste fino relativamente economico (QLoRA sobre una unica GPU T4 de Kaggle) puede transformar un modelo base con capacidad practicamente nula de traduccion al swahili (BLEU 0,41) en un traductor funcional (BLEU 28,86 en FLORES-200).

El entrenamiento se realizo en dos etapas: un preentrenamiento continuado (CPT) sobre texto monolingue en swahili y un ajuste supervisado (SFT) sobre pares de traduccion y datos de instrucciones. El resultado se distribuye como pesos fusionados en fp16 y tambien como version cuantizada GGUF q4_K_M publicada en Ollama.

El modelo esta pensado para escenarios de traduccion de bajo coste y despliegue en hardware de consumo, no para tareas de razonamiento complejo o generacion de codigo. Su licencia es la Gemma non-commercial, lo que restringe el uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | GGUF q4_K_M (~814 MB) publicado en Ollama; pesos fp16 en el repo |
| Idiomas soportados | Ingles (en), swahili (sw) |
| Licencia | gemma-noncommercial (licencia "other" con nombre gemma-noncommercial) |
| Formato de pesos | safetensors (fp16 fusionado), GGUF (q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, con 999.885.952 parametros en total y la misma arquitectura `gemma3_text` del modelo base google/gemma-3-1b-it. El entrenamiento se estructuro en dos fases sobre una unica GPU T4 de Kaggle. La primera fase consistio en un preentrenamiento continuado con QLoRA (base en 4 bits NF4 mas adaptadores LoRA) durante una epoca sobre texto monolingue en swahili: 200.000 filas de JamiiForums y 200.000 filas del subconjunto swahili de Inkuba-Mono (Lelapa AI), descartando filas de menos de 30 caracteres y empaquetando en bloques de 512 tokens. Esta fase produjo un checkpoint intermedio CPT fusionado.

La segunda fase, que corresponde a esta release, aplico QLoRA sobre el checkpoint CPT con LoRA de rango 32, alpha 64 y dropout 0,05, apuntando a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Los parametros entrenables fueron 26,09 millones (2,54% del total). Se usaron 3 epocas, batch efectivo de 32, learning rate 2e-4 con schedule coseno y 3% de warmup, precision fp16 con atencion SDPA, optimizador paged AdamW 8-bit, 2.388 pasos y una perdida final de entrenamiento de 1,543. El tiempo total fue de aproximadamente 9 horas y 45 minutos. Los adaptadores se fusionaron a pesos completos fp16 para la publicacion. Los datos de SFT sumaron 159.311 ejemplos tras el filtrado de calidad, empaquetados en 25.452 bloques de 512 tokens (~13,0 millones de tokens de entrenamiento). La retro-traduccion con NLLB estaba prevista pero no se ejecuto.

## Capacidades

- Traduccion ingles-swahili con un formato de prompt especifico que maximiza la fiabilidad de la salida.
- Seguimiento de instrucciones generales en swahili, gracias al entrenamiento con datos de Aya y Alpaca-Swahili.
- Generacion de texto conversacional multi-turno mediante el formato de chat de Gemma (`<start_of_turn>` / `<end_of_turn>`).
- Traduccion en modo determinista (greedy) o con busqueda por haz (beam=8 en la evaluacion).
- Capacidad limitada de instrucciones en ingles, heredada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica del ingles al swahili: el modelo puede procesar parrafos y frases con el template recomendado, adecuado para equipos que localizan manuales o guias para mercados de Africa Oriental.
- Localizacion de interfaces y contenido web: traduccion de cadenas cortas y textos de producto, con la ventaja de que el modelo cabe en hardware de consumo y permite desplegar el servicio en local sin coste por token.
- Atencion al cliente en swahili: el modelo puede mantener conversaciones multi-turno en swahili y responder instrucciones generales, util para chatbots de primer nivel en mercados donde el swahili es lengua franca.
- Traduccion de noticias y contenido editorial: el entrenamiento incluye el dominio de noticias de MAFAND-MT, lo que lo hace adecuado para traducir articulos y comunicados con terminologia periodistica.
- Prototipado rapido de pipelines de traduccion: al estar disponible en Ollama con cuantizacion q4_K_M (~814 MB), permite integrar traduccion en scripts y herramientas de desarrollo sin infraestructura GPU dedicada.
- Investigacion en NLP de bajos recursos: sirve como punto de partida reproducible para experimentos de ajuste fino en lenguas africanas, dado que el autor documenta el pipeline completo y las configuraciones.
- Generacion de subtitulos y transcripciones bilingues: traduccion de transcripciones en ingles a swahili para contenido audiovisual, con la ventaja de un modelo pequeno que puede ejecutarse en el mismo equipo de edicion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en FLORES-200 `devtest`, ingles-swahili, beam search (beam=8), 256 tokens maximos de salida:

| Modelo | BLEU | chrF++ |
|---|---|---|
| Gemma 3 1B base (sin ajuste) | 0,41 | 14,28 |
| Swahili-gemma-1b-it | 28,86 | 54,77 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2 GB para los pesos mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB para contextos moderados.
- Version cuantizada q4_K_M: ~814 MB de pesos, ejecutable en CPU y en GPUs con 2 GB o menos de VRAM.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, GTX 1660) y GPUs de datacenter (A100, H100) para despliegues con alta concurrencia.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de 4 GB o mas, y en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (con `device_map="auto"`), Ollama (`ollama run amplifiedaccessorg/Swahili-gemma-1b-it`), llama.cpp con el GGUF q4_K_M, y text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una T4, lo que sugiere que la inferencia en esa GPU es viable, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU EN→SW (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swahili-gemma-1b-it | ~1B | no disponible | 28,86 | gemma-noncommercial | Hugging Face, Ollama |
| google/gemma-3-1b-it (base) | ~1B | no disponible | 0,41 | gemma-noncommercial | Hugging Face |
| NLLB-200 (referencia de traduccion) | variable segun variante | no disponible | no disponible en esta ficha | CC-BY-NC | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de traduccion ingles-swahili en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Licencia gemma-noncommercial: el uso comercial esta restringido por los terminos de la licencia Gemma; es necesario revisar el archivo LICENSE.md antes de cualquier despliegue productivo.
- Riesgo de alucinacion: como modelo generativo de ~1B parametros, puede producir traducciones plausibles pero incorrectas, especialmente en frases largas, terminologia tecnica o dominios no representados en el entrenamiento.
- Cobertura limitada de idiomas: solo ingles y swahili; no se ha entrenado para otras lenguas.
- El modelo base tenia una capacidad de traduccion practicamente nula (BLEU 0,41), por lo que el ajuste fino es el unico responsable de la calidad; esto implica que los sesgos y errores del modelo base persisten.
- La retro-traduccion con NLLB no se ejecuto, lo que puede limitar la cobertura de vocabulario y estructuras en la direccion swahili-ingles (el modelo esta optimizado para ingles-swahili).
- El contexto maximo de entrenamiento fue de 512 tokens empaquetados; aunque la ventana del modelo base puede ser mayor, la calidad en secuencias largas no esta garantizada.
- La calidad de traduccion depende fuertemente del formato de prompt recomendado; otros formatos pueden degradar el rendimiento.
- Los benchmarks declarados no estan verificados por un tercero (`verified: false` en el model-index).
- El modelo se entreno en una unica GPU T4 con un presupuesto limitado (~9h 45m), lo que sugiere que no se exploraron configuraciones de mayor escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmplifiedAccess/Swahili-gemma-1b-it
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Release en Ollama: https://ollama.com/amplifiedaccessorg/Swahili-gemma-1b-it
- Dataset MAFAND-MT (Masakhane): https://huggingface.co/datasets/masakhane/mafand
- Dataset Rogendo/English-Swahili-Sentence-Pairs: https://huggingface.co/datasets/Rogendo/English-Swahili-Sentence-Pairs
- Dataset Sunbird SALT: https://huggingface.co/datasets/Sunbird/salt
- Dataset Svngoku/Inkuba-Swahili-MMT: https://huggingface.co/datasets/Svngoku/Inkuba-Swahili-MMT
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset iamshnoo/alpaca-cleaned-swahili: https://huggingface.co/datasets/iamshnoo/alpaca-cleaned-swahili
- Dataset AlexLeoTz/swahili_large_corpus_mini: https://huggingface.co/datasets/AlexLeoTz/swahili_large_corpus_mini
- Dataset lelapa/Inkuba-Mono: https://huggingface.co/datasets/lelapa/Inkuba-Mono
- Dataset FLORES-200: https://huggingface.co/datasets/facebook/flores
