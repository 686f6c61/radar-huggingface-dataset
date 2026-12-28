# AbrahamPJ/nightmare-upscalers

## Resumen

`AbrahamPJ/nightmare-upscalers` es un repositorio de modelos de superresolución de imagen (upscalers) recopilados por AbrahamPJ para la aplicación Nightmare Mobile (https://github.com/AbrahamPaulJ/nightmare-mobile). No es un modelo único, sino un paquete de cuatro ficheros de pesos agrupados: dos upscalers ESRGAN 4x (Remacri y UltraSharp) redistribuidos sin modificar desde sus fuentes originales, y tres variantes de WinkyUpscaler 2 Detailed x4 convertidas específicamente para la NPU de Qualcomm (QDSP/QNN).

El propósito es práctico: permitir que la app móvil descargue los modelos en un solo toque y los ejecute en el dispositivo. Los dos ESRGAN se ejecutan mediante el motor ggml de la app, mientras que los ficheros de WinkyUpscaler están compilados para el backend QAIRT 2.28 con pesos de 8 bits y activaciones de 16 bits, usando teselas de 192x192 píxeles. El tamaño total del repositorio es de 0,2 GB.

La relevancia es limitada respecto a modelos generativos de gran tamaño, pero es un ejemplo claro de despliegue de superresolución en chips de teléfono con NPU, un caso de uso cada vez más común para restauración y ampliación de imagen en local, sin enviar datos a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESRGAN (RRDB, 64nf, 23nb) para Remacri y UltraSharp; arquitectura no detallada para WinkyUpscaler 2 Detailed |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WinkyUpscaler: 8-bit pesos y 16-bit activaciones (QAIRT 2.28); Remacri y UltraSharp: pesos `.pth` sin cuantizar en el repositorio |
| Idiomas soportados | no disponible (tarea de imagen, sin componente de texto) |
| Licencia | Per-file: CC BY-NC-SA 4.0 para Remacri y UltraSharp; Apache 2.0 para WinkyUpscaler 2 Detailed |
| Formato de pesos | `.pth` (PyTorch) para Remacri y UltraSharp; `.bin` para las variantes QNN de WinkyUpscaler |

## Arquitectura y entrenamiento

Los upscalers Remacri (4x_foolhardy_Remacri) y UltraSharp (4x-UltraSharp) son modelos ESRGAN con arquitectura RRDB configurada con 64 características y 23 bloques residuales (64nf, 23nb), tal como indica la model card. Se distribuyen sin cambios respecto a las versiones de OpenModelDB y sus autores originales (foolhardy y Kim2091), con los hashes SHA-256 verificados por OpenModelDB. La model card destaca que conservan mejor la textura y el grano de película que los upscalers con eliminación de ruido.

WinkyUpscaler 2 Detailed x4, obra de Luca Castelli (zyromay), se distribuye en tres variantes compiladas para la NPU de Qualcomm con QAIRT 2.28, trabajando en teselas de 192x192 píxeles. Una variante está optimizada para Snapdragon 8 Gen 2 y posteriores, otra para el 8 Gen 1 y una tercera (`min`) para chips más antiguos con NPU. No se dispone de datos sobre el conjunto de entrenamiento, los tokens vistos ni si hubo ajuste por preferencias, ya que la tarea no lo requiere.

## Capacidades

- Superresolución de imagen 4x (aumento de resolución por un factor de 4) mediante ESRGAN.
- Preservación de textura y grano de película en Remacri y UltraSharp.
- Ejecución en el dispositivo mediante el motor ggml de la app Nightmare Mobile (Remacri y UltraSharp).
- Ejecución en la NPU de Qualcomm (WinkyUpscaler 2 Detailed) en chips Snapdragon 8 Gen 2, 8 Gen 1 y anteriores con NPU.
- Procesamiento por teselas de 192x192 píxeles en las variantes QNN.
- Tarea de imagen a imagen; no hay capacidades de texto, razonamiento, código, visión generativa ni tool calling.

## Casos de uso

- Restauración de fotos antiguas o de baja resolución en un teléfono: el usuario añade una imagen a la app; Remacri o UltraSharp la escalan 4x en local mediante ggml, conservando el grano de película y la textura sin recurrir a la nube.
- Ampliación de capturas de pantalla o miniaturas para redes sociales: WinkyUpscaler 2 Detailed en la NPU permite escalar en tiempo real sobre un Snapdragon 8 Gen 2 o posterior empleando teselas de 192x192 píxeles.
- Mejora de fondos de pantalla y avatares: el usuario escala una imagen a 4x y ajusta el nivel de detalle según el modelo elegido (Remacri conserva grano; UltraSharp tiende a bordes más definidos, según la comparación de la model card).
- Postprocesado de fotografía móvil antes de imprimir o archivar: las variantes ESRGAN permiten mejorar resolución sin conexión y sin enviar datos sensibles a servidores externos.
- Integración en pipelines de edición por lotes para colecciones de imágenes pequeñas: el motor ggml ejecuta los modelos `.pth` en escritorio o móvil, permitiendo procesar lotes sin GPUs dedicadas.
- Generación de recursos de videojuego o arte 2D de baja poligonización que necesita reescalado: el 4x de los modelos es útil para reescalar sprites o texturas de baja resolución con preservación de detalle.
- Demostración y evaluación de cuantización 8-bit para NPU: los ficheros QNN de WinkyUpscaler (con hashes verificables) sirven como ejemplo reproducible de conversión con QAIRT 2.28 para otros desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; los `.pth` de Remacri y UltraSharp pesan aproximadamente 67 MB y 66,96 MB respectivamente, y las variantes QNN binarias entre 12,5 MB y 17,7 MB, lo que indica un modelo compacto apto para ejecución en dispositivo.
- GPU recomendadas: no disponible en la documentación; los `.pth` ESRGAN suelen ejecutarse en GPU consumer de gama media, aunque no se facilitan métricas específicas.
- Cabe en GPU consumer: sí previsiblemente, dado el tamaño de los ficheros y la arquitectura RRDB 64nf/23nb; las variantes QNN están orientadas a NPU de Snapdragon 8 Gen 2, 8 Gen 1 y anteriores con NPU.
- Opciones de despliegue: motor ggml de Nightmare Mobile, backend QAIRT 2.28 para las variantes `.bin`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponible; la card indica que se probó en un Galaxy S25 Ultra (Snapdragon 8 Elite) sin dar cifras concretas.

## Comparativa con modelos similares

| Modelo | Factor de escala | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Remacri (4x_foolhardy_Remacri) | 4x | ESRGAN RRDB 64nf/23nb | CC BY-NC-SA 4.0 | Hugging Face (FacehugmanIII) y OpenModelDB |
| UltraSharp (4x-UltraSharp) | 4x | ESRGAN RRDB 64nf/23nb | CC BY-NC-SA 4.0 | Hugging Face (Kim2091) y OpenModelDB |
| WinkyUpscaler 2 Detailed x4 | 4x | no detallada (conversión QNN) | Apache 2.0 | GitHub (zyromay/WinkyUpscaler-2) |
| Otros upscalers ESRGAN (p. ej. ESRGAN estándar) | 4x | RRDB | variable | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Los modelos Remacri y UltraSharp están bajo CC BY-NC-SA 4.0: prohibido el uso comercial sin permiso y con obligación de compartir igual, atribuyendo a foolhardy y Kim2091. El repositorio no cambia esas condiciones.
- Solo los ficheros de WinkyUpscaler 2 Detailed son Apache 2.0; aplicar esa licencia a todo el repo sería un error.
- Las variantes QNN de WinkyUpscaler están verificadas en un Galaxy S25 Ultra (8 Elite); los ficheros para 8 Gen 1 y chips anteriores cargaron y se ejecutaron en ese dispositivo, pero no se han probado en sus propios chips, por lo que su comportamiento real es incierto.
- No hay datos de benchmarks ni de calidad subjetiva publicados; la afirmación de "preservan mejor textura y grano" no está cuantificada.
- Los modelos son de superresolución 4x; no escalan por otros factores ni hacen eliminación de ruido (más allá de lo inherente a ESRGAN).
- No hay soporte multilingüe ni de texto al ser tareas de imagen.
- La redistribución de ficheros `.pth` sin modificar de terceros exige mantener la atribución y los hashes; cualquier alteración invalidaría la comprobación de integridad.
- La licencia "per-file" puede confundir a herramientas automáticas de cumplimiento: hay que revisar archivo por archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-upscalers
- Repositorio Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- 4x-Remacri en OpenModelDB: https://openmodeldb.info/models/4x-Remacri
- 4x-UltraSharp en OpenModelDB: https://openmodeldb.info/models/4x-UltraSharp
- Fuente original de Remacri: https://huggingface.co/FacehugmanIII/4x_foolhardy_Remacri
- Fuente original de UltraSharp: https://huggingface.co/Kim2091/UltraSharp
- WinkyUpscaler 2 (GitHub): https://github.com/zyromay/WinkyUpscaler-2
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
