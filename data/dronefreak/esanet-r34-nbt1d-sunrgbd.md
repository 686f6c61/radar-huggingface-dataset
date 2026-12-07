# dronefreak/esanet-r34-nbt1d-sunrgbd

## Resumen

ESANet (Efficient RGB-D Semantic Segmentation for Indoor Scene Analysis) es un modelo de segmentacion semantica que combina informacion de color (RGB) y profundidad (depth) para interpretar escenas de interior. Lo desarrollaron Daniel Seichter, Mona Kohler, Benjamin Lewandowski, Tim Wengefeld y Horst-Michael Gross en el laboratorio de Neuroinformatica y Robotica Cognitiva de la TU Ilmenau, y se presento en la ICRA 2021. El checkpoint aqui descrito es un espejo no oficial en Hugging Face de los pesos originales publicados por los autores, con licencia Apache-2.0.

El modelo resuelve la segmentacion densa de 37 clases semanticas sobre el dataset SUN RGB-D, un corpus de referencia para comprension de escenas interiores. Su interes radica en el equilibrio entre precision y eficiencia: con 47 millones de parametros y dos codificadores ResNet34-NBt1D (uno para RGB y otro para profundidad) mas una fusion basada en atencion, esta pensado para ejecutarse en plataformas roboticas y de tiempo real, no solo en servidores de altas prestaciones.

Este repositorio concreto no aporta pesos nuevos: reproduce bit a bit el `state_dict` original en formato safetensors y anade un `config.json` con metadatos de arquitectura, dataset y procedencia. Es relevante para quien quiera cargar los pesos sin depender de Google Drive y con un formato compatible con el ecosistema moderno de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESANet: dos codificadores ResNet34-NBt1D (RGB y profundidad) con fusion por atencion y decodificador de segmentacion |
| Parametros totales | 47.000.056 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`r34_NBt1D.pth`) |
| Tarea | Segmentacion semantica RGB-D |
| Clases | 37 clases semanticas (SUN RGB-D) |
| Dataset de entrenamiento | SUN RGB-D |
| Preentrenamiento del encoder | ImageNet |
| Tamano del repositorio | 0,4 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

ESANet es una red totalmente convolucional de tipo encoder-decoder con dos ramas de entrada. Cada rama emplea un codificador ResNet34 con bloques NBt1D (normalizacion por lotes y convoluciones 1D en los bloques residuales), uno para la imagen RGB y otro para el mapa de profundidad. Las caracteristicas de ambas ramas se combinan mediante modulos de fusion con atencion (attention-based fusion) en varias escalas del codificador, y el decodificador reconstruye la mascara de segmentacion a la resolucion de entrada. Los codificadores se inicializan con pesos preentrenados en ImageNet.

El entrenamiento se realiza sobre SUN RGB-D con 37 clases semanticas. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni menciona tecnicas de RLHF/DPO (no aplicables a un modelo de vision). El objetivo de diseno del paper es la eficiencia computacional para robotica: la arquitectura busca reducir el coste frente a alternativas mas pesadas manteniendo una precision competitiva en segmentacion de interiores.

## Capacidades

- Segmentacion semantica densa de escenas interiores a partir de pares RGB + profundidad.
- Clasificacion de cada pixel en una de las 37 clases de SUN RGB-D (suelo, pared, silla, mesa, cama, etc.).
- Fusion multimodal RGB-D mediante atencion, lo que mejora la delimitacion de objetos frente a modelos solo RGB.
- Inferencia en tiempo real en hardware moderado gracias a su tamano contenido (47 M de parametros).
- Integracion con el codigo oficial de TUI-NICR para evaluacion y despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Robotica movil de interior: el modelo permite a un robot identificar suelo transitable, obstaculos y mobiliario en tiempo real usando su camara RGB-D, lo que facilita la navegacion segura en entornos domesticos y de oficina.
- Asistencia a personas mayores o dependientes: la segmentacion de escenas interiores ayuda a un robot asistencial a reconocer objetos y contextos (cama, silla, mesa) para interactuar de forma segura.
- Realidad aumentada y reconstruccion de interiores: la mascara semantica por pixel permite etiquetar superficies y objetos para aplicaciones de AR, inventario de espacios o modelado 3D.
- Analisis de imagenes de vigilancia en interiores: deteccion y clasificacion de elementos de la escena para sistemas de monitorizacion.
- Automatizacion de tareas de limpieza robotica: identificacion de zonas (suelo, alfombra, muebles) para planificar rutas y evitar colisiones.
- Investigacion en percepcion 3D: punto de partida reproducible para experimentos de segmentacion RGB-D y comparacion de arquitecturas, gracias a los pesos originales y al codigo oficial.
- Etiquetado asistido de datasets: generacion de mascaras semanticas preliminares que luego se revisan manualmente, acelerando la anotacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los reportados por los autores:

| Metrica | Valor |
|---|---|
| mIoU (SUN RGB-D test) | 48,17 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, NYUv2) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 47 M de parametros, la huella en memoria es reducida; una estimacion conservadora en FP32 ronda los 0,2 GB solo para pesos, mas las activaciones intermedias de las dos ramas. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura y a alta velocidad.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer reciente puede ejecutar la inferencia.
- Opciones de despliegue: el codigo oficial de TUI-NICR (PyTorch) es la via recomendada; tambien es posible exportar a ONNX o TensorRT para despliegue en produccion, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el paper original describe el modelo como eficiente para robotica, pero no se aportan cifras concretas en este repositorio.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de segmentacion RGB-D (por ejemplo, variantes de ESANet con otros encoders, o arquitecturas como SA-Gate o CMX) que permitan una comparacion rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son identicos a los originales, pero el repositorio no esta mantenido por los autores. Cualquier cambio o retirada depende de la comunidad.
- Dominio limitado: entrenado exclusivamente en SUN RGB-D (escenas de interior); su rendimiento en exteriores u otros dominios puede degradarse notablemente.
- Requiere entrada RGB-D: necesita un mapa de profundidad alineado con la imagen RGB; no funciona solo con RGB sin adaptaciones.
- 37 clases cerradas: no reconoce categorias fuera del vocabulario de SUN RGB-D.
- Riesgo de error en objetos pequenos, oclusiones o condiciones de iluminacion adversas, comun en segmentacion semantica.
- Sesgos del dataset: SUN RGB-D tiene una distribucion sesgada hacia ciertos tipos de habitaciones y entornos geograficos; el modelo puede fallar en escenas atipicas.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero conviene citar a los autores originales segun pide la model card.
- No es un modelo generativo ni de lenguaje: no debe evaluarse con criterios de LLM (alucinacion textual, contexto, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/esanet-r34-nbt1d-sunrgbd
- Repositorio oficial de codigo: https://github.com/TUI-NICR/ESANet
- Paper (arXiv): https://arxiv.org/abs/2011.06961
- Dataset SUN RGB-D (espejo en el Hub): https://huggingface.co/datasets/dronefreak/SUN-RGBD
