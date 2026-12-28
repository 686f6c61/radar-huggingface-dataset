# meotian/adyge-nano-ocr

## Resumen
AdygeNanoOCR es un modelo OCR compacto desarrollado por el usuario meotian para reconocer texto impreso en cirílico circasiano, concretamente en cabardino-circasiano (kbd) y adigué (ady). Resuelve un problema muy específico y poco cubierto: la digitalización de libros escaneados en lenguas circasianas, y lo hace con un modelo de apenas 3,9 MB que se ejecuta en CPU mediante ONNX cuantizado a int8.

Técnicamente es una red CTC con vocabulario de 92 entradas (91 caracteres más el token blank) que toma como entrada una imagen de línea en escala de grises normalizada a 48 px de alto y anchura variable, y devuelve texto mediante decodificación greedy. La arquitectura combina DSConv en tres etapas, una BiGRU con dimensión oculta de 160 y una proyección lineal final a 92 clases.

La relevancia radica en su eficiencia y en el nicho que cubre: ocupación mínima (menos de 4 MB en disco), ejecución sin GPU y un CER agregado del 1,16 % en el conjunto de evaluación publicado por el propio autor. Es un modelo recién publicado (28 de diciembre de 2026), sin descargas ni likes todavía en Hugging Face.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + BiGRU + CTC (DSConv x3, BiGRU 160x2, capa lineal 92) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable: entrada de imagen de línea de altura 48 px y anchura arbitraria |
| Tipos de cuantización | int8 (por defecto, 3,85 MB) y fp32 (3,93 MB); también se distribuye checkpoint PyTorch `.pth` |
| Idiomas soportados | kbd (cabardino-circasiano) y ady (adigué) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8 y fp32) y `.pth` de PyTorch |

## Arquitectura y entrenamiento
El modelo sigue un pipeline clásico de OCR de líneas: tres bloques de convolución con DSConv extraen mapa de características de la imagen en escala de grises, una BiGRU bidireccional con 160 unidades por sentido modela la secuencia temporal y una capa lineal proyecta a 92 clases (91 símbolos del diccionario más blank), sobre las que se aplica pérdida y decodificación CTC greedy. El diccionario `dict.txt` contiene las letras del calendario circasiano con ambos registros, la palochka `Ӏ`, dígitos y puntuación.

Los datos de entrenamiento no están detallados en la información disponible: se menciona un conjunto basado en escaneos de libros a 300 dpi en gris o blanco y negro, con una única obra en adigué, pero no se indica número de páginas, tokens ni composición exacta. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación; el entrenamiento es puramente supervisado sobre pares imagen-línea y transcripción.

## Capacidades
- Reconocimiento OCR de líneas de texto impreso en cabardino-circasiano y adigué.
- Salida de texto en sistema cirílico circasiano, incluyendo mayúsculas, minúsculas, la palochka y signos de puntuación.
- Procesamiento de páginas de PDF completo mediante la utilidad de línea de comandos incluida (`python -m adygenanoocr`), con selección de rango de páginas y archivo de salida.
- Segmentación de líneas opcional mediante Tesseract con idioma `kbd` o, en su defecto, mediante un perfil de proyección integrado.
- Inferencia en CPU con `onnxruntime`, sin requisito de GPU.
- No soporta: visión general, generación de texto libre, razonamiento, código, tool calling, agentes, traducción ni OCR de manuscritos, fotografías o carteles.

## Casos de uso
- Digitalización retrospectiva de fondos editoriales circasianos: el pipeline parte de PDF con capa de texto o de imágenes a 300 dpi, segmenta líneas y devuelve un `.txt` por libro; el tamaño del modelo permite procesar volúmenes completos en CPU sin aprovisionar GPU.
- Archivística y bibliotecas con colecciones en lenguas del Cáucaso: permite obtener texto plano de libros impresos del siglo XX con un CER declarado del 1,16 % en el conjunto de evaluación, suficiente como borrador para catalogación y búsqueda.
- Investigación lingüística de corpus: investigadores de adigué y cabardino pueden generar transcripciones preliminares de obras descatalogadas con una herramienta de 4 MB desplegable en cualquier equipo.
- Integración en flujos de digitalización con revisión humana: el aviso de que no sustituye la corrección editorial encaja con un flujo de poseer borrador acordado y pasar la corrección por revisores nativos.
- Aplicaciones educativas o divulgativas en formato distribuible: el tamaño de 3,85 MB permite incrustar la inferencia ONNX en aplicaciones de escritorio o servidores modestos sin dependencias pesadas.
- Automatización de pruebas de corpus: el script de benchmark incluido puede servir como regresión continua para validar nuevas versiones del modelo frente a las 12 páginas y 23 016 símbolos de referencia.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre 12 páginas de 3 libros (23 016 símbolos), tomando como referencia el texto embebido de los propios PDF; segmentación con Tesseract `kbd`.

