# leogaudin/scratch-removal-mlx

## Resumen

`leogaudin/scratch-removal-mlx` es un paquete de pesos en formato MLX (Apple Silicon) que reúne dos redes convolucionales para restauración de fotografías antiguas: un detector de arañazos procedente de *Bringing Old Photos Back to Life* (Microsoft, MIT) y un modelo de inpainting LaMa (Samsung Research, Apache-2.0) que rellena las zonas detectadas. Lo publica el desarrollador leogaudin el 24 de diciembre de 2026 como componente del proyecto OpenRestore, con un tamaño de repositorio de 0,2 GB y pesos en float16.

El pipeline resuelve la eliminación de arañazos y grietas en escaneos de fotografía analógica: primero detecta las zonas dañadas y después las reconstruye. Su relevancia es de nicho pero técnica: ofrece una conversión lista para usar en macOS (Apple Silicon) de dos modelos académicos conocidos, con un detector ejecutado a tres resoluciones (256, 384 y 512 píxeles en el lado corto) más sus respectivas versiones espejadas, exigiendo que las seis salidas coincidan con más del 90 % de confianza para marcar un arañazo.

No se proporciona información sobre idiomas soportados, número de parámetros, contexto ni benchmarks; es un modelo de imagen a imagen, no de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos redes convolucionales: detector de arañazos de Bringing Old Photos Back to Life y LaMa (big-lama) para inpainting |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a imagen) |
| Tipos de cuantización | float16; batch normalisations plegadas en las convoluciones; canales en último eje (channels last) |
| Idiomas soportados | no disponible (no aplica; pipeline de imagen) |
| Licencia | MIT (detector) y Apache-2.0 (LaMa); etiqueta `other` con nombre `mit-and-apache-2.0` |
| Formato de pesos | formato MLX (librería `mlx`), float16 |

## Arquitectura y entrenamiento

El paquete contiene dos redes en un mismo fichero: `detector.*`, el detector de arañazos de *Bringing Old Photos Back to Life* de Microsoft (licencia MIT), y `fill.*`, LaMa en variante big-lama de Samsung Research (licencia Apache-2.0), encargado de rellenar los huecos marcados por el detector. No se aportan detalles sobre la arquitectura interna (capas, convoluciones, receptores), número de parámetros ni datos de entrenamiento originales de ambos modelos.

La conversión a MLX se realizó con `scripts/convert_scratch_models.py` del repositorio OpenRestore. Los pesos están en float16 con canales en el último eje y las normalizaciones por lotes plegadas en las convoluciones previas. Frente a las redes originales en 32 bits, la diferencia media es de 0,0002 para el detector y 0,0003 para el rellenador (escala 0-1), lo que indica una pérdida numérica mínima.

El procedimiento de inferencia del detector combina tres tamaños de entrada (256, 384 y 512 píxeles en el lado corto) y sus versiones espejadas; un píxel solo se considera arañazo si las seis salidas superan el 90 % de confianza. El autor advierte que, ejecutado solo a un tamaño, el detector también marca gafas, cables, perlas y bordes de ropa, motivo del ensamblado multi-escala.

## Capacidades

- Detección de arañazos y grietas en fotografías antiguas escaneadas (pipeline image-to-image).
- Inpainting de las zonas detectadas mediante LaMa (big-lama) para reconstruir la imagen.
- Ensamblado multi-escala y multi-orientación del detector (256, 384, 512 px; original y espejado) con umbral de confianza del 90 %.
- Ejecución nativa en Apple Silicon mediante MLX y macOS.
- Integración con la librería de Swift `OpenRestoreKit/Sources/Scratches`.
- No dispone de texto, visión comprensiva, tool calling, agentes ni capacidades multilingües: es un pipeline de imagen a imagen.

## Casos de uso

