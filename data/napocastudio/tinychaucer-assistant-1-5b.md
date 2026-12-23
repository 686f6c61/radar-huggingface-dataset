# napocastudio/tinychaucer-assistant-1.5b

## Resumen

TinyChaucer Assistant 1.5B es un modelo de generacion de texto conversacional derivado de Qwen/Qwen2.5-1.5B y ajustado para responder en prosa en ingles medio tardio del siglo XIV, en el estilo de Chaucer y de *The Forme of Cury*. Lo desarrolla el usuario napocastudio (con repo asociado zwfiles) y su proposito es tanto servir como asistente de estilo historico como demostrar, de forma reproducible, un pipeline completo de adaptacion de un modelo base pequeno: preentrenamiento continuado, SFT, DPO y cuantizacion a GGUF, ejecutado en una unica GPU L4 de Google Colab en aproximadamente 35 minutos.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only de 1.5B parametros) y se adapta mediante QLoRA en 4 bits NF4 con LoRA de rango 16. Acepta preguntas en ingles moderno o en ingles medio y responde como un clerigo de hacia 1390, con plantilla ChatML y un system prompt por defecto en ingles medio. Su relevancia actual es metodologica: documenta con metricas reales sobre datos reservados el efecto de cada etapa de entrenamiento y advierte explicitamente de que el modelo imita el estilo pero no conoce los hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptado con QLoRA |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B); adaptador LoRA de 18.5M parametros entrenables (1.2%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB); entrenamiento en 4-bit NF4; pesos finales fusionados en 16-bit |
| Idiomas soportados | enm (ingles medio), en (ingles moderno) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B y se ajusta en tres etapas secuenciales, todas con QLoRA (base en 4 bits NF4, LoRA r=16, alpha=32, dropout 0.05, aplicado a todas las proyecciones de atencion y MLP):

- Preentrenamiento continuado: 5.394 pasajes de unos 1.500 caracteres procedentes de 11 volumenes de Project Gutenberg en ingles medio (Chaucer, Gower, Langland, *Sir Gawain*, Malory, *The Forme of Cury*), empaquetados en secuencias de 512 tokens, learning rate 1e-4 con decaimiento coseno, batch 16, 1 epoca (25 minutos en L4).
- SFT: 945 pares de preguntas y respuestas sinteticos (mitad de las preguntas en ingles moderno), con plantilla ChatML de Qwen y perdida solo sobre la respuesta, learning rate 2e-4, 2 epocas (4 minutos).
- DPO: 337 pares que enfrentan la respuesta en ingles medio contra una en ingles moderno o pseudoarcaica, beta 0.1, learning rate 2e-5, perdida sigmoide mas una perdida SFT de igual peso sobre la respuesta elegida (RPO), 1 epoca (2 minutos), con el modelo SFT como referencia.

El adaptador DPO se fusiono con la base en 16 bits en CPU y se convirtio a GGUF con `convert_hf_to_gguf.py` y `llama-quantize ... Q4_K_M`. Un detalle tecnico documentado es que Qwen2.5-1.5B base tiene el embedding de `<|im_end|>` sin entrenar (norma 0.41 frente a una media de 1.0), lo que hacia que el modelo no terminase de generar; el ajuste conversacional corrige ese comportamiento.

## Capacidades

- Generacion de texto conversacional en prosa de ingles medio del siglo XIV, con spelling plausible pero no ligado a un manuscrito concreto.
- Comprension de preguntas tanto en ingles moderno como en ingles medio.
- Estilo consistente con Chaucer y *The Forme of Cury*, con marcadores lexicos de ingles medio real (*whan, nat, swich, eek, thou, y-cleped*).
- Terminacion controlada de la respuesta: el 97% de las respuestas termina por si sola en 160 tokens o menos tras el DPO.
- No dispone de modo de razonamiento: la model card indica explicitamente que el modelo no puede "pensar" y lo compara con Qwen3-1.7B.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Demostracion educativa de pipelines de ajuste: el modelo sirve como ejemplo reproducible de preentrenamiento continuado, SFT y DPO sobre un modelo de 1.5B en una sola GPU L4, con notebooks ejecutados y metricas por etapa.
- Generacion de dialogo de epoca para ficcion o juegos: puede dar voz a personajes de ambientacion medieval tardia en ingles, respondiendo en registro historico tanto a entradas modernas como arcaicas.
- Prototipado de asistentes con estilos linguisticos minoritarios: valido para experimentar con adaptacion de registro y variantes historicas del ingles sin entrenar desde cero.
- Investigacion sobre alineacion de preferencias: los pares DPO y las metricas de recompensa (100% de acierto en datos reservados, margen 5.9) permiten estudiar el efecto de DPO sobre estilo frente a contenido.
- Pruebas de cuantizacion y despliegue ligero: el GGUF Q4_K_M de 986 MB con plantilla ChatML integrada permite validar flujos con Ollama y llama.cpp en hardware modesto.
- Evaluacion de trade-offs de perplexidad: util para estudiar como el SFT conversacional degrada la perplexidad sobre texto plano (de 25.3 a 52.1 y 59.0 tras DPO) manteniendo la calidad conversacional.
- No es adecuado como fuente de conocimiento historico ni para consejos practicos: la propia model card advierte de que remedios, fechas y consejos agricolas son inventados.

