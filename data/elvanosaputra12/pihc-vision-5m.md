# ElvanoSaputra12/PIHC-Vision-5M

## Resumen

PIHC-Vision-5M es un modelo de deteccion de objetos de una sola etapa, con aproximadamente 5,03 millones de parametros, desarrollado por ElvanoSaputra12 como parte de la serie PIHC AI y construido desde cero en PyTorch. Su proposito es detectar objetos de interior, exterior y eventos en imagenes de entrada, dibujando cajas delimitadoras de colores vivos y etiquetas de confianza con el formato `Label conf XX.X%`.

El modelo combina un backbone convolucional estilo CSP de cinco etapas con un cuello de fusion de piramides de caracteristicas (FPN) y una cabeza de deteccion convolucional de 1x1 que trabaja sobre una rejilla espacial de 10x10 a una resolucion de entrada de 320x320. Se entreno mediante destilacion de conocimiento desde un profesor de vocabulario abierto (YOLO-World) sobre un conjunto de datos mixto de escenas callejeras exteriores, interiores y espectaculos de fuegos artificiales nocturnos.

Su relevancia actual es limitada pero clara: se trata de una pieza experimental muy ligera (repo de 0,0 GB, 0 descargas, 0 likes en el momento de la consulta) pensada para despliegue en entornos con recursos muy restringidos y para explorar el desarrollo de detectores convolucionales pequenos desde cero. El propio autor advierte que el modelo es inestable o incorrecto y que puede cometer errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de una etapa: backbone CSP convolucional de 5 etapas (3 -> 40 -> 80 -> 160 -> 280 -> 336 canales), cuello FPN y cabeza de deteccion convolucional 1x1 |
| Parametros totales | 5.032.849 (~5,03 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 320x320 con rejilla de deteccion de 10x10) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision; las etiquetas de clase estan en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`pihc_vision_5m.pth`) |

## Arquitectura y entrenamiento

El backbone es una red convolucional CSP de cinco etapas con bloques residuales tipo cuello de botella compuestos por `Conv2d` + `BatchNorm2d` + `SiLU`, con una progresion de canales de 3 a 40, 80, 160, 280 y 336. Sobre el se monta un cuello de fusion de piramides de caracteristicas que combina caracteristicas semanticas profundas de 10x10 con caracteristicas espaciales de nivel medio de 20x20 reescaladas, resultando en una representacion fusionada de 224 canales. La cabeza de deteccion es una convolucion de 1x1 sobre la rejilla que emite `[objectness, tx, ty, bw, bh, class_logits...]`, filtrada posteriormente mediante supresion de no maximos (NMS).

El entrenamiento se realizo por destilacion de conocimiento desde el profesor de vocabulario abierto YOLO-World sobre un conjunto mixto de escenas callejeras exteriores, distribuciones de habitaciones interiores y fuegos artificiales nocturnos. La funcion de perdida combina entropia cruzada binaria ponderada para la puntuacion de objeto, perdida Smooth L1 para las coordenadas de las cajas y entropia cruzada para la prediccion de clase. No se detallan el numero de tokens ni el volumen exacto del dataset, ni si se aplicaron fases de RLHF o DPO (no aplicables en un detector de objetos).

## Capacidades

- Deteccion de objetos de una sola etapa sobre imagenes de 320x320 con 12 clases: `House`, `Tree`, `Streetlight`, `Car`, `Person` (exterior), `Fireworks` (eventos) y `Bed`, `Sofa`, `Chair`, `Table`, `Tv`, `Lamp` (interior).
- Generacion de cajas delimitadoras de colores vivos y etiquetas de confianza con formato `Label conf XX.X%`.
- Filtrado de detecciones mediante supresion de no maximos (NMS) y umbral de confianza configurable (`conf_thresh`).
- Extraccion de caracteristicas visuales mediante backbone convolucional con fusion FPN multi-escala.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No dispone de capacidades multilingues documentadas (etiquetas de clase en ingles).
- No dispone de modo de razonamiento explicito, vision-a-texto general, audio ni otras capacidades multimodales fuera de la deteccion de objetos.

