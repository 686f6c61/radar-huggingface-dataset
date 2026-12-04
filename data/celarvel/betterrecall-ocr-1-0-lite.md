# Celarvel/BetterRecall-OCR-1.0-Lite

## Resumen

BetterRecall-OCR-1.0-Lite es un modelo de reconocimiento de texto (OCR de linea, no de deteccion) publicado por Celarvel y afinado a partir de PaddlePaddle/PP-OCRv6_small_rec, un reconocedor pequeno de la familia PP-OCRv6 de PaddleOCR. Su proposito es leer una linea de texto ya recortada de una imagen y devolver la cadena correspondiente; la deteccion de las regiones de texto corre a cargo de un modelo separado. El modelo se distribuye en formato ONNX con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo hace apto para inferencia en CPU y para integrarse en aplicaciones de escritorio o pipelines ligeros.

La especializacion del modelo es el texto de pantalla: ventanas, menus, chats, documentos, paginas web y codigo. Segun la model card, el afinado eleva la precision por linea en texto de pantalla vietnamita del 51,47 % al 97,67 %, y en texto de interfaz japones del 50,21 % al 94,00 % respecto al modelo base con el diccionario ampliado. Ademas incorpora en su diccionario los caracteres vietnamitas con diacriticos, que el modelo original no contemplaba.

El coste de esa especializacion es una perdida de rendimiento en texto de escenas reales (fotos de carteles y rotulos), especialmente en chino y japones. La version 1.0-Lite intenta mitigar ese retroceso mediante un segundo entrenamiento sobre texto renderizado en fotos reales con destilacion del modelo original y una mezcla posterior de pesos con el modelo afinado para pantallas. La licencia es Apache 2.0 y el modelo declara soporte para 27 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto de PP-OCRv6 (rec) afinada; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no generativo) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX (tamano de repo 0,1 GB) |
| Idiomas soportados | vi, en, zh, ja, ca, cs, da, de, es, et, fi, fr, hr, hu, id, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, tr (27) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un afinado del reconocedor PP-OCRv6_small_rec de PaddleOCR, una red de reconocimiento de linea de texto de la familia PP-OCRv6. La model card no detalla la arquitectura interna (tipo de backbone, cabeza de decodificacion ni numero de parametros), por lo que estos datos se consideran no disponibles. El modelo no es generativo ni conversacional: recibe un recorte de una linea de texto y produce la transcripcion.

El entrenamiento combina texto renderizado sinteticamente y fotos reales. Las lineas de texto se generan a partir de Wikipedia (vietnamita, chino, japones y 24 idiomas latinos), Wiktionary (vietnamita) y Tatoeba, con tipografias de Google Fonts (Noto Sans y Noto Serif, Noto Sans CJK y varias familias CJK), Liberation, Carlito, Caladea, Cascadia Code y DejaVu. Como imagenes de fondo y recortes reales se emplean TextOCR, Open Images, DOCCI y JaWildText. En la fase de recuperacion para fotos, el texto se renderiza sobre fotos reales y se aplica destilacion desde el modelo original de PaddleOCR, tras lo cual los pesos se mezclan con el modelo afinado para pantallas. Segun el autor, no se utilizo ningun dataset de investigacion o no comercial para el entrenamiento; VinText, BCTR, la particion de validacion de TextOCR y una particion reservada de JaWildText se usaron solo para evaluacion.

## Capacidades

- Reconocimiento de texto de linea en recortes de imagen (image-to-text), no deteccion de regiones.
- Lectura de texto de pantalla: ventanas, menus, chats, documentos, paginas web y codigo.
- Soporte completo de diacriticos vietnamitas, ausentes en el diccionario del modelo original.
- Lectura de texto de interfaz en chino y japones, con mejoras notables frente al modelo base.
- Cobertura de 27 idiomas, principalmente de escritura latina, mas chino y japones.
- Lectura de texto en fotogramas de video y fotografias, con las limitaciones indicadas mas abajo.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento: es un modelo puro de OCR.

## Casos de uso

