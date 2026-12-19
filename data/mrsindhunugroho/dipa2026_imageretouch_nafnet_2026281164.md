# mrsindhunugroho/dipa2026_imageretouch_nafnet_2026281164

## Resumen

El modelo `dipa2026_imageretouch_nafnet_2026281164`, publicado por el usuario `mrsindhunugroho`, es una red NAFNet de 29,16 millones de parametros afinada para una tarea muy concreta de retoque fotografico: la eliminacion de acne y marcas visibles en retratos, preservando la textura natural de la piel y los rasgos faciales. Se distribuye como pesos de PyTorch (`.pth`) junto con el codigo de inferencia (`retouch.py`, `NAFNet_arch.py`) y un modelo auxiliar de MediaPipe Face Landmarker que guia la mascara de correccion.

La relevancia practica del modelo esta en su enfoque por etapas: no es solo una red de restauracion generica, sino un pipeline con deteccion de region facial, proteccion de ojos, cejas, nariz y labios, normalizacion de iluminacion y una fase de refinamiento residual sobre frente y mejillas. El checkpoint final seleccionado corresponde a la fase "Cell 2" (paso 20000), mientras que las fases posteriores (Cell 2B, Cell 2C y Cell 2D) actuan como funciones de correccion en tiempo de inferencia con fallback automatico.

Es un modelo pequeno (repo de 0,5 GB), con licencia Apache 2.0, pensado para edicion cosmetica de imagen y no para generacion ni razonamiento. Su interes radica en que ejemplifica un caso de uso vertical de NAFNet fuera del ambito academico de restauracion de imagen (denoising, deblurring), aplicado a un problema de retoque facial concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (encoder-decoder con SimpleGate, Simplified Channel Attention y Layer Normalization) |
| Parametros totales | 29.159.715 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (pesos `.pth` en precision nativa; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (se menciona un TorchScript opcional) |
| Canales de entrada / salida | 3 / 3 (RGB) |
| Base width | 32 |
| Bloques encoder | [2, 2, 4, 8] |
| Bloques middle | 12 |
| Bloques decoder | [2, 2, 2, 2] |
| Pipeline | image-to-image |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network), propuesto por Megvii en "Simple Baselines for Image Restoration" (Chen et al.), es una arquitectura encoder-decoder que elimina las funciones de activacion no lineales tradicionales (ReLU, GELU) y las sustituye por SimpleGate y Simplified Channel Attention, junto con Layer Normalization. Esta configuracion concreta usa 3 canales de entrada y salida, ancho base 32, un encoder con bloques [2, 2, 4, 8], 12 bloques en el cuello y un decoder [2, 2, 2, 2], con conexiones skip entre encoder y decoder y aprendizaje residual.

El entrenamiento se describe por fases. La fase "Cell 2" (fine-tuning inicial) usa blemishes sinteticos como entrada y retratos originales como objetivo, de modo que la red aprende correcciones a nivel de pixel preservando el detalle fuera de las zonas editadas. La fase "Cell 2B" anade objetivos de refinamiento local (granos elevados, centros amarillos, clusters rojos, marcas oscuras residuales, rojeces circundantes, iluminacion local y reconstruccion de textura). La fase "Cell 2C V3" incorpora landmarks faciales de MediaPipe para guiar la mascara de correccion, con contraste local adaptativo, mayor sensibilidad en bordes faciales, normalizacion de iluminacion y proteccion de labios, ojos, cejas y nariz. La fase "Cell 2D" evalua blemishes residuales en frente y mejillas con deteccion de rojez residual, analisis de sombras locales, deteccion de clusters y fallback automatico a Cell 2C V3.

Los checkpoints seleccionados son: Cell 2 en el paso 20000, Cell 2B en el paso 0 y Cell 2C en el paso 0. Un paso de refinamiento cero indica que se retuvo el checkpoint anterior. Los pesos finales de la red neuronal corresponden a Cell 2; Cell 2C V3 y Cell 2D se aplican como funciones de correccion en inferencia. No se documenta el numero de tokens ni el volumen del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de imagen de este tipo).

## Capacidades

