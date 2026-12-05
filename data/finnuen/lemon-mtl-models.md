# finnuen/lemon-mtl-models

## Resumen

Lemon MTL models es un repositorio de pesos que agrupa los modelos necesarios para un pipeline completo de traduccion automatica de manga (MTL, *machine translation*). No se trata de un unico modelo entrenado de forma end-to-end, sino de una coleccion de detectores, segmentadores, motores de OCR y modulos de inpainting que la aplicacion Android [Lemon MTL](https://github.com/finnuen/LemonMTL) descarga bajo demanda para procesar paginas de comic japones. El autor del repositorio es finnuen, y los pesos originales proceden de distintos proyectos de la comunidad (deepghs, mayocream, muscgab, entre otros), en su mayoria replicados byte a byte.

El repositorio resuelve la cadena de tareas tipica de un traductor de manga: localizar globos de texto y bloques de texto, reconocer los caracteres japoneses, generar una mascara sobre las letras y rellenar el hueco con inpainting para poder superponer la traduccion. La estructura de etapas (`detection`, `ocr`, `masking`, `inpainting`) permite que la app descargue solo los modelos que necesita el pipeline elegido: el conjunto por defecto ocupa unos 37 MB y el indice actual de la app lista 20 archivos que suman 936 MiB.

La relevancia de este repositorio es practica: documenta con detalle las dimensiones, licencias y procedencias de cada peso, e incluye un mecanismo de integridad basado en tamano y SHA-256 declarado en el manifiesto `assets/models_remote.json` de la APK. El repositorio completo ocupa 1,6 GB e incluye 25 archivos de pesos, entre ellos algunos retirados de la app (el tier tiny de PaddleOCR) conservados como registro historico. Cada peso tiene su propia licencia, por lo que el conjunto no es homogeneo a efectos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: RF-DETR Seg 2XL, YOLO12 (N/S/M/L/X), RT-DETR, YOLO11n, CharSpot (OCR), LaMa y Hayai Inpaint (UNet de inpainting), UNet resnet18 (mascaras), PP-OCRv6 (detector y reconocedor CTC) |
| Parametros totales | No disponible de forma agregada; Hayai Inpaint Nano declara 1,78 M de parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 con computo en float (LaMa), exportaciones INT8 ONNX (detector de globos), FP32/FP16 segun el export original; TFLite y ONNX |
| Idiomas soportados | Japones (CharSpot, AnimeText); PP-OCRv6 small cubre kana, kanji y latin en 50 idiomas; PP-OCRv6 tiny solo chino y latin |
| Licencia | Apache-2.0 para el repositorio, pero cada peso mantiene su licencia: AGPL-3.0, GPL-3.0, CC BY-NC-SA 4.0, MIT y Apache-2.0 |
| Formato de pesos | ONNX y TFLite |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: agrega y, en la mayoria de los casos, replica byte a byte pesos ya publicados por otros proyectos. La etapa de deteccion combina un RF-DETR Seg 2XL a 528 px (`layout.tflite`, 131 MiB) que segmenta texto, globos, paneles y onomatopeyas con mascara por instancia, con la familia AnimeText YOLO12 en cinco tamanos (de 10 MiB en la variante N a 225,7 MiB en la X) para bloques de texto, y dos detectores auxiliares de globos: un RT-DETR pequeno a 640 px en INT8 y un YOLO11n a 1600 px sobre Manga109 del que solo se usan las cajas.

La etapa de OCR usa CharSpot en dos tamanos: small (42 MiB) con vocabulario y orden de lectura aprendido, y nano (6,6 MiB) con algo menos de precision en lineas largas; ambos son solo para japones y se distribuyen bajo CC BY-NC-SA 4.0. Como alternativa, el repositorio conserva PP-OCRv6 small (detector de 9,4 MiB y reconocedor CTC de 20,2 MiB con 18.708 caracteres) y el tier tiny retirado, que no incluye kana. La etapa de mascaras usa una UNet resnet18 a 384 px que clasifica texto o no texto por caja, y el inpainting se resuelve con LaMa a 512x512 en INT8 (59,2 MiB) o con Hayai Inpaint Nano (8,8 MiB, unos ocho veces mas rapido que LaMa), que recibe dos tensores: recorte y agujero. No se documentan volumenes de entrenamiento ni procesos de RLHF/DPO, ya que son modelos de vision supervisados por sus autores originales.

## Capacidades

- Deteccion y segmentacion de layout de pagina de manga: texto, globos de dialogo, paneles y onomatopeyas con mascara por instancia de texto (RF-DETR Seg 2XL).
- Deteccion de bloques de texto en cinco niveles de precision y coste (AnimeText YOLO12 N/S/M/L/X).
- Deteccion de globos de dialogo con dos enfoques complementarios (RT-DETR a 640 px y YOLO11n a 1600 px).
- OCR de japones mediante caracter spotting con orden de lectura aprendido (CharSpot small y nano).
- OCR multilingue con PP-OCRv6 small: kana, kanji y latin, 50 idiomas, 18.708 caracteres en el diccionario.
- Generacion de mascaras de texto ajustadas a las letras por caja, sin pase a pagina completa (UNet resnet18 a 384 px).
- Inpainting de alta calidad a 512x512 con LaMa ajustado a manga, o inpainting rapido con Hayai Inpaint Nano.
- Integracion en pipelines por etapas: la app descarga solo los modelos que la configuracion seleccionada necesita.
- Verificacion de integridad de cada archivo por tamano y SHA-256 contra el manifiesto de la APK.
- No incluye tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un conjunto de modelos de vision, no un LLM.

## Casos de uso

- Traduccion automatica de manga en Android: la app Lemon MTL encadena deteccion, OCR, mascara e inpainting para sustituir el texto original por la traduccion; el conjunto por defecto de 37 MB mantiene la descarga inicial reducida.
- Digitalizacion y catalogacion de archivos de comic: usar AnimeText YOLO12L o X para extraer bloques de texto y CharSpot para transcribir dialogos a texto indexable.
- Preprocesado para motores de traduccion externos: el pipeline exporta el texto reconocido y las coordenadas de cada globo, que se pueden enviar a un traductor NMT y recomponer la pagina.
- Limpieza de paginas para reimpresion o reedicion: LaMa a 512x512 elimina el lettering original y deja el fondo limpio para rotular de nuevo.
- Procesamiento por lotes en servidor: los ONNX se pueden ejecutar con ONNX Runtime o convertirse a otros runtimes; Hayai Inpaint Nano reduce el coste por pagina en flujos de alto volumen.
- Investigacion en vision para comic: los pesos sirven como linea base reproducible para comparar detectores de globos, OCR de japones e inpainting sobre el mismo pipeline.
- Aplicaciones de accesibilidad: generar transcripciones de dialogos y orden de lectura para lectores con discapacidad visual a partir de CharSpot y el detector de layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparaciones cualitativas: AnimeText YOLO12L queda "a un punto de X" en el benchmark del autor con la mitad de tamano, y Hayai Inpaint Nano es "aproximadamente ocho veces" mas rapido que LaMa.

## Requisitos de hardware

- El conjunto por defecto (AnimeText YOLO12N, detector de globos, CharSpot nano y Hayai Inpaint Nano) ocupa unos 37 MB y esta pensado para ejecutarse en un telefono Android; no requiere GPU de escritorio.
- LaMa INT8 a 512x512 (59,2 MiB) es el modulo mas costoso del pipeline de inpainting; Hayai Inpaint Nano (8,8 MiB, 1,78 M de parametros) es la alternativa ligera.
- El detector de layout RF-DETR Seg 2XL (131 MiB) y AnimeText YOLO12X (225,7 MiB) son los pesos mas grandes y los que mas VRAM consumen; en servidor se recomienda GPU con al menos 4-8 GB para ejecutarlos con comodidad, aunque no se dispone de cifras oficiales.
- Cabe en GPU de consumo (RTX 3060, 4060, 4090) para las variantes N/S/M y para el inpainting; las variantes L/X y el layout de alta resolucion se benefician de GPU dedicada.
- Opciones de despliegue: ONNX Runtime para los archivos `.onnx`, TensorFlow Lite para `layout.tflite`, y los runtimes moviles de Android usados por la app; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles; solo la comparacion relativa de Hayai frente a LaMa (unas ocho veces mas rapido).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lemon MTL models (este repo) | Pipeline completo de deteccion, OCR, mascara e inpainting | 25 archivos, ~1,5 GiB; set por defecto ~37 MB | Japones y multilingue segun etapa | Mixta (Apache-2.0, AGPL-3.0, GPL-3.0, CC BY-NC-SA 4.0, MIT) | Hugging Face, descarga por etapas |
| manga-ocr (kha-white) | OCR de japones | Modelo unico | Japones | Apache-2.0 | Hugging Face |
| PaddleOCR (PP-OCRv6) | Deteccion y reconocimiento OCR | Varios tamanos | 50 idiomas en small | Apache-2.0 | Hugging Face, PaddlePaddle |
| LaMa (saicinpainting) | Inpainting | Modelo unico | No aplica | Apache-2.0 (codigo) / MIT (pesos en este repo) | GitHub, Hugging Face |

La comparativa es aproximada: este repositorio no es un modelo unico sino una integracion de pesos de terceros, por lo que la comparacion directa con un solo modelo de OCR o de inpainting no es equivalente.

## Limitaciones y advertencias

- Licencias heterogeneas: el repositorio se declara Apache-2.0, pero `layout.tflite` es AGPL-3.0, los AnimeText YOLO son GPL-3.0 y CharSpot es CC BY-NC-SA 4.0 (no comercial). El uso comercial del pipeline completo requiere revisar cada peso por separado.
- CharSpot solo reconoce japones; PP-OCRv6 tiny no incluye kana y fue retirado de la app por ese motivo.
- El OCR de CharSpot nano es menos fiable en lineas largas que el small.
- El detector de layout RF-DETR Seg 2XL y AnimeText YOLO12X son los mas precisos pero tambien los mas pesados; el equilibrio precision/rendimiento depende de la configuracion.
- El inpainting LaMa esta fijado a 512x512 y cuatro canales; no admite resoluciones arbitrarias sin reescalado.
- La app rechaza cualquier archivo cuyo tamano o SHA-256 no coincida con el manifiesto: sustituir un peso sin actualizar el manifiesto rompe todas las instalaciones existentes.
- No hay datos de benchmarks publicados, por lo que las afirmaciones de precision relativa proceden solo del autor.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez; al ser modelos de vision, el riesgo principal es el error de deteccion u OCR, no la generacion de texto.
- El repositorio incluye archivos retirados (tier tiny de PaddleOCR) que no forman parte del indice de la app y no deberian usarse en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finnuen/lemon-mtl-models
- Proyecto Lemon MTL para Android: https://github.com/finnuen/LemonMTL
- Layout RF-DETR (koharu): https://huggingface.co/mayocream/koharu-layout-highres
- AnimeText YOLO (deepghs, ModelScope): https://modelscope.cn/models/deepghs/AnimeText_yolo
- Detector de globos de comic: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Segmentacion de globos Manga109: https://huggingface.co/huyvux3005/manga109-segmentation-bubble
- CharSpot small: https://huggingface.co/muscgab/manga-ocr-charspot-small
- CharSpot nano: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- LaMa para manga (mayocream): https://huggingface.co/mayocream/lama-manga-onnx
- Hayai Inpaint Nano: https://huggingface.co/JustANormalTinkerer/hayai-inpaint-nano
- Mascara de texto de comic: https://huggingface.co/TareHimself/comic-text-mask
- PP-OCRv6 tiny det: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- PP-OCRv6 tiny rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_onnx
- PP-OCRv6 small det: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
