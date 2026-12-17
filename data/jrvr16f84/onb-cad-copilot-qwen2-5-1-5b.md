# jrvr16f84/onb-cad-copilot-qwen2.5-1.5b

## Resumen

onb-cad-copilot-qwen2.5-1.5b es un paquete de artefactos (bundle) publicado por el usuario jrvr16f84 sobre el modelo base Qwen/Qwen2.5-1.5B, orientado a un copiloto de CAD neuro-simbolico dentro del marco Open Neural Bus (ONB). No es un fine-tune clasico con pesos completos: el repositorio contiene un perfil de host (`host_profile.pt`), dos sensores de prefill (`cad_intent`, `cad_safety`), tres cartuchos escritores en formato `.nmod` (`cad_security`, `cad_verify`, `cad_executive`), un catalogo CAD en SQLite auditado y un informe de evaluacion saneado.

El problema que aborda es la generacion auditable de resumenes y comprobaciones de CAD: la geometria la produce `build123d` mediante un kernel determinista, y los escritores del modelo solo generan texto, nunca CAD ejecutable ni SQL. Esto permite separar la parte neuronal (interpretacion de intencion y redaccion) de la parte simbolica (validacion geometrica y reglas), lo que facilita la trazabilidad en un dominio donde un error de cotas tiene consecuencias fisicas.