- Restauración de archivo fotográfico: digitalizar colecciones de negativos o copias en papel y eliminar arañazos de forma automática antes de catalogarlas, usando el detector multi-escala y el inpainting de LaMa.
- Aplicaciones de edición fotográfica en macOS: integrar los pesos MLX en una app nativa de Apple Silicon mediante `OpenRestoreKit` para ofrecer limpieza de arañazos en local, sin subir imágenes a la nube.
- Digitalización de álbumes familiares: procesar lotes de fotos antiguas con GPU integrada de Mac, eliminando grietas y arañazos de forma masiva con bajo consumo de memoria (pesos float16 y repo de 0,2 GB).
- Preprocesado para OCR o reconocimiento facial histórico: retirar arañazos que interfieren en etapas posteriores de análisis de imagen antes de aplicar modelos de segmentación o clasificación.
- Prototipado de investigación en restauración: reutilizar la conversión MLX del detector y de LaMa como base para experimentos comparativos de detección de daños y reconstrucción.
- Desarrollo de herramientas open source para museos y archivos: al estar bajo MIT + Apache-2.0, se puede incorporar en aplicaciones de gestión documental con requisitos de licencia permisiva.
- Integración en flujos de escaneado profesional: automatizar la detección y reparación de daños en un pipeline de escaneo con salida a TIFF/PNG antes de la entrega al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la fidelidad numérica de la conversión: diferencia media de 0,0002 en el detector y 0,0003 en el rellenador frente a los modelos originales en 32 bits, en una escala de 0 a 1.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (macOS), por uso de la librería MLX.
- Repositorio de 0,2 GB y pesos float16, por lo que la memoria necesaria para cargar ambos modelos es del orden de centenares de megabytes, más las activaciones según la resolución de entrada (256-512 px en el lado corto). VRAM exacta no disponible.
- GPU recomendadas: no se especifican; está pensado para GPU integrada de Apple Silicon (chips M-series) y no para NVIDIA A100/H100/RTX.
- Cabe en equipos consumer de Apple; no se documenta ejecución en GPU de NVIDIA ni en CPU genérica.
- Opciones de despliegue: MLX en macOS (Python y Swift, vía OpenRestoreKit).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño/contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `leogaudin/scratch-removal-mlx` | Detector de arañazos + LaMa en MLX | 0,2 GB repo; float16 | MIT + Apache-2.0 | Hugging Face, macOS/Apple Silicon |
| Bringing Old Photos Back to Life (Microsoft) | Detector + restauración en PyTorch original | no disponible | MIT | Repositorio GitHub oficial |
| LaMa / big-lama (Samsung Research) | Inpainting | no disponible | Apache-2.0 | Repositorio GitHub oficial |
| OpenRestore | Aplicación/kit que usa estos modelos | no disponible | no disponible | Repositorio GitHub |

La alternativa directa es usar ambas redes originales en PyTorch; la de este paquete está optimizada para MLX en Apple Silicon y con fidelidad numérica verificada frente a las redes en 32 bits.

## Limitaciones y advertencias

- El detector, ejecutado a una sola escala, marca falsos positivos en gafas, cables, perlas y bordes de ropa; solo el ensamblado multi-escala a seis salidas con umbral del 90 % lo evita, con el coste computacional asociado.
- Es un pipeline específico de arañazos y grietas; no cubre otros daños (desenfoque, manchas, pérdida de color) salvo lo que resuelva el inpainting de LaMa.
- Solo funciona en macOS/Apple Silicon por depender de MLX; no se documenta ejecución en CUDA ni en entornos Linux/Windows.
- No hay datos sobre sesgos, idiomas (no aplica), benchmarks o rendimiento medido; cualquier uso en producción debe validarse con datos propios.
- Riesgo de alucinación en el rellenado: LaMa reconstruye contenido plausible, no recupera el original, en zonas grandes puede inventar texturas.
- Licencia compuesta MIT + Apache-2.0; ambos permiten uso comercial con atribución y avisos de copyright, pero debe conservarse el archivo `LICENSE` con ambas licencias.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta; es un paquete recién creado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/leogaudin/scratch-removal-mlx
- Repositorio OpenRestore: https://github.com/leogaudin/openrestore
- Bringing Old Photos Back to Life (Microsoft): https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life
- LaMa (Samsung Research): https://github.com/advimman/lama
