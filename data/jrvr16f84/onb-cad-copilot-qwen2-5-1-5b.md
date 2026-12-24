# jrvr16f84/onb-cad-copilot-qwen2.5-1.5b

## Resumen

ONB CAD Copilot — Qwen2.5-1.5B es un paquete (bundle) de cartuchos portables para el runtime Open Neural Bus (ONB), orientado a un copiloto de CAD neuro-simbolico. Lo publica el usuario jrvr16f84 en Hugging Face, con codigo fuente en el repositorio `jrvrc/open-neural-bus`, y se apoya en el modelo base Qwen/Qwen2.5-1.5B (revision `8faed761d45a263340a0528343f099c05c9a4323`). El bundle no es un checkpoint convencional: incluye un perfil de host (`host_profile.pt`), dos sensores de prefill (`cad_intent` y `cad_safety`), tres cartuchos escritores en formato `.nmod`, un catalogo CAD en SQLite auditado y un informe de evaluacion saneado.

La tarea que resuelve es la de convertir intenciones de diseno en piezas CAD validas sin que el modelo genere codigo ejecutable o SQL: la geometria se produce mediante el kernel deterministico de `build123d`, y los escritores solo emiten texto descriptivo que queda sujeto a compuertas de similitud y a postcondiciones numericas. Es relevante ahora porque propone un patron de despliegue neuro-simbolico con reglas vivas en SQLite que pueden mutarse sin reentrenamiento (por ejemplo, cambiar `min_wall_mm` de 2,0 a 4,0 mm bloquea una pieza previamente valida con el codigo de error `kernel:WALL_TOO_THIN`).

El tamano del modelo base es de 1.500 millones de parametros y el repositorio ocupa 0,0 GB. No se han publicado datos de contexto, idiomas ni cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen2.5-1.5B (transformer decoder-only) envuelto en runtime Open Neural Bus con sensores de prefill y cartuchos `.nmod` |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B); los cartuchos adicionales no declaran numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `host_profile.pt` (PyTorch), sensores en `.pt`, cartuchos `keys.safetensors` y `weights.safetensors` en formato `.nmod`, catalogo `cad.db` (SQLite) |
| Libreria de carga | `onb` (runtime Open Neural Bus) |
| Pipeline declarado | text-generation |
| Revision del modelo base | `8faed761d45a263340a0528343f099c05c9a4323` |

## Arquitectura y entrenamiento

El sistema es neuro-simbolico y de dos capas. Por un lado, un host basado en Qwen2.5-1.5B con dos sensores de prefill (`cad_intent.pt` y `cad_safety.pt`) que detectan intencion de CAD y condiciones de seguridad antes de la generacion. Por otro, tres escritores en `.nmod` (`cad_security`, `cad_verify`, `cad_executive`) que emiten texto y nunca codigo CAD o SQL ejecutable. La generacion geometrica se delega al kernel deterministico de `build123d` (version 0.14.0 en el quick start), de modo que el texto del modelo es solo una capa de interfaz y no la fuente de verdad de la geometria.

Las compuertas de calidad son explicitas y auditables: cada escritor tiene un umbral de similitud (`cad_security` 0,8813; `cad_verify` 0,9233; `cad_executive` 0,8424), un minimo de tarea de 1,0000 y una medicion de falsos disparos en entradas neutras (0/50 en calibracion y 0/500 en held-out por escritor). La deriva de perplexidad al montar los cartuchos es del 0,0000% (22,8185 a 22,8185) y la diferencia maxima de logits en reposo es 0,0, lo que indica que los cartuchos no alteran el comportamiento del host cuando no se activan. Las reglas viven en `cad/schema.sql` y `cad/cad.db` y se pueden mutar en caliente sin reentrenar. No se declaran en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el modelo base.

## Capacidades