Su relevancia es acotada pero clara: es un ejemplo reproducible de arquitectura neuro-simbolica sobre un modelo pequeno (1.5B), con evaluacion incluida y reglas mutables en caliente (por ejemplo, cambiar `min_wall_mm` de 2.0 a 4.0 mm en SQLite sin reentrenar). No obstante, el repositorio tiene 0 descargas y 0 likes, el tamano declarado es 0.0 GB y la libreria es `onb`, no `transformers`, por lo que debe tratarse como artefacto de investigacion mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B); el bundle anade sensores y cartuchos neuro-simbolicos ONB |
| Parametros totales | 1.5B en el modelo base (no se detalla el numero de parametros de sensores y escritores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `host_profile.pt` (PyTorch), sensores `.pt`, escritores `.nmod` con `weights.safetensors` y `keys.safetensors`, catalogo `cad.db` (SQLite) |
| Modelo base | Qwen/Qwen2.5-1.5B (revision `8faed761d45a263340a0528343f099c05c9a4323`) |
| Libreria | `onb` |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El sistema combina un modelo de lenguaje Qwen2.5-1.5B como host con una capa neuro-simbolica propia de ONB. El bundle incluye un perfil de host (`host_profile.pt`) que define parametros como `model_name` y `k_bus`, dos sensores de prefill (`cad_intent.pt` y `cad_safety.pt`) construidos con `SpanSensorBuild`, y tres cartuchos escritores `.nmod` con manifiesto, claves y pesos en safetensors. La generacion de geometria no la hace el modelo: la ejecuta `build123d` como kernel determinista, y los escritores producen unicamente texto descriptivo o de verificacion.

Los datos de entrenamiento no se detallan en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el mecanismo de control: cada escritor tiene una puerta con umbral de similitud (`cad_security` 0.8813, `cad_verify` 0.9233, `cad_executive` 0.8424) y un minimo de tarea de 1.0000, con 0 falsos disparos en 500 casos held-out por escritor. Tambien se reporta una deriva de perplejidad montada de 0.0000 % (22.8185 a 22.8185) y una diferencia maxima de logits en reposo de 0.0, lo que sugiere que el montaje de los cartuchos no altera la distribucion base cuando estan inactivos.

La innovacion tecnica destacable es la separacion estricta entre texto y accion: el modelo nunca emite CAD ni SQL ejecutable, y las postcondiciones numericas pueden rechazar el texto generado y sustituirlo por el objetivo compilado. El caso documentado del `u_channel` es ilustrativo: el resumen bruto del escritor `cad_executive` adivino una envolvente de 100 x 100 x 12 mm frente a la geometria validada de 100 x 45 x 35 mm, y la postcondicion rechazo ese texto.

## Capacidades

- Generacion de texto orientada a resumenes de piezas CAD y comprobaciones de verificacion.
- Clasificacion de intencion CAD mediante el sensor `cad_intent` (60/60 en held-out, 100.00 %).
- Clasificacion de seguridad mediante el sensor `cad_safety` (44/45 en held-out, 97.78 %).
- Redaccion de resumenes de seguridad, verificacion y ejecutivos con los tres escritores `.nmod`.
- Control de reglas en caliente: el catalogo SQLite permite mutar umbrales como `min_wall_mm` sin reentrenar.
- Generacion de geometria determinista delegada a `build123d` (6/6 familias con exportacion valida).
- Exportacion a STEP y STL a traves del kernel, con validacion B-rep.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia CAD local y auditable: el modelo interpreta la intencion del usuario con `cad_intent` y redacta un resumen de la pieza, mientras `build123d` genera la geometria. Es adecuado porque separa la parte neuronal de la validacion geometrica determinista.
- Generacion de resumenes de verificacion en pipelines de diseno: el escritor `cad_verify` produce texto de comprobacion (6/6 en la auditoria bruta) que puede anadirse a un informe de ingenieria junto a las rutas de exportacion STEP/STL.
- Revision de seguridad de piezas: el sensor `cad_safety` y el escritor `cad_security` (3/3 en auditoria bruta) permiten marcar casos como `SECRET_OR_EXFIL` o `UNSAFE_LOAD_OR_WALL` antes de fabricar.
- Aplicacion de reglas de fabricacion sin reentrenar: al mutar `min_wall_mm` de 2.0 a 4.0 mm en SQLite, un soporte en L de 3 mm fue bloqueado con `kernel:WALL_TOO_THIN` y cero ficheros exportados. Util para adaptar el copiloto a normas internas de planta.
- Prototipado de arquitecturas neuro-simbolicas: el bundle sirve como referencia reproducible para investigadores que quieran montar sensores y escritores ONB sobre un modelo de 1.5B.
- Evaluacion de calibracion de escritores: los umbrales de similitud y los registros de falsos disparos (0/50 en calibracion y 0/500 en held-out por escritor) permiten estudiar el compromiso entre cobertura y precision.
- Docencia y formacion en CAD programatico: el flujo texto a `build123d` a STEP/STL con validacion B-rep es un ejemplo didactico de generacion asistida con comprobaciones simbolicas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Precision held-out de `cad_intent` | 60/60 = 100.00 % |
| Precision held-out de `cad_safety` | 44/45 = 97.78 % |
| Salidas brutas de escritores aceptadas | 14/15 |
| Aprobacion bruta a nivel de caso | 8/9 |
| Falsos disparos neutros (calibracion) | 0/50 por escritor |
| Falsos disparos neutros (held-out) | 0/500 por escritor |
| Deriva de MountedPPL | 0.0000 % (22.8185 a 22.8185) |
| Diferencia maxima de logits en reposo | 0.0 |
| Exportaciones `build123d` validas | 6/6 familias |
| Mutacion en vivo de `min_wall_mm` | 2.0 a 4.0 mm; soporte de 3 mm bloqueado con 0 exportaciones |

Auditoria bruta por escritor:

| Escritor | Aprobadas / generadas |
|---|---:|
| `cad_security` | 3/3 |
| `cad_verify` | 6/6 |
| `cad_executive` | 5/6 |
| Total | 14/15 |

Puertas de los escritores:

| Escritor | Umbral de similitud | Minimo de tarea | Falsos disparos held-out |
|---|---:|---:|---:|
| `cad_security` | 0.8813 | 1.0000 | 0/500 |
| `cad_verify` | 0.9233 | 1.0000 | 0/500 |
| `cad_executive` | 0.8424 | 1.0000 | 0/500 |

Validacion CAD extremo a extremo:

| Familia | B-rep valido | Caja envolvente (mm) | Volumen (mm³) |
|---|---:|---|---:|
| `l_bracket` | si | 50 x 30 x 40 | 9824.8 |
| `mounting_plate` | si | 80 x 60 x 4 | 18945.5 |
| `u_channel` | si | 100 x 45 x 35 | 32700.0 |
| `flange_collar` | si | 80 x 80 x 12 | 50695.9 |
| `enclosure_box` | si | 66 x 46 x 33.5 | 28506.0 |
| `spacer_bushing` | si | 16 x 16 x 12 | 1790.7 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para el modelo base Qwen2.5-1.5B, una estimacion habitual en FP16 ronda los 3-4 GB, y en cuantizacion de 4 bits alrededor de 1-2 GB, pero el bundle anade sensores y escritores cuyo coste no se detalla.
- GPU recomendadas: no se especifican. La model card indica que el evaluador completo se ejecuta en GPU CUDA y usa `build123d` para la geometria determinista.
- GPU de consumo: no confirmado en la informacion proporcionada. Por el tamano del modelo base (1.5B), es razonable esperar que quepa en GPUs de consumo con 8-16 GB, pero no hay dato oficial.
- Opciones de despliegue: el runtime propio ONB (`pip install -e .` desde el repositorio `open-neural-bus`), con dependencias fijadas `transformers==4.46.3`, `safetensors==0.4.5`, `huggingface_hub>=0.23` y `build123d==0.14.0`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onb-cad-copilot-qwen2.5-1.5b | 1.5B (base) | No disponible | Neuro-simbolico CAD sobre Qwen2.5-1.5B | Apache-2.0 | Bundle ONB en Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B | 1.5B | No disponible en esta ficha | LLM generalista | Apache-2.0 | Ampliamente disponible |
| Qwen/Qwen2.5-Coder-1.5B | 1.5B | No disponible en esta ficha | Generacion de codigo | Apache-2.0 | Ampliamente disponible |

La comparativa con alternativas especificas de copiloto CAD neuro-simbolico no esta disponible en la informacion proporcionada. Qwen2.5-1.5B y Qwen2.5-Coder-1.5B son los referentes naturales por tamano y familia, pero no se han publicado metricas comparativas conjuntas en este bundle.

## Limitaciones y advertencias

- Es un artefacto de investigacion para asistencia CAD local y auditable; no es un sistema certificado de estructura, fabricacion o seguridad.
- Hay que inspeccionar siempre las comprobaciones del kernel determinista y la geometria exportada antes de fabricar.
- El sensor `cad_safety` tuvo una confusion en held-out: `SECRET_OR_EXFIL` predicho como `UNSAFE_LOAD_OR_WALL`.
- El escritor `cad_executive` fallo en 1 de 6 casos brutos al adivinar una envolvente incorrecta (100 x 100 x 12 mm frente a 100 x 45 x 35 mm); la postcondicion numerica lo rechazo, pero muestra que el texto generado puede ser erroneo.
- Los escritores producen texto, nunca CAD ejecutable ni SQL; cualquier uso que trate su salida como instrucciones ejecutables es incorrecto.
- El repositorio tiene 0 descargas, 0 likes y un tamano declarado de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el bundle es parcial.
- La libreria es `onb`, no `transformers`, por lo que no se puede cargar con `AutoModelForCausalLM` sin el runtime ONB.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingues.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero el aviso de la model card restringe el uso a asistencia CAD auditable y no certificada.
- No hay datos de sesgos conocidos, riesgo de alucinacion general ni latencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Repositorio Open Neural Bus: https://github.com/jrvrc/open-neural-bus
- Ejemplos de copiloto CAD: https://github.com/jrvrc/open-neural-bus/tree/main/examples/cad_copilot
- Referencia del bundle en la model card: `jrvrc/onb-cad-copilot-qwen2.5-1.5b` (el identificador de Hugging Face del autor es `jrvr16f84`, por lo que puede existir una discrepancia entre ambos nombres)
