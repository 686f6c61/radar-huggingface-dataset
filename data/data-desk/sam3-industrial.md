# data-desk/sam3-industrial

## Resumen

SAM 3 industrial es un ajuste fino (fine-tune) de SAM 3 de Meta, publicado por data-desk, especializado en delimitar instalaciones industriales sobre imagenes de satelite a partir de un unico punto de prompt. El punto suele ser una antorcha de gas (gas flare) o el origen de una pluma de metano, y el modelo dibuja el poligono vallado que rodea esa instalacion concreta: una refineria, una terminal o una planta quimica, no toda la zona industrial.

El modelo se entreno con 1.926 contornos procedentes de OpenStreetMap y Overture Maps, verificados contra Esri World Imagery. Su relevancia practica es que reduce el coste de cartografiar instalaciones industriales a escala global: una inferencia tarda unos 12 segundos en un MacBook Air M2 (incluyendo la carga del modelo) y un entrenamiento completo requiere unos 70 minutos en una GPU alquilada.

Con 458 millones de parametros, el modelo mejora de forma sustancial a SAM 3 original en esta tarea: obtiene un IoU medio de 0,656 frente a 0,282 de SAM 3 en 17 sitios ciegos con prompts de antorcha, y 0,545 frente a 0,352 en 74 sitios con puntos interiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3 (segun el modelo base facebook/sam3; detalles de arquitectura interna no disponibles) |
| Parametros totales | 458.260.881 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de segmentacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | SAM License (licencia "other" con license_name sam-license); codigo bajo Apache 2.0; etiquetas de entrenamiento bajo ODbL |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de SAM 3 (facebook/sam3) cargable con `Sam3TrackerModel` de la libreria `transformers`. La arquitectura subyacente corresponde a la familia SAM (Segment Anything Model), disenada para segmentacion de imagenes a partir de prompts, aunque la model card no detalla la configuracion interna del backbone ni del decodificador de mascaras.

El entrenamiento se realizo sobre 1.926 contornos de instalaciones industriales extraidos de OpenStreetMap y Overture Maps, revisados por un juez (Claude) contra imagenes de Esri World Imagery. El modelo aprendio una convencion concreta: el contorno es el terreno dentro de un perimetro continuo que un operador gestiona como una sola planta; una carretera publica o un canal entre dos bloques vallados separa dos sitios. Se entrenaron siete runs; el checkpoint publicado corresponde al run E, paso 3.500. El modelo se entreno unicamente con un punto positivo en el centro de la imagen y con la salida de mascara 1. No se menciona el numero de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

El pipeline de inferencia del repositorio aplica un esquema de zoom iterativo: recorta un cuadrado de 1.024 pixeles alrededor del punto (unos 2,4 m por pixel), dibuja, y si la mascara toca el borde reduce la resolucion a la mitad y vuelve a dibujar (hasta dos veces), con vistas de 2,5 km, 5 km y 10 km de ancho. Finalmente conserva la parte de la mascara bajo el punto y simplifica el borde con una tolerancia de 10 m.

## Capacidades

- Segmentacion de imagenes con prompt de un unico punto positivo (point-prompted segmentation).
- Delimitacion de instalaciones industriales (refinerias, terminales, plantas quimicas) sobre imagenes de satelite.
- Estimacion propia de la calidad del contorno: el campo `score` es la estimacion del IoU por parte del modelo.
- Mecanismo de abstenccion: descarta contornos con score inferior a 0,17 o area menor de 0,1 ha.
- Resolucion multi-escala mediante zoom iterativo (vistas de 2,5 km, 5 km y 10 km).
- Salida en GeoJSON con propiedades `outcome`, `score`, `level` y `hectares`.
- Procesamiento por lotes desde CSV con columnas `lat` y `lon`.
- Ejecucion en CUDA, Apple silicon y CPU.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Cartografia de instalaciones industriales a escala global: dado un listado de coordenadas de antorchas de gas o fuentes de plumas de metano, el modelo genera poligonos GeoJSON de cada planta para integrarlos en un SIG o en un mapa web como Aerial de Data Desk.
- Deteccion y seguimiento de emisiones de metano: al conocer el origen de una pluma, el modelo delimita la planta responsable, lo que permite atribuir la emision a una instalacion concreta y priorizar inspecciones.
- Analisis de riesgo y cumplimiento regulatorio: generar inventarios de plantas quimicas o terminales en una region para evaluar proximidad a nucleos de poblacion, cursos de agua o areas protegidas.
- Planificacion de respuesta a emergencias: obtener el perimetro de una planta afectada por un incidente para estimar zonas de evacuacion o de exclusion a partir de coordenadas de una antorcha o punto conocido.
- Enriquecimiento de bases de datos de OpenStreetMap: proponer contornos para revision humana en zonas donde la cartografia de instalaciones industriales esta incompleta, dado que el modelo se entreno con esa convencion.
- Monitorizacion de cambios en el tiempo: ejecutar el modelo sobre imagenes de distintas fechas para detectar ampliaciones o nuevas plantas industriales comparando areas (`hectares`) y geometrias.
- Investigacion sobre uso del suelo: cuantificar superficie industrial por region combinando los poligonos con datos de poblacion o de calidad del aire.

