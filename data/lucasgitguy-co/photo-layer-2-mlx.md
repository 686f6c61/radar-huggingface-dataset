# Lucasgitguy-co/Photo-Layer-2-MLX

## Resumen

Photo-Layer-2-MLX es la conversión al framework MLX (Apple Silicon) del modelo Photo-Layer-2, un modelo de segmentación de imágenes especializado en matting y descomposición en capas (image layers). Lo desarrolla el autor independiente Lucasgitguy-co y resuelve el problema de separar una imagen RGB en tres componentes: la máscara alfa (matte), el primer plano (foreground) y el fondo (background), una tarea habitual en edición fotográfica, composición y pipelines de posproducción.

El modelo es una red de segmentación de imagen, no un modelo de lenguaje, por lo que no dispone de ventana de contexto, vocabulario ni capacidades de generación de texto. Su relevancia radica en que permite ejecutar la inferencia completa en hardware Apple mediante MLX, sin depender de PyTorch, y en que los pesos son idénticos valor a valor al checkpoint original, de modo que los resultados de calidad se mantienen sin cambios.

El repositorio ocupa 0,1 GB, contiene dos checkpoints entrenados (en los directorios `local/` y `modal/`) y se distribuye bajo licencia Apache 2.0. La arquitectura subyacente no se detalla en la información disponible; la model card solo indica que llama.cpp no puede ejecutar esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación de imagen para matting (detalles no disponibles) |
| Parametros totales | no disponible (240 tensores en 2 ficheros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (existe una variante GGUF en repo aparte) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe exportación GGUF en repo separado |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de que se trata de una red de segmentación que opera sobre tensores de entrada con forma `[batch, height, width, 3]` en rango 0..1 y devuelve logits de matte, foreground y background. El runtime `photo_runtime.py` implementa la red completa en MLX y expone la interfaz `PhotoLayers(path)(rgb)`. Los dos checkpoints entrenados se distribuyen en los directorios `local/` y `modal/`.

La conversión a MLX conserva los pesos del modelo original: los 240 tensores del repositorio son idénticos valor a valor al checkpoint de Photo-Layer-2 en el commit `55569ec`, y 28 de ellos se almacenan en orden de ejes distinto (convoluciones channels-last) por requisitos de MLX. El proceso de entrenamiento y las instrucciones de fine-tuning se documentan en el directorio `training/` del repo, y la calibración aplicable en `calibration/README.md`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste por preferencias.

## Capacidades

- Matting de imagen: genera una máscara alfa (matte) a partir de una imagen RGB de entrada.
- Descomposición en capas: produce simultáneamente primer plano (foreground) y fondo (background) separados.
- Segmentación de imagen: tarea declarada en el pipeline del repositorio (`image-segmentation`).
- Inferencia nativa en MLX sobre Apple Silicon, sin dependencia de PyTorch en tiempo de ejecución.
- Carga de pesos en formato GGUF mediante el mismo runtime (requiere el paquete `gguf`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general ni audio; su única modalidad de entrada es la imagen.

## Casos de uso

- Edición fotográfica con separación de sujeto: el modelo devuelve el matte y el foreground, lo que permite sustituir el fondo de un retrato o producto conservando bordes suaves en el pelo y detalles finos.
- Composición de capas en herramientas de diseño: al entregar foreground y background por separado, un editor puede reordenar o recolorear capas sin volver a segmentar manualmente.
- Preprocesado en pipelines de generación de imagen: la máscara alfa generada puede alimentar modelos de inpainting o de sustitución de fondo como entrada auxiliar.
- Automatización de catálogos de producto: procesar lotes de imágenes de e-commerce para aislar el producto sobre fondo transparente, ejecutando la inferencia en MLX sobre equipos Apple.
- Prototipado local en Mac: investigadores que trabajan en Apple Silicon pueden ejecutar el modelo completo en MLX sin montar un entorno CUDA ni PyTorch.
- Rotoscopia asistida en vídeo frame a frame: aplicar el matting por fotograma para generar máscaras temporales que después se refinan en la herramienta de composición.
- Validación de conversiones de formato: el runtime MLX admite pesos GGUF, lo que permite comprobar la equivalencia entre exportaciones dentro de un mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (métricas de matting como SAD, MSE o Grad/Conn) en la información disponible para este repositorio. La model card indica que, al ser los pesos idénticos al checkpoint original, los resultados publicados en la tarjeta de Photo-Layer-2 aplican sin cambios, pero no reproduce esas cifras.

La única verificación cuantitativa documentada es de equivalencia de pesos: los 240 tensores de los dos ficheros del repositorio coinciden valor a valor con el checkpoint original en el commit `55569ec`, con 28 tensores reordenados en ejes por las convoluciones channels-last de MLX.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,1 GB, por lo que la huella de pesos es muy reducida y la memoria vendrá dominada por las activaciones según la resolución de imagen de entrada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el runtime es MLX.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a esta exportación concreta; para CUDA habría que usar el checkpoint original en PyTorch.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no se especifican requisitos mínimos de memoria unificada.
- Opciones de despliegue: runtime propio `photo_runtime.py` sobre MLX; carga de GGUF con el paquete `gguf`. llama.cpp no puede ejecutar esta arquitectura según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de contexto estructural:

| Modelo | Tipo | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|
| Photo-Layer-2-MLX | Matting y capas | MLX | Apache 2.0 | Hugging Face |
| Photo-Layer-2 (original) | Matting y capas | PyTorch | Apache 2.0 | Hugging Face |
| Photo-Layer-2-GGUF | Matting y capas | GGUF | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros autores (por ejemplo, modelos de matting basados en SAM o en redes dedicadas) no está disponible en la información consultada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La arquitectura no es compatible con llama.cpp, lo que descarta ese ecosistema de despliegue.
- Solo se ha validado la ejecución en MLX; para otros backends debe usarse el checkpoint original.
- No se documentan sesgos, tasas de alucinación ni límites de resolución de imagen en la información disponible.
- El matting puede degradarse en imágenes con fondos de color similar al sujeto o con transparencias reales; no se aportan métricas que cuantifiquen este extremo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución correspondientes.
- El repositorio tiene un uso muy bajo (19 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que carece de validación comunitaria extensa.
- La model card no incluye instrucciones de instalación ni requisitos de versiones de MLX; es necesario consultar el repositorio de GitHub para el flujo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Photo-Layer-2-GGUF
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/photo-layer-2
- Herramientas de calibración: https://github.com/Gitguy268/lvw-calibrate
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
