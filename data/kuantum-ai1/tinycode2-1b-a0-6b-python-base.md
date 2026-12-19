# Kuantum-ai1/TinyCode2-1B-A0.6B-Python-Base

## Resumen

TinyCode2-1B-A0.6B-Python-Base es un modelo de generacion de codigo en Python desarrollado por Kuantum-ai1, construido mediante "sparse upcycling" sobre TinyCode2-360M-Python-Base, que a su vez deriva de SmolLM2-360M-Instruct. El modelo adopta una arquitectura Mixture-of-Experts de tipo Mixtral con 4 expertos y enrutamiento top-2, alcanzando aproximadamente 1,07 mil millones de parametros totales con unos 598 millones activos por token.

Su relevancia radica en que demuestra que es posible transformar un modelo denso pequeno en un MoE mas grande con un presupuesto de entrenamiento muy reducido: solo se entrenaron el router y los expertos, manteniendo congelados embeddings, atencion y normalizacion, sobre hasta 50 millones de tokens de Python en bloques de 1024 tokens. Es un modelo base (no instruido mediante RLHF), pensado para generacion de codigo Python en entornos con recursos muy limitados.

La ventana de contexto es de 1024 tokens, el modelo esta orientado exclusivamente al ingles y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y varias cuantizaciones GGUF listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts tipo Mixtral (4 expertos, enrutamiento top-2) |
| Parametros totales | ~1.069.732.800 (~1,07B) |
| Parametros activos | ~598M (~0,6B) |
| Longitud de contexto | 1024 tokens (bloques de entrenamiento; no se especifica contexto maximo de inferencia) |
| Tipos de cuantizacion | Q4_0, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixtral: un transformer con capas de expertos dispersos donde cada token activa 2 de los 4 expertos disponibles. Se obtuvo mediante sparse upcycling a partir de TinyCode2-360M-Python-Base (linea base SmolLM2-360M-Instruct de Hugging Face): las capas de embeddings, atencion y normalizacion se congelaron, y solo se entrenaron el router y los expertos. El entrenamiento uso hasta 50 millones de tokens de Python en bloques de 1024 tokens.

Los datos de entrenamiento provienen de tres fuentes: nvidia/OpenCodeInstruct (CC BY 4.0), bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-By) y jon-tow/starcoderdata-python-edu (CC BY 4.0). El pipeline de preparacion incluyo filtrado con `ast.parse`, deduplicacion y eliminacion de solapamiento con los conjuntos de evaluacion HumanEval y MBPP. No se menciona uso de RLHF ni DPO; se trata de un modelo base con formato de prompt de instruccion simple (`### Instruction:` / `### Response:`).

## Capacidades

- Generacion de codigo Python a partir de instrucciones en lenguaje natural con un formato de prompt fijo.
- Completado de funciones y fragmentos de codigo (modelo base, no afinado con RLHF).
- Razonamiento basico sobre problemas de programacion de baja complejidad (HumanEval y MBPP).
- Capacidad multilingue limitada al ingles en las instrucciones; el codigo generado es Python.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), vision, audio ni otras modalidades.
- No es un modelo de chat: no hay plantilla conversacional ni entrenamiento de instrucciones general.

## Casos de uso