## Benchmarks y rendimiento

Resultados publicados en la model card, medias sobre sitios de referencia en 12 areas ciegas (protocolo fijado antes de que ningun modelo dibujara y una sola pasada por modelo):

| Modelo | Prompts de antorcha, 17 sitios (IoU) | Puntos interiores, 74 sitios (IoU) |
|---|---:|---:|
| SAM 3 industrial (run E, paso 3.500) | 0,656 | 0,545 |
| Run B, paso 3.500 | 0,656 | 0,555 |
| SAM 2.1, ajustado anteriormente | 0,664 | 0,542 |
| SAM 3 original (stock) | 0,282 | 0,352 |

En 12 areas de reserva, usadas para elegir el checkpoint, el modelo obtuvo 0,703 frente a 0,660 de SAM 2.1. La model card advierte de que los contornos de referencia no siempre siguen la convencion de bloque unico aprendida por el modelo, por lo que el IoU frente a ellos subestima su rendimiento real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 458 millones de parametros en safetensors el repo ocupa 1,9 GB, por lo que en precision completa cabria en GPUs de 8-12 GB y en cuantizacion en GPUs de 4-6 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor solo menciona CUDA en general y un entrenamiento de 70 minutos en una GPU alquilada sin especificar modelo.
- Cabe en GPU de consumo: si, segun el tamano de pesos; el autor confirma ejecucion en Apple silicon (MacBook Air M2) y CPU.
- Opciones de despliegue: script `engine/outline.py` del repositorio (requiere `uv` y Git LFS) y carga directa con `transformers` mediante `Sam3TrackerModel.from_pretrained('.')`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentacion.
- Latencia: unos 12 segundos por dibujo en un MacBook Air M2 incluyendo la carga del modelo. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | IoU (antorcha, 17 sitios) | IoU (interior, 74 sitios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SAM 3 industrial | 458 M | Segmentacion de plantas industriales | 0,656 | 0,545 | SAM License (pesos), Apache 2.0 (codigo) | Hugging Face, sin gate |
| SAM 3 original | no disponible | Segmentacion general | 0,282 | 0,352 | SAM License | Hugging Face (gated) |
| SAM 2.1 ajustado | no disponible | Segmentacion de plantas industriales | 0,664 | 0,542 | no disponible | no disponible |

SAM 3 industrial supera ampliamente a SAM 3 original en la tarea especifica (0,656 frente a 0,282 en prompts de antorcha) y es comparable a un SAM 2.1 ajustado previamente para la misma tarea (0,664), con la ventaja de que el repositorio incluye pesos y codigo sin requerir acceso a los pesos con gate de SAM 3.

## Limitaciones y advertencias

- Plantas grandes: las de 200 ha o mas obtienen 0,51 de IoU en las areas ciegas frente a 0,74 de las mas pequenas, porque las mayores no caben en la vista mas amplia (10 km).
- Falsos positivos: el modelo delimita cualquier superficie vallada o uniforme, como marismas, campos o viviendas junto a plantas; el score no los rechaza.
- Plantas adyacentes: a veces se unen. En validacion, 17 de 97 prompts con un vecino cubrieron mas de la mitad de el.
- Sensibilidad a datos de entrada: imagenes desactualizadas o degradadas y coordenadas imprecisas provocan errores.
- Los poligonos deben tratarse como propuestas para revision humana; un poligono no establece la propiedad del terreno.
- Licencia: los pesos derivan de SAM 3 y se distribuyen bajo SAM License, que impone sus propios terminos (revisar el archivo SAM-LICENSE antes de uso comercial); las etiquetas de entrenamiento estan bajo ODbL.
- El modelo solo funciona con prompts de un punto positivo en el centro de la imagen y con la salida de mascara 1; no se ha entrenado para otros modos de prompt.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-desk/sam3-industrial
- Modelo base SAM 3: https://huggingface.co/facebook/sam3
- Licencia SAM: https://huggingface.co/data-desk/sam3-industrial/blob/main/SAM-LICENSE
- Mapa Aerial de Data Desk: https://aerial.datadesk.eco/
- Repositorio del modelo (codigo, benchmarks y datos de entrenamiento): https://huggingface.co/data-desk/sam3-industrial/tree/main
- OpenStreetMap: https://www.openstreetmap.org/copyright
- Overture Maps Foundation: https://overturemaps.org/
- Licencia ODbL: https://opendatacommons.org/licenses/odbl/
