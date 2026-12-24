# larql/gemma-1.1-2b-it

## Resumen

`larql/gemma-1.1-2b-it` es un contenedor VINDEX3 de los pesos instructivos de Gemma 1.1 2B publicado originalmente por Google. El repositorio ha sido generado por el usuario larql para la herramienta LARQL, y no modifica los pesos originales: incluye el modelo en precisión BF16 junto con su estructura representada como un grafo ejecutable e inspeccionable.

El interés de esta ficha no está en el modelo base, sino en el formato de empaquetado. VINDEX3 expone la arquitectura interna del transformer de forma programática, lo que permite inspeccionar capas, activaciones y capturar o intervenir sobre representaciones mediante el lenguaje LQL. Es una herramienta orientada a interpretabilidad, depuración y experimentación académica más que a despliegue en producción.

El contenedor requiere LARQL v0.7.0 o superior y soporta generación de texto en CPU y, mediante `larql run --metal`, en Apple Silicon. El modelo subyacente es un transformer denso de 2.000 millones de parámetros con una ventana de contexto de 8.192 tokens y una licencia Gemma que restringe ciertos usos comerciales y de redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 1.1 2B instruct) |
| Parametros totales | Aproximadamente 2.000 millones (2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible en el repo; los pesos se distribuyen en BF16 sin cuantizar |
| Idiomas soportados | No disponible en la model card del contenedor (el modelo base Gemma 1.1 está entrenado principalmente en inglés) |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | Contenedor VINDEX3 con pesos BF16 y grafo estructural ejecutable |
| Tamano del repositorio | 5,0 GB |
| Libreria requerida | larql (v0.7.0 o superior) |
| Pipeline | No disponible |
| Modelo base | google/gemma-1.1-2b-it (revisión d750f5eceb83e978c09e2b3597c2a8784e381022) |

## Arquitectura y entrenamiento

El contenedor envuelve el modelo `google/gemma-1.1-2b-it`, un transformer decoder-only denso de 2B parámetros con 8.192 tokens de contexto. Gemma 1.1 es la revisión instructiva de la familia Gemma 1 de Google, entrenada con datos de texto predominantemente en inglés y ajustada con técnicas de alineación (RLHF y datos de instrucciones) para conversación y seguimiento de instrucciones.

La capa diferencial de este repositorio es el formato VINDEX3. En lugar de distribuir únicamente los tensores, LARQL serializa la estructura del modelo como un grafo que puede ejecutarse, inspeccionarse y modificarse en tiempo de inferencia. Esto permite intervenciones sobre activaciones, captura de estados internos mediante LQL y análisis de la mecánica interna del modelo sin necesidad de reescribir código de inferencia. Los pesos BF16 no se alteran respecto al original de Google, tal y como indican la model card y el archivo PROVENANCE.md.

En cuanto a precisión, la model card reporta un error máximo de log-probabilidad de 5,0e-05 en Metal (Apple Silicon) y 1,1e-04 en CPU sobre secuencias de más de 300 tokens, lo que indica que la ejecución del grafo VINDEX3 reproduce fielmente el comportamiento del modelo original.

## Capacidades

- Generación de texto en modo chat, aplicando automáticamente la plantilla de conversación del modelo.
- Seguimiento de instrucciones y respuesta conversacional multi-turno (capacidad heredada del modelo instruct de Gemma 1.1).
- Exposición del grafo interno del modelo para inspección estructural capa por capa.
- Captura de activaciones y estados internos mediante el lenguaje LQL.
- Intervenciones sobre representaciones internas (edición y ablación de componentes) para experimentos de interpretabilidad.
- Ejecución en CPU y aceleración en Apple Silicon mediante Metal.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en esta versión del modelo.
- Multilingüismo: no documentado en la ficha del contenedor; el modelo base está orientado principalmente a inglés.

## Casos de uso

- Investigación en interpretabilidad: capturar activaciones intermedias con LQL para estudiar cómo el modelo representa conceptos concretos y comparar el efecto de intervenir sobre capas específicas.
- Estudio de mecánica interna de transformers: inspeccionar el grafo de atención y MLP capa por capa para analizar circuitos, cabezas de atención y su contribución a la predicción de tokens.
- Docencia y formación técnica: usar el grafo ejecutable para mostrar de forma tangible cómo fluye la información en un transformer de 2B parámetros en clase de deep learning.
- Depuración de comportamientos del modelo base: aislar capas o componentes para diagnosticar por qué determinadas entradas generan salidas erróneas, sin reentrenar.
- Reproducibilidad de experimentos: el contenedor fija la revisión exacta (`d750f5ece...`) y los pesos BF16, de modo que los experimentos de interpretabilidad realizados sobre él son reproducibles.
- Desarrollo de extensiones LARQL: servir como banco de pruebas para validar nuevas operaciones de captura, edición o análisis del grafo sobre un modelo conocido y bien documentado.
- Inferencia local en Apple Silicon: ejecutar generación de texto en un portátil con chip M-seriestanto por motivos de privacidad como de pruebas rápidas en desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada en la model card es el error máximo de log-probabilidad frente a la referencia con pesos BF16 (5,0e-05 en Metal, 1,1e-04 en CPU), que mide fidelidad numérica del contenedor VINDEX3 y no calidad del modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en BF16 para los 2B parámetros del modelo, más sobrecoste por el grafo VINDEX3 serializado (el repositorio ocupa 5,0 GB en disco). No se documentan variantes cuantizadas en este repositorio.
- GPU recomendadas: no se especifican en la model card. Para el modelo base Gemma 2B en BF16 son suficientes GPU con 8 GB de VRAM o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A10, L4, A100 u H100 sobran).
- ¿Cabe en consumer GPU?: sí, un modelo de 2B en BF16 entra holgadamente en cualquier GPU consumer con 8 GB o más.
- Opciones de despliegue: este repositorio está pensado para LARQL v0.7.0 o superior (`larql run hf://larql/gemma-1.1-2b-it ...`), en CPU o con `--metal` en Apple Silicon. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este contenedor concreto; para esos motores habría que acudir al repositorio original `google/gemma-1.1-2b-it`.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de latencia; solo el error numérico frente al modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato principal | Diferenciador | Licencia |
|---|---|---|---|---|---|
| larql/gemma-1.1-2b-it (este) | 2B densos | 8.192 | VINDEX3 (pesos BF16 + grafo LARQL) | Grafo inspeccionable, LQL para captura e intervención de activaciones | Gemma Terms of Use |
| google/gemma-1.1-2b-it | 2B densos | 8.192 | Safetensors | Modelo original, compatible con Hugging Face Transformers y ecosistema estándar | Gemma Terms of Use |
| google/gemma-2-2b-it | 2B densos | 8.192 | Safetensors | Generación posterior, mejoras de calidad en benchmarks; sin grafo inspeccionable | Gemma Terms of Use |
| Modelos Qwen2 1.5B instruct | 1.5B densos | hasta 32K según variante | Safetensors, GGUF | Licencia Apache 2.0 más permisiva para uso comercial | Apache 2.0 |

