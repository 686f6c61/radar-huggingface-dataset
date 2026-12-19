# mittel/bafelier_PLaMo1

## Resumen

`bafelier_PLaMo1` es una aplicación de escritorio para Windows que realiza traducción de pantalla in situ: detecta el texto en inglés visible en una ventana, lo elimina mediante inpainting y dibuja la traducción al japonés en la misma posición, con un tamaño, color y tipografía similares a los originales. El repositorio, publicado por el usuario `mittel`, contiene el código de la aplicación (MIT) y los scripts de descarga de los modelos auxiliares, no los pesos del modelo de traducción en sí.

La traducción la realiza **PLaMo 3 Translate 0.8B** de Preferred Networks, un modelo de 0,8 mil millones de parámetros distribuido en formato GGUF con cuantización Q4_K_M y sujeto a la PLaMo Community License. El pipeline completo combina OCR (PP-OCRv6), segmentación de texto (Hi-SAM + Segment Anything ViT-B), inpainting (LaMa y MI-GAN) y el servidor de inferencia llama.cpp, todo orquestado desde una aplicación Python con interfaz PySide6.

Su relevancia radica en que demuestra un caso de uso práctico de extremo a extremo —traducción visual de pantalla— ejecutable en equipos Windows sin GPU dedicada (aunque el inpainting sobre fotografías requiere GPU para resultados de calidad), con un modelo de traducción pequeño y desplegable en local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la aplicación orquesta PLaMo 3 Translate 0.8B, PP-OCRv6, Hi-SAM/SAM ViT-B, LaMa y MI-GAN; la arquitectura interna de cada componente no se detalla en la model card) |
| Parámetros totales | 0,8 B (modelo de traducción PLaMo 3 Translate 0.8B); el resto de componentes no especifica parámetros |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) para el modelo de traducción; ONNX para PP-OCRv6, LaMa y MI-GAN |
| Idiomas soportados | Japonés (ja) y inglés (en) |
| Licencia | Código del repositorio: MIT. Modelo de traducción PLaMo 3 Translate 0.8B: PLaMo Community License. Componentes auxiliares: Apache-2.0, MIT y SIL OFL 1.1 |
| Formato de pesos | GGUF (traducción), ONNX (OCR e inpainting); los pesos no se incluyen en el repositorio (se descargan en el primer arranque) |

## Arquitectura y entrenamiento

El repositorio no publica detalles de entrenamiento del modelo de traducción ni de los componentes de visión. Lo que sí documenta es la arquitectura del pipeline de la aplicación:

1. **Captura y OCR**: PP-OCRv6 small (detección de texto) y medium (reconocimiento), en formato ONNX.
2. **Segmentación de texto**: Hi-SAM SAM-TS-B junto con Segment Anything ViT-B para separar las regiones de texto, incluyendo texto decorativo sobre fotografías.
3. **Eliminación del texto original**: inpainting con LaMa (ONNX) y MI-GAN.
4. **Traducción**: PLaMo 3 Translate 0.8B servido mediante llama.cpp (versiones CPU y Vulkan), en cuantización Q4_K_M.
5. **Renderizado**: dibujo del texto japonés con fuentes Noto Sans JP, Noto Serif JP, Dela Gothic One, M PLUS Rounded 1c, Klee One y Yusei Magic, ajustando posición, tamaño, color y estilo.

La aplicación selecciona automáticamente el dispositivo más rápido en el primer arranque (CUDA para NVIDIA, DirectML para otras GPU, CPU como alternativa). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se aplicó RLHF o DPO en ninguno de los modelos.

## Capacidades

