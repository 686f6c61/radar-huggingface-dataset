# Akahsizrr/MiniCPM5-2B-Frontend-RL-LoRA

## Resumen

MiniCPM5-2B-Frontend-RL-LoRA es un adaptador LoRA de PEFT publicado por el usuario Akahsizrr sobre el modelo base openbmb/MiniCPM5-2B, orientado a la generacion de aplicaciones frontend interactivas de un solo archivo (HTML, CSS y JavaScript). El autor lo describe como el mejor checkpoint post-entrenado (`rl_r3`) de un pipeline nocturno de SFT seguido de cuatro rondas de GRPO con evaluacion automatica mediante Playwright, ejecutado en una NVIDIA L4 de Google Colab.

El adaptador esta pensado para usarse con el modo thinking activado (etiquetas think) y para producir respuestas dentro de un bloque de codigo delimitado con "```html". En la evaluacion propia del autor con 10 prompts, el checkpoint obtiene una puntuacion media de 4,96 frente a 6,43 del modelo base, pero genera salidas sustancialmente mas extensas (media de 39,2 KB en los 10 prompts y 49,0 KB en los 8 completados, frente a 24,6 KB del baseline) y mas completas en HTML: 7/10 frente a 10/10 del baseline. Es relevante como ejemplo de post-entrenamiento con recompensas verificables (GRPO con un juez Playwright) sobre un modelo de 2B, aunque la trazabilidad de los pesos intermedios esta incompleta.

No es un modelo autonomo: requiere cargar openbmb/MiniCPM5-2B y aplicar el adaptador con PEFT. El repositorio pesa unos 0,2 GB y contiene `adapter_model.safetensors` (201.012.176 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT 0.22.0) sobre transformer decoder-only MiniCPM5-2B |
| Parametros totales | No disponible (adaptador de ~201 MB; parametros del modelo base no disponibles en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card del adaptador; el autor infiere con `max_model_len=131072` en vLLM |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el autor uso `kv_cache_dtype="fp8"` en inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

Configuracion del adaptador:

| Campo | Valor |
|---|---|
| Modelo base | openbmb/MiniCPM5-2B |
| Tipo PEFT | LoRA |
| Rango (r) | 32 |
| Alpha | 64 |
| Dropout | 0.05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) del modelo base openbmb/MiniCPM5-2B. El entrenamiento se divide en dos etapas. La etapa 1 fue un SFT con LoRA fusionado con Liger (r=64, 2 epocas, 1.119 ejemplos, 10.022,8 s de duracion, con perdida descendiendo de 0,819 a 0,4984). La etapa 2 consistio en 4 rondas de GRPO con rollouts evaluados por Playwright, 320 rollouts en total y LoRA de r=32 y alpha=64.

Un detalle critico de procedencia: en el pipeline V1 los adaptadores se fusionaron entre etapas en Colab (base -> SFT fusionado -> rl_r1 fusionado -> rl_r2 fusionado -> rl_r3 LoRA), por lo que el archivo distribuido es el delta GRPO de la ronda 3 guardado contra `rl_r2_merged`, no contra el modelo base. El autor normalizo `base_model_name_or_path` a openbmb/MiniCPM5-2B para evitar fallos de carga, pero los pesos intermedios fusionados (`sft_merged`, `rl_r1_merged`, `rl_r2_merged`) no se conservaron al terminarse la sesion de Colab. En la practica esto implica que cargar el adaptador directamente sobre el modelo base no reproduce exactamente el entrenamiento y puede degradar el comportamiento. Los diagnósticos de la ronda 3 registran una media de rollout de 5,658, con errores libres en el 20% y 14 actualizaciones con KL de 0,00027. No hay informacion sobre la composicion del dataset de SFT, el numero de tokens de entrenamiento ni tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto con modo razonamiento mediante etiquetas think activadas.
- Generacion de aplicaciones frontend de un solo archivo: HTML5, CSS y JavaScript dentro de un bloque de codigo delimitado con "```html".
- Refuerzo especifico para interfaz interactiva: los rollouts puntuan interactividad y penalizan bug de overlay, segun los diagnosticos de GRPO.
- Generacion larga: la evaluacion del autor usa `max_new_tokens=65536` en vLLM y 8.192 en el ejemplo de Transformers.
- Conversacional: la model card usa `apply_chat_template` con roles system y user.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling, agentes y capacidades multimodales: no documentadas.
- Salvaguardas: no solicitadas en el prompt ni documentadas en la model card.

## Casos de uso

- Prototipado rapido de interfaces: el modelo genera en un unico fichero HTML/CSS/JS una interfaz completa a partir de una descripcion textual, lo que permite pasar el bloque de codigo directamente a un navegador o a un servidor estatico para revisiones visuales rapidas.
- Generacion de dashboards y paneles de analitica: en la evaluacion del autor se usan prompts como un panel interactivo de analitica con efecto liquid-glass; el modelo produce alrededor de 39 KB de media por respuesta, con mas de 8.000 tokens de generacion disponibles.
- Maquetas para revision de producto: los 10 prompts de evaluacion sirven para comparar variantes visuales generadas por un modelo de 2B, lo que resulta util para iterar conceptos sin depender de un modelo grande.
- Integracion en un pipeline interno de evaluacion de frontend: el adaptador se puede cargar con `PeftModel.from_pretrained` sobre MiniCPM5-2B y exponerse en vLLM para generar y puntuar automaticamente candidatos con Playwright.
- Ejemplo de investigacion en RL con recompensas verificables: la combinacion de SFT y GRPO con un juez Playwright sobre un modelo de 2B sirve como referencia para otros proyectos de post-entrenamiento.
- Generacion por lotes de componentes de UI: en vLLM, con B=64 se observan 2.108,1 tok/s en L4, lo que permite generar multiples variantes de HTML en paralelo para pruebas A/B.
- Prototipos de componentes interactivos para formacion o demos: el prompt de sistema incluido en la model card esta orientado a un uso "elite frontend design engineer", con generacion de apps autosuficientes sin build step.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor incluye evaluaciones propias de generacion frontend con Playwright sobre 10 prompts reservados:

