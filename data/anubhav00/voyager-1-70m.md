# Anubhav00/voyager-1-70m

## Resumen

Voyager 1 (70M) es un modelo de lenguaje de 68,2 millones de parametros entrenado desde cero (sin inicializacion a partir de pesos preentrenados) por el desarrollador independiente Anubhav00. Se trata de un transformer de estilo Llama implementado en PyTorch plano, con 16 capas, 8 cabezas de atencion y una dimension de modelo de 512, orientado explicitamente a fines educativos y de investigacion sobre el funcionamiento interno de los LLM.

El modelo se entreno sobre 4.000 millones de tokens procedentes de conjuntos de datos publicos con una mezcla especifica: 40 % general, 30 % ciberseguridad, 12 % hindi, 10 % codigo (Python y JavaScript) y 8 % matematicas. Posteriormente se ajusto con aproximadamente 4.800 conversaciones cortas y ejemplos de llamada a herramientas, generadas simulando dialogos con un modelo mayor. Su relevancia radica en ser un ejemplo reproducible y auditable de extremo a extremo: el codigo de entrenamiento, la curva de perdida, el tokenizador y los pesos estan publicados.

El nombre homenajea a las sondas Voyager de la NASA. No obstante, el propio autor advierte de que se trata de un modelo experimental que no debe utilizarse en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estilo Llama (PyTorch plano), 16 capas, 8 cabezas, dimension 512 |
| Parametros totales | 68,2 M (68.207.104 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF de 74 MB); f16 GGUF de 138 MB en la release de GitHub; pesos PyTorch `.pt` de 273 MB |
| Idiomas soportados | Ingles (principal) y algo de hindi; no entrenado con hinglish en alfabeto latino |
| Licencia | Learning-and-research-only (solo aprendizaje e investigacion); el codigo de GitHub es MIT |
| Formato de pesos | GGUF (q8_0 y f16) y PyTorch `.pt`; tokenizador propio en `tokenizer.json` (32.832 tokens, 64 especiales reservados) |

## Arquitectura y entrenamiento

Voyager 1 sigue una arquitectura transformer causal de estilo Llama con 68,2 M de parametros, 16 capas, 8 cabezas de atencion y ancho de 512. El tokenizador es propio, de 32.832 tokens totales, de los cuales 64 son especiales reservados. El preentrenamiento se realizo en PyTorch con optimizador AdamW, precision bf16 y `torch.compile`, sobre una unica H100 durante aproximadamente 2,2 horas y 4.000 millones de tokens (de 9.900 millones preparados).

La mezcla de datos procede de fuentes publicas como FineWeb-Edu y FineWeb-2, Primus (Trend Micro), UltraData Math y Code (OpenBMB), MITRE ATT&CK, CWE, CAPEC, CISA KEV, NVD y reglas Sigma. El ajuste conversacional posterior uso unas 4.800 conversaciones cortas generadas por simulacion con un modelo mayor, que cubren charla cotidiana, preguntas breves, seguimientos, uso sencillo de herramientas ejecutadas en un sandbox y conocimiento de identidad. El modelo aprende solo de la parte del asistente. El formato de chat emplea marcas propias como `<|tools|>`, `<|user|>`, `<|assistant|>`, `<|tool_call|>` y `<|tool_result|>` delimitadas por `<|end|>`.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas correctas en saludos, charla trivial y explicaciones sencillas.
- Razonamiento basico limitado por el tamano del modelo.
- Generacion de codigo (Python y JavaScript) a un nivel elemental; el modelo pierde por debajo de 4,4 de perplexity en codigo sepgun la tabla del autor.
- Matematicas basicas, con perdida de 2,30 en ese dominio.
- Conocimiento basico de terminologia de ciberseguridad, por la proporcion del 30 % del dataset de preentrenamiento.
- Soporte de tool calling bajo formato propio (`<|tool_call|>` con JSON de nombre y argumentos). En las pruebas del autor acierta la primera herramienta correcta en 6 de 7 indicaciones y no genera llamadas erroneas en 8 preguntas simples.
- Multilingue limitado: ingles principal y hindi debil; no trained en hinglish.
- Identidad propia: reconoce su nombre y origen.
- No dispone de modo de razonamiento explicito, vision, audio ni funciones multimodales.

## Casos de uso