| Obra | Idioma | Páginas | CER | WER |
|---|---|---:|---:|---:|
| Адыгэ литературэм и тхыдэ, т. 3 | kbd | 4 | 0,67 % | 4,9 % |
| Адыгэ нарт лӀыхъужьищ, т. 2 (fuera de entrenamiento) | kbd | 4 | 2,18 % | 9,9 % |
| Адыгэ литературэр. Кн. 1 | ady | 4 | 0,50 % | 5,4 % |
| Total | | 12 | 1,16 % | 6,7 % |

Adicionalmente, el autor reporta aproximadamente un 3 % de CER y un 20 % de WER cuando se sustituye la segmentación de Tesseract por el perfil de proyección interno, y aproximadamente un 0,3 % de CER sobre escaneos del mismo tipo que los usados en entrenamiento.

## Requisitos de hardware
- No requiere GPU: el modelo está diseñado para ejecutarse en CPU con `onnxruntime`.
- Huella de disco: 3,85 MB (int8) o 3,93 MB (fp32); la memoria RAM de trabajo queda dominada por dependencias (`onnxruntime`, `pymupdf`, `pillow`, `numpy`) y el tamaño de las páginas rasterizadas a 300 dpi.
- Recomendado: CPU moderna con instrucciones AVX2; la latencia depende más de la rasterización y no hay cifras de throughput publicadas en la información disponible.
- Cualquier GPU de consumo es innecesaria, aunque la inferencia puede ejecutarse en ONNX Runtime con proveedor CUDA si estuviera disponible.
- Despliegue: `onnxruntime` con el paquete Python `adygenanoocr` (instalable con `pip install .` y comando `adyge-nano-ocr`). No se documenta soporte oficial para vLLM, TGI, llama.cpp ni Ollama (`ollama` no es una vía válida al no ser un modelo de lenguaje generativo).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | CER reportado |
|---|---|---|---|---|---|
| AdygeNanoOCR | OCR CTC (ONNX, int8) | 3,85 MB | kbd, ady | Apache-2.0 | 1,16 % (propio) |
| Tesseract `kbd.traineddata` | OCR clásico LSTM | no disponible | kbd (incluido en pipeline como segmentador y referencia) | Apache-2.0 | el autor indica que el modelo propio mejora aproximadamente de un 1 % a un 3 % según segmentación |
| Modelos OCR generales (p. ej. Tesseract cirílico estándar, PaddleOCR cirílico) | OCR genérico | cientos de MB | cirílico amplio | Apache-2.0 / MIT según variante | sin datos comparativos publicados para kbd/ady en la información disponible |

No hay datos de comparación numérica frente a otros modelos específicos para circasiano en la información proporcionada; la única referencia es la del propio autor de Tesseract como segmentador y comparativa cualitativa.

## Limitaciones y advertencias
- Solo cubre texto impreso de libros escaneados a 300 dpi en gris o blanco y negro; manuscritos, letreros, fotografías o recibos quedan fuera de su dominio.
- Sensible al contraste: requiere líneas normalizadas (el pipeline aplica `autocontrast` de forma automática).
- Líneas extremadamente anchas (más de aproximadamente 1500 px con altura 48 px) rinden peor; se desaconseja comprimir la línea y se recomienda rasterizar a 300 dpi.
- La cobertura del adigué es parcial (una sola obra en entrenamiento) frente a un cabardino-circasiano mejor cubierto.
- No está diseñado para validación editorial final: nombres propios raros, guiones de partición y notas al pie pueden presentar errores.
- El pipeline no soporta maquetación en dos columnas ni diagramas complejos; los versos pueden procesarse verso a verso.
- Riesgo de alucinación bajo en el sentido generativo (es un OCR discriminativo), pero puede producir inserciones corruptas puntuales en tramos degradados; no se han hallado datos de sesgo ni evaluaciones independientes.
- Licencia Apache-2.0 permite uso comercial; conviene conservar aviso de copyright y licencia según los términos del propio texto.
- Repositorio recién publicado con cero descargas y cero likes: no hay todavía validación independiente de las cifras.

## Enlaces
- Hugging Face: https://huggingface.co/meotian/adyge-nano-ocr
- Fichero de instrucciones para agentes (mencionado en la model card): AGENT_PROMPT.md en el repositorio
- Página de benchmark y resultados: benchmark/README.md y benchmark/results.json en el repositorio
- Ejemplo de página reconocida: demo/example_tom3_p20.txt en el repositorio
- No se han proporcionado enlaces adicionales a papers, blogs o demos en la información disponible.
