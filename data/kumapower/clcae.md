# KumaPower/CLCAE

## Resumen

CLCAE (Contrastive Learning in Latent space for Auto-Encoding) es un modelo de inversión y edición de imágenes basado en StyleGAN2, desarrollado por Hongyu Liu, Yibing Song y Qifeng Chen y publicado en CVPR 2023. Su función principal es mapear una fotografía real al espacio latente de un generador StyleGAN2 preentrenado, de modo que el usuario pueda reconstruirla y aplicar ediciones semánticas controladas (sonrisa, edad, color de pintura, fondo, etc.) sin reentrenar el generador.

El modelo resuelve el problema clásico de la inversión GAN: encontrar un código latente que reproduzca fielmente una imagen real y, al mismo tiempo, sea editable. CLCAE aborda esto aprendiendo primero una correspondencia entre imágenes generadas y sus códigos W conocidos mediante aprendizaje contrastivo, y después entrenando un codificador de inversión que predice un código W compartido, refinamientos por capa en W+ y un mapa de características espacial F para recuperar detalles finos.

Se distribuyen dos checkpoints PyTorch: uno para retratos (FFHQ, 1024×1024) y otro para coches (512×384). El repositorio ocupa 2,6 GB y la licencia es MIT. Es relevante ahora porque ofrece una implementación verificada numéricamente frente al código original (coincidencia exacta en 228 tensores en FP32 sobre H100) y una API de Python sencilla para edición de imágenes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleGAN2 con codificador de inversión (encoder + generator); aprendizaje contrastivo en espacio latente |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt): `best_model_face2.pt` y `best_model_car.pt` |

## Arquitectura y entrenamiento

CLCAE se construye sobre un generador StyleGAN2 preentrenado. La innovación central es un esquema de entrenamiento en dos fases: primero, un módulo de aprendizaje contrastivo asocia imágenes generadas con sus códigos W conocidos, estableciendo un espacio latente "fundacional" bien estructurado; después, un codificador de inversión predice tres componentes: un código W compartido entre capas, refinamientos específicos por capa en W+ y un mapa de características espacial F que aporta detalle fino al decodificador.

La edición se realiza mediante dos métodos: InterFaceGAN (que desplaza W y recalcula W+ y F, con `factor` como desplazamiento relativo) para atributos como `smile`, `age` y `pose`; y GANSpace (que edita capas seleccionadas de W+ con un objetivo absoluto sobre una componente principal) para `eyes`, `beard`, `lip`, `white_hair`, `viewpoint1`, `viewpoint2`, `cube`, `color` y `grass`. Ambos caminos usan ruido de síntesis fijo y transfieren el cambio de características en la capa 5 del decodificador. No se documentan en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, aunque el checkpoint de retratos usa FFHQ y el de coches un dataset de vehículos.

## Capacidades

- Inversión de imágenes reales al espacio latente de StyleGAN2 con reconstrucción fiel.
- Edición semántica controlada de atributos faciales: sonrisa, edad, pose, ojos, barba, labios, pelo blanco.
- Edición de atributos de vehículos: color de pintura, fondo de hierba, punto de vista, cubo.
- Edición multi-atributo independiente a partir de una única inversión.
- Control fino mediante el parámetro `factor` (desplazamiento relativo o absoluto según el método).
- API de Python con métodos `invert`, `reconstruct` y `edit`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Edición de retratos para fotografía comercial:** invertir un retrato alineado y aplicar ajustes de sonrisa o edad con `factor` controlado, útil para retoque rápido sin Photoshop y con resultados reproducibles.
- **Pruebas de concepto en investigación de GAN inversion:** comparar métodos de edición (InterFaceGAN vs GANSpace) sobre el mismo espacio latente gracias a la API unificada y a los checkpoints verificados.
- **Generación de variaciones de producto (automoción):** cambiar el color de pintura o el fondo de un coche manteniendo la geometría, adecuado para catálogos y configuradores visuales.
- **Aumento de datos sintéticos:** generar versiones editadas de imágenes reales para entrenar clasificadores con atributos controlados (edad, expresión, color).
- **Demostraciones interactivas:** el Space CLCAE-Studio permite probar la inversión y edición sin infraestructura propia, útil para validar casos antes de integrar en producción.
- **Integración en pipelines de visión por computador:** usar el codificador de inversión como extractor de códigos latentes W/W+ para tareas posteriores de análisis o clustering.
- **Evaluación de robustez de modelos de reconocimiento facial:** generar ediciones controladas para estudiar cómo cambian las representaciones ante variaciones de atributos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 2,6 GB y los checkpoints se ejecutan en FP32. Se recomienda al menos 8-12 GB de VRAM para inferencia cómoda en 1024×1024.
- GPU recomendadas: la verificación oficial se realizó en una H100 en FP32 determinista; cualquier GPU NVIDIA con CUDA y suficiente VRAM es válida.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090/4090 (24 GB) y en GPUs de 12 GB o más; no se documenta el mínimo exacto.
- Opciones de despliegue: PyTorch con CUDA (requiere `nvcc` y compilador C++); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica, es un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| CLCAE | Inversión StyleGAN2 + edición | 1024×1024 (retrato), 512×384 (coche) | MIT | Hugging Face + GitHub |
| pSp (pixel2style2pixel) | Inversión StyleGAN2 | 1024×1024 | MIT (según repo original) | GitHub |
| e4e (encoder for editing) | Inversión StyleGAN2 | 1024×1024 | MIT (según repo original) | GitHub |
| InterFaceGAN | Edición en espacio latente | dependiente del generador | MIT (según repo original) | GitHub |

No se dispone de datos comparativos de rendimiento numérico en la información proporcionada.

## Limitaciones y advertencias

- La inversión puede alterar detalles faciales, la geometría del coche y los fondos antes de aplicar cualquier edición; conviene comparar siempre con la reconstrucción.
- Ajustes fuertes de `factor` pueden afectar a atributos no deseados.
- Las ediciones de retratos pueden cambiar la identidad aparente de la persona.
- Requiere entradas alineadas y centradas: retrato cuadrado con una cara centrada o foto 4:3 con el coche completo.
- En GANSpace, `factor=0` puede seguir modificando la imagen; omitir `factor` usa el objetivo preestablecido.
- La imagen media del checkpoint de coches se regeneró desde el decodificador StyleGAN2 porque el PNG original privado no estaba disponible.
- Licencia MIT para CLCAE, pero el código y assets de terceros conservan sus propios avisos; revisar antes de uso comercial.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica en el sentido de modelos de lenguaje, pero sí posibles artefactos visuales).

## Enlaces

- Hugging Face: https://huggingface.co/KumaPower/CLCAE
- Space de demostración: https://huggingface.co/spaces/KumaPower/CLCAE-Studio
- Código PyTorch: https://github.com/KumapowerLIU/CLCAE
- Paper (CVPR 2023): https://openaccess.thecvf.com/content/CVPR2023/papers/Liu_Delving_StyleGAN_Inversion_for_Image_Editing_A_Foundation_Latent_Space_CVPR_2023_paper.pdf
- Proyecto: https://kumapowerliu.github.io/CLCAE/
- Guía de entrenamiento: https://github.com/KumapowerLIU/CLCAE/blob/main/docs/training.md
- Verificación: https://github.com/KumapowerLIU/CLCAE/blob/main/docs/verification.md
- Código original (legacy): https://github.com/KumapowerLIU/CLCAE/tree/legacy
- Licencia: https://github.com/KumapowerLIU/CLCAE/blob/main/LICENSE