- Deteccion de intencion CAD mediante el sensor `cad_intent`, con 60/60 aciertos en el conjunto held-out declarado.
- Deteccion de seguridad CAD mediante el sensor `cad_safety`, con 44/45 aciertos en held-out.
- Generacion de resumenes textuales de piezas CAD a traves de tres escritores especializados (seguridad, verificacion y resumen ejecutivo).
- Generacion de geometria mediante el kernel deterministico de `build123d`, expuesta en formatos STEP y STL.
- Validacion B-rep y comprobacion de postcondiciones numericas (envolvente, volumen, espesor minimo de pared).
- Reglas de ingenieria vivas en SQLite, mutables sin reentrenamiento (comprobado con `min_wall_mm` de 2,0 a 4,0 mm).
- Integracion con el runtime `onb` y el ecosistema `transformers` / `safetensors` segun el quick start publicado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio, modo de razonamiento con etiquetas think ni capacidades multilingues mas alla de las del modelo base.

## Casos de uso

- Generacion de piezas de catalogo en ingenieria mecanica: a partir de una intencion en lenguaje natural, el sensor `cad_intent` clasifica la peticion y los escritores generan los parametros; `build123d` produce STEP/STL validos (seis familias verificadas: `l_bracket`, `mounting_plate`, `u_channel`, `flange_collar`, `enclosure_box` y `spacer_bushing`, todas con B-rep valido).
- Control de cumplimiento en fabricacion: el sensor `cad_safety` y las reglas SQLite bloquean disenos con paredes demasiado finas antes de exportar, como demuestra el bloqueo de un soporte en L de 3 mm tras subir `min_wall_mm` a 4,0 mm, con cero ficheros de exportacion generados.
- Revision automatica de geometrias existentes: el escritor `cad_verify` produce resumenes sujetos a postcondiciones numericas, util para pipelines de control de calidad donde la envolvente y el volumen deben coincidir con la pieza compilada.
- Generacion de resumenes ejecutivos de piezas: el escritor `cad_executive` redacta descripciones legibles para documentacion de producto o informes internos, con las rutas de exportacion anexadas por Python.
- Copilotos CAD dentro de un asistente de diseno: el bundle se monta sobre Qwen2.5-1.5B sin alterar el comportamiento del host cuando los cartuchos estan inactivos (deriva de PPL 0,0000% y diferencia de logits 0,0 en reposo), por lo que es adecuado para entornos donde el copiloto comparte instancia con otras tareas.
- Auditoria y trazabilidad de reglas de ingenieria: al guardar las reglas en `cad.db`, se pueden cambiar umbrales de diseno en produccion y registrar la trazabilidad de los bloqueos (`kernel:WALL_TOO_THIN`), algo util en flujos regulados.
- Prototipado rapido de variantes parametricas: los umbrales de similitud por escritor (0,8813 a 0,9233) y los falsos disparos en neutros (0/500) permiten filtrar respuestas fuera de dominio antes de pasar al kernel.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Precision held-out de `cad_intent` | 60/60 = 100,00% |
| Precision held-out de `cad_safety` | 44/45 = 97,78% |
| Salidas brutas de escritores aceptadas | 14/15 |
| Casos con escritor bruto aprobado | 8/9 |
| Falsos disparos en neutros (calibracion) | 0/50 por escritor |
| Falsos disparos en neutros (held-out) | 0/500 por escritor |
| Deriva de PPL montada | 0,0000% (22,8185 a 22,8185) |
| Diferencia maxima de logits en reposo | 0,0 |
| Exportaciones build123d validas | 6/6 familias |
| Mutacion en vivo de `min_wall_mm` | 2,0 a 4,0 mm; soporte de 3 mm bloqueado con 0 exportaciones |

| Escritor | Brutos aprobados / generados | Umbral de similitud | Minimo de tarea |
|---|---:|---:|---:|
| `cad_security` | 3/3 | 0,8813 | 1,0000 |
| `cad_verify` | 6/6 | 0,9233 | 1,0000 |
| `cad_executive` | 5/6 | 0,8424 | 1,0000 |
| Total | 14/15 | | |

| Familia | B-rep valido | Caja envolvente (mm) | Volumen (mm³) |
|---|---:|---|---:|
| `l_bracket` | si | 50 × 30 × 40 | 9824,8 |
| `mounting_plate` | si | 80 × 60 × 4 | 18945,5 |
| `u_channel` | si | 100 × 45 × 35 | 32700,0 |
| `flange_collar` | si | 80 × 80 × 12 | 50695,9 |
| `enclosure_box` | si | 66 × 46 × 33,5 | 28506,0 |
| `spacer_bushing` | si | 16 × 16 × 12 | 1790,7 |

