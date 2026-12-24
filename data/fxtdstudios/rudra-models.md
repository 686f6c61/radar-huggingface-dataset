# fxtdstudios/rudra-models

## Resumen

RUDRA models es un paquete de artefactos publicados por FXTD Studios (fxtdstudios) en Hugging Face para su herramienta RUDRA, centrada en la reconstruccion de HDR escena-lineal (scene-linear) a partir de material SDR en flujos de VFX y etalonaje. El repositorio no contiene un unico modelo generativo, sino cuatro carpetas con componentes distintos: un modulo de reconstruccion ACES 2.0 (RUDRA ACES 2, 2,2 MB, en TorchScript y ONNX) y tres LoRA de relleno generativo por region (rudra_genfill_v3, v4 y v5, en torno a 263 MB cada uno) sobre el modelo base Wan-AI/Wan2.1-VACE-1.3B-diffusers.

La relevancia del paquete es practica: combina una transformacion determinista de SDR a ACEScg con un relleno de zonas sobreexpuestas que utiliza un modelo de difusion video (Wan2.1-VACE, 1.300 millones de parametros) adaptado mediante LoRA. La version vigente en RUDRA 1.5 es la pareja RUDRA ACES 2 mas RUDRA AI fill v5, mientras que v3 y v4 se conservan para versiones anteriores de la aplicacion.

El pipeline declarado en Hugging Face es image-to-image, la libreria es "rudra" (propia del autor), el tamano total del repositorio es de 0,8 GB y la licencia es GNU AGPL-3.0. La model card no aporta informacion sobre numero de parametros del adaptador, ventana de contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan-AI/Wan2.1-VACE-1.3B-diffusers (modelo de difusion video) para el relleno generativo; modulo de reconstruccion ACES 2.0 exportado en TorchScript y ONNX para RUDRA ACES 2 |
| Parametros totales | No disponible para el LoRA; el modelo base Wan2.1-VACE-1.3B tiene 1.300 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el relleno opera por ventanas de fotogramas, 33 fotogramas en la prueba citada) |
| Tipos de cuantizacion | No disponible; RUDRA ACES 2 se distribuye en TorchScript y ONNX (DirectML/CPU) |
| Idiomas soportados | No disponible |
| Licencia | GNU AGPL-3.0 (uso comercial permitido segun la model card) |
| Formato de pesos | TorchScript y ONNX para RUDRA ACES 2; LoRA para Wan2.1-VACE-1.3B (formato exacto no disponible) |

Desglose de carpetas del repositorio:

| Carpeta | Contenido | Tamano | Uso |
|---|---|---|---|
| models/RUDRA_ACES_2/ | Reconstruccion aprendida ACES 2.0 (SDR 8 bits a master ACEScg) | 2,2 MB | RUDRA 1.2.0 y posteriores |
| models/rudra_genfill_v5/ | LoRA de Wan2.1-VACE-1.3B para redibujar regiones brillantes | 263 MB | AI fill de RUDRA 1.5; RUDRA 1.3 y posteriores |
| models/rudra_genfill_v4/ | LoRA de re-render por region | 263 MB | RUDRA 1.2.4 a 1.2.9 (reemplazado por v5) |
| models/rudra_genfill_v3/ | LoRA que rellena la forma en altas luces totalmente saturadas, con estimador de brillo (brightness.json) | 271 MB | RUDRA 1.0 a 1.3.3 (retirado en RUDRA 1.5) |

## Arquitectura y entrenamiento

El componente generativo es un adaptador LoRA entrenado sobre Wan2.1-VACE-1.3B-diffusers, un modelo de difusion para tareas de edicion y relleno de video. La model card no detalla la configuracion del LoRA (rank, modulos objetivo), ni el dataset de entrenamiento, ni si hubo etapas de RLHF/DPO (no aplicables en un modelo de difusion de imagen/video). Lo que si se documenta es el comportamiento funcional: v3 completa solo pixeles totalmente saturados (codigo 255) con un maximo de +3 stops sobre el master; v4 y v5 redibujan toda la region brillante a partir de la fuente, guiando color y brillo por la imagen original y estabilizando la secuencia en el tiempo.

RUDRA ACES 2 es un modelo distinto, de reconstruccion de color: recibe SDR de 8 bits y produce un master ACEScg cuya vista SDR ACES 2.0 de 100 nits devuelve los codigos de 8 bits de la fuente con una tolerancia de 1 codigo, incluidos los pixeles totalmente saturados. La variante "2.0 (w4 + lock)" retiene los canales que la camara registro en altas luces parcialmente saturadas y reconstruye unicamente el canal saturado. La validacion se hizo sobre un conjunto retenido propio de FXTD Studios con material ARRI ALEXA LogC3: 56 casos de 18 escenas, con registro previo de la prueba y una sola ejecucion. Los resultados fueron mejores que el inverso ACES 2.0 plano a −3 EV y +3 EV y en color de altas luces, pero en la exposicion entregada quedaron a 0,1 codigo RMS de el (0,311 frente a 0,242). La model card advierte explicitamente de que es un resultado sobre ese material y esa camara, no sobre todo el metraje.