- Autocompletado de codigo en editores ligeros: con 598M parametros activos y cuantizaciones de 628 MB (Q4_0), el modelo puede ejecutarse en portatiles y ofrecer sugerencias de Python con baja latencia.
- Generacion de funciones Python sencillas en pipelines de scripting: util para crear utilidades de procesamiento de texto, ficheros o datos a partir de una descripcion breve, siempre con revision humana del codigo.
- Prototipado educativo: permite estudiar el comportamiento de un MoE pequeno y comparar su salida con modelos densos equivalentes en cursos o experimentos de investigacion.
- Generacion de tests unitarios basicos o ejemplos de uso a partir de una firma de funcion, dado que el modelo ha sido entrenado sobre datos de instrucciones de codigo (OpenCodeInstruct, self-oss-instruct).
- Relleno de plantillas de codigo repetitivo (parseo de CSV/JSON, funciones de cadenas, utilidades de ficheros) en herramientas internas donde no se justifica un modelo grande.
- Experimentacion con sparse upcycling: el modelo sirve como referencia reproducible para investigar tecnicas de expansion de modelos densos a MoE con presupuesto minimo.
- Despliegue en entornos con CPU o GPU de gama baja mediante llama.cpp u Ollama usando los GGUF Q4, donde un modelo de 1B denso no cabria con la misma calidad de codigo.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (pass@1), usando el formato de prompt del modelo y `max_new_tokens=384`:

| Benchmark | pass@1 |
|---|---|
| HumanEval (164 problemas) | 20,7% |
| MBPP (500 problemas, split de test) | 27,8% |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,1-2,5 GB para los ~1,07B parametros totales mas overhead.
- Con cuantizacion GGUF: 628 MB (Q4_0), 721 MB (Q4_K_S), 759 MB (Q4_K_M), 822 MB (Q5_K_M), 1063 MB (Q6_K) y 1139 MB (Q8_0).
- Cabe en cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y en CPU via llama.cpp u Ollama.
- GPU recomendadas para mayor throughput: RTX 4090, A10, L4 o superiores; el modelo es lo bastante pequeno para ejecutarse en lotes grandes en A100/H100.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento codigo | Disponibilidad |
|---|---|---|---|---|---|
| TinyCode2-1B-A0.6B-Python-Base | ~1,07B totales / ~598M activos | 1024 tokens | Apache 2.0 | HumanEval 20,7%, MBPP 27,8% | Hugging Face (safetensors + GGUF) |
| TinyCode2-360M-Python-Base (modelo base) | ~360M | no disponible | Apache 2.0 (heredada) | no disponible | Hugging Face |
| SmolLM2-360M-Instruct (linea base) | ~360M | 2048 tokens (segun documentacion publica de SmolLM2) | Apache 2.0 | no disponible para codigo puro | Hugging Face |
| Qwen2.5-Coder-0.5B | ~0,5B | 32K tokens (segun documentacion publica) | Apache 2.0 | no disponible en esta ficha | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables no forman parte de la informacion proporcionada en esta busqueda y se indican solo cuando son de conocimiento publico general; para evaluaciones rigurosas conviene consultar sus model cards.

## Limitaciones y advertencias

- Modelo muy pequeno (598M parametros activos): la calidad del codigo generado es limitada y puede contener errores logicos o sintacticos; es obligatorio revisar todo el codigo antes de ejecutarlo.
- Ventana de contexto de solo 1024 tokens: no apto para ficheros grandes, conversaciones largas ni tareas que requieran contexto extenso.
- Entrenado unicamente en Python e ingles: no soporta otros lenguajes de programacion ni instrucciones en castellano de forma fiable.
- Es un modelo base sin RLHF/DPO: no sigue instrucciones complejas ni mantiene conversaciones multi-turno; requiere el formato de prompt exacto documentado.
- Riesgo de alucinacion en APIs, nombres de librerias y firmas de funciones, especialmente en codigo poco representado en los datos de entrenamiento.
- Sesgos: no se documentan analisis de sesgo; al derivar de SmolLM2-360M-Instruct y de datasets de codigo publicos, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero los datasets de entrenamiento tienen sus propias atribuciones (CC BY 4.0, ODC-By) que conviene respetar.
- Solo se entrenaron router y expertos: las capacidades heredadas de la linea base estan limitadas por el modelo de 360M original.
- No dispone de tool calling, agentes ni modo de razonamiento; no es adecuado para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode2-1B-A0.6B-Python-Base
- Modelo base: https://huggingface.co/Kuantum-ai1/TinyCode2-360M-Python-Base
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Linea base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
