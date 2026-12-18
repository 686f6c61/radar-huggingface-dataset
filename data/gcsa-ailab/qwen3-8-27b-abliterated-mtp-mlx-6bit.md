# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX-6bit es una derivada comunitaria no oficial del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab. Se trata de un modelo multimodal de 27.000 millones de parametros en arquitectura densa de 64 capas que combina capas Gated DeltaNet con capas de atencion con compuerta, y que incorpora prediccion multi-token (MTP) para decodificacion especulativa. Esta version concreta esta cuantizada a 6 bits en formato MLX, pensada para ejecucion en Apple Silicon, y ha sido sometida a un proceso de "abliteration" que modifica el comportamiento de rechazo del modelo base.

El modelo resuelve tareas de comprension de imagen y video, generacion de codigo, razonamiento multi-paso con uso de herramientas y conversacion multilingue, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN. Su relevancia actual radica en que permite ejecutar un modelo de 27B con capacidades de vision y contexto muy largo en hardware de consumo Apple, algo inviable con los pesos originales en FP8 o BF16.

Es importante senalar que no es un lanzamiento oficial de Qwen: es una modificacion experimental orientada a investigacion de comportamiento del modelo y evaluacion autorizada, con cambios en los mecanismos de seguridad que deben validarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atencion con compuerta; soporte de MTP (multi-token prediction) |
| Parametros totales | 27B (dato del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 6 bits (MLX); el repo solo distribuye la variante 6bit |
| Idiomas soportados | Multilingue (sin listado detallado en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 6 archivos de pesos, ~21,554 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas que alterna en grupos de cuatro: tres capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) seguidas de una capa de atencion con compuerta. Esta combinacion reduce el coste computacional del contexto largo frente a atencion completa y es la razon por la que el modelo puede sostener ventanas de 262K tokens nativos. Ademas, integra prediccion multi-token (MTP), que actua como cabeza auxiliar para decodificacion especulativa y acelera la generacion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La derivada de GCSA-AiLab anade dos modificaciones respecto al original: la cuantizacion a 6 bits en MLX (realizada con la herramienta abliterix, segun los tags) y el proceso de abliteration, que ajusta los pesos para reducir la tendencia del modelo a rechazar peticiones. Los pesos MTP deben mantenerse referenciados en el indice incluso si se desactiva la decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en varios idiomas.
- Comprension de imagenes y video (pipeline image-text-to-text): lectura de diagramas tecnicos, documentos y graficos.
- Generacion de codigo y peticiones de llamada a herramientas (tool calling).
- Razonamiento multi-paso con planificacion y revision de pasos intermedios a partir de resultados de herramientas.
- Esfuerzo de razonamiento ajustable por peticion (reasoning effort configurable).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Capacidades multilingues (el listado concreto de idiomas no esta disponible).

## Casos de uso

- Analisis de documentos tecnicos con imagenes: el modelo puede comparar graficos, tablas y texto de un informe y senalar discrepancias, como en el ejemplo de la model card (detectar una etiqueta de crecimiento interanual presentada como intermensual). La ventana de 262K tokens permite cargar informes extensos completos.
- Revision de codigo en pipelines de CI/CD: con soporte de tool calling, puede integrarse como paso de analisis que consulta el repositorio, ejecuta comprobaciones y propone parches.
- Agentes de automatizacion multi-paso: su capacidad de planificar y revisar pasos segun resultados de herramientas lo hace adecuado para flujos donde el modelo encadena llamadas a APIs.
- Asistencia sobre video: resumir o responder preguntas sobre grabaciones, util en revision de material audiovisual o soporte tecnico con capturas.
- Procesamiento de informes financieros o legales con contexto largo: cargar cientos de paginas y hacer preguntas cruzadas sin trocear el documento.
- Prototipado en Mac con Apple Silicon: al estar en MLX 6 bits, permite experimentar con un modelo de 27B multimodal en un portatil o Mac Studio sin GPU dedicada.
- Investigacion sobre comportamiento de modelos: la variante abliterated esta pensada explicitamente para estudiar el efecto de los ajustes de rechazo en evaluaciones controladas.

## Benchmarks y rendimiento

Los datos historicos publicados corresponden a un checkpoint distinto: la version standalone Qwen3.8-27B Abliterix FP8 servida con vLLM. No son resultados de esta cuantizacion MLX 6 bits.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas, 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT (rechazos) | 1,5% | Primeros 150 prompts; la metrica no esta definida en la fuente y no puede interpretarse como tasa de rechazo |

Las variantes cuantizadas pueden diferir de estos resultados. No hay benchmarks publicados especificos para esta release MLX 6bit.

## Requisitos de hardware

- El repo ocupa 23,1 GB y los pesos descargables suman unos 21,554 GiB; el consumo de memoria en ejecucion depende del runtime y de la longitud de contexto.
- Disenado para MLX, es decir, Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No hay soporte documentado para CUDA en esta release.
- En un Mac con 32 GB de memoria unificada deberia caber con contexto moderado; para contexto muy largo (cientos de miles de tokens) se recomienda 64 GB o mas. Esta estimacion es orientativa: la model card no publica cifras de VRAM ni de memoria por contexto.
- No cabe en GPUs consumer con 24 GB (RTX 4090) en este formato, ya que MLX no se ejecuta en CUDA y los pesos en 6 bits superan los 20 GB.
- Opciones de despliegue: runtime MLX con soporte de Qwen3.8-27B y mlx-vlm para las componentes de vision. Se necesita una build que reconozca la arquitectura; no se documentan vLLM, llama.cpp ni Ollama para esta release.
- Latencia y throughput: no disponibles. La model card recomienda comparar velocidad con MTP activado y desactivado sobre los mismos prompts, verificando primero las respuestas con MTP desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-MLX-6bit | 27B denso | 262K (1M con YaRN) | Texto, imagen, video | Apache-2.0 | MLX 6bit, comunidad |
| Qwen/Qwen3.8-27B (original) | 27B denso | 262K (1M con YaRN) | Texto, imagen, video | Apache-2.0 | Pesos oficiales, sin abliteration |
| Qwen3.8-27B Abliterix FP8 | 27B denso | 262K (1M con YaRN) | Texto, imagen, video | Apache-2.0 | FP8, servido con vLLM (checkpoint evaluado) |

No se dispone de datos para comparar con modelos de otros proveedores de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration altera los mecanismos de seguridad del modelo base; reducir los rechazos no implica mayor precision ni capacidades intactas. Hay que validar salidas y salvaguardas en el entorno de uso.
- Es una derivada comunitaria no oficial: no cuenta con el respaldo del proveedor del modelo base.
- La cuantizacion a 6 bits puede degradar la calidad respecto a FP8 o BF16; los benchmarks publicados no corresponden a esta release.
- Riesgo de alucinacion inherente a modelos de lenguaje; la model card advierte de que las salidas pueden ser inexactas.
- La metrica de rechazos del 1,5% en StrongREJECT no esta definida en la fuente y no debe citarse como tasa de rechazo.
- El uso de imagenes requiere las componentes de vision del runtime; sin ellas el pipeline multimodal no funciona.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero exige conservar avisos de copyright y atribucion al redistribuir; las dependencias de inferencia tienen sus propios terminos.
- Uso previsto segun el autor: investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue; no para actividades ilegales o dano a terceros.
- No hay informacion sobre sesgos especificos ni sobre el listado concreto de idiomas soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit/blob/main/docs/en.md