En la version v5 se introducen dos cambios de ingenieria: 20 pasos por defecto en lugar de 30 (en el plano de comprobacion 09V, 22 minutos frente a 29, manteniendo las comprobaciones de parpadeo y bandas) y descarga del transformer de la GPU mientras trabaja el VAE, lo que en una RTX 4080 SUPER reduce una ventana de 33 fotogramas de 488 s a 131 s y el pico de memoria de 16,2 GB a 12,7 GB, con resultado identico bit a bit. El fichero del LoRA de v5 es el mismo que el de RUDRA 1.3 (mismo SHA-256).

## Capacidades

- Reconstruccion SDR a HDR escena-lineal (inverse tone mapping) con salida en ACEScg y vista SDR ACES 2.0 de 100 nits.
- Preservacion verificable de codigos: la vista SDR del master devuelve los codigos de 8 bits de la fuente con tolerancia de 1 codigo, incluidos los pixeles totalmente saturados.
- Modo "lock" para altas luces parcialmente saturadas: conserva los canales registrados por la camara y reconstruye solo el canal saturado.
- Relleno generativo de regiones sobreexpuestas (lamparas, ventanas, puertas, reflejos solares, objetos finos contra cielo quemado) mediante LoRA sobre un modelo de difusion de video.
- Estabilizacion temporal del relleno: control de parpadeo (limite de 0,10 EV p95) y deteccion de bandas horizontales (limite de 0,03 stop) en el informe de QC.
- Ajuste de deriva lenta de brillo en el relleno (plano 04: de 0,226 a 0,098 stop p95).
- Marcado de pixeles generados y reconstruidos en canales EXR dedicados: rudra.generated y rudra.reconstructed.
- Exportacion a TorchScript y ONNX (DirectML/CPU) para el modulo de color.
- Integracion con la aplicacion RUDRA (Windows, macOS y Linux) y con la CLI rudra-native.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Reconstruccion de HDR en postproduccion VFX: aplicar RUDRA ACES 2 sobre planos SDR de rodaje para obtener un master ACEScg que alimente composicion y etalonaje, manteniendo la correspondencia exacta con los codigos de 8 bits del material original.
- Etalonaje con material de archivo: convertir fuentes SDR a un espacio lineal ACEScg para igualar planos de distintas camaras en una linea de grading comun, con la vista SDR ACES 2.0 como referencia de entrega.
- Relleno de altas luces quemadas en planos con ventanas o lamparas: usar AI fill v5 para redibujar la region saturada a partir del contenido de la fuente y recuperar detalle plausible en lugar de un blanco plano.
- Limpieza de cielos y reflejos solares: v4/v5 redibujan toda la region brillante guiandose por el color y el brillo de la fuente; util en planos con deslumbramiento donde v3 solo rellenaba pixeles a 255.
- Flujos de QC automatizados: el informe de la aplicacion marca parpadeo y bandas horizontales en el relleno y anota los pixeles generados en rudra.generated, lo que permite auditar que parte del plano es sintetica antes de aprobar el plano.
- Procesado por lotes en linea de comandos: rudra-native aces-v2 y python -m rudra.genfill.run permiten integrar la conversion y el relleno en scripts de render o en pipelines nocturnos sin abrir la interfaz grafica.
- Restauracion de material historico o de baja latitud dinamica: el modulo ACES 2 mejora el comportamiento a −3 EV y +3 EV respecto al inverso ACES 2.0 plano, segun la prueba retenida del autor.
- Trabajo en estaciones sin GPU dedicada: RUDRA ACES 2 se distribuye en ONNX con soporte DirectML y CPU, por lo que la parte de color no depende de una tarjeta NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.), ya que no es un modelo de lenguaje. Los datos cuantitativos que si aparecen en la model card son los siguientes:

| Prueba | Resultado | Referencia |
|---|---|---|
| RUDRA ACES 2, exposicion entregada | 0,311 codigos RMS | 0,242 del inverso ACES 2.0 plano (no mejora; dentro de 0,1 codigo RMS) |
| RUDRA ACES 2, a −3 EV y +3 EV y color de altas luces | Mejor que el inverso ACES 2.0 plano | Conjunto retenido FXTD Studios, ARRI ALEXA LogC3, 56 casos de 18 escenas, registro previo y ejecucion unica |
| AI fill v4, PU21 a −3 EV (ruta BT.1886 analitica) | −26,9 | BT.1886 plano; IC 95 % de −33,9 a −19,6; mejor en 21 de 22 y en 7 de 7; cuatro planos y 29 escenas retenidas (registration_v4.json, report_v4.json) |
| AI fill v4, parpadeo en agua de movimiento rapido | 0,11 EV p95 | Limite de 0,10 EV p95 (incumple) |
| AI fill v5, plano 09V | 22 minutos con 20 pasos | 29 minutos con 30 pasos |
| AI fill v5, plano 04 (deriva lenta de brillo) | 0,098 stop p95 | 0,226 stop p95 en la version anterior |
| AI fill v5, ventana de 33 fotogramas en RTX 4080 SUPER | 131 s y 12,7 GB de pico | 488 s y 16,2 GB antes del cambio de gestion de memoria |

