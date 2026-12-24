# abakei/amortized-psma-reg

## Resumen

`amortized-psma-reg` es un conjunto de pesos entrenados para registro deformable de imagenes medicas, publicado por el usuario `abakei` (autoria del articulo: Jingru Fu, Yining Jiao y Malte Hoffmann) como parte de su participacion en el reto PSMAReg de Learn2Reg 2026. El modelo resuelve un problema concreto de oncologia: alinear una exploracion PET/CT PSMA de seguimiento con la exploracion basal del mismo paciente, de modo que los biomarcadores de carga tumoral (volumen tumoral metabolico, MTV, y glucolisis tumoral total, TLG) sigan siendo comparables entre ambas exploraciones.

Tecnicamente es una red de dos flujos con arquitectura en cascada de grueso a fino (denominada DPWC en la model card) con 80,2 millones de parametros, que predice un campo de desplazamiento difeomorfico residual a partir de las imagenes de TC. El pipeline completo parte de una alineacion rigida con ANTs y ejecuta una unica pasada hacia delante de la red, con un tiempo de registro de aproximadamente 20 segundos. La innovacion central es una perdida de "Jacobiano de lesion" que impide que la deformacion altere el volumen de las lesiones PET durante el entrenamiento.

Su relevancia practica reside en que sustituye flujos de registro iterativos costosos por una inferencia amortizada rapida, con requisitos modestos (unos 7 GB de VRAM) y licencia MIT, lo que facilita su integracion en herramientas de investigacion clinica y en pipelines de analisis longitudinal. El repositorio ocupa 1,0 GB e incluye tres checkpoints con recetas de entrenamiento distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de dos flujos con esquema en cascada de grueso a fino (DPWC, "dual-stream, coarse-to-fine") para prediccion de campo de desplazamiento difeomorfico residual |
| Parametros totales | 80,2 M |
| Parametros activos | No aplica (no es un modelo MoE); no disponible |
| Longitud de contexto | No aplica; tamano de entrada fijo de 192 x 192 x 288 voxeles en la rejilla PSMAReg |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en precision de entrenamiento en formato PyTorch) |
| Idiomas soportados | No aplica; modelo de imagen medica, sin capacidades linguisticas |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); tres ficheros: `psmareg_challenge.pt`, `psmareg_ablation_heldout.pt`, `psmareg_allpairs.pt`, con sumas de verificacion en `SHA256SUMS` |

## Arquitectura y entrenamiento

La red es un modelo de registro deformable amortizado de dos flujos (mueble y fijo) con arquitectura en cascada de grueso a fino, que recibe pares de TC en la rejilla PSMAReg (192 x 192 x 288 voxeles) y produce un campo de desplazamiento en voxeles con forma (3, 192, 192, 288) sobre la rejilla de la imagen basal. El prototipo de deformacion es difeomorfico, y la salida de la red es un desplazamiento residual que se compone con la alineacion rigida previa obtenida por ANTs. El tamano de entrada esta fijado por los pesos de la red.

El entrenamiento utiliza los pares de entrenamiento del reto Learn2Reg 2026 PSMAReg: PET/CT PSMA longitudinales con etiquetas de organos y mascaras de lesion PET (202 pares en el conjunto de entrenamiento). La funcion de perdida combina terminos de correlacion cruzada normalizada (NCC), Dice y ciclo, a los que se anaden terminos de suavidad y una perdida de Jacobiano de lesion que penaliza cambios de volumen en las lesiones PET, con pesos λc = 0,01 y λℓ = 1 en los tres checkpoints. El checkpoint `psmareg_challenge.pt` se entreno con arranque en caliente anadiendo un termino de perdida cada vez y con aumento de datos durante todo el proceso; `psmareg_ablation_heldout.pt` uso todas las perdidas desde el inicio, sin aumento de datos, 300 epocas y excluyendo 29 sujetos retenidos (semilla 42); `psmareg_allpairs.pt` uso todas las perdidas con aumento de datos, entrenamiento inicial sobre el 80 % de los sujetos y ajuste fino posterior con todos ellos.