- Eliminacion de acne y blemishes visibles en retratos de una sola cara.
- Preservacion de textura de piel y rasgos faciales mediante aprendizaje residual.
- Deteccion de region facial con MediaPipe Face Landmarker para generar la mascara de correccion.
- Proteccion explicita de labios, ojos, cejas y nariz durante el retoque.
- Normalizacion de iluminacion y contraste local adaptativo en la zona facial.
- Refinamiento residual de rojez, sombras locales y clusters de blemishes en frente y mejillas.
- Modos de correccion seleccionables: `auto` (frente y mejillas), `pipi` (mejillas), `dahi` (frente) y `v3` (salida de Cell 2C V3).
- Modo debug que devuelve informacion de estado, conteos, error absoluto medio en labios (`lip_mae`), cambios en zonas protegidas y mascaras intermedias.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Retoque automatico de retratos en aplicaciones de fotografia movil: el pipeline `load_retouch()` procesa una imagen y devuelve el retrato con el acne reducido, con modos `pipi` y `dahi` para limitar la correccion a mejillas o frente segun el caso.
- Procesado por lotes en estudios fotograficos: al ser un modelo de 29 M de parametros y pesos de ~0,5 GB, puede ejecutarse en GPU de consumo para retocar sesiones completas de retratos sin intervencion manual.
- Edicion cosmetica en plataformas de contenido generado por usuarios: la proteccion de ojos, cejas, nariz y labios reduce el riesgo de artefactos en rasgos criticos, lo que facilita su integracion en flujos de moderacion y publicacion.
- Preprocesado para pipelines de vision por computador: al normalizar iluminacion y reducir blemishes, las imagenes resultantes pueden mejorar la estabilidad de sistemas posteriores de reconocimiento facial o analisis de piel.
- Herramientas de telemedicina dermatologica estetica: el modo debug con mascaras y conteos de blemishes permite generar informes visuales de la correccion aplicada, util como comparativa antes/despues.
- Prototipado de investigacion en restauracion de imagen: sirve como referencia de como adaptar NAFNet a una tarea vertical con landmarks faciales y refinamiento por etapas, reutilizable como base para otras tareas de retoque.
- Integracion en editores de imagen de escritorio o web: la API `retouch(image)` y el modo `debug=True` permiten exponer controles de fuerza (`cheek_strength`, `forehead_strength`, `edge_sensitivity`) al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (PSNR, SSIM, LPIPS ni evaluaciones perceptuales) ni comparaciones con otros modelos de retoque facial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29,16 M de parametros en FP32 los pesos ocupan aproximadamente 117 MB, mas el modelo de MediaPipe Face Landmarker y los tensores intermedios de la imagen de entrada. En la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: inferencia directa con PyTorch mediante `load_retouch()` del modulo `retouch.py`; se menciona un archivo TorchScript opcional. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAFNet acne retouch (este modelo) | 29,16 M | Retoque facial / eliminacion de acne | Imagen RGB 3 canales | Apache 2.0 | Hugging Face, pesos `.pth` + codigo |
| NAFNet original (Megvii) | No disponible en la informacion | Restauracion de imagen generica (denoising, deblurring) | Imagen RGB | No disponible en la informacion | GitHub Megvii |
| CodeFormer / GFPGAN | No disponible en la informacion | Restauracion de rostros | Imagen RGB | No disponible en la informacion | Repos publicos |
| Stable Diffusion inpainting | No disponible en la informacion | Edicion generativa de imagen | Imagen + prompt | No disponible en la informacion | Hugging Face |

La comparativa con alternativas concretas de retoque de acne no esta disponible en la informacion proporcionada; los modelos citados son referencias de la misma categoria (restauracion y edicion facial) pero no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- Disenado para una unica cara visible; no se documenta comportamiento con multiples rostros.
- Algunos blemishes oscuros y marcas cerca de los bordes faciales pueden permanecer en condiciones de iluminacion dificiles.
- El modelo esta destinado a edicion cosmetica de imagen; no debe usarse como herramienta de diagnostico dermatologico.
- No se documentan sesgos conocidos, pero al entrenarse con blemishes sinteticos y retratos de origen no especificado puede heredar sesgos de tono de piel, iluminacion y demografia del dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de artefactos o suavizado excesivo de textura en zonas de piel con detalle fino.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo auxiliar MediaPipe Face Landmarker tiene su propia licencia, que debe verificarse por separado.
- La documentacion no detalla el dataset de entrenamiento, el numero de imagenes ni las metricas de validacion, lo que dificulta evaluar su robustez en produccion.
- El pipeline depende de funciones de correccion en inferencia (Cell 2C V3 y Cell 2D) implementadas en `retouch.py`; los pesos `.pth` por si solos solo contienen la red neuronal de la fase Cell 2.
- No se documenta soporte multiidioma ni de texto porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/mrsindhunugroho/dipa2026_imageretouch_nafnet_2026281164
- Repositorio original de NAFNet (Megvii): https://github.com/megvii-research/NAFNet
- Modelo de landmarks faciales de MediaPipe: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
- Paper de referencia: Chen et al., "Simple Baselines for Image Restoration" (enlace no disponible en la informacion proporcionada)
