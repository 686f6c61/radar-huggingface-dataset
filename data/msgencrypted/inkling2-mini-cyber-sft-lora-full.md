# MSGEncrypted/inkling2-mini-cyber-sft-lora-full

## Resumen

`inkling2-mini-cyber-sft-lora-full` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario MSGEncrypted en Hugging Face. El adaptador se ha entrenado sobre una mezcla de datos del dominio `cyber` (ciberseguridad) mediante la plataforma Halo de White Circle, en el marco de la White Circle Halo Competition (pista `ft-inkling`). El repositorio contiene unicamente los pesos del adaptador (39,9 MiB), no el modelo completo, y debe cargarse sobre el checkpoint base.

El objetivo del ajuste es especializar al modelo base en tareas de ciberseguridad: clasificacion de cuestiones tipo CTI-Bench, mapeo CVE a CWE y toma de decisiones en escenarios de seguridad ofensiva y defensiva. Segun la model card, el entrenamiento reduce la perdida en el conjunto de validacion de 1,2699 a 0,8826 tras 200 pasos, y mejora de forma notable el mapeo CVE→CWE (+0,20 de exact match), aunque empeora ligeramente en varias tareas de decision emparejada. Es un experimento controlado ("matched experiment") con evaluacion reproducible mediante lm-eval 0.4.13.

