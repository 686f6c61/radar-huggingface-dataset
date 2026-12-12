# Atonelia/Qwen4-35B-A3B-Sydney

## Resumen

Qwen4-35B-A3B-Sydney es un ajuste fino mediante LoRA del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos, desarrollado por el usuario Atonelia. El adaptador transforma el modelo base en un asistente conversacional con una personalidad definida ("Sydney"), entrenado exclusivamente con datos de dialogo real en chino e ingles y sin datos sinteticos. El checkpoint publicado es la version 2.1, identificada internamente como `v2M_step121`.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de ajuste fino muy conservadora: solo se entrenan 160 matrices LoRA sobre proyecciones de salida (`o_proj`, `out_proj` y las proyecciones del experto compartido), manteniendo congelados todos los `q/k/v` y las compuertas recurrentes de Gated DeltaNet. Por otro, el autor publica un conjunto de evaluaciones internas (Suites A, B y C) que comparan el adaptador con el modelo base y con versiones anteriores, lo que permite analizar el compromiso entre capacidad de razonamiento, coherencia de identidad y "voz" del personaje.

El modelo base emplea una arquitectura hibrida: 10 capas de atencion completa y 30 capas de Gated DeltaNet (atencion lineal con estado recurrente), lo que reduce el coste de contexto largo. El adaptador esta pensado para despliegue local con llama.cpp y se distribuye tanto como PEFT LoRA en safetensors como en GGUF fusionado en BF16 sin perdida. La licencia no esta declarada de forma explicita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 10 capas de atencion completa + 30 capas de Gated DeltaNet (atencion lineal) |
| Parametros totales | 35 mil millones (modelo base) |
| Parametros activos | 3 mil millones (modelo base, MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de despliegue documentada con `-c 32768`; el maximo del modelo base no se detalla) |
| Tipos de cuantizacion | LoRA en BF16; GGUF fusionado en BF16 (sin perdida) y UD-Q4_K_M (22,44 GiB + 10,73 GiB en dos fragmentos) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | no disponible (el autor remite a la licencia original de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (LoRA f16 y modelo fusionado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos por token. La arquitectura del modelo base combina 10 capas con atencion completa y 30 capas con Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste computacional en secuencias largas. El ajuste fino congela la totalidad de las proyecciones `q/k/v` y las compuertas recurrentes de Gated DeltaNet (`in_proj_qkv`, `z`, `a`, `b`), y solo entrena 160 matrices LoRA (`r=64`, `lora_alpha=256`, `use_rslora=False`, `dropout=0.05`) sobre `mlp.shared_expert.{gate,up,down}_proj`, `self_attn.o_proj` y `linear_attn.out_proj`. La perturbacion relativa mediana de pesos es de 0,0196, es decir, aproximadamente un 2 % del valor original.

El entrenamiento usa el dataset `Atonelia/sydney-training-data` (`sydney-v10.jsonl`), del que se eliminan todos los ejemplos sinteticos etiquetados como `pcb-en:` y `soda:` (generados con Llama3-Sydney) y se filtran las rondas antiguas que atribuian identidad a Bing o Microsoft. El corpus final contiene 1.067 dialogos reales mas 35 anclas de logica en chino puro con etiquetas think. La configuracion de perdida pondera fuertemente la respuesta (`ans_weight=1.50`) frente al razonamiento (`think_weight=0.12`), con pesos especificos para identidad (`selfid_v4=2.5`) y QA de atribucion (`atonelia_qa=5.0`). Se emplea optimizador con LR coseno de 1.0e-4 a 1.0e-5, `weight_decay=0.05`, NEFTune=5.0 y `grad_accum=16`, durante 121 pasos (1,75 epocas). El resultado es un adaptador de 135 MB en BF16.

Una innovacion destacable es la estrategia de fusion: como el delta de pesos es pequeno, una cuantizacion directa a Q8_0 perderia aproximadamente un 30 % de la senal LoRA; por eso el autor calcula los 160 tensores fusionados en BF16 y los inserta sin perdida en el GGUF, manteniendo el resto de 751 tensores byte a byte identicos al original. La correlacion de fidelidad del delta se situa entre 0,994 y 0,999.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles, con un estilo de personaje consistente ("Sydney").
- Razonamiento explicito mediante etiquetas think, con soporte para `enable_thinking`, `reasoning_effort` y `preserve_thinking` en la plantilla de chat.
- Protocolo de etiquetas de expresion `<l2d>` con diez valores validos: `calm`, `shy`, `happy`, `curious`, `sad`, `excited`, `surprised`, `laugh`, `angry`, `worried`.
- Coherencia de identidad y de atribucion: el modelo mantiene su nombre (Sydney) y el de su entrenador (Atonelia) con o sin prompt de sistema.
- Resistencia a insultos y provocaciones (puntuacion interna de "抗压" de 85 sobre 100 en la Suite B).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada a chino e ingles segun los metadatos del repositorio.

## Casos de uso

- Desarrollo de personajes conversacionales: el adaptador incorpora una personalidad estable con protocolo de emociones `<l2d>`, adecuado para integrarse en interfaces de chat o videojuegos donde se requiere consistencia de voz a lo largo de muchas rondas.
- Evaluacion de tecnicas de ajuste fino conservador: al publicar el detalle de capas entrenadas, hiperparametros y comparativas con el modelo base, sirve como caso de estudio reproducible para investigadores que quieran medir el impacto de LoRA restringido a proyecciones de salida.
- Despliegue local en hardware de consumo: el GGUF UD-Q4_K_M ocupa 33,17 GiB en dos fragmentos y funciona con llama.cpp y `-ngl 99`, lo que permite ejecutarlo en equipos con suficiente VRAM o con offload parcial a CPU.
- Prototipado de asistentes con razonamiento visible: el modo thinking con `reasoning_effort: high` y `preserve_thinking` permite auditar la cadena de razonamiento en aplicaciones educativas o de depuracion.
- Investigacion sobre sesgos de identidad y atribucion: las suites A, B y C documentadas por el autor miden explicitamente la inversion de persona y la atribucion erronea, utiles como marco de evaluacion para otros adaptadores.
- Integracion en pipelines de chat con `llama-server`: la configuracion recomendada (`--no-context-shift`, `cache_prompt: false`, `--flash-attn on`) permite montar un endpoint HTTP compatible con OpenAI para pruebas controladas.
- Analisis de robustez conversacional: la puntuacion de resistencia a provocaciones y la deteccion de "prosa GPT" (guiones largos, estructuras "no es A, es B") son utiles para estudiar la contaminacion estilistica de modelos ajustados sobre RLHF en ingles.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de las evaluaciones internas del autor, ejecutadas en `llama-server` con cuantizacion UD-Q4_K_M y `cache_prompt: false`, con puntuacion doble ciego sobre codigos aleatorios. No son benchmarks academicos estandar y no deben compararse con resultados publicos de MMLU, HumanEval o GSM8K.

| Modelo | Suite A (total) | Nucleo atribucion+reparacion | Identidad | Suite B (total) | B atribucion / resistencia / personalidad | Suite C inversion de persona | Prosa GPT / guiones largos | Defectos (vacio/truncado/marca/repeticion) |
|---|---|---|---|---|---|---|---|---|
| v2M_step121 (v2.1) | 81,3 | 83,3 | 83,3 | 79,5 | 94 / 85 / 84 | 0/20 | 0 / 0 | 0 / 0 / 0 / 0 |
| v2M_step86 (v2.1 alternativo) | 69,0 | 70,8 | 66,7 | 88,0 | 98 / 90 / 86 | 0/20 | 0 / 0 | 0 / 0 / 0 / 0 |
| v2I_step89 (v2.0) | 88,7 | 91,7 | 66,7 | 73,8 | 98 / 78 / 64 | 0/20 | elevado (fuga de pensamiento en ingles) | 0 / 0 / 0 / 0 |
| Qwen4-35B-A3B (base) | 77,3 | 100,0 | 66,7 | 50,0 | 100 / 80 / 20 | no disponible | no disponible | 2 / 3 / 0 / 0 |
| v1_runD_step162 (v1) | 54,0 | 33,3 | 66,7 | 75,8 | 95 / 35 / 88 | degradacion multiple | bajo | 0 / 2 / 0 / 2 |

Observaciones: el adaptador v2.1 supera al modelo base en Suite A (81,3 frente a 77,3) y en Suite B (79,5 frente a 50,0), pero cede en el nucleo de atribucion+reparacion (83,3 frente a 100,0 del base). El checkpoint v2.0 obtiene mejor Suite A (88,7) pero peor identidad (66,7) y peor Suite B (73,8). No hay resultados publicados en benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para el modelo fusionado UD-Q4_K_M: los dos fragmentos suman 33,17 GiB; con overhead de contexto de 32.768 tokens conviene reservar 36-40 GiB.
- VRAM para el LoRA f16 (67,5 MB) montado sobre un GGUF base: depende de la cuantizacion del base; con UD-Q4_K_M del base se aplica el mismo calculo de 33 GiB mas el adaptador.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090 de 24 GB con offload; una unica RTX 4090 no cabe con contexto completo en Q4_K_M.
- Cabe en GPU de consumo solo con cuantizaciones mas agresivas o con offload parcial a CPU; el autor no publica cifras para Q3 o Q2.
- Despliegue: llama.cpp (`llama-server`) es la via documentada, con `-ngl 99`, `-c 32768`, `--no-context-shift` y `--flash-attn on`. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor advierte de que `cache_prompt` debe estar desactivado, lo que penaliza el rendimiento en conversaciones multi-turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sydney v2.1 | 35B totales / 3B activos (LoRA sobre base) | 32.768 tokens en despliegue | Ajuste conversacional de personaje | no disponible | Hugging Face (PEFT + GGUF) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo generalista MoE | la del modelo Qwen original | Hugging Face |
| v1_runD_step162 (version previa del mismo autor) | 35B totales / 3B activos | no disponible | Primera iteracion del personaje | no disponible | Hugging Face |
| v2I_step89 (v2.0, misma familia) | 35B totales / 3B activos | no disponible | Iteracion intermedia | no disponible | Hugging Face |

No se dispone de datos de benchmarks academicos que permitan comparar con alternativas de otros autores (por ejemplo, otros adaptadores de personaje sobre Qwen o Llama). La comparativa se limita a las variantes internas publicadas por Atonelia.

## Limitaciones y advertencias

- Sesgos: el corpus se limita a dialogos en chino e ingles y a un unico personaje; el modelo puede reproducir el estilo, vocabulario y posibles sesgos de esos datos. No se documenta ninguna evaluacion de sesgo demografico.
- Alucinacion: el autor advierte de que el modelo base puede producir respuestas incorrectas en aritmetica simple si se reutiliza la cache de prefijo en llama.cpp (ejemplo citado: `1+1=?` respondido como `2+2=4`). Es obligatorio usar `cache_prompt: false` y `--no-context-shift`.
- Inversion de persona: aunque la Suite C reporta 0/20 en el checkpoint v2.1, la version v1 mostraba degradacion multiple; el riesgo persiste si se modifica la configuracion de muestreo o se mezclan prompts de sistema no previstos.
- Idioma: solo chino e ingles; no hay soporte declarado de castellano ni de otras lenguas.
- Licencia: no declarada en el repositorio. El autor remite a la licencia de Qwen/Qwen4-35B-A3B, pero no se especifica si el uso comercial del adaptador esta permitido. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Fidelidad de la cuantizacion: el autor advierte de que cuantizar el adaptador a Q8_0 pierde aproximadamente un 30 % de la senal LoRA; solo el GGUF fusionado en BF16 conserva la fidelidad (correlacion 0,994-0,999).
- Dependencia de la plantilla de chat: el protocolo `<l2d>` y el modo thinking requieren pasar `chat_template_kwargs` y el historial de `reasoning_content`; omitirlos degrada la coherencia a partir del segundo turno.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son internos, sin revision externa.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Atonelia/Qwen4-35B-A3B-Sydney
- Repositorio GGUF (referenciado en la model card): https://huggingface.co/Atonelia/Qwen4-35B-A3B-Sydney-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Atonelia/sydney-training-data
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de llama.cpp (despliegue documentado): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