La comparativa de rendimiento cuantitativo no está disponible en la información proporcionada: la model card de este repositorio no reporta resultados de MMLU, HumanEval ni GSM8K, por lo que no se ofrecen cifras comparadas.

## Limitaciones y advertencias

- Licencia Gemma: el uso y la redistribución están sujetos a Gemma Terms of Use y a la Gemma Prohibited Use Policy. Existen restricciones explícitas en la sección 3.2 de los términos para determinados usos comerciales y duales.
- El contenedor no modifica los pesos originales; las limitaciones del modelo base (sesgos del preentrenamiento, riesgo de alucinación, conocimiento limitado a la fecha de corte de entrenamiento de Gemma 1.1) se trasladan íntegramente.
- Modelo de 2B parámetros: capacidad de razonamiento, matemáticas y código notablemente inferior a modelos de mayor tamaño; no es adecuado como modelo único en tareas complejas.
- Multilingüismo no documentado: la model card del contenedor no declara idiomas soportados y el modelo base está orientado principalmente a inglés, por lo que el rendimiento en castellano será reducido.
- Dependencia de LARQL: el contenedor exige LARQL v0.7.0 o superior; no es directamente cargable por Transformers, vLLM, llama.cpp ni Ollama sin conversión previa.
- Sin resultados de benchmarks publicados: no hay evidencia de calidad reportada por el autor del contenedor; procede remitir a la documentación de Google para el modelo base.
- Repositorio recién creado en Hugging Face con 0 descargas y 0 likes: no hay comunidad de verificación independiente; para entornos de producción conviene validar PROVENANCE.md y la integridad de los pesos antes de confiar en él.
- Repositorio de 5,0 GB frente a los aproximadamente 4 GB de pesos en BF16: el sobrecoste del grafo VINDEX3 incrementa el espacio en disco y debe tenerse en cuenta en despliegues con almacenamiento limitado.
- Precisión reducida en Metal frente a CPU: el error máximo de log-probabilidad es 5,0e-05 en Metal frente a 1,1e-04 en CPU, diferencia pequeña pero que conviene considerar si se realizan experimentos de interpretabilidad sensibles a pequeñas variaciones numéricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/larql/gemma-1.1-2b-it
- Modelo base original: https://huggingface.co/google/gemma-1.1-2b-it
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Archivos de procedencia y términos empaquetados: PROVENANCE.md y GEMMA_TERMS.txt dentro del repositorio del modelo.