## Capacidades

- Registro deformable de imagenes medicas: estima un campo de desplazamiento denso y difeomorfico entre dos TC, guiado por la alineacion rigida previa de ANTs.
- Preservacion de volumen de lesiones: la perdida de Jacobiano de lesion evita cambios de volumen en las lesiones PET, manteniendo comparables MTV, TLG y el numero de regiones metabolicas (NDV) entre exploraciones.
- Registro longitudinal rapido: una sola pasada hacia delante (inferencia amortizada) con un tiempo de registro de aproximadamente 20 segundos por par.
- Transformacion de imagenes con el campo estimado: la herramienta de linea de comandos genera la TC de seguimiento desplazada (`--moved-ct`).
- Salida utilizable en voxeles sobre la rejilla de la imagen basal, con forma (3, 192, 192, 288).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Seguimiento de pacientes con cancer de prostata PSMA-positivo: el modelo registra la PET/CT de seguimiento con la basal en aproximadamente 20 segundos, lo que permite comparar exploraciones de forma sistematica en estudios longitudinales sin recurrir a registro iterativo manual.
- Cuantificacion reproducible de biomarcadores: al preservar el volumen de las lesiones PET, MTV (volumen tumoral metabolico), TLG (glucolisis tumoral total) y NDV quedan comparables entre exploraciones; en el conjunto de prueba propio el error mediano porcentual de MTV es de 2,4-4,9 % segun el checkpoint, dato util para protocolos de monitorizacion de respuesta al tratamiento.
- Normalizacion de datos para pipelines de investigacion: la salida del registro (imagen desplazada o campo de desplazamiento) permite agregar cohortes multi-paciente en una geometria comun antes de entrenar segmentadores o modelos predictivos, con una unica pasada por par.
- Despliegue en contenedor dentro de infraestructura clinica o de investigacion: existe una imagen Docker (`jrfu/psmareg_abakei`) con el checkpoint de competicion, lo que reduce la friccion para reproducir resultados en entornos hospitalarios aislados.
- Reproduccion de la participacion en Learn2Reg 2026 PSMAReg: el fichero `psmareg_challenge.pt` es el modelo enviado al reto, que quedo tercero en precision de registro y septimo de 16 equipos en la clasificacion global.
- Punto de partida para ajuste fino con datos propios: `psmareg_allpairs.pt` se entreno con todos los pares y aumento de datos, y se ofrece explicitamente como base para reentrenar con pares adicionales.
- Generacion de campos de deformacion para analisis morfometrico: el campo de desplazamiento por voxel sobre la rejilla basal puede usarse para calcular metricas locales de deformacion (por ejemplo, mapas de Jacobiano) en estudios de anatomia y respuesta a terapia.

## Benchmarks y rendimiento

Resultados sobre los 29 sujetos del split de retencion propio (un par por sujeto; MTV y TLG son errores medianos porcentuales; el resto, medias). Solo `psmareg_ablation_heldout.pt` se entreno sin estos sujetos; las cifras de los otros dos modelos son en muestra.

| Modelo | Retenido | Dice ↑ | HD95 (mm) ↓ | MTV (%) ↓ | TLG (%) ↓ | NDV (%) ↓ |
|---|---|---|---|---|---|---|
| `psmareg_challenge.pt` | no (en muestra) | 0,837 | 5,87 | 2,4 | 2,9 | 0,00075 |
| `psmareg_ablation_heldout.pt` | si | 0,787 | 7,21 | 4,9 | 6,9 | 0,0019 |
| `psmareg_allpairs.pt` | no (en muestra) | 0,819 | 6,42 | 1,1 | 1,5 | 0,00013 |

