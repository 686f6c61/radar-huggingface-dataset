# digitalpresso/floorplan-dfine-obj

## Resumen

floorplan-dfine-obj es un detector de objetos especializado en simbolos de instalaciones (sanitarios y electrodomesticos) dentro de planos arquitectonicos. Lo desarrolla digitalpresso y forma parte de una familia de tres modelos hermanos que comparten una unica taxonomia de clases: este cubre la capa OBJ (fixtures), mientras que floorplan-dfine-str y floorplan-dfine-spa cubren estructura y espacios. Sus salidas pueden fusionarse en un unico parseo de pagina.

El modelo se basa en D-FINE-M con backbone HGNetv2-B2, tiene 19,9 millones de parametros y se distribuye en safetensors (unos 80 MB). Se inicializa desde el checkpoint oficial D-FINE-M entrenado solo con COCO (sin linaje Objects365) y detecta cinco clases: toilet, washbasin, bathtub, sink y stove. Los identificadores de clase no empiezan en 1 porque siguen la taxonomia compartida (id = indice de taxonomia + 1).

Es relevante para pipelines de digitalizacion de planos: convierte dibujos rasterizados de alta resolucion en detecciones estructuradas en JSON, con mAP@0.5 de 0,976 en el conjunto de test coreano retenido y 0,976 en la validacion de Swiss Dwellings. Su licencia Apache-2.0 y su reducido tamano lo hacen desplegable incluso en CPU para paginas de 2048 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-M con backbone HGNetv2-B2 (detector transformer con 128 queries) |
| Parametros totales | 19.939.766 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de deteccion de objetos, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no aplica (no procesa texto; entrenado con planos de Corea y Suiza) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga con strict=True en el codigo upstream D-FINE) |

## Arquitectura y entrenamiento

D-FINE es un detector basado en transformers con un mecanismo de refinamiento iterativo de las predicciones de cajas (fine-grained distribution refinement). Esta instancia usa la variante M con backbone HGNetv2-B2, 128 queries y cabeza de deteccion sobre cinco clases. La inferencia debe reproducir el protocolo de entrenamiento: teselas de 1920 x 1920 px con 25 % de solapamiento, deteccion por tesela y NMS por clase entre teselas (IoU 0,6 por defecto, umbral de score 0,3).

El entrenamiento combina 134.053 teselas del dataset AI-Hub 71465 (planos de apartamentos coreanos, NIA) y 18.070 teselas de Swiss Dwellings v3.0.0 rasterizado por el autor (CC BY 4.0). Se usaron 6 epocas, AdamW, batch 12 y aumentacion fuerte durante las dos primeras epocas, incluyendo una aumentacion de degradacion de escaneo/reescaneado aplicada a la mitad de las teselas (perdida de resolucion, desenfoque, cambios de nivel de papel y tinta, ruido y artefactos JPEG). En las teselas suizas se enmascara la perdida de las clases sink y stove, ausentes en ese corpus. El modelo publicado corresponde a la semilla 0 de tres semillas de entrenamiento.

## Capacidades

- Deteccion de objetos de cinco clases en planos: toilet, washbasin, bathtub, sink y stove.
- Procesamiento de dibujos de alta resolucion mediante teselado 1920 px con 25 % de solapamiento y NMS entre teselas.
- Salida estructurada en JSON con etiqueta, category_id, bbox en pixeles de pagina y score de confianza.
- Fusion con los modelos hermanos str y spa gracias a una taxonomia de clases compartida.
- Robustez parcial frente a escaneos degradados gracias a la aumentacion de degradacion de escaneo.
- Opcion de descartar fragmentos truncados en bordes interiores de tesela (flag --drop-truncated).
- Ejecucion en CPU o GPU (--device cpu / cuda:0).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni generacion de texto.

## Casos de uso

- Digitalizacion de inventarios de vivienda: procesar lotes de planos de apartamentos para extraer la posicion y el tipo de cada sanitario y electrodomestico, generando un inventario estructurado por estancia a partir del JSON de detecciones.
- Verificacion de planos as-built frente a diseno: comparar las detecciones del modelo sobre el plano original y el plano final para detectar cambios de ubicacion de banos o cocinas en reformas.
- Automatizacion de tasaciones inmobiliarias: inferir el numero de banos y la presencia de cocina equipada a partir de los planos del expediente, reduciendo la revision manual en la valoracion de inmuebles.
- Enriquecimiento de BIM y CAD: usar las cajas detectadas como capa de referencia para cotejar con el modelo federado y localizar elementos no modelados o desplazados.
- Analisis de accesibilidad y cumplimiento normativo: localizar sanitarios y cocinas para comprobar distancias minimas, superficies de maniobra o presencia de banera frente a ducha en viviendas de proteccion oficial.
- Procesamiento masivo de archivos historicos: al ejecutarse en CPU en pocos segundos por pagina de 2048 px, permite indexar fondos documentales de planos sin infraestructura GPU dedicada.
- Fusion multi-capa en pipelines de parseo de pagina: combinar la salida OBJ con las de los modelos str y spa para reconstruir una representacion completa de la pagina (estructura, espacios e instalaciones).
- Control de calidad de escaneos: usar la tasa de deteccion y los scores como senal para marcar paginas con escaneo deficiente que requieran reescaneo.