## Benchmarks y rendimiento

Resultados publicados sobre 67 preguntas reservadas y 166 pasajes de ingles medio reservados:

| Metrica | base | + CPT | + SFT | + DPO |
|---|---|---|---|---|
| Perplexidad en pasajes ME reservados | 43.1 | 25.3 | 52.1 | 59.0 |
| Proporcion de palabras de respuesta que son marcadores ME | 0.09 | 0.14 | 0.36 | 0.42 |
| Respuestas con alguna palabra moderna | 15% | 1.5% | 0% | 0% |
| Respuestas que terminan solas (<=160 tokens) | 27% | 34% | 100% | 97% |
| Prefiere la respuesta ME frente a la moderna (log-prob) | 4% | 27% | 100% | 100% |
| Prefiere la respuesta ME frente a la pseudoarcaica | 58% | 90% | 100% | 100% |

La precision de recompensa DPO en datos reservados fue del 100% con un margen de 5.9. Las respuestas de referencia del dataset puntuan 0.40 en marcadores ME, por lo que el modelo final (0.42) esta al nivel de sus datos de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia con GGUF Q4_K_M: el archivo pesa 986 MB, por lo que cabe en GPU de consumo con 4 GB de VRAM o mas, y previsiblemente en CPU.
- Inferencia en 16-bit (safetensors): el repo ocupa 4.1 GB; se estima un requisito de VRAM en torno a 3-4 GB, sin dato oficial publicado.
- GPU recomendadas: cualquier RTX con 4 GB o mas para Q4_K_M; el entrenamiento se ejecuto en una Google Colab L4.
- Despliegue: Ollama (`ollama run zwfiles/tinychaucer-assistant`), llama.cpp con el GGUF Q4_K_M y plantilla ChatML integrada, y transformers 4.57 o 5.x con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (CPT + SFT + DPO) tardo unos 35 minutos en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyChaucer Assistant 1.5B | 1.5B | no disponible | Ingles medio conversacional (QLoRA sobre Qwen2.5-1.5B) | apache-2.0 | Hugging Face, GGUF, Ollama |
| zwfiles/tinychaucer-15m | 15M | no disponible | Ingles medio entrenado desde cero | no disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1.5B | no disponible | Modelo base generalista en ingles y chino | apache-2.0 | Hugging Face |
| Qwen3-1.7B | 1.7B | no disponible | Modelo generalista con modo de razonamiento | no disponible | Hugging Face |

El modelo base Qwen2.5-1.5B, sin ajuste conversacional, tiende a derivar hacia ingles moderno o chino y no termina de generar cuando se le pregunta en ingles medio, segun la model card. TinyChaucer-15m cubre la ruta alternativa de preentrenar desde cero un modelo diminuto.

## Limitaciones y advertencias

- Alucinacion factual: el estilo esta aprendido, pero los hechos no; remedios, fechas, dias de santos y consejos agricolas son normalmente inventados. No debe usarse como fuente historica ni seguir sus remedios.
- Ortografia: el spelling es una mezcla plausible, no el de un manuscrito concreto.
- Razonamiento: el modelo no tiene modo de pensamiento; la model card lo compara con Qwen3-1.7B para ilustrar la diferencia.
- Contexto e idiomas: solo enm y en; la longitud de contexto no esta documentada en la informacion disponible.
- Perplexidad: el SFT y el DPO elevan la perplexidad sobre texto plano (hasta 59.0), porque el modelo espera ahora un turno de chat; es un trade-off documentado, no un defecto.
- Licencia: apache-2.0, permisiva para uso comercial, pero las advertencias sobre contenido inventado siguen aplicando en produccion.
- En produccion conviene fijar el system prompt por defecto en ingles medio y usar `repetition_penalty=1.1`, con parada en `<|im_end|>` o `<|endoftext|>`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/napocastudio/tinychaucer-assistant-1.5b
- Dataset de Q&A sintetico: https://huggingface.co/datasets/zwfiles/middle-english-qa-synthetic
- Modelo hermano: https://huggingface.co/zwfiles/tinychaucer-15m
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Tutorial para principiantes y notebooks: rutas `tutorial/README.md` y `notebook/tinychaucer_assistant.ipynb` dentro del repositorio del modelo.