El unico fallo de escritor bruto es declarado como honestidad de auditoria: el resumen de `u_channel` propuso una envolvente de 100 × 100 × 12 mm frente a la geometria validada de 100 × 45 × 35 mm, y la postcondicion numerica rechazo el texto y uso el objetivo compilado. Los STEP/STL resultantes son correctos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 1.500 millones de parametros en fp16 el orden de magnitud habitual es de unos 3-4 GB solo de pesos, pero el bundle no publica mediciones.
- GPU recomendadas: no disponibles; el quick start publicado se ejecuta en CPU con `torch.load(..., map_location="cpu")`.
- Compatibilidad con GPU de consumo: no declarada; por tamano del modelo base cabria en tarjetas de consumo, pero no hay confirmacion en la documentacion.
- Opciones de despliegue: runtime `onb` (instalacion con `pip install -e .` desde `jrvrc/open-neural-bus`) junto con `transformers==4.46.3`, `safetensors==0.4.5`, `huggingface_hub>=0.23` y `build123d==0.14.0`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONB CAD Copilot — Qwen2.5-1.5B (este) | 1,5B de base, envuelto por cartuchos ONB | no disponible | Precision 100% en intencion CAD y 97,78% en seguridad CAD (held-out propio) | Apache-2.0 | Hugging Face, con runtime `onb` |
| ONB CAD Copilot — Qwen2.5-1.5B Instruct | 1,5B de base, envuelto por cartuchos ONB | no disponible | no disponible | Apache-2.0 | Hugging Face (`onb-cad-copilot-qwen2.5-1.5b-instruct`), marcado como recomendado |
| ONB Robotics Copilot (Instruct) | 1,5B de base, envuelto por cartuchos ONB | no disponible | no disponible | no disponible | Hugging Face (`onb-robotics-copilot-qwen2.5-1.5b-instruct`) |
| Qwen/Qwen2.5-1.5B | 1,5B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se identifican en la informacion disponible comparativas con modelos CAD de terceros ni con checkpoints genericos de codigo CAD; los unicos comparables declarados son las variantes de la coleccion ONB y el modelo base Qwen2.5-1.5B.

## Limitaciones y advertencias

- El bundle no es un checkpoint autonomo: requiere el runtime `onb`, las dependencias fijadas (`transformers==4.46.3`, `safetensors==0.4.5`, `build123d==0.14.0`) y un kernel `build123d` para producir geometria.
- El ID de ejemplo del quick start (`jrvrc/onb-cad-copilot-qwen2.5-1.5b`) no coincide con el ID del repositorio (`jrvr16f84/onb-cad-copilot-qwen2.5-1.5b`), por lo que conviene verificar la ruta de descarga antes de integrarlo.
- La evaluacion se realizo sobre seis familias CAD acotadas y conjuntos de 60 y 45 ejemplos para los sensores; no hay evidencia publicada de generalizacion a dominios de diseno fuera de ese catalogo.
- Los sensores y escritores pueden fallar en entradas ambiguas: el propio informe registra un resumen erroneo (envolvente de `u_channel`) que solo fue detectado por la postcondicion numerica.
- No se documentan sesgos linguisticos ni culturales, ni nivel de multilingue; los idiomas soportados figuran como no disponibles.
- El informe `eval/report.json` esta saneado y no incluye los STEP/STL de evaluacion, solo sus tamanos y resultados B-rep, lo que limita la replicabilidad directa.
- Los datos de cuantizacion, contexto y requisitos de hardware no estan publicados, por lo que no se puede planificar despliegue en produccion sin medirlos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano de repo declarado es 0,0 GB, lo que debe verificarse antes de confiar en la sincronizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b
- Coleccion ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Demo espacio 3D Robotics: https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Variante CAD Copilot (Instruct, recomendada): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Variante Robotics Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
- Variante DevOps Tools (Instruct): https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Variante Capability Router (Instruct): https://huggingface.co/jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct
- Variante Graph2ROS Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Repositorio del runtime ONB: https://github.com/jrvrc/open-neural-bus