## Requisitos de hardware

- AI fill v5: requiere GPU NVIDIA con 16 GB de memoria (en Mac, 16 GB de memoria unificada) segun la model card. La instalacion completa del paquete, que incluye el modelo base Wan2.1-VACE-1.3B-diffusers y el entorno Python, ocupa unos 23 GB.
- Con la gestion de memoria de v5 (el transformer sale de la GPU mientras trabaja el VAE), una ventana de 33 fotogramas cabe en 12,7 GB de pico en una RTX 4080 SUPER, frente a 16,2 GB de las versiones anteriores.
- RUDRA ACES 2: al ocupar 2,2 MB y distribuirse en ONNX con DirectML y CPU, es ejecutable en equipos sin GPU dedicada; no se especifican requisitos minimos.
- Opciones de despliegue: aplicacion RUDRA 1.5 (Windows, macOS, Linux), CLI rudra-native y modulo python -m rudra.genfill.run. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput conocidos: 131 s por ventana de 33 fotogramas en una RTX 4080 SUPER (v5); 22 minutos frente a 29 minutos en el plano de comprobacion 09V con 20 frente a 30 pasos. No hay datos para otras GPU.
- Verificacion de integridad: cada fichero del paquete se comprueba contra su SHA-256 antes de usarse, y un LoRA solo se acepta si su SHA-256 coincide con el de v5.

## Comparativa con modelos similares

No hay datos de modelos comparables en la informacion disponible. Las alternativas directas serian los propios modelos base Wan2.1-VACE-1.3B-diffusers (sin adaptador) y las versiones anteriores de este mismo paquete (genfill v3 y v4, RUDRA ACES 2 frente al inverso ACES 2.0 plano), pero la model card no publique metricas cruzadas con otros modelos de terceros.

| Aspecto | RUDRA AI fill v5 | RUDRA AI fill v4 | RUDRA AI fill v3 | Wan2.1-VACE-1.3B base |
|---|---|---|---|---|
| Tipo | LoRA de relleno por region | LoRA de re-render por region | LoRA de relleno de saturados | Modelo de difusion video |
| Tamano | 263 MB | 263 MB | 271 MB (incluye brightness.json) | 1.300 millones de parametros |
| Conserva codigos dentro de la region | No | No | Si (solo toca codigo 255) | No aplica |
| Maximo anadido sobre el master | No disponible | No disponible | +3 stops | No aplica |
| Versiones de RUDRA compatibles | 1.5 (y 1.3+) | 1.2.4 a 1.2.9 | 1.0 a 1.3.3 | No aplica |
| Licencia | AGPL-3.0 | AGPL-3.0 | AGPL-3.0 | No disponible |
| Estado | Activo | Reemplazado por v5 | Retirado en RUDRA 1.5 | Dependencia externa |

## Limitaciones y advertencias

- Los pixeles reconstruidos son estimaciones, no RAW de camara: se marcan en el canal EXR rudra.reconstructed y no deben tratarse como informacion original.
- La prueba de RUDRA ACES 2 se hizo sobre un unico conjunto propio con material ARRI ALEXA LogC3 (56 casos, 18 escenas) y una sola ejecucion con registro previo; la model card advierte de que el resultado aplica a ese metraje y esa camara, no a todo el material.
- En la exposicion entregada, RUDRA ACES 2 no supera al inverso ACES 2.0 plano (0,311 frente a 0,242 codigos RMS); su ventaja se limita a −3 EV, +3 EV y color de altas luces.
- AI fill v3 es experimental y esta desactivado por defecto en la aplicacion; lo que dibuja es plausible, no recuperado, y solo actua sobre pixeles a 255.
- AI fill v4 y v5 no conservan los codigos dentro de la region redibujada, a diferencia de v3; solo los pixeles fuera de la region son identicos bit a bit al master.
- AI fill v4 parpadea ligeramente en agua de movimiento rapido (0,11 EV p95 frente al limite de 0,10) y, en deslumbramientos suaves como un sol con calima, fija el brillo pero no dibuja textura.
- La regla de decision de v4 se fijo despues de ver una ejecucion anterior, tal como reconoce el registro de la prueba.
- La licencia GNU AGPL-3.0 permite uso comercial segun la model card, pero impone obligaciones de copyleft sobre el software derivado; conviene revisarlas antes de integrar el codigo en productos distribuidos.
- El paquete no contiene un modelo de lenguaje: no ofrece generacion de texto, razonamiento, tool calling ni soporte de agentes, y no declara idiomas.
- No se publican datos de sesgo, ventana de contexto, cuantizacion ni rendimiento fuera de las GPU citadas, por lo que la planificacion en produccion con otro hardware requiere pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fxtdstudios/rudra-models
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- Repositorio de codigo de RUDRA: https://github.com/FXTD-Studios/RUDRA
- Carpetas de modelos: models/RUDRA_ACES_2/, models/rudra_genfill_v5/, models/rudra_genfill_v4/, models/rudra_genfill_v3/ (dentro del repositorio de Hugging Face)
- Documentacion del desarrollador: https://github.com/fxtdstudios
