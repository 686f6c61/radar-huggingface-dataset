# Lucasgitguy-co/Photo-Layer-1-MLX

## Resumen

Photo-Layer-1-MLX es la conversión al framework MLX (Apple Silicon) de Photo-Layer-1, un modelo de segmentación de imágenes especializado en matting y descomposición en capas (image layers). Lo desarrolla Lucasgitguy-co y se publica bajo licencia Apache 2.0. El modelo no es un transformer generativo de lenguaje, sino una red de segmentación de imágenes cuya tarea es separar una fotografía en máscara alfa (matte), primer plano (foreground) y fondo (background) a partir de una imagen RGB.

El repositorio contiene los pesos en formato safetensors nativo de MLX y un runtime propio (`photo_runtime.py`) que ejecuta la red completa dentro del ecosistema MLX. La entrada es un array MLX float32 con forma [batch, height, width, 3] en el rango 0..1, y la salida son logits de matte, primer plano y fondo. El tamaño total del repositorio es de aproximadamente 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia local en hardware Apple.

Es relevante porque demuestra un patrón de portabilidad de modelos de visión a MLX con verificación numérica frente al original en PyTorch (`validation.json`), y porque advierte explícitamente de que llama.cpp no puede ejecutar esta arquitectura, lo que lo diferencia de la ruta habitual de despliegue GGUF/llama.cpp para modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación/matting de imágenes (arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se mencionan exportaciones GGUF, pero sin detallar tipos) |
| Idiomas soportados | no disponible (no aplica a la tarea de segmentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF (carga mediante el runtime propio, no llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (capas, tipo de backbone ni número de parámetros). Lo que sí se documenta es la interfaz de ejecución: `PhotoLayers(path)(rgb)` recibe un array MLX float32 [batch, height, width, 3] normalizado en 0..1 y devuelve tres salidas: logits de matte, foreground y background. El repositorio incluye dos checkpoints entrenados, uno en `local/` y otro en `modal/`, lo que apunta a dos variantes de entrenamiento o despliegue.

Sobre el entrenamiento, la model card remite a `training/` para la explicación del proceso y a `calibration/README.md` para la calibración aplicable a este repositorio, con la herramienta `lvw-calibrate` como soporte. No se especifican el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con preferencias; esos datos no están disponibles en la información proporcionada. La innovación destacable es la portabilidad a MLX con validación numérica frente al modelo PyTorch original mediante `validation.json`.

## Capacidades

- Matting de imágenes: genera una máscara alfa (matte) a partir de una imagen RGB de entrada.
- Descomposición en capas: produce primer plano y fondo separados, útil para edición por capas.
- Segmentación de imágenes: pipeline declarado como `image-segmentation`.
- Inferencia en MLX: ejecución nativa en Apple Silicon mediante el runtime incluido.
- Carga de pesos GGUF: los ficheros GGUF se cargan a través del mismo runtime (requiere el paquete `gguf`).
- Verificación de exportaciones: `validation.json` compara cada exportación con el modelo PyTorch original.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Edición fotográfica por capas: separar sujeto y fondo para recomponer la imagen en herramientas de retoque; el modelo devuelve foreground y background de forma conjunta, lo que simplifica el flujo.
- Recorte automático de producto en e-commerce: generar máscaras alfa limpias para catálogos, con inferencia local en Macs del equipo de diseño.
- Sustitución de fondos en vídeo o foto fija: usar el matte para componer sobre nuevos fondos sin trabajo manual de selección.
- Previsualización en dispositivos Apple: al estar en MLX, permite prototipar la segmentación directamente en un Mac sin depender de CUDA.
- Pipeline de generación de assets: integrar la descomposición en capas en un flujo que produzca capas editables para diseño gráfico.
- Validación cruzada de exportaciones: usar `validation.json` y el runtime para comprobar que los pesos MLX y GGUF reproducen el comportamiento del modelo PyTorch antes de desplegar.
- Investigación en portabilidad de modelos de visión: servir como referencia de cómo portar una red de matting a MLX manteniendo paridad numérica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona `validation.json` como comparación de cada exportación con el modelo PyTorch, sin cifras de métricas de matting (como SAD, MSE o IoU) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa unos 0,1 GB, lo que sugiere un modelo pequeño que cabría con holgura en memoria unificada de Apple Silicon.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M1, M2, M3, M4); no se documentan requisitos para GPU NVIDIA.
- GPU de consumo: previsiblemente cabe en cualquier Mac con memoria unificada suficiente, aunque no se publican cifras oficiales de memoria mínima.
- Opciones de despliegue: runtime propio `photo_runtime.py` sobre MLX; carga de pesos GGUF mediante el paquete `gguf`. llama.cpp no puede ejecutar esta arquitectura según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo-Layer-1-MLX | Matting y capas | MLX | Apache 2.0 | Hugging Face (este repo) |
| Photo-Layer-1 | Matting y capas | PyTorch (original) | Apache 2.0 | Hugging Face |
| Photo-Layer-1-GGUF | Matting y capas | GGUF (runtime propio) | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos de matting comparables (parámetros, contexto o rendimiento) en la documentación proporcionada; por tanto, la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La arquitectura no es ejecutable en llama.cpp, lo que descarta la ruta de despliegue más común para pesos GGUF.
- No se documentan sesgos conocidos ni evaluación de robustez en distintos tipos de imagen; no disponible.
- Riesgo de artefactos en el matte en bordes finos, pelo o transparencias, habitual en modelos de matting, aunque no se cuantifica en la información disponible.
- No hay datos sobre resolución de entrada soportada, generalización a dominios distintos del entrenamiento ni rendimiento en imágenes de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los checkpoints incluidos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.
- El runtime requiere el paquete `gguf` para cargar los ficheros GGUF; sin él, esa vía de carga no funciona.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-GGUF
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/photo-layer-model
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