## Casos de uso

- Monitorizacion de aforo en interiores: el modelo detecta `Person`, `Chair`, `Table`, `Sofa` y `Bed` en imagenes de habitaciones, util para estimar ocupacion en espacios controlados con un modelo de 5 M de parametros desplegable en dispositivos de borde.
- Vigilancia de escenas urbanas: la deteccion de `Car`, `House`, `Streetlight`, `Tree` y `Person` permite clasificar elementos de una calle en pipelines de analitica visual de bajo coste.
- Procesamiento de imagenes de eventos nocturnos: la clase `Fireworks` permite etiquetar automaticamente fotografias de espectaculos pirotecnicos en catalogos o aplicaciones de gestion de medios.
- Automatizacion de etiquetado de imagenes para inventario domestico: la deteccion de `Bed`, `Sofa`, `Chair`, `Table`, `Tv` y `Lamp` sirve como preetiquetador en herramientas de anotacion o catalogacion de inmuebles.
- Prototipado educativo de vision por computador: al estar construido desde cero en PyTorch con codigo y pesos abiertos (licencia MIT), es util como referencia didactica para estudiar CNN, FPN y cabezas de deteccion.
- Despliegue experimental en aplicaciones moviles o embebidas: con ~5 M de parametros y entrada de 320x320, el modelo puede integrarse en demos de deteccion en tiempo casi real sobre CPU o GPU de gama baja, usando el script `inference.py` incluido en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano (~5,03 M de parametros) y la entrada de 320x320, la huella de pesos en punto flotante de 32 bits es de aproximadamente 20 MB, por lo que el modelo cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA (por ejemplo, GTX/RTX serie 10 en adelante) es suficiente, y tambien puede ejecutarse en CPU.
- Compatibilidad con GPU consumer: si, practicamente cualquier GPU consumer, asi como CPU.
- Opciones de despliegue: inferencia directa con PyTorch y el script `inference.py` del repositorio; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un detector de objetos convolucional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIHC-Vision-5M | ~5,03 M | 320x320 | 12 clases especificas (interior, exterior, eventos) | MIT | Hugging Face (repositorio del autor) |
| YOLO-World (profesor de destilacion) | No disponible en la informacion | No disponible | Vocabulario abierto | No disponible | Proyecto abierto (referenciado en la model card) |
| Otros detectores ligeros de la misma categoria (por ejemplo familia YOLO nano) | No disponible | No disponible | Multiples clases COCO | No disponible | No disponible |

La unica comparacion documentada es con YOLO-World, empleado como profesor de destilacion; no se proporcionan datos de parametros, contexto ni rendimiento del resto de alternativas en la informacion disponible.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es inestable o incorrecto y que puede cometer errores.
- Entrenado sobre un conjunto de datos mixto pequeno: las cajas pueden solaparse, se pueden omitir objetos pequenos o lejanos y se pueden clasificar mal texturas en fondos complejos.
- Se recomienda un umbral de confianza (`conf_thresh`) entre 0,50 y 0,65 para equilibrar exhaustividad y falsos positivos.
- Solo reconoce 12 clases; cualquier objeto fuera de esa lista se etiquetara incorrectamente o no se detectara.
- No hay informacion sobre sesgos demograficos ni de dominio, ni sobre riesgos de alucinacion specificos (aunque el propio autor advierte de errores).
- No hay documentacion sobre idiomas soportados; las etiquetas de clase se emiten en ingles.
- La licencia MIT permite uso comercial, pero dado el estado experimental declarado por el autor, no deberia usarse en produccion sin una validacion exhaustiva en el dominio de destino.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter experimental y la ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ElvanoSaputra12/PIHC-Vision-5M
- No se han proporcionado otros enlaces (papers, blogs, repositorios ni demos) en la informacion disponible.