- Educacion y estudio de arquitecturas LLM: reproduce de principio a fin el pipeline (tokenizacion, preentrenamiento, ajuste conversacional) con codigo accesible y curvas de perdida publicadas.
- Investigacion en tokenizadores de bajo recurso: util para experimentar con tokenizacion de hindi o con el impacto del tokenizador en modelos pequenos.
- Experimentos de cuantizacion e inferencia local: el GGUF Q8_0 de 74 MB permite probar rapidamente llama.cpp, llama-server o pipelines de IDs de tokens.
- Fine-tuning educativo: base minima para practicar LoRA, SFT o alineacion sobre un corpus pequeno.
- Simulaciones de agentes con tool calling de juguete: entorno controlado para estudiar analisis de JSON, interpretacion de resultados y errores de encadenamiento.
- Demostraciones de ciberseguridad aplicada: probar prompts sobre conceptos de CVEs, ATT&CK y Sigma en un modelo que ha visto ese dominio, siempre con fines didacticos.
- Prototipado de chat format propio: sirve para validar la plantilla `<|user|>...<|end|>` y el manejo de delimitadores en aplicaciones de investigacion.
- Pruebas de robustez y alucinacion: modelo de bajo coste para estudiar tasas de fabricacion de hechos y bucles repetitivos en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente perdida y perplejidad de evaluacion sobre los dominios de entrenamiento:

| Ambito | Loss | Perplejidad |
|---|---:|---:|
| Ciberseguridad | 2,89 | 18,0 |
| General | 3,12 | 22,6 |
| Hindi | 3,17 | 23,9 |
| Codigo | 1,49 | 4,4 |
| Matematicas | 2,30 | 10,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (74 MB de pesos mas overhead de contexto y KV cache de 4.096 tokens); 273 MB para los pesos PyTorch en precision completa.
- Cabe en cualquier GPU consumer, e incluso en CPU moderada: el modelo es mas pequeno que la mayoria de modelos de 1B.
- GPU recomendadas para entrenar o reentrenar: H100 (utilizada por el autor, ~2,2 horas para 4B tokens). Para inferencia no se requiere GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli -m voyager-70m-v1-q8_0.gguf --jinja -cnv`), `llama-server` (con endpoint `/completion` que acepta listas de IDs de tokens para tokenizacion exacta), y PyTorch via `chat_test.py`. No hay soporte confirmado en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. Por el tamano, se espera generacion muy rapida en CPU/GPU consumer; sin embargo, no hay cifras publicadas.
- Nota practica: para resultados exactos en hindi es necesario tokenizar con `tokenizer.json` y enviar token IDs a `llama-server`, porque llama.cpp no replica exactamente las reglas del tokenizador propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Voyager 1 (70M) | 68,2 M | 4.096 | Learning/research only | HF + GitHub | Experimental, ingles y poco hindi, tool calling propio |
| TinyStories (modelos ~1-33M) | ~1-33 M | 512-2.048 segun variante | Licencia abierta (varia) | HF | Entrenado para narrativa infantil; sin tool calling |
| SmolLM-135M (HuggingFace) | 135 M | 8.192 | Apache 2.0 | HF | Modelo mas grande, licencia permisiva, contexto mayor |
| GPT-2 (124M) | 124 M | 1.024 | MIT (pesos) | HF | Referencia clasica; sin tool calling ni chat nativo |

Comparativa orientativa: Voyager 1 es mas pequeno que SmolLM-135M y GPT-2, con contexto mayor que GPT-2 pero menor que SmolLM-135M, y con la licencia mas restrictiva de los cuatro.

## Limitaciones y advertencias

- Modelo experimental: el propio autor pide no usarlo en aplicaciones reales. Alta tasa de alucinacion por el tamano de 68 M.
- Matemáticas y argumentos de herramientas poco fiables: aunque elija herramientas razonables, puede rellenar valores erroneos, repetir respuesta o ignorar el resultado.
- Hinglish en alfabeto latino no estuvo en el entrenamiento; hindi es debil.
- Riesgo de divagacion, repeticion y degradacion de calidad en conversaciones largas, pese al contexto de 4.096 tokens.
- Sin ajuste de seguridad significativo: las salidas pueden ser sesgadas o inapropiadas.
- Licencia solo para aprendizaje e investigacion; las licencias de los datos de entrenamiento (por ejemplo ODC-By de algunos corpus) aplican tambien a los pesos.
- Tokenizador propio incompatible con la copia exacta de reglas en llama.cpp: las respuestas en Q8_0 difieren ligeramente de la precision completa, y la tokenizacion del hindi no coincide.
- No soporta idiomas distintos del ingles y el hindi de forma significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anubhav00/voyager-1-70m
- Repositorio GitHub: https://github.com/anu-sin-theta/voyager-1-70m
- Releases (pesos `.pt` y GGUF f16): https://github.com/anu-sin-theta/voyager-1-70m/releases/latest
- Licencia: https://github.com/anu-sin-theta/voyager-1-70m#license