- Traducción inglés a japonés de texto en pantalla, con superposición en la misma posición del original.
- Detección y reconocimiento de texto (OCR) en imágenes de pantalla.
- Eliminación de texto sobre imágenes mediante inpainting, incluido texto decorativo sobre fotografías (requiere GPU para buena calidad).
- Renderizado de texto japonés con múltiples fuentes y ajuste de estilo (tamaño, color, tipografía).
- Modo residente en la bandeja del sistema con atajo global Ctrl+Alt+T para activar y desactivar la traducción.
- Actualización dinámica: si el contenido de la ventana cambia (por ejemplo, al hacer scroll), las traducciones obsoletas se eliminan.
- Memoria de traducciones en SQLite (`cache/translations.sqlite`), desactivable con `--no-memory`.
- Ejecución en CPU, GPU NVIDIA (CUDA) u otras GPU (DirectML).
- Modo `--no-picture` para omitir la traducción de texto sobre fotografías en equipos sin GPU.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Lectura de documentación y software en inglés**: el usuario activa la traducción con Ctrl+Alt+T sobre una ventana de documentación o una interfaz en inglés y obtiene el texto en japonés superpuesto en su sitio, sin copiar y pegar manualmente.
- **Traducción de subtítulos o texto en vídeo**: al cambiar el contenido de la ventana (scroll o reproducción), la aplicación elimina las traducciones anteriores y traduce solo el texto nuevo, lo que permite seguir contenido en movimiento.
- **Localización de interfaces para usuarios japoneses**: permite a usuarios que no dominan el inglés operar aplicaciones de escritorio cuyo texto no está localizado, manteniendo el diseño visual original.
- **Traducción de material gráfico**: con GPU disponible, el pipeline Hi-SAM + LaMa/MI-GAN reemplaza texto decorativo sobre miniaturas y pósters, útil para revisar material promocional en inglés.
- **Entorno con restricciones de privacidad**: al ejecutarse en local con llama.cpp y modelos descargados una sola vez, no requiere enviar capturas de pantalla a servicios en la nube.
- **Equipos sin GPU dedicada**: con `--no-picture` y el servidor llama.cpp en CPU, la traducción y el OCR funcionan en cualquier PC con Windows 10 (2004 o posterior) u 11 y Python 3.12.
- **Integración en flujos de trabajo de escritorio**: el modo residente y el atajo global permiten usarlo como utilidad transversal mientras se trabaja con otras aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no se especifica cifra concreta. La model card indica que basta una GPU NVIDIA con 3 GB o más de memoria dedicada para el modo CUDA; el resto de GPU usan DirectML.
- **GPU recomendadas**: cualquier NVIDIA con 3 GB o más de VRAM para CUDA; otras GPU mediante DirectML. No se enumeran modelos concretos (A100, H100, RTX 4090, etc.).
- **CPU**: la traducción y el OCR funcionan en CPU; el inpainting sobre fotografías requiere GPU para calidad adecuada.
- **Almacenamiento**: el ZIP del ejecutable ocupa unos 2 GB; en el primer arranque se descargan unos 1,4 GB adicionales de modelos, fuentes y servidor de traducción.
- **Sistemas operativos**: Windows 10 (2004 o posterior) y Windows 11; Python 3.12 si se ejecuta desde código.
- **Opciones de despliegue**: ejecutable Windows autocontenido (`bafelier_PLaMo1-v1.1-win64.zip`) o ejecución desde Python con `python -m ot.app`; el servidor de traducción es llama.cpp (CPU y Vulkan).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otras herramientas de traducción de pantalla ni con otros modelos de traducción.

## Limitaciones y advertencias

- El modelo de traducción es pequeño (0,8 B), por lo que pueden producirse errores de contexto, según reconoce el propio autor.
- Solo cubre el par inglés-japonés; no se documenta soporte para otros idiomas.
- La licencia del modelo de traducción (PLaMo Community License) impone restricciones: el uso comercial, incluido el uso dentro de organizaciones, requiere registro previo en PFN; las empresas con ingresos superiores a 1.000 millones de yenes en el último ejercicio fiscal no pueden usarlo comercialmente sin una licencia adicional; y el texto traducido que se publique debe indicar que fue generado con PLaMo.
- La licencia MIT del repositorio cubre únicamente el código propio; los modelos, fuentes y programas descargados tienen licencias independientes (Apache-2.0, MIT, SIL OFL 1.1, PLaMo Community License).
- El ejecutable no está firmado, por lo que Windows puede mostrar un aviso de protección en el primer arranque.
- El inpainting de texto sobre fotografías requiere GPU; sin ella, el texto sobre imágenes no se traduce (o se deja intacto con `--no-picture`).
- La aplicación no está afiliada a Preferred Networks, Google, Meta, Samsung, Picsart ni PaddlePaddle.
- No se documentan sesgos conocidos ni tasas de alucinación del modelo de traducción.
- El repositorio no incluye los pesos; requiere conexión a internet en el primer arranque para descargarlos desde Hugging Face y GitHub, con verificación SHA-256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mittel/bafelier_PLaMo1
- Ejecutable Windows (v1.1): https://huggingface.co/mittel/bafelier_PLaMo1/resolve/main/exe/bafelier_PLaMo1-v1.1-win64.zip
- Releases en GitHub: https://github.com/mittel-miteru/bafelier_PLaMo1/releases/latest
- Modelo de traducción PLaMo 3 Translate 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Formulario de registro para uso comercial de PLaMo: https://forms.gle/mTL8tBLrMYXKNZD56
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PP-OCRv6 small (detección): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- PP-OCRv6 medium (reconocimiento): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Hi-SAM: https://github.com/ymy-k/Hi-SAM y https://huggingface.co/GoGiants1/Hi-SAM
- LaMa ONNX: https://huggingface.co/Carve/LaMa-ONNX
- MI-GAN: https://huggingface.co/andraniksargsyan/migan
- Fuentes de Google: https://github.com/google/fonts
