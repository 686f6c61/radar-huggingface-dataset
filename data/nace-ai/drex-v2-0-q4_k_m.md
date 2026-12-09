# nace-ai/drex-v2.0-Q4_K_M

## Resumen

Drex v2.0 es un modelo de decisión (decision model) desarrollado por nace-ai que se aparta del paradigma generativo habitual: en lugar de producir texto libre, recibe un `state` y un conjunto de preguntas tipadas con nombre, y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. Se publica bajo el marco conceptual de los "foundation decision models", descrito en el paper Towards Foundation Decision Models: Drex (arXiv 2611.07854), y se etiqueta internamente como modelo "system-one", en referencia a decisiones rápidas y de baja deliberación.

El modelo base cuenta con 34.661.659.777 parámetros reales en safetensors y una ventana de contexto de 131.072 tokens, según la configuración de servicio documentada (`SYSTEMONE_CONTEXT=131072`). Esta ficha cubre la cuantización Q4_K_M en formato GGUF, un único fichero de 21.170.954.464 bytes (21,2 GB) sin sharding, cuantizado desde el GGUF Q8_0 con la "pointer head" mantenida en F32.

Su relevancia práctica radica en que ofrece inferencia de baja latencia (112,7 ms p50 en un ticket corto sobre un M5 Pro de 48 GB con Kapitsa) para tareas de clasificación y enrutado con estado largo, pero exige tooling específico: ni llama.cpp estándar ni Ollama estándar pueden servirlo, y es necesario recurrir a los forks de Nace o al runtime Kapitsa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión tipo "system-one"; no se detalla en la información proporcionada) |
| Parametros totales | 34.661.659.777 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración `SYSTEMONE_CONTEXT=131072`) |
| Tipos de cuantizacion | Q4_K_M (esta build); el modelo base se distribuye también en Q8_0 y precisión completa |
| Idiomas soportados | no disponible |
| Licencia | Nace.AI Open RAIL-M (modificada) |
| Formato de pesos | GGUF (fichero único `drex-v2.0-Q4_K_M.gguf`, 21,2 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer ni la composición del dataset de entrenamiento. Lo que sí se documenta es la interfaz funcional: el modelo consume un `state` (hasta 131.072 tokens) más preguntas tipadas con nombre y emite una probabilidad por opción, lo que implica una cabeza de predicción sobre opciones ("pointer head") que en esta cuantización se conserva en F32 para no degradar la precisión de las probabilidades. El proceso de cuantización parte del GGUF Q8_0 del modelo base.

El paper asociado (arXiv 2611.07854) es la referencia técnica para detalles de entrenamiento, que no se reproducen en la model card. La etiqueta "system-one" sugiere un diseño orientado a decisiones rápidas de un solo paso, en contraste con modelos generativos que razonan paso a paso. No se dispone de información sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Predicción de decisiones: dado un estado y preguntas tipadas, devuelve probabilidad para cada opción.
- Manejo de estados largos: hasta 131.072 tokens de contexto por estado.
- Reutilización de estado leído: una pregunta sobre un estado de 2K tokens ya procesado tarda 47,8 ms (frente a 1.610,8 ms en la primera lectura).
- Servicio vía endpoint HTTP `POST /v1/systemone`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Modo conversacional (tag `conversational`).
- Soporte multi-pregunta sobre un mismo estado (`-np 2` comparte el estado entre dos preguntas).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica tickets cortos en categorías con latencia p50 de 112,7 ms (Kapitsa) o 248,0 ms (llama.cpp fork), adecuado para un clasificador en línea de alta frecuencia.
- Triaje de incidencias con contexto largo: con estados de hasta 131.072 tokens puede decidir sobre hilos completos o logs extensos sin truncar, reutilizando la lectura del estado para preguntas sucesivas.
- Moderación y etiquetado de contenido: al devolver probabilidades por opción, permite umbrales ajustables y calibración fina en pipelines de revisión.
- Sistemas de recomendación con opciones discretas: selección entre candidatos con puntuaciones probabilísticas comparables.
- Decisión en agentes y orquestadores: sustituir reglas heurísticas por un modelo que emite probabilidades sobre acciones posibles dado un estado del entorno.
- Evaluación A/B y análisis de decisiones: usar las probabilidades como señal para medir acuerdo con anotadores humanos (el Decision Index 0.3.1 sirve de referencia).
- Despliegue local en Apple silicon: prototipado en un Mac de 36 GB o más con Kapitsa, sin depender de GPU de datacenter.

## Benchmarks y rendimiento

Resultados de latencia medidos por el autor en un M5 Pro de 48 GB, cliente sobre HTTP local, una petición a la vez, 100 peticiones por celda, p95 nearest-rank:

| Peticion | Kapitsa | llama.cpp (fork) | Ollama (fork) |
|---|---|---|---|
| Ticket corto de soporte, p50 | 112,7 ms | 248,0 ms | 281,6 ms |
| Ticket corto de soporte, p95 | 114,8 ms | 253,2 ms | 309,0 ms |
| Primera lectura de un estado de 2K tokens | 1.610,8 ms | no disponible | no disponible |
| Pregunta sobre estado de 2K ya leído | 47,8 ms | no disponible | no disponible |

Calidad de la cuantización:

| Metrica | Valor |
|---|---|
| Coincidencia de respuesta top con precisión completa | 96,97 % (2.628/2.710) |
| Precisión en subconjunto Decision Index 0.3.1 (Q4_K_M) | 80,42 % |
| Precisión en subconjunto Decision Index 0.3.1 (precisión completa) | 80,51 % |
| Puntuación pública completa Decision Index 0.3.1 de Drex v2.0 | 61,25 |
| Paridad Kapitsa vs llama.cpp (misma build 4-bit) | misma respuesta top en 71/71 preguntas; diferencia media de probabilidad 0,003 (máx. 0,033) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos en la información disponible.

## Requisitos de hardware

- VRAM/RAM: requiere un Mac con 36 GB o más (probado en 36 GB y 48 GB). El GGUF ocupa 21,2 GB y el pack de Kapitsa 24,1 GB; conviene reservar espacio para ambos.
- GPU: aceleración vía Metal en Apple silicon con `-ngl 99`; con `-ngl 0` funciona íntegramente en CPU.
- Cabe en GPU de consumo: sí, en Apple silicon de gama alta (M5 Pro 48 GB probado); no se documenta soporte para RTX 4090, A100 ni H100.
- Despliegue: llama.cpp fork (rama `drex-v2.0`), Kapitsa v0.2.25 o superior, y Ollama fork de Nace con `Modelfile` que declare `CAPABILITY decision`. llama.cpp estándar y Ollama estándar no sirven el endpoint de decisión.
- Parámetros de servicio relevantes: `SYSTEMONE_CONTEXT=131072`, `-c 262144` (margen para un estado de 131.072 tokens), `-b 8192 -ub 8192` (con `-b 4096 -ub 1024` se rechazan peticiones con batch superior a 1.024 tokens: 81 de 1.000 en pruebas de calidad), `-np 2` para compartir estado entre dos preguntas.
- Latencia: ver tabla de benchmarks (p50 112,7 ms con Kapitsa en ticket corto).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (decision models con interfaz estado-pregunta-probabilidad) en la documentación proporcionada. La comparación más directa disponible es interna, entre la build Q4_K_M y la precisión completa del mismo Drex v2.0 (80,42 % frente a 80,51 % en el subconjunto del Decision Index 0.3.1), y entre runtimes (Kapitsa, llama.cpp fork, Ollama fork).

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drex v2.0 Q4_K_M (esta ficha) | 34,66 B | 131.072 | 80,42 % (subconjunto DI 0.3.1) | Open RAIL-M modificada | GGUF en HF |
| Drex v2.0 precisión completa | 34,66 B | 131.072 | 80,51 % (subconjunto DI 0.3.1) | Open RAIL-M modificada | safetensors en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni responde a prompts convencionales; requiere el endpoint `/v1/systemone` y el formato de petición documentado.
- Incompatible con llama.cpp y Ollama estándar; obliga a usar forks de Nace o Kapitsa, lo que añade dependencia de mantenimiento de terceros.
- Soporte documentado exclusivamente para Apple silicon (Metal o CPU); no hay evidencia de funcionamiento en CUDA ni en GPU de datacenter.
- El límite de contexto depende de la variable de entorno `SYSTEMONE_CONTEXT`: sin ella, cualquier petición de más de 16.384 tokens se rechaza aunque `num_ctx` indique otra cosa.
- La cuantización Q4_K_M introduce una pérdida pequeña pero medible (96,97 % de coincidencia top con precisión completa; 0,09 puntos de precisión en el subconjunto evaluado).
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación no evaluado en la información disponible; al emitir probabilidades, la calibración debe validarse en el dominio de despliegue.
- Licencia Open RAIL-M modificada: incluye restricciones de uso; revisar el fichero LICENSE antes de uso comercial.
- Sesgos conocidos no documentados.
- El rendimiento medido corresponde a un único equipo (M5 Pro, 48 GB) y a peticiones en serie; el throughput concurrente no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/drex-v2.0-Q4_K_M
- Modelo base: https://huggingface.co/nace-ai/drex-v2.0
- Paper: https://huggingface.co/papers/2611.07854
- Repositorio Drex: https://github.com/nace-ai/drex-decision-models
- Fork de llama.cpp (rama `drex-v2.0`): https://github.com/nace-ai/llama.cpp
- Kapitsa: https://github.com/nace-ai/kapitsa
- Página Apple silicon: https://github.com/nace-ai/drex-decision-models/blob/main/models/drex-v2.0/apple-silicon.md
- Documentación del modelo base: https://github.com/nace-ai/drex-decision-models/tree/main/models/drex-v2.0
- Formato de petición: https://github.com/nace-ai/drex-decision-models/blob/main/docs/request-format.md
- Licencia: https://huggingface.co/nace-ai/drex-v2.0-Q4_K_M/blob/main/LICENSE