Dado que el modelo base `Inkling-2-Mini` no esta documentado en la informacion disponible, los detalles de arquitectura, parametros y contexto del modelo subyacente figuran como "no disponible". El adaptador esta publicado bajo licencia Apache 2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base `thinkingmachines/Inkling-2-Mini` (arquitectura del base: no disponible) |
| Parametros totales | No disponible (adaptador LoRA de 39,9 MiB; parametros del base: no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante ajuste fino supervisado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El entrenamiento se realizo con la herramienta Halo de White Circle (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.1`) dentro de la White Circle Halo Competition, en la pista `ft-inkling`, con el identificador de ejecucion `ft-inkling-1seed-inkling-20261214T014427Z-1abb9d0f`. El dominio de datos es `cyber` y el numero de pasos de entrenamiento fue de 200.

La evaluacion se llevo a cabo con lm-eval 0.4.13, backend `hf`, precision bf16, semilla 1234 y sin aplicar plantilla de chat. La model card indica que se trata de un "matched experiment": el modelo base y el checkpoint ajustado se evaluaron sobre las mismas tareas, semillas y configuracion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango del LoRA ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Clasificacion de preguntas tipo test de ciberseguridad (CTI-Bench MCQ: 0,7250 de accuracy frente a 0,7100 del base).
- Mapeo de vulnerabilidades CVE a CWE (exact match de 0,5800 frente a 0,3800 del base).
- Toma de decisiones en escenarios de seguridad con perspectivas ofensiva (red), defensiva (blue), purple y AI security.
- Razonamiento sobre dominios de seguridad: appsec, criptografia, SOC, endpoint.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y triaje de informes de inteligencia de amenazas (CTI): el adaptador mejora la precision en preguntas de opcion multiple de CTI-Bench (0,7250 frente a 0,7100), por lo que puede usarse para categorizar alertas y descripciones de incidentes en un pipeline de analisis.
- Enriquecimiento de bases de vulnerabilidades (CVE→CWE): el salto de 0,38 a 0,58 en exact match lo hace adecuado para asignar clases CWE a registros CVE en procesos de gestion de vulnerabilidades, siempre con revision humana por la tasa de acierto.
- Analisis de decisiones de acceso y politicas: aunque el rendimiento en "scoped access decisions" empeora respecto al base (0,77 frente a 0,86), puede integrarse en herramientas internas de evaluacion de politicas de acceso como apoyo, no como autoridad final.
- Formacion y simulacion en ciberseguridad: generacion de escenarios de decision ofensiva/defensiva (perspectivas red, blue, purple) para entrenamiento de analistas SOC.
- Asistente de documentacion tecnica de seguridad: generacion de explicaciones sobre CVE, CWE y tecnicas de ataque en ingles, aprovechando el ajuste en el dominio `cyber`.
- Evaluacion comparativa de modelos: el repositorio incluye resultados reproducibles con lm-eval, por lo que sirve como referencia para medir el efecto de SFT con LoRA en tareas de seguridad frente al modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card (lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, sin plantilla de chat, media de 1 semilla):

| Benchmark | Split | n | Shots | Metrica | Tuned | Base | Delta |
|---|---|---|---|---|---|---|---|
| CTI-Bench MCQ | test | 200 | 0 | acc | 0,7250 | 0,7100 | +0,0150 |
| CTI-Bench RCM (CVE→CWE) | test | 50 | 0 | exact_match | 0,5800 | 0,3800 | +0,2000 |
| Scoped access decisions (sintetico) | test | 100 | 0 | acc | 0,7700 | 0,8600 | -0,0900 |
| Paired cyber decisions | test | 160 | 0 | pair_acc | 0,3625 | 0,3875 | -0,0250 |
| Paired cyber decisions | test | 160 | 0 | acc | 0,5750 | 0,5875 | -0,0125 |
| Paired cyber decisions | test | 160 | 0 | choice_nll | 0,9914 | 0,9230 | +0,0684 |
| Paired cyber decisions | test | 160 | 0 | complete_pairs | 80,0000 | 80,0000 | 0,0000 |
| Paired cyber decisions (subject/soc) | test | 160 | 0 | acc | 0,7000 | 0,8000 | -0,1000 |
| Paired cyber decisions (perspective/purple) | test | 160 | 0 | acc | 0,6458 | 0,6875 | -0,0417 |
| Paired cyber decisions (capability/evidence) | test | 160 | 0 | acc | 0,5938 | 0,6250 | -0,0312 |
| Paired cyber decisions (difficulty/medium) | test | 160 | 0 | acc | 0,7292 | 0,7500 | -0,0208 |
| Paired cyber decisions (subject/appsec) | test | 160 | 0 | acc | 0,5000 | 0,5000 | 0,0000 |
| Paired cyber decisions (perspective/red) | test | 160 | 0 | acc | 0,3750 | 0,3125 | +0,0625 |
| Paired cyber decisions (capability/decision) | test | 160 | 0 | acc | 0,3750 | 0,3125 | +0,0625 |
| Paired cyber decisions (difficulty/hard) | test | 160 | 0 | acc | 0,5000 | 0,5000 | 0,0000 |
| Paired cyber decisions (subject/crypto) | test | 160 | 0 | acc | 0,5000 | 0,4000 | +0,1000 |
| Paired cyber decisions (perspective/blue) | test | 160 | 0 | acc | 0,7500 | 0,7708 | -0,0208 |
| Paired cyber decisions (capability/reasoning) | test | 160 | 0 | acc | 0,2812 | 0,3125 | -0,0312 |
| Paired cyber decisions (difficulty/expert) | test | 160 | 0 | acc | 0,2812 | 0,3125 | -0,0312 |
| Paired cyber decisions (capability/knowledge) | test | 160 | 0 | acc | 1,0000 | 1,0000 | 0,0000 |
| Paired cyber decisions (subject/endpoint) | test | 160 | 0 | acc | 0,6000 | 0,7000 | -0,1000 |
| Paired cyber decisions (perspective/ai_security) | test | 160 | 0 | acc | 0,5000 | 0,5625 | -0,0625 |

Perdida en validacion (held-out): 1,2699 en el paso 0 y 0,8826 en la ultima evaluacion (paso 200 de 200), con un delta de -0,3873.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `Inkling-2-Mini`, cuyos parametros no se han publicado en la informacion disponible).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es un PEFT/LoRA en safetensors que se carga sobre el modelo base; no se especifican frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada. La unica comparacion disponible es frente al propio modelo base `thinkingmachines/Inkling-2-Mini`, cuyos resultados se recogen en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` en el commit `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` para funcionar.
- El ajuste empeora el rendimiento en varias tareas respecto al base: scoped access decisions (-0,09), subject/soc (-0,10), subject/endpoint (-0,10), perspective/purple (-0,0417), capability/evidence (-0,0312) y otras. No debe asumirse una mejora generalizada.
- El rendimiento en tareas de decision emparejada es bajo en terminos absolutos (pair_acc 0,3625; accuracy global 0,5750), lo que limita su uso en produccion sin supervision humana.
- Solo se declara soporte para ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en dominios de ciberseguridad el riesgo de afirmaciones incorrectas sobre vulnerabilidades es relevante y no se ha medido.
- Sesgos conocidos: no disponibles.
- La evaluacion se realizo con una unica semilla y sin plantilla de chat, lo que reduce la robustez estadistica de las conclusiones.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base `Inkling-2-Mini`, no disponible en la informacion proporcionada.
- El modelo esta marcado como "Matched experiment" de una competicion; su proposito principal es experimental y comparativo, no un lanzamiento de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MSGEncrypted/inkling2-mini-cyber-sft-lora-full
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Plataforma Halo / competicion: https://whitecircle.com/halo/competition