- Indexacion y busqueda de texto en pantalla: el modelo transcribe el contenido visible de ventanas y aplicaciones para permitir busquedas posteriores, que es el caso de uso principal para el que fue disenado.
- Digitalizacion de capturas de pantalla y chats: convertir conversaciones y documentos capturados en imagenes a texto buscable, con buena precision en texto de interfaz en vietnamita, ingles, chino y japones.
- Extraccion de texto de codigo y terminales: leer fragmentos de codigo mostrados en pantalla o en capturas de terminal para reutilizarlos, gracias al entrenamiento con tipografias monoespaciadas como Cascadia Code.
- Accesibilidad: transcribir el texto de la interfaz en imagenes para lectores de pantalla o funciones de aumento, con soporte multilingue para usuarios de 27 idiomas.
- Procesamiento de fotogramas de video: extraer subtitulos, rotulos o texto superpuesto en fotogramas, con precision alta cuando el texto es de estilo pantalla y menor en escenas reales.
- Localizacion y control de calidad de interfaces: verificar que los textos renderizados en capturas de UI en distintos idiomas se muestran correctamente, comparando la transcripcion con la cadena esperada.
- Preprocesado en pipelines de documentos: como etapa de reconocimiento tras un detector de lineas, en flujos de digitalizacion ligeros que se ejecutan en CPU gracias al formato ONNX y al tamano reducido del modelo.

## Benchmarks y rendimiento

Precision por linea en porcentaje: una linea cuenta como correcta solo si coincide cada caracter. "Stock" es PP-OCRv6_small con el diccionario ampliado con caracteres vietnamitas (filas nuevas sin entrenar).

| Conjunto | Descripcion | Stock | BetterRecall-OCR-1.0-Lite | Delta |
|---|---|---|---|---|
| val | lineas de pantalla renderizadas, vietnamita y mixto | 51,47 | 97,67 | +46,20 |
| eval-fonts | lineas de pantalla con tipografias no vistas en entrenamiento | 19,80 | 92,65 | +72,85 |
| eval-text | lineas de pantalla con texto no visto en entrenamiento | 20,93 | 94,35 | +73,42 |
| gate-en | texto de pantalla en ingles | 91,34 | 97,07 | +5,73 |
| gate-zh | texto de pantalla en chino | 86,20 | 98,63 | +12,43 |
| gate-ja | texto de pantalla en japones | 50,21 | 94,00 | +43,79 |
| val3 | texto estilo pantalla sobre fondos de foto | 54,76 | 87,11 | +32,35 |
| vintext-dev | texto de escena vietnamita (VinText) | 42,93 | 52,10 | +9,17 |
| textocr-val | texto de escena en ingles (TextOCR) | 55,13 | 54,37 | -0,76 |
| jawild-dev | rotulos japoneses (JaWildText) | 58,65 | 49,12 | -9,53 |
| bctr-dev | texto de escena en chino (BCTR) | 62,60 | 24,73 | -37,87 |
| photo-check | texto zh/ja renderizado sobre fotos reales (reservado) | 72,54 | 60,43 | -12,11 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB en ONNX, por lo que la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeno para que la GPU no sea el factor limitante.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo) y PaddleOCR como ecosistema de referencia; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de reconocimiento de linea.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BetterRecall-OCR-1.0-Lite | Reconocimiento de linea (PP-OCRv6_small afinado) | 27 | Apache 2.0 | ONNX | Optimizado para texto de pantalla; pierde precision en escenas zh/ja |
| PaddlePaddle/PP-OCRv6_small_rec | Reconocimiento de linea (modelo base) | no disponible | Apache 2.0 | PaddlePaddle | Mejor en escenas reales zh/ja; sin diacriticos vietnamitas en el diccionario |
| PaddleOCR PP-OCRv6 (otras variantes) | Reconocimiento de linea | no disponible | Apache 2.0 | PaddlePaddle | Familia de referencia; no se dispone de cifras comparativas en la informacion proporcionada |

## Limitaciones y advertencias

- No realiza deteccion de texto: requiere un modelo de deteccion separado que recorte las lineas antes de la inferencia.
- Rendimiento degradado en escenas reales en chino y japones: BCTR cae del 62,60 % al 24,73 % y JaWildText del 58,65 % al 49,12 % frente al modelo base. Si priman las fotos de carteles en zh/ja sobre el texto de pantalla, el autor recomienda usar el modelo original.
- En texto de escena en ingles (TextOCR) queda ligeramente por debajo del base (54,37 % frente a 55,13 %).
- En texto zh/ja renderizado sobre fotos reales tambien pierde precision (60,43 % frente a 72,54 %).
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni comportamiento fuera de los conjuntos evaluados; al ser un modelo de transcripcion, los errores se manifiestan como sustituciones de caracteres, no como texto inventado.
- Cobertura limitada a los 27 idiomas declarados; no se documenta soporte para otras escrituras.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de las fuentes y datasets citados si se redistribuyen derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0-Lite
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- PaddleOCR (repositorio y codigo de entrenamiento): https://github.com/PaddlePaddle/PaddleOCR
- TextOCR (Singh et al., 2021): https://textvqa.org/textocr/
- DOCCI (Onoe et al., 2024): https://google.github.io/docci/
- JaWildText: no disponible
- VinText (Nguyen et al., 2021): no disponible
- BCTR: no disponible
