# Mazonakis/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen
`Mazonakis/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantización GGUF de pesos dinámicos («UD», *dynamic*) de una variante **abliterated** (censura eliminada mediante cirugía de direcciones de rechazo) del modelo MoE Qwen4-35B-A3B, distribuida por el usuario Mazonakis a partir de los GGUF de cuantización de Unsloth. El nombre indica una arquitectura de mezcla de expertos con 35 000 millones de parámetros totales y unos 3000 millones activos (*A3B*), orientada a generación texto-imagen (*image-text-to-text*) y con etiquetas declaradas de razonamiento y contexto largo.

El interés práctico es doble: por un lado, poner a disposición de llama.cpp una familia completa de cuantizaciones dinámicas (etiquetas que indican cuantización *dynamic*, *tensor-transplant* y la convivencia con un LoRA «P3») para poder ejecutar el modelo en hardware de consumo; por otro, ofrecer una versión sin los filtros de rechazo habituales, útil para *red-teaming* y evaluación de seguridad. El repositorio pesa 272,4 GB en total, lo que corresponde al conjunto de todas las variantes publicadas, no a un único archivo de pesos.

Conviene señalar que los metadatos del modelo base (`unsloth/Qwen4-35B-A3B-GGUF`) y la denominación «Qwen4» no se han verificado contra documentación oficial en la información disponible; los datos de esta ficha proceden únicamente de la tarjeta y de los *tags* del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen4; detalles de capas y atención no disponibles |
| Parámetros totales | 35B según la nomenclatura del modelo (recuento sin verificar) |
| Parámetros activos | ~3B según la nomenclatura «A3B» (recuento sin verificar) |
| Longitud de contexto | no disponible (la tarjeta incluye la etiqueta `long-context` sin cifra) |
| Tipos de cuantización | GGUF «UD» (*dynamic*), varios niveles o *tiers* (la tarjeta menciona «9 tiers») |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |
| Modalidad de entrada | Texto e imagen (`pipeline: image-text-to-text`) |
| Modelo base | `unsloth/Qwen4-35B-A3B-GGUF` (relación: cuantizado) |
| Tamaño total del repositorio | 272,4 GB |

## Arquitectura y entrenamiento
Se trata de un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce de forma sustancial el coste computacional por paso respecto a un modelo denso del mismo tamaño. El tag `long-context` indica que el modelo base contempla ventanas de contexto extendidas, aunque la tarjeta no publica la cifra exacta ni la estrategia de atención empleada.

El proceso de obtención combina tres pasos que la tarjeta documenta mediante etiquetas: (1) una modificación de tipo *abliterated*, que en esta familia de técnicas consiste en proyectar fuera las direcciones de activación asociadas al rechazo para eliminar el comportamiento de negativa; (2) cuantización GGUF dinámica con etiquetas `unsloth`, `dynamic` y `tensor-transplant`, en la que distintos tensores reciben precisiones heterogéneas; y (3) la publicación de variantes adicionales (la tarjeta enlaza versiones «GSQ-RCO», «Strata», «Basalt» y «Swift») y un LoRA «P3». No se dispone de información sobre el volumen de tokens, la composición del conjunto de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento, con la etiqueta declarada `reasoning`; no se detalla si existe un modo de pensamiento explícito.
- Comprensión de entradas imagen-texto: el *pipeline* de Hugging Face es `image-text-to-text`, aunque no se documenta el codificador visual ni la resolución soportada.
- Generación de código y matemáticas: no se documenta explícitamente en la tarjeta; debe asumirse comportamiento similar al modelo base, sin datos verificables.
- Uso de herramientas (*tool calling*) y razonamiento multi-paso en modo agente: no disponible en la información proporcionada.
- Capacidad multilingüe limitada a inglés y chino según los *tags*; no se declara castellano.
- Comportamiento «uncensored»: los filtros de rechazo han sido atenuados, por lo que responde a solicitudes que el modelo base rechazaría.
- Compatibilidad con llama.cpp y con la ejecución en memoria reducida propia de MoE con pocos parámetros activos.

## Casos de uso
- **Red-teaming y evaluación de seguridad**: el propósito declarado de la variante abliterated es medir cómo responde un modelo al que se le ha retirado la alineación de rechazo; sirve para elaborar conjuntos de *prompts* adversarios y comparar tasas de cumplimiento frente al modelo base.
- **Investigación sobre abliteración y cuantización**: permite estudiar el efecto combinado de la cirugía de direcciones de rechazo y de la cuantización dinámica GGUF sobre la calidad y la coherencia del modelo, comparando los distintos *tiers* publicados.
- **Inferencia local en equipos de gama alta de consumo**: al ser MoE con ~3B parámetros activos y estar en formato GGUF, se puede ejecutar con llama.cpp o Ollama en una GPU de consumo con suficiente VRAM para el *offload* correspondiente, con velocidad de un modelo mucho menor.
- **Procesamiento de documentos con imágenes**: la modalidad imagen-texto permite resumir o extraer información de capturas, escaneos y figuras, siempre que la calidad del codificador visual se valide de forma independiente.
- **Atención al cliente interna en inglés o chino**: con la ventana de contexto extendida declarada, puede gestionar conversaciones multi-turno, aunque su uso comercial exige revisar el riesgo derivado de la ausencia de filtros.
- **Generación sin restricciones en entornos cerrados**: entornos de creación de contenido o investigación en los que la negativa de tema sea indeseable, ejecutando el modelo en infraestructura controlada para limitar la exposición a contenidos sensibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en concreto. Como referencia de orden de magnitud y no como dato verificado, un MoE de 35B requiere cargar todos los parámetros residentes (más el codificador de visión), por lo que la memoria necesaria depende del *tier* GGUF elegido; los *tiers* bajos de cuantización reducen la huella, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. No se documenta compatibilidad con A100, H100 ni por modelo concreto.
- GPU de consumo: no disponible como dato verificado; la combinación de GGUF y MoE de pocos parámetros activos sugiere que un *tier* muy cuantizado podría caber en tarjetas de 24 GB y superiores si el *offload* de expertos es suficiente, pero debe comprobarse empíricamente.
- Opciones de despliegue: llama.cpp (librería declarada) y, por compatibilidad GGUF, herramientas derivadas como Ollama o servidores con soporte GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mazonakis/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos (sin verificar) | no disponible | Apache-2.0 | Hugging Face (GGUF) | Variante abliterated, 0 descargas y 0 *likes* en el momento de la consulta |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos (sin verificar) | no disponible | no disponible | Hugging Face | Modelo base cuantizado del que deriva |
| Versiones GSQ-RCO, Strata, Basalt y Swift del mismo autor | mismas, sin verificar | no disponible | no disponible | Hugging Face | Variantes alternativas de cuantización enlazadas desde la tarjeta |
| Otros modelos MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la información proporcionada |

## Limitaciones y advertencias
- La abliteración elimina los mecanismos de rechazo, lo que aumenta de forma deliberada la probabilidad de generar contenido dañino, ilegal o inexacto; no es apta para despliegues de cara al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de precisión, y la cuantización dinámica agresiva puede degradar la coherencia, especialmente en el razonamiento de contexto largo.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia se declara en los metadatos del repositorio y no se ha contrastado con la del modelo base, por lo que conviene verificarla antes de un uso en producción.
- Procedencia no verificada: la existencia del modelo base `unsloth/Qwen4-35B-A3B-GGUF` y la denominación «Qwen4» no se han confirmado con fuentes oficiales en la información disponible.
- Tamaño del repositorio: 272,4 GB, lo que implica descargar un conjunto de variantes si se quieren probar varios *tiers*; conviene descargar solo el archivo GGUF del tier deseado.
- Repositorio sin tracción: 0 descargas y 0 *likes* en el momento de la consulta, sin validación comunitaria del funcionamiento.
- La modalidad *image-text-to-text* se declara por *pipeline tag*, sin documentación del componente visual ni de sus requisitos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mazonakis/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base citado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Repositorio principal enlazado desde la tarjeta: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Árbol de archivos del repositorio: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
