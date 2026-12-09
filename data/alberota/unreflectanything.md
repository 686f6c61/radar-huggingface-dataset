# AlbeRota/UnReflectAnything

## Resumen

UnReflectAnything es un modelo de vision por computador para la eliminacion de reflejos especulares y brillos (specular highlights) en imagenes RGB, devolviendo una salida unicamente difusa. Lo desarrolla AlbeRota y se publica con licencia MIT. A diferencia de los modelos generativos de texto, es un modelo image-to-image especializado: recibe una imagen y produce una version limpia sin reflejos, trabajando tanto en escenas naturales de interior como en imagenes quirurgicas y endoscopicas.

La arquitectura combina un encoder DINOv3-L congelado (300 M de parametros) con un predictor de reflejos, un inpainter de tokens en el espacio latente y un decoder DPT que devuelve la imagen a espacio de pixeles. El modelo completo (v2) suma 566 M de parametros y opera a 896 x 896 pixeles. La innovacion clave es la supervision en el espacio de caracteristicas de DINOv3 mediante reflejos sinteticos renderizados, lo que evita depender de pares reales con y sin reflejo, escasos en la practica.

La version v2 (diciembre de 2026) mantiene el encoder congelado pero cambia la estrategia de eliminacion: sustrae la componente especular en RGB lineal donde el sensor no ha saturado y regenera solo las zonas perdidas con un generador estilo LaMa. El modelo es relevante para pipelines de vision medica, robotica quirurgica y mejora de imagen donde los brillos degradan la senal util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3-L (ViT-L/16) congelado + predictor de reflejos + token inpainter + decoder DPT |
| Parametros totales | 566 M (v2); DINOv3-L aporta 300 M congelados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 896 x 896 pixeles) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en fp32) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch `.pt` (v2: `weights_v2/unreflectanything_v2.pt`, 2,26 GB fp32 con pesos EMA y config embebida; v1: `weights/full_model_weights.pt`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno en cascada. El encoder es DINOv3-large preentrenado y congelado, que extrae caracteristicas latentes de la imagen de entrada. Un cabezal predictor de reflejos (H) genera una mascara suave de brillos especulares; esa mascara se binariza y se aplica sobre el mapa de caracteristicas, dejando "huecos" en las zonas contaminadas. Un token inpainter (T) rellena esos huecos en el espacio de embeddings usando el contexto limpio circundante y un token de mascara aprendido. Finalmente, un decoder DPT proyecta las caracteristicas completadas de vuelta a pixeles para producir la imagen difusa.

El entrenamiento usa supervision especular sintetica: se infiere la geometria 3D con MoGe-2/MoGe-3 y se renderizan brillos con un modelo de reflexion Blinn-Phong (v1) o un modelo microfacet GGX (v2), muestreando posiciones de luz en 3D en cada iteracion. El proceso es en dos etapas: primero se preentrena el decoder DPT en configuracion autoencoder para reconstruir texturas RGB realistas desde el espacio latente de DINOv3, y despues se afina el pipeline completo de extremo a extremo. En v2, los datos de entrenamiento combinan imagenes cotidianas e interiores (COCO, Places365, ADE2K, DIV2K, Flickr2K, DTD, Hypersim, ScanNet) y video quirurgico/endoscopico (CholecSeg8k, Hamlyn, EndoVis18, HyperKvasir, C3VD); SHIQ y PSD se reservan solo para evaluacion.

## Capacidades

- Eliminacion de reflejos especulares y brillos en imagenes RGB, con salida difusa limpia.
- Funcionamiento en dominio natural (interiores, objetos cotidianos) y en dominio quirurgico/endoscopico.
- Sustraccion fisicamente informada de la componente especular en RGB lineal (v2), preservando la textura original bajo brillos tenues.
- Regeneracion de zonas saturadas o dominadas por el brillo mediante un generador LaMa-style, con paste-back difuminado.
- Procesamiento de imagenes a 896 x 896 (otras resoluciones se redimensionan automaticamente mediante la API `unreflectanything.inference`).
- API de Python y CLI distribuidas como paquete `unreflectanything` en PyPI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Cirugia asistida por ordenador: eliminar brillos especulares en video endoscopico antes de alimentar modulos de segmentacion o deteccion de tejidos, ya que el modelo se entrena especificamente con datos quirurgicos (CholecSeg8k, Hamlyn, EndoVis18).
- Preprocesado para pipelines de vision medica: limpiar imagenes de laparoscopia o endoscopia para mejorar la robustez de modelos aguas abajo que fallan ante saturaciones del sensor.
- Fotografia de producto e interiores: recuperar la textura real bajo reflejos en imagenes de catalogo, donde el brillo oculta el material o el acabado.
- Vision por computador general: como etapa de preprocesado en tareas de deteccion, segmentacion o reconstruccion 3D que se degradan con reflejos especulares.
- Restauracion de imagen de patrimonio o documentacion tecnica: eliminar brillos de superficies pulidas en fotografias de archivo o inspeccion industrial.
- Robotica e inspeccion: limpiar imagenes de camaras en entornos con iluminacion controlada donde los reflejos introducen artefactos en la percepcion.
- Investigacion en eliminacion de reflejos: servir como baseline reproducible con pesos abiertos (MIT) y comparacion contra SHIQ y PSD, que no se usaron en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint v2 ocupa 2,26 GB en fp32; se requiere adicionalmente memoria para activaciones a 896 x 896. Una GPU con 8-12 GB deberia ser suficiente en fp32, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible de forma explicita; por tamano (566 M de parametros) cabe en GPUs de consumo como RTX 3060/4060/4090 y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, por el tamano del modelo, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: paquete Python `unreflectanything` (API y CLI) con Python >= 3.11; descarga de pesos mediante `unreflectanything download --weights`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de eliminacion de reflejos.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en eliminacion de reflejos; no es un modelo de lenguaje ni un modelo generativo general.
- El entrenamiento se basa en reflejos sinteticos; el rendimiento en reflejos reales muy distintos del modelo GGX/Blinn-Phong puede degradarse.
- El checkpoint distribuido es fp32 (2,26 GB); no se documentan versiones cuantizadas ni en otros formatos.
- La resolucion de trabajo es fija a 896 x 896; imagenes de otra relacion de aspecto se redimensionan, lo que puede afectar a detalles finos.
- Riesgo de artefactos en la region regenerada por el generador LaMa-style cuando la zona saturada es grande.
- No se documentan sesgos demograficos ni de dominio, pero el sesgo del dataset (interiores, escenas quirurgicas) limita la generalizacion a otros dominios.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (COCO, Places365, ADE20K, datasets quirurgicos) si se redistribuye el modelo en productos.
- El modelo no procesa texto ni idiomas; cualquier expectativa multilingue no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlbeRota/UnReflectAnything
- Pagina del proyecto: https://alberto-rota.github.io/UnReflectAnything/
- Paper en arXiv: https://arxiv.org/abs/2512.09583
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AlbeRota/UnReflectAnything-Demo
- Paquete PyPI: https://pypi.org/project/unreflectanything/
- Wiki / API: https://github.com/alberto-rota/UnReflectAnything/wiki
- Repositorio GitHub: https://github.com/alberto-rota/UnReflectAnything
- DINOv3-large (encoder): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- MoGe-2 (geometria para sintesis): https://wangrc.site/MoGe2Page/
- Licencia MIT: https://mit-license.org/