| Etapa | Puntuacion media | HTML completo | Zero-JS-Error | Eval Tok/s |
|---|---|---|---|---|
| baseline (openbmb/MiniCPM5-2B) | 6,43 | 10/10 | 0/10 | 225,5 |
| sft (etapa 1) | 3,12 | 3/10 | 2/10 | 265,5 |
| rl_r1 | 4,30 | 4/10 | 2/10 | 253,2 |
| rl_r2 | 3,50 | 1/10 | 1/10 | 127,8 |
| rl_r3 (este checkpoint) | 4,96 | 7/10 | 1/10 | 121,8 |
| rl_r4 | 4,61 | 6/10 | 0/10 | 259,5 |

Diagnosticos de las rondas de GRPO:

| Ronda | Media rollouts | Sin errores | Interactividad | Bug de overlay | Actualizaciones | KL |
|---|---|---|---|---|---|---|
| 1 | 5,462 | 0,150 | 0,312 | 0,325 | 15 | 0,00048 |
| 2 | 5,442 | 0,200 | 0,287 | 0,388 | 15 | 0,00028 |
| 3 | 5,658 | 0,200 | 0,300 | 0,300 | 14 | 0,00027 |
| 4 | 5,553 | 0,125 | 0,312 | 0,412 | 16 | 0,00025 |

Rendimiento de inferencia medido por el autor con vLLM 0.32.0, FP8 KV-cache, `max_model_len=131072` en NVIDIA L4: tiempo de carga de 71,3 s; B=1: 42,0 tok/s (512 tokens en 12,18 s); B=16: 622,7 tok/s (8.192 tokens en 13,15 s); B=64: 2.108,1 tok/s (32.601 tokens en 15,46 s).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El autor entreno e infirio sobre una NVIDIA L4 de 23.034 MB con el modelo base a FP16/BF16, FP8 KV-cache y contexto de 128K.
- GPU recomendadas: NVIDIA L4 (22,49 GB) es la referencia medida por el autor; no constan datos para A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el modelo base de 2B y un adaptador de 201 MB son compatibles en principio con GPU de consumo de 8-16 GB, pero no hay mediciones publicadas.
- Despliegue: PEFT/Transformers (`PeftModel.from_pretrained`) y vLLM 0.32.0 con `max_model_len=131072` y `kv_cache_dtype="fp8"`, segun el autor. No consta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de vLLM en la seccion de benchmarks; B=1 con 42,0 tok/s indica que la generacion interactiva de una sola interaccion es lenta para interfaces grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frontend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Frontend-RL-LoRA (rl_r3) | Adaptador LoRA r=32 sobre 2B | Inferido 128K en vLLM; no declarado | 4,96 en evaluacion propia de 10 prompts; 7/10 HTML completo; 1/10 sin errores JS | No disponible | Hugging Face, 0 descargas, 0 likes |
| openbmb/MiniCPM5-2B (baseline) | 2B (no confirmado en la ficha) | No disponible | 6,43 en la misma evaluacion; 10/10 HTML completo; 0/10 sin errores JS | No disponible | Hugging Face |
| rl_r4 (otra ronda del mismo pipeline) | Mismo adaptador sobre rl_r3 | No disponible | 4,61; 6/10 HTML completo; 0/10 sin errores JS | No disponible | No distribuido en el repo |

No se dispone de datos de terceros para comparar con modelos como Qwen2.5-Coder-1.5B o similares especializados en frontend en la informacion proporcionada.

## Limitaciones y advertencias

- La puntuacion media del adaptador (4,96) es inferior a la del modelo base (6,43) en la evaluacion del propio autor; la mejora es en longitud y riqueza visual del output, no en puntuacion agregada. Todos los checkpoints SFT/GRPO estan por debajo del baseline.
- El porcentaje de salidas sin errores de JavaScript es muy bajo: 1/10 en este checkpoint frente a 0/10 del baseline. El modelo raramente produce codigo JS funcional sin errores.
- HTML completo: 7/10 frente a 10/10 del baseline; el modelo truncó o se corto en 3 de los 10 prompts (solo 8 completados).
- Proveniencia de pesos: el adaptador se guardo contra `rl_r2_merged`, que no se ha publicado. Cargarlo sobre el modelo base no reproduce exactamente el entrenamiento y puede dar resultados distintos a los reportados.
- Idioma: no se documentan idiomas soportados; toda la formacion y evaluacion aparece en ingles.
- Licencia no disponible: imposibilidad de verificar si se permite uso comercial. Es un riesgo relevante para produccion.
- Sesgos: no documentados; el modelo es un SFT + GRPO sobre un dataset de interfaz de 1.119 ejemplos y un juez Playwright, lo que sesga el output hacia ese estilo concreto.
- Riesgo de alucinacion en codigo: sin evaluacion de correccion funcional, los errores de JS y los fallos de interactividad sugieren riesgo alto.
- Reproduccion y calidad de código: el autor no publica codigo de evaluacion, prompts ni el scorer de Playwright.
- El contexto de 131.072 tokens no esta declarado en la model card del adaptador, solo en la configuracion de vLLM utilizada.
- Repositorio con 0 descargas y 0 likes: no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Akahsizrr/MiniCPM5-2B-Frontend-RL-LoRA
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- No se han publicado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales.