En el conjunto de prueba oculto del reto, el equipo quedo tercero en precision de registro y septimo de 16 equipos en la clasificacion global. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 7 GB de memoria GPU para el registro, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 8 GB de VRAM y soporte CUDA deberia ser suficiente. Por presupuesto de memoria, encajan tarjetas consumer de gama media-alta (por ejemplo, RTX 3060 de 12 GB, RTX 4070 o RTX 4090) y aceleradores de datacenter (A100, H100), aunque el autor no publica datos especificos por modelo.
- Cabe en GPU consumer: si, con el umbral de unos 7 GB de VRAM.
- Opciones de despliegue: paquete Python instalable con `pip install -e ".[prepare,hub]"`, CLI `psmareg-register` con carga directa desde el Hub (`hf://abakei/amortized-psma-reg/...`), API de Python `psmareg.load_pretrained(...)`, y contenedor Docker `jrfu/psmareg_abakei`.
- Latencia: aproximadamente 20 segundos por registro en el flujo descrito para hardware GPU no especificado. No se publican cifras de throughput ni de latencia desglosada por etapa (ANTs vs. red).
- Almacenamiento: repositorio de 1,0 GB con los tres checkpoints.

## Comparativa con modelos similares

No se han proporcionado datos que permitan comparar `amortized-psma-reg` con modelos concretos de registro deformable publicados en el mismo contexto; la model card solo ofrece la comparativa entre sus tres propios checkpoints. Por tanto:

| Criterio | `amortized-psma-reg` | Alternativas comparables |
|---|---|---|
| Parametros | 80,2 M | no disponible |
| Contexto / resolucion de entrada | 192 x 192 x 288 voxeles (fija) | no disponible |
| Rendimiento | Dice 0,787 en el split retenido; ranking 3 de registros y 7 de 16 global en Learn2Reg 2026 | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | Pesos `.pt` en Hugging Face, codigo en GitHub, Docker en Docker Hub | no disponible |

## Limitaciones y advertencias

- Sobreajuste al dominio: los modelos se entrenaron exclusivamente con los datos de entrenamiento de PSMAReg (Learn2Reg 2026) y no se han probado en otros escaneres, otros trazadores ni otros campos de vision. El autor lo advierte explicitamente.
- Tamano de entrada fijo: la red exige las imagenes remuestreadas a la rejilla PSMAReg de 192 x 192 x 288 voxeles; no es un modelo agnostico a la resolucion.
- Generalizacion a datos externos: las cifras principales (`psmareg_challenge.pt`, Dice 0,837; `psmareg_allpairs.pt`, Dice 0,819) son en muestra y no deben interpretarse como rendimiento esperable en una cohorte nueva; la unica medicion fuera de muestra disponible es de 0,787 de Dice con 29 sujetos.
- Tamano de la evaluacion: solo 29 sujetos en el split de retencion y una pareja por sujeto, lo que limita la precision estadistica de las cifras de MTV, TLG y NDV.
- Rendimiento variable en biomarcadores: con el checkpoint fuera de muestra, el error mediano porcentual sube a 4,9 % en MTV y 6,9 % en TLG, frente a 2,4 % y 2,9 % del checkpoint de competicion; en produccion conviene usar el checkpoint adecuado y documentar la receta de entrenamiento asociada.
- Dependencia de una alineacion rigida previa: el flujo requiere ANTs para la fase rigida antes de la inferencia de la red, con la latencia y las dependencias de instalacion que ello implica.
- Uso clinico: pese a la licencia MIT y a la orientacion medica, no hay evidencia en la informacion disponible de validacion regulatoria, ensayo prospectivo ni uso aprobado como dispositivo medico; debe tratarse como herramienta de investigacion.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de deformaciones incorrectas en pacientes fuera de la distribucion de entrenamiento, sin estimacion de incertidumbre publicada.
- Licencia MIT: permisiva, sin restricciones conocidas para uso comercial; aun asi, la licencia no cubre las condiciones de uso de los datos de entrenamiento de Learn2Reg, que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abakei/amortized-psma-reg
- Codigo: https://github.com/Fjr9516/amortized-psma-reg
- Release v1.0 (mismos ficheros que el repo HF): https://github.com/Fjr9516/amortized-psma-reg/releases/tag/v1.0
- Imagen Docker: https://hub.docker.com/r/jrfu/psmareg_abakei
- Articulo: https://arxiv.org/abs/2612.34024
- Descripcion del split de datos: `REPR-DATA.md` en el repositorio de codigo