## Benchmarks y rendimiento

Resultados publicados en la model card. Media ± desviacion estandar sobre 3 semillas de entrenamiento; la ultima columna corresponde a la semilla 0, que es la publicada.

| Benchmark | Metrica | 3 semillas, media ± sd | Esta release (semilla 0) |
|---|---|---|---|
| Test coreano retenido (1.010 planos, derivado de AI-Hub 71465) | mAP@0.5 | 0,977 ± 0,001 | 0,976 |
| Swiss Dwellings val | mAP@0.5 | 0,974 ± 0,002 | 0,976 |
| Swiss Dwellings val | mAP@0.5:0.95 | 0,969 ± 0,002 | 0,969 |

AP@0.5 por clase, semilla 0, Swiss Dwellings val:

| Clase | AP@0.5 | Cajas GT |
|---|---|---|
| toilet | 0,977 | 5.682 |
| washbasin | 0,976 | 5.977 |
| bathtub | 0,973 | 4.034 |

AP@0.5 por clase, semilla 0, test coreano retenido:

| Clase | AP@0.5 |
|---|---|
| toilet | 0,971 |
| washbasin | 0,981 |
| sink | 0,963 |
| stove | 0,986 |
| bathtub | 0,979 |

No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB con los pesos en precision original (19,9 M de parametros, unos 80 MB), mas el coste de activaciones con teselas de 1920 px.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3060 no aportan ventaja de memoria y solo aceleran el throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU (una pagina de 2048 px tarda unos pocos segundos en CPU segun la model card).
- Opciones de despliegue: el codigo de inferencia oficial (inference/infer.py) sobre el repositorio upstream D-FINE fijado al commit 956d170; requiere PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no se publican cifras de throughput; la model card solo indica que una pagina de 2048 px tarda unos segundos en CPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| floorplan-dfine-obj (este) | 19,9 M | teselas 1920 px, 5 clases de fixtures | Apache-2.0 | Hugging Face |
| floorplan-dfine-str (hermano) | no disponible | misma taxonomia compartida, capa estructura | no disponible | Hugging Face |
| floorplan-dfine-spa (hermano) | no disponible | misma taxonomia compartida, capa espacios | no disponible | Hugging Face |
| D-FINE-M oficial (COCO) | clase M de D-FINE | 80 clases COCO | Apache-2.0 | GitHub Peterande/D-FINE |

Para comparaciones de precision frente a otros detectores de simbolos en planos no hay datos publicados en la informacion disponible.

## Limitaciones y advertencias

- El render suizo solo contiene toilet, washbasin y bathtub; sink y stove se aprenden unicamente de AI-Hub y no se evaluan en Swiss Dwellings.
- Los simbolos dibujados con convenciones poco habituales (por ejemplo, unidades suspendidas en pared o en esquina con otra simbologia) pueden no detectarse.
- Convenciones de dibujo: entrenado con planos de apartamentos coreanos, apartamentos suizos y edificios sinteticos. Planos con estilos de rayado, esquemas de color CAD o bocetos a mano muy distintos quedan fuera de distribucion.
- Escala: en los datos de entrenamiento una puerta mide aproximadamente 60-70 px. Los rasterizados a resolucion mucho menor deben reescalarse a esa escala antes de la inferencia.
- Calidad de escaneo: aunque se entreno con aumentacion de degradacion, los escaneos muy degradados, especialmente los reducidos de resolucion, aumentan las cajas perdidas y las espurias.
- Solo deteccion: no genera poligonos de habitaciones, no hace OCR ni lectura de textos, y no interpreta cotas.
- Riesgo de alucinacion en el sentido de falsos positivos: el umbral de score y el NMS son parametros criticos; los valores por defecto (0,3 y 0,6) se fijaron con las metricas medidas sin --drop-truncated.
- La licencia Apache-2.0 cubre los pesos, pero los datos de AI-Hub no se redistribuyen y su uso esta sujeto a los terminos de AI-Hub con atribucion; Swiss Dwellings es CC BY 4.0 y requiere atribucion a Archilyse AG.
- El modelo depende del codigo upstream D-FINE fijado al commit 956d170; versiones distintas pueden romper la carga con strict=True.
- No se documentan sesgos demograficos ni linguisticos porque el modelo no procesa texto ni personas; el sesgo relevante es geografico y de convencion de dibujo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/digitalpresso/floorplan-dfine-obj
- Modelo hermano (estructura): https://huggingface.co/digitalpresso/floorplan-dfine-str
- Modelo hermano (espacios): https://huggingface.co/digitalpresso/floorplan-dfine-spa
- Codigo upstream D-FINE: https://github.com/Peterande/D-FINE
- Paper D-FINE (arXiv:2410.13842): https://arxiv.org/abs/2410.13842
- Dataset AI-Hub 71465 (NIA, Corea): https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71465
- Swiss Dwellings v3.0.0 (Zenodo): https://doi.org/10.5281/zenodo.7788422
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
