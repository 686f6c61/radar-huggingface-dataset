# MSDDDD/Kestrel-600M-Chat

## Resumen

Kestrel-600M-Chat es la version afinada para conversacion del modelo Kestrel-600M, un modelo de lenguaje de 729 millones de parametros (496 millones fuera de la tabla de embeddings) entrenado desde cero por un desarrollador independiente sobre una unica GPU y 15.000 millones de tokens. Lo desarrolla el usuario MSDDDD y se publica en Hugging Face bajo licencia Apache-2.0.

El modelo resuelve el problema de disponer de un modelo conversacional pequeno, reproducible y de codigo abierto para investigacion y experimentacion en entornos con recursos limitados. Esta construido sobre una arquitectura tipo Qwen3 (tag `qwen3` en el Hub) con `trust_remote_code=True` para aplicar el soft-cap final de logits con el que fue entrenado, y se ha afinado mediante SFT sobre el dataset `smol-smoltalk` de Hugging Face.

Su relevancia actual radica en que demuestra que es posible entrenar y afinar un modelo conversacional funcional desde cero con un presupuesto de computo minimo, lo que lo convierte en una referencia util para estudiar el ciclo completo de entrenamiento de un SLM y para prototipado rapido en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), con soft-cap final de logits |
| Parametros totales | 728.891.392 (~729M); 496M fuera de la tabla de embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Kestrel-600M-Chat parte de Kestrel-600M, un transformer de 729M de parametros entrenado desde cero sobre 15.000 millones de tokens en una sola GPU. La model card indica que la implementacion requiere `trust_remote_code=True` porque anade el soft-cap final de logits con el que el modelo fue entrenado, un mecanismo de estabilizacion numerica habitual en modelos de la familia Qwen.

El afinado conversacional consistio en una epoca de supervised fine-tuning sobre `smol-smoltalk` (aproximadamente 300 millones de tokens) mas 3.000 ejemplos cortos de identidad. La perdida se calculo unicamente sobre los turnos del asistente. Se uso el optimizador AdamW con tasa de aprendizaje 1e-4 y schedule coseno, durante 2.722 pasos de unos 130.000 tokens cada uno. No se aplico RLHF ni DPO. El formato de chat es texto plano con la plantilla `User: ... / Assistant: ... <|endoftext|>`, y las opciones de generacion por defecto usan decodificacion greedy con `no_repeat_ngram_size=12`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento aritmetico basico: sumas y multiplicaciones simples suelen resolverse correctamente.
- Generacion de codigo en Python para tareas sencillas (por ejemplo, funciones de primalidad o inversion de cadenas).
- Redaccion creativa basica (haikus, textos cortos), aunque con tendencia a la repeticion.
- Identidad definida: se presenta como Kestrel, un modelo de lenguaje hecho por un desarrollador independiente.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo cabe en GPUs de consumo y permite iterar sobre plantillas de chat y prompts sin coste de API, gracias a su tamano de 729M de parametros.
- Investigacion sobre entrenamiento de SLM: sirve como caso de estudio reproducible de un pipeline completo (preentrenamiento desde cero, SFT sobre `smol-smoltalk`, evaluacion) para comparar tecnicas de afinado.
- Generacion de codigo auxiliar en editores o scripts: puede producir funciones Python cortas y autocontenidas como las mostradas en la model card (por ejemplo, `is_prime`), adecuado para autocompletado de bajo riesgo.
- Educacion y demos de IA: su licencia Apache-2.0 y su tamano reducido lo hacen util para talleres donde se ensena a cargar, ejecutar y evaluar un modelo con `transformers`.
- Generacion de texto creativo exploratorio: con `do_sample=True, temperature=0.7, repetition_penalty=1.1` puede producir textos breves, aunque la repeticion es una limitacion conocida.
- Evaluacion de tecnicas de decodificacion: la model card documenta que greedy con `no_repeat_ngram_size=12` da mejores resultados en matematicas y codigo que sampling o repetition penalty, lo que lo convierte en un banco de pruebas para estudiar estrategias de decoding.
- Clasificacion o etiquetado ligero de texto en ingles: para tareas simples de formato fijo donde no se requiera precision factual alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye ejemplos cualitativos sin editar con la configuracion por defecto: acierta en `290+189 = 479` y en `12 * 15 = 180`, y genera una funcion `is_prime` correcta, pero falla en hechos (afirma que el agua hierve a 212 grados Celsius) y produce texto repetitivo en peticiones creativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,5 GB para los pesos (el repo ocupa 1,5 GB); en cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF o GPTQ, no documentados por el autor) cabria en torno a 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente en fp16; tambien cabe en CPU con llama.cpp si se convierte a GGUF.
- Cabe en GPU consumer: si, con holgura en tarjetas de 4 GB o superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y con Inference Endpoints de Hugging Face. No se documenta soporte nativo de vLLM, llama.cpp u Ollama, aunque al ser un transformer estandar de transformers es probable que se pueda convertir.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kestrel-600M-Chat | 729M | No disponible | Apache-2.0 | Entrenado desde cero, solo ingles, SFT sobre smol-smoltalk, sin RLHF |
| Qwen2.5-0.5B-Instruct | ~500M | 32K (segun documentacion publica de Qwen) | Apache-2.0 | Modelo instructivo de Alibaba, multilingue, con RLHF |
| SmolLM2-360M-Instruct | ~360M | 8K (segun documentacion publica de Hugging Face) | Apache-2.0 | Entrenado por Hugging Face, multilingue, con post-entrenamiento |
| TinyLlama-1.1B-Chat | ~1,1B | 2K (segun documentacion publica) | Apache-2.0 | Entrenado por el proyecto TinyLlama, solo ingles |

La comparativa se basa en datos publicos de los modelos alternativos; los datos de contexto de Kestrel-600M-Chat no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Hechos: el modelo inventa o mezcla hechos con frecuencia; en pruebas afirmo que el agua hierve a 212 grados Celsius y dio una respuesta confusa a si la Tierra es plana.
- Razonamiento: las sumas simples suelen ser correctas, pero el razonamiento multi-paso no es fiable.
- Autoconocimiento: mas alla de su nombre, puede hacerse pasar por un humano.
- Contenido inseguro: no se aplico safety tuning ni preference tuning (RLHF/DPO), por lo que puede generar contenido inapropiado, sesgado o grosero.
- Longitud y repeticion: las respuestas largas tienden a desviarse del tema o repetirse, especialmente en tareas creativas.
- Idioma: solo ingles; no hay soporte documentado de otros idiomas.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar su uso en conversaciones largas.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento tienen sus propias licencias, que deben revisarse si se redistribuye o se usa comercialmente.
- Uso previsto: la model card indica explicitamente que es solo para investigacion y experimentacion, y que no debe usarse para consejos ni para nada importante.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor al cargar el modelo; conviene auditar ese codigo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MSDDDD/Kestrel-600M-Chat
- Modelo base: https://huggingface.co/MSDDDD/Kestrel-600M
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
