# fastforks/anycalib-pinhole-fp16

## Resumen

anycalib-pinhole-fp16 es una conversión a FP16 del modelo AnyCalib (variante pinhole), un modelo de calibración de cámara desarrollado por Tirado-Garín y Civera y presentado en ICCV 2025. AnyCalib estima los parámetros intrínsecos de una cámara a partir de una única imagen, sin necesidad de patrones de calibración ni de múltiples vistas, lo que lo convierte en una herramienta relevante para pipelines de visión por computador donde la calibración tradicional resulta impractical.

Esta ficha corresponde a una conversión no oficial realizada por el usuario fastforks, que transforma los pesos originales en PyTorch (.pt) a un checkpoint FP16 en formato safetensors, reduciendo el tamaño de descarga de 1281,20 MB a 644,13 MB sin reentrenamiento. El conversor preserva los buffers de normalización de imagen y los embeddings posicionales en precisión completa. La validación reportada por el autor de la conversión indica que ambos ficheros producen tensores y salidas de referencia idénticos bit a bit en una RTX 5060 Ti.

No se trata de un modelo de lenguaje, sino de un modelo de visión especializado en calibración geométrica. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa en la model card proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para calibración de cámara, variante pinhole) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica, modelo de visión) |
| Tipos de cuantización | FP16 (conversión desde checkpoint original en precisión completa) |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint original en .pt) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de AnyCalib. Se sabe que el modelo original fue publicado por Tirado-Garín y Civera en ICCV 2025 y que la variante "pinhole" está orientada a la estimación de parámetros intrínsecos de cámaras con modelo de proyección pinhole. El checkpoint original se distribuye como `anycalib_pinhole.pt` en el repositorio GitHub del autor.

La conversión realizada por fastforks no implica reentrenamiento: se limita a convertir matrices seleccionadas a FP16 y a empaquetar los pesos en safetensors. Los buffers de normalización de imagen (`backbone.image_mean`, `backbone.image_std`) y los embeddings posicionales se mantienen en precisión completa para preservar la fidelidad numérica. El proceso de conversión es reproducible mediante los scripts `flatten_checkpoint.py` y `convert_fp16.py`, que requieren únicamente torch, NumPy y safetensors. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes procesadas, ni sobre el uso de técnicas de ajuste fino.

## Capacidades

- Estimación de parámetros intrínsecos de cámara (calibración pinhole) a partir de una única imagen.
- Calibración sin patrón: no requiere tableros de ajedrez ni objetos de calibración conocidos.
- Ejecución en precisión FP16 en GPU CUDA, con salidas idénticas bit a bit respecto al checkpoint original según la validación del conversor.
- Compatible con el ecosistema FastForks (librería `fastforks`), que permite seleccionar este checkpoint en una descarga CUDA FP16.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, que no aplican a un modelo de visión de este tipo.

## Casos de uso

- Calibración automática en pipelines de fotogrametría y reconstrucción 3D: el modelo permite obtener los intrínsecos de una cámara a partir de una sola imagen, eliminando la necesidad de capturar un patrón de calibración antes de iniciar la reconstrucción.
- Procesamiento de vídeo en tiempo real: al ejecutarse en FP16 sobre GPU CUDA, puede integrarse en sistemas de captura donde la calibración debe estimarse por fotograma o por escena sin intervención manual.
- SLAM y odometría visual: la estimación de intrínsecos por imagen sirve como inicialización o refinamiento en sistemas donde la cámara puede cambiar de configuración (zoom, enfoque) durante la sesión.
- Realidad aumentada y mezcla de imágenes: conocer los intrínsecos de la cámara permite proyectar elementos virtuales de forma coherente sobre imágenes capturadas con dispositivos cuya calibración no está documentada.
- Análisis forense de imágenes: estimar los parámetros de la cámara que capturó una imagen permite inferir características del dispositivo y apoyar tareas de verificación.
- Integración en herramientas de visión por computador de código abierto: al estar bajo licencia Apache-2.0 y en formato safetensors, puede incorporarse en pipelines de investigación y producción sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada por el autor de la conversión es la equivalencia bit a bit entre el checkpoint original y el convertido en una RTX 5060 Ti, con 399 tensores en modo portable (1 llamada de referencia) y 400 tensores en modo kernels (2 llamadas de referencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint FP16 ocupa 644,13 MB en disco, por lo que la VRAM necesaria será del orden de 1-2 GB incluyendo activaciones, aunque no se proporciona una cifra oficial.
- GPU recomendadas: la validación se realizó en una RTX 5060 Ti; no se especifican otras GPU.
- Cabe en GPU consumer: sí, según la validación en RTX 5060 Ti.
- Opciones de despliegue: librería `fastforks` (selección del checkpoint en descarga CUDA FP16); el checkpoint original se usa en precisión completa. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de calibración de cámara con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de error del modelo.
- El modelo está especializado en la variante pinhole; no se dispone de información sobre su comportamiento con otros modelos de proyección (fisheye, omnidireccional).
- La conversión a FP16 puede introducir diferencias numéricas en casos no cubiertos por la validación reportada (que se limita a dos modos y a una GPU concreta).
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del publicador original y el fichero NOTICE de atribución y cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre el dataset de entrenamiento, lo que limita la evaluación de posibles sesgos de dominio.
- El autor de la conversión no es el autor original del modelo; para usos críticos se recomienda verificar el SHA-256 del checkpoint original contra `base_model_sha256` en `config.json`.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/anycalib-pinhole-fp16
- Repositorio original de AnyCalib: https://github.com/javrtg/AnyCalib
- Pesos originales: https://github.com/javrtg/AnyCalib/releases/download/v1.0.0/anycalib_pinhole.pt
- Términos del publicador: https://github.com/javrtg/AnyCalib/blob/027a8497d893f4b2596f23d6324c05e4b81064ed/README.md
- Herramientas de conversión: https://github.com/kleinicke/fastforks/tree/0df5e5ad76b7e41f8529c0979dfc5cc8d67a61f9/tools
