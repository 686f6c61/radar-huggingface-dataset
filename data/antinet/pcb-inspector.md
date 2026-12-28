# Antinet/pcb-inspector

## Resumen

Antinet/pcb-inspector es un modelo de deteccion de objetos especializado en la inspeccion visual de placas de circuito impreso (PCB). Lo desarrolla Antinet y consiste en un ajuste fino (fine-tuning) de RT-DETRv2-R18, el detector de objetos en tiempo real de PekingU, entrenado sobre el conjunto de datos DsPCBSD+ para localizar nueve tipos de defectos de fabricacion. El repositorio ocupa 0,1 GB y los metadatos del Hub indican 20.118.552 parametros.

El modelo resuelve el problema de la inspeccion automatica de PCB: dada una imagen de una placa, devuelve cajas delimitadoras con la clase de defecto y una puntuacion de confianza. Esta etiquetado explicitamente como experimental y su propia documentacion advierte de que se le escapan aproximadamente 22 de cada 100 defectos, por lo que sirve como apoyo a un inspector humano, no como sustituto.

Es relevante ahora porque demuestra el uso de detectores ligeros de una etapa (RT-DETR sin anclas ni NMS) aplicados a control de calidad industrial, con una licencia Apache 2.0 en los pesos que facilita la integracion en entornos de produccion, siempre que se aclaren antes los terminos del conjunto de datos de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2-R18 (detector DETR en tiempo real, backbone ResNet-18) |
| Parametros totales | 20.118.552 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; las imagenes de entrenamiento son mayoritariamente de 226 x 226 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 (pesos y modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un RT-DETRv2 con backbone ResNet-18, la variante ligera de la familia RT-DETR v2. Se trata de un detector de objetos basado en transformer que predice directamente las cajas y las clases sin necesidad de anclas ni de supresion no maxima (NMS). El modelo parte de los pesos preentrenados de PekingU/rtdetr_v2_r18vd y se ajusta fino para la tarea de deteccion de defectos en PCB.

El entrenamiento se realizo sobre DsPCBSD+ (Shengping Lv), un conjunto con 10.259 imagenes y 20.276 defectos anotados manualmente. De ellas, 6.397 se usaron para entrenar y 718 para seleccionar la ronda de entrenamiento y el umbral de confianza. El conjunto de test proviene de la particion oficial de validacion, tras excluir 1.093 imagenes que mostraban la misma zona de placa que alguna imagen de test, por lo que las cifras no son directamente comparables con articulos que usan la particion oficial. La evaluacion se hizo sobre 2.051 imagenes no vistas. No consta informacion sobre tecnicas de aumento de datos, funciones de perdida ni procesos de RLHF o DPO.

## Capacidades

- Deteccion de objetos en imagenes de PCB: devuelve cajas delimitadoras en pixeles (izquierda, arriba, derecha, abajo) con clase y puntuacion.
- Nueve clases de defecto: cortocircuito (short), espuela (spur), cobre espurio (spurious copper), circuito abierto (open), mordisco de raton (mouse bite), perforacion de agujero (hole breakout), raya en conductor (conductor scratch), objeto extrano sobre conductor y objeto extrano sobre base.
- Uso directo con la libreria transformers mediante AutoImageProcessor y RTDetrV2ForObjectDetection.
- Postprocesado con umbral de confianza configurable (por ejemplo, 0,5) y conversion de cajas a coordenadas de imagen.
- Sin capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes: es exclusivamente un modelo de vision para deteccion.
- No soporta entrada de video ni audio de forma nativa; opera sobre imagenes individuales.

## Casos de uso

- Inspeccion asistida en linea de produccion: el modelo procesa capturas de las placas y marca las zonas sospechosas para que un operario las revise, reduciendo el tiempo de revision manual. Es adecuado porque devuelve coordenadas exactas de cada defecto y su clase, lo que permite priorizar las placas con hallazgos.
- Pre-clasificacion de lotes en control de calidad: se corta una foto de placa completa en recortes de tamano similar al de entrenamiento (unos 226 x 226 px) y se pasan por el modelo para generar un listado de defectos por lote antes de la inspeccion humana.
- Monitorizacion de deriva en procesos de fabricacion: agregando las clases y frecuencias de defectos detectados por turno se pueden detectar patrones (por ejemplo, aumento de "spur" o "open") que indiquen un problema en una maquina concreta.
- Filtrado previo en pipelines de vision automatica: sirve como primera etapa barata (20 millones de parametros) para descartar imagenes sin defectos antes de pasar las sospechosas a un modelo mas grande o a un inspector.
- Prototipado de sistemas de vision industrial: al estar disponible en transformers con licencia Apache 2.0 y pesos en safetensors, permite integrarlo rapidamente en un prototipo de linea de inspeccion sin depender de un proveedor comercial.
- Generacion de conjuntos de datos etiquetados asistida: las detecciones con confianza alta pueden usarse como preanotaciones para revisar y corregir manualmente, acelerando la creacion de datos propios de una fabrica.

## Benchmarks y rendimiento

Evaluacion del autor sobre 2.051 imagenes de test no vistas. Un defecto se considera detectado si la clase es correcta, las cajas se solapan al menos la mitad y la puntuacion es al menos 0,5.

| Defecto | En test | Detectados | Fallados | Erroneos | AP50 |
|---|---:|---:|---:|---:|---:|
| short (cortocircuito) | 169 | 140 | 29 | 28 | 0.884 |
| spur (espuela) | 929 | 669 | 260 | 147 | 0.789 |
| spurious copper (cobre espurio) | 285 | 218 | 67 | 54 | 0.812 |
| open (circuito abierto) | 338 | 288 | 50 | 82 | 0.856 |
| mouse bite (mordisco de raton) | 546 | 392 | 154 | 123 | 0.793 |
| hole breakout (perforacion de agujero) | 608 | 577 | 31 | 103 | 0.969 |
| conductor scratch (raya en conductor) | 448 | 335 | 113 | 174 | 0.746 |
| foreign object on conductor (objeto extrano en conductor) | 423 | 270 | 153 | 110 | 0.696 |
| foreign object on base (objeto extrano en base) | 346 | 299 | 47 | 69 | 0.885 |
| **Total** | **4.092** | **3.188** | **904** | **890** | **0.826** |

El modelo detecta el 78 % de los defectos y el 78 % de sus marcas son correctas. Segun el autor, el codigo de ejemplo produjo los mismos hallazgos y la misma puntuacion en 80 imagenes de validacion. Los resultados completos estan en `results.json` del repositorio. La clase mas debil es "foreign object on conductor" (AP50 0,696) y la mas fuerte "hole breakout" (AP50 0,969).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 20,1 millones de parametros (unos 80 MB en float32), el modelo es muy pequeno y cabe con holgura en cualquier GPU, aunque no se ha publicado una medicion concreta.
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU moderna (RTX 3090, RTX 4090, A100, H100) puede ejecutarlo; incluso una GPU de gama baja o CPU seria viable, pero no hay datos publicados.
- Compatibilidad con GPU de consumo: si, por el tamano del modelo (20 millones de parametros) cabe sin problemas en tarjetas de consumo, aunque no hay mediciones especificas.
- Opciones de despliegue: libreria `transformers` con `RTDetrV2ForObjectDetection`; el repositorio esta marcado como `endpoints_compatible` en el Hub. No consta soporte documentado de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antinet/pcb-inspector | 20,1 M | Deteccion de defectos PCB (9 clases) | mAP/AP50 global 0,826; recall 78 % | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| PekingU/rtdetr_v2_r18vd (modelo base) | no disponible | Deteccion generica de objetos (COCO) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| Otras variantes de RT-DETRv2 | no disponible | Deteccion generica de objetos | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables especificos de deteccion de defectos en PCB; el unico punto de referencia claro es su modelo base PekingU/rtdetr_v2_r18vd.

## Limitaciones y advertencias

- Estado experimental: el propio autor indica que se le escapan unos 22 de cada 100 defectos y que no sustituye a un inspector humano.
- Clases debiles: "foreign object on conductor" (AP50 0,696) y "conductor scratch" (AP50 0,746) son las mas flojas; en versiones anteriores los defectos de menos de 15 pixeles se fallaban con mayor frecuencia.
- Sin medicion de falsos positivos en placas buenas: todas las imagenes del conjunto de datos tienen algun defecto, por lo que no se ha medido la tasa de falsas alarmas en placas correctas.
- Un solo origen de datos: todas las imagenes proceden de una misma fuente; no se han probado otras camaras, iluminaciones o tipos de placa. Es imprescindible validarlo con placas propias antes de usarlo.
- Escala de entrada: las imagenes de entrenamiento muestran una fraccion pequena de la placa y miden sobre todo 226 x 226 px; una foto de placa completa debe recortarse en fragmentos de escala similar.
- Licencia del conjunto de datos: DsPCBSD+ no declara licencia en su registro. La licencia Apache 2.0 cubre los pesos y el modelo base, pero los terminos del dataset deben aclararse antes de un uso comercial.
- No es util para tareas fuera de la deteccion visual de defectos en PCB: no genera texto, no razona y no soporta tool calling ni agentes.
- Evaluacion no directamente comparable: al excluir 1.093 imagenes con la misma zona que imagenes de test, las cifras no son equivalentes a las de articulos que usan la particion oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Antinet/pcb-inspector
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Conjunto de datos DsPCBSD+: https://doi.org/10.6084/m9.figshare.24970329.v1
