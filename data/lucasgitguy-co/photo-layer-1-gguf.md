# Lucasgitguy-co/Photo-Layer-1-GGUF

## Resumen

Photo-Layer-1-GGUF es la version en formato GGUF de Photo-Layer-1, un modelo de segmentacion y matting de imagenes desarrollado por Lucasgitguy-co. Su tarea no es la generacion de texto, sino la descomposicion de una imagen RGB en tres salidas: logits de matte (canal alfa), primer plano (foreground) y fondo (background). Con apenas 7.987.390 parametros (unos 8 millones), es un modelo muy compacto orientado a la extraccion de capas fotograficas en local.

El modelo es relevante por su tamano reducido y su licencia Apache 2.0, que permiten integrarlo en flujos de edicion de imagen sin dependencias de servicios en la nube. La model card advierte de un detalle critico: llama.cpp no puede ejecutar esta arquitectura, por lo que el GGUF no se carga con el runtime habitual de llama.cpp sino con el runtime propio del autor (`photo_runtime.py`), que opera sobre MLX.

La version GGUF se publico el 6 de diciembre de 2026 y actualizo dos dias despues. Segun el autor, los 228 tensores de este repositorio son identicos valor a valor al checkpoint original, de modo que los resultados del modelo base se aplican sin cambios a esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para matting y descomposicion de capas (detalles no disponibles) |
| Parametros totales | 7.987.390 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen RGB) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el repo base, MLX en variante aparte) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de describir el flujo de inferencia: `PhotoLayers(path)(rgb)` recibe un array MLX float32 con forma [batch, height, width, 3] en el rango 0..1 y devuelve logits de matte, primer plano y fondo. El repositorio incluye dos checkpoints entrenados (`local/` y `modal/`), lo que sugiere dos variantes de entrenamiento o despliegue. La documentacion de entrenamiento y ajuste fino se encuentra en el directorio `training/` del repositorio y en el repositorio de GitHub del autor.

No se especifican en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO (poco habituales en modelos de vision de este tipo). El autor menciona un proceso de calibracion documentado en `calibration/README.md` y herramientas propias (`lvw-calibrate`).

## Capacidades

- Segmentacion de imagenes y matting: genera un canal alfa (matte) a partir de una imagen RGB.
- Descomposicion en capas: produce primer plano y fondo separados, util para composicion fotografica.
- Entrada de imagen RGB en float32 normalizada en 0..1, con soporte de lotes (batch).
- Inferencia en MLX mediante el runtime `photo_runtime.py`.
- Carga de pesos GGUF a traves del paquete `gguf` dentro del mismo runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision.

## Casos de uso

- Eliminacion de fondos en fotografia de producto: el modelo genera el matte y el fondo separado, lo que permite sustituir el fondo manteniendo bordes finos en objetos como cabello o telas.
- Composicion y retoque fotografico: la salida de primer plano y fondo en capas independientes facilita el montaje en herramientas de edicion sin recortes manuales.
- Generacion de mascaras para pipelines de vision por computador: el matte puede alimentar etapas posteriores de segmentacion, deteccion o inpainting.
- Procesamiento por lotes en local: con unos 8 millones de parametros, el modelo cabe en memoria modesta y puede ejecutarse sobre lotes de imagenes en estaciones de trabajo sin GPU de gran capacidad.
- Previsualizacion de recortes en aplicaciones de diseno: la inferencia ligera permite integrar el matte en tiempo casi real dentro de editores.
- Investigacion en matting: al ser Apache 2.0 y con scripts de entrenamiento publicos, sirve como base para ajuste fino en dominios especificos (retrato, producto, etc.).

## Benchmarks y rendimiento

La model card no publica resultados numericos de benchmarks (como SAD, MSE o gradient error propios del matting) en la informacion disponible. El autor indica que, al ser los pesos identicos al checkpoint original, los resultados de la model card de Photo-Layer-1 se aplican a esta copia, pero esos valores no se incluyen en los datos proporcionados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja por el tamano del modelo (aproximadamente 8 millones de parametros, repo de 0,1 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU compatible con MLX (Apple Silicon) para el runtime oficial; en otras plataformas seria necesario adaptar el runtime, ya que llama.cpp no soporta esta arquitectura.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y equipos Apple con memoria unificada.
- Opciones de despliegue: runtime propio `photo_runtime.py` sobre MLX con el paquete `gguf`; llama.cpp no es compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Photo-Layer-1-GGUF | 7.987.390 | no aplica | Apache 2.0 | GGUF | Hugging Face |
| Alternativas de matting | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- llama.cpp no puede ejecutar esta arquitectura; el GGUF requiere el runtime MLX del autor, lo que limita su portabilidad fuera de entornos Apple.
- Es un modelo exclusivamente de vision: no procesa texto ni mantiene conversaciones.
- No se documentan en la informacion disponible los sesgos del dataset de entrenamiento ni su comportamiento en dominios distintos al fotografico.
- Riesgo de artefactos en bordes complejos (cabello, transparencias, movimiento) inherente al matting; no se aportan metricas que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio de GitHub y de la calibracion asociada.
- El modelo tiene muy pocas descargas (130) y ningun like, por lo que su validacion por la comunidad es practicamente nula.
- La model card esta en ingles y no detalla la composicion del dataset ni el proceso de evaluacion, lo que dificulta auditar su calidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Photo-Layer-1-MLX
- Repositorio de codigo y entrenamiento: https://github.com/Gitguy268/photo-layer-model
- Herramientas de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Scripts de verificacion: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
