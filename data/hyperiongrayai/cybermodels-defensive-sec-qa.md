# HyperionGrayAI/cybermodels-defensive-sec-qa

## Resumen

HyperionGrayAI/cybermodels-defensive-sec-qa (v0.3) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, especializado en conocimiento de seguridad defensiva y Q&A tecnico extraido de Information Security StackExchange. Lo desarrolla Hyperion Gray dentro de su familia Cybermodels, y su proposito es actuar como especialista de dominio para consultas de arquitectura, hardening, defensa en profundidad y criptografia segura.

El adaptador se entrena con una tecnica poco habitual: GPUless native averaged MeZO combinada con pTPU VNNI, con una adaptacion rank-4 dispersa sobre `lm_head`. El autor declara ausencia de fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion held-out. El repo incluye el adaptador (`adapter_model.safetensors`, `adapter_config.json`), un indice de referencia offline SQLite FTS5 (`references.sqlite`), puntuaciones held-out exactas y metadatos de procedencia.

Su relevancia ahora es acotada pero clara: demuestra que se puede especializar un modelo grande de codigo en un dominio de seguridad con un LoRA de rango bajo entrenado sin GPU dedicada, y que el rendimiento en tareas de QA cerrado mejora de forma marginal pero medible, mientras que con recuperacion FTS5 el sistema alcanza casi el 94% de Top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; adaptacion rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (solo se publica el adaptador; el modelo base no se detalla en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); indice de referencia SQLite FTS5 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo (rank-4) sobre `lm_head` del modelo base Qwen/Qwen3-Coder-Next, cargado mediante la libreria PEFT. El entrenamiento emplea una combinacion de MeZO (zeroth-order optimization) con promediado nativo y pTPU VNNI, en modo GPUless, lo que permite ajustar el adaptador sin GPUs dedicadas. El autor indica que se garantiza cero fuga de pasajes entre los splits de entrenamiento y held-out.

El dataset de dominio procede de Q&As defensivos curados de Information Security StackExchange, cubriendo hardening de arquitectura, defensa en profundidad y criptografia segura. El alcance declarado es estrictamente defensivo: seguridad y conocimiento de ingenieria de sistemas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas de seguridad defensiva.
- Especializacion en arquitectura hardening, defensa en profundidad y criptografia segura.
- Integracion con recuperacion offline mediante indice SQLite FTS5 (`references.sqlite`) para respuestas ancladas a fuentes.
- Capacidad de codigo heredada del modelo base Qwen/Qwen3-Coder-Next (no evaluada especificamente en la informacion disponible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de consulta tecnica de seguridad defensiva: el modelo responde preguntas sobre hardening de arquitectura y defensa en profundidad, apoyandose en el indice FTS5 para anclar las respuestas a pasajes de referencia y reducir alucinaciones.
- Base para un chatbot interno de operaciones de seguridad: al estar entrenado sobre Q&As de Information Security StackExchange, puede gestionar consultas de analistas sobre buenas practicas y configuracion segura sin salir del dominio defensivo.
- Generacion de documentacion de seguridad: puede redactar guias y procedimientos tecnicos sobre criptografia segura y controles de defensa, partiendo de conocimiento curado del dominio.
- Componente de un sistema RAG offline: el indice SQLite FTS5 incluido permite desplegar un pipeline de recuperacion sin dependencias de red, util en entornos aislados o air-gapped.
- Filtrado y clasificacion de consultas de seguridad: el adaptador puede usarse para distinguir preguntas dentro del alcance defensivo frente a consultas fuera de dominio antes de enrutarlas a otro modelo.
- Investigacion sobre entrenamiento sin GPU: sirve como referencia reproducible para estudiar MeZO con pTPU VNNI y adaptaciones rank-4 dispersas en `lm_head` sobre modelos de codigo de gran tamano.
- Evaluacion de tecnicas de especializacion de dominio: el repo publica puntuaciones held-out exactas (`eval/scores.json`) y procedencia (`release.json`), lo que facilita comparar metodologias de adaptacion LoRA.

## Benchmarks y rendimiento

Evaluacion held-out declarada por el autor (cero fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1999 | 42.92% | 43.37% | 2.979 | 2.968 |
| Con recuperacion FTS5 (`test-rag`) | 2518 | 93.73% | 93.92% | 0.308 | 0.297 |

La mejora del adaptador sobre el modelo base es marginal en ambos escenarios (menos de un punto porcentual en Top-1 y reducciones de NLL de 0.011 y 0.011 respectivamente). El salto grande en rendimiento proviene de la recuperacion FTS5, no del ajuste LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next, cuyos parametros no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); el resto de servidores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el entrenamiento del adaptador se realizo en modo GPUless (MeZO + pTPU VNNI), pero la inferencia del modelo base requiere recursos no especificados.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El unico punto de comparacion interno es el propio modelo base Qwen/Qwen3-Coder-Next sin adaptador, cuyos resultados figuran en la tabla de benchmarks (Base Top-1 42.92% en `test-closed` y 93.73% en `test-rag`).

## Limitaciones y advertencias

- El alcance es estrictamente defensivo; el autor no garantiza comportamiento adecuado en consultas ofensivas o fuera de dominio.
- Idioma limitado al ingles, lo que restringe su uso en entornos en castellano sin traduccion previa.
- La mejora del adaptador sobre el modelo base es marginal (menos de 1 punto porcentual en Top-1); el rendimiento real depende en gran medida del pipeline de recuperacion FTS5.
- No se publican datos sobre sesgos, tasa de alucinacion, contexto maximo ni cuantizaciones soportadas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0.0 GB, lo que sugiere un artefacto muy pequeno o recien publicado; conviene verificar la integridad de los archivos antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y las del modelo base Qwen/Qwen3-Coder-Next.
- El indice `references.sqlite` es offline y esta fijado a una version concreta; no se documenta un procedimiento de actualizacion.
- No hay informacion sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-defensive-sec-qa
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
