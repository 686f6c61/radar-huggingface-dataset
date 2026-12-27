# larql/gemma-3-270m

## Resumen

`larql/gemma-3-270m` es un contenedor VINDEX3 del modelo `google/gemma-3-270m` (Gemma 3 base, 270 millones de parámetros) publicado por el usuario `larql` el 24 de diciembre de 2026. No es un modelo entrenado desde cero ni un fine-tune con datos nuevos: contiene los pesos BF16 originales de Google sin modificar y añade la estructura del modelo como un grafo ejecutable e inspeccionable que puede recorrer el runtime LARQL.

El objetivo del paquete es la interpretabilidad mecanística y el análisis estructural: permite ejecutar el modelo en CPU o en Apple Silicon con `larql run`, lanzar consultas LQL y aplicar intervenciones sobre componentes internos, algo que los formatos de pesos convencionales no exponen de forma directa. El tamaño del repositorio es de 0,6 GB.

Su relevancia es acotada pero específica: quien necesite hacer experimentos de intervención o trazado sobre un transformer pequeño y de licencia abierta dispone de un contenedor ya empaquetado, con verificación de procedencia incluida, a cambio de depender de una herramienta concreta y de renunciar al uso conversacional (es un modelo base sin plantilla de chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3); el contenedor añade un grafo de estructura ejecutable VINDEX3 |
| Parametros totales | 270 millones (modelo base `google/gemma-3-270m`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el contenedor incluye los pesos BF16 originales sin modificar |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | Contenedor VINDEX3 (librería `larql`), con pesos BF16; tamaño de repo 0,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-270m`, un transformer de la familia Gemma 3 con 270 millones de parámetros. Este repositorio no documenta el proceso de entrenamiento de Google (tokens, composición del dataset, RLHF/DPO) ni detalles de capas, cabezas de atención o dimensiones ocultas; en la información disponible no consta nada de ello.

La aportación técnica del paquete es el formato VINDEX3: los pesos BF16 se conservan intactos y la estructura del modelo se exporta como grafo inspeccionable sobre el que se pueden aplicar intervenciones en tiempo de ejecución mediante LQL. El autor reporta errores de probabilidad logarítmica máxima de 2,8e-04 en backend Metal y 1,5e-04 en CPU por encima de 528 tokens; el backend `reference`, pensado para diagnóstico, supera su propio límite de precisión con un error máximo de 5,7e-3 a 528 tokens (el float32 de Hugging Face registra 5,6e-3 en el mismo punto). El modelo se codificó desde la revisión `9b0cfec892e2bc2afd938c98eabe4e4a7b1e0ca1` del repositorio de Google.

## Capacidades

- Generación de texto: es un modelo base, completa texto a partir de un prefijo sin formato de instrucciones.
- Captura e intervenciones LQL: permite registrar activaciones y modificar componentes internos del grafo durante la inferencia.
- Inspección estructural: la arquitectura del modelo se expone como grafo ejecutable consultable.
- Ejecución en CPU y en Apple Silicon mediante el backend Metal (`larql run --metal`).
- No dispone de plantilla de chat, por lo que no está orientado a diálogo ni a instrucciones conversacionales.
- No consta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de mecanismos internos: ejecutar el modelo con LQL para capturar activaciones de capas y cabezas concretas y estudiar qué componentes intervienen en una predicción determinada, aprovechando que la estructura completa es un grafo inspeccionable.
- Intervenciones de tipo ablation o steering: modificar la activación de una capa o atención durante la generación para medir el efecto sobre la distribución de salida, con los errores numéricos reportados por el autor como referencia de precisión.
- Investigación reproducible sobre transformers pequeños: el repositorio incluye `PROVENANCE.md` con digests y la revisión exacta del modelo base, lo que facilita reproducir experimentos y verificar que los pesos son los originales.
- Validación de precisión de backends: comparar las salidas de Metal, CPU y el backend `reference` frente al float32 de Hugging Face usando los valores de error publicados como línea base de aceptación.
- Docencia y prototipado en portátiles Apple Silicon: al ejecutarse en CPU o Metal con 270 millones de parámetros y 0,6 GB de repo, sirve para demostraciones de interior de un modelo sin GPU dedicada.
- Pruebas de infraestructura ML: usar el modelo como carga de trabajo ligera para validar pipelines de descarga, verificación de integridad y ejecución local con LARQL >= 0.7.0 antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato numérico de rendimiento corresponde a la fidelidad numérica de las salidas frente a la implementación de referencia: error máximo de probabilidad logarítmica de 2,8e-04 en Metal y 1,5e-04 en CPU por encima de 528 tokens, y 5,7e-3 en el backend `reference` a 528 tokens. No hay cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 270 millones de parámetros en BF16 el peso ronda los 0,54 GB, por lo que en la práctica cabe en memoria de cualquier GPU de consumo moderna.
- GPU recomendadas: no se especifican en la documentación. El autor solo documenta ejecución en CPU y en Apple Silicon con `larql run --metal`; no hay referencias a CUDA, A100, H100 ni RTX 4090.
- GPU de consumo: el modelo cabe con holgura en GPU de consumo por tamaño, pero la información proporcionada solo acredita backends de CPU y Metal, no rutas CUDA.
- Opciones de despliegue: runtime LARQL v0.7.0 o superior, mediante `larql run hf://larql/gemma-3-270m "prompt"` y `larql run --metal`. No hay conversión documentada a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Observaciones |
|---|---|---|---|---|---|
| `larql/gemma-3-270m` (este) | 270 M | No disponible | VINDEX3 para LARQL | Gemma Terms of Use | Pesos BF16 sin modificar más grafo inspeccionable; requiere LARQL >= 0.7.0 |
| `google/gemma-3-270m` | 270 M | No disponible | Pesos originales (Hugging Face) | Gemma Terms of Use | Modelo base del que procede el contenedor |
| Alternativas comparables de 270M | No disponible | No disponible | No disponible | No disponible | No consta información de modelos equivalentes en la documentación consultada |

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones ni mantiene roles; solo completa texto.
- No se documentan capacidades multilingües, contexto máximo ni cobertura de tareas; no asuma comportamiento específico en idiomas distintos del que use el modelo base.
- Riesgo de alucinación: como cualquier modelo de 270 millones de parámetros de tipo base, la probabilidad de afirmaciones plausibles pero incorrectas es alta. No hay evaluación publicada que lo acote.
- Dependencia fuerte del runtime: requiere LARQL v0.7.0 o superior y usa la librería `larql`; no es directamente consumible por los runners habituales.
- El backend `reference` no cumple su límite de precisión en este modelo a 528 tokens; no debe usarse cuando se necesite fidelidad numérica alta.
- Licencia Gemma Terms of Use: incluye restricciones de uso (sección 3.2) y la Gemma Prohibited Use Policy. El contenedor redistribuye pesos de Google sin modificar; cualquier uso o redistribución queda sujeta a esos términos, que conviene revisar antes de un uso comercial.
- El repositorio no presenta adaptación ni fine-tune: no ha habido entrenamiento adicional por parte de `larql`, de modo que las hipotéticas mejoras de calidad respecto al modelo base no existen.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni de soporte de la comunidad.
- No hay benchmarks publicados que permitan comparar rendimiento frente a otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larql/gemma-3-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Formato VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Procedencia y digests: `PROVENANCE.md` dentro del repositorio de Hugging Face
- Copia de los términos: `GEMMA_TERMS.txt` dentro del repositorio de Hugging Face
