# larql/gemma-3-270m

## Resumen
`larql/gemma-3-270m` es un contenedor VINDEX3 del modelo base `google/gemma-3-270m` (Gemma 3, 270 M de parámetros) publicado por el usuario larql. No es un fine-tune ni una variante entrenada: los pesos BF16 originales de Google se repaquetizan sin modificar junto con la estructura del modelo como grafo ejecutable e inspeccionable, pensado para la herramienta LARQL (captura e intervenciones con LQL).

Su relevancia es de tipo infraestructural: permite ejecutar un modelo base de 270 M en CPU —y con Metal en Apple Silicon— desde un único contenedor con pesos y topología, lo que facilita tareas de interpretabilidad y experimentación sobre la estructura interna de la red. El repositorio ocupa 0,6 GB y exige LARQL v0.7.0 o superior. Al ser un modelo base, completa texto y carece de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-3-270m); empaquetada como grafo ejecutable VINDEX3 |
| Parametros totales | 270 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el contenedor incluye los pesos BF16 originales sin modificar |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (https://ai.google.dev/gemma/terms) |
| Formato de pesos | Contenedor VINDEX3 (BF16); verificación y digests en PROVENANCE.md |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de `google/gemma-3-270m`, un transformer denso de 270 M de parámetros. Este repositorio no aporta entrenamiento propio: repaquetiza los pesos BF16 del checkpoint `google/gemma-3-270m@9b0cfec892e2bc2afd938c98eabe4e4a7b1e0ca1` sin modificar y añade la estructura del modelo como grafo ejecutable e inspeccionable en formato VINDEX3, consumible por LARQL.

La innovación técnica aquí no está en el modelo sino en el formato: VINDEX3 expone la topología de la red para capturas e intervenciones (LQL) sobre las activaciones, lo que permite inspeccionar y modificar el comportamiento interno del modelo durante la inferencia. No se documentan datos de entrenamiento, composición del dataset ni fases de alineamiento (RLHF/DPO) en la información disponible.

## Capacidades
- Generación de texto en modo continuación: es un modelo base sin plantilla de chat.
- Inspección estructural e intervenciones mediante LQL (captura de activaciones y modificaciones sobre el grafo).
- Ejecución en CPU y en Apple Silicon con `larql run --metal`; error máximo de log-probabilidad de 2,8e-04 en Metal frente a 1,5e-04 en CPU para secuencias de más de 528 tokens.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Interpretabilidad mecanística: ejecutar el modelo en CPU con LARQL y usar las capturas LQL para estudiar cómo se representan conceptos en las capas de un transformer de 270 M, aprovechando que el contenedor expone la estructura como grafo.
- Intervenciones en activaciones: aplicar ediciones LQL sobre el grafo para experimentar con steering o ablación de componentes y medir el efecto en las probabilidades de salida.
- Validación de fidelidad numérica: comparar log-probabilidades entre CPU y Metal (2,8e-04 frente a 1,5e-04) para verificar la reproducibilidad de la decodificación en ambos backends.
- Prototipado de pipelines de análisis en portátil: el modelo de 270 M y 0,6 GB de repositorio cabe en un equipo sin GPU y permite desarrollar flujos de inspección antes de escalar a modelos mayores.
- Educación y demostraciones: ilustrar el funcionamiento interno de un transformer con un modelo pequeño que se ejecuta en una sola llamada (`larql run hf://larql/gemma-3-270m "The capital of France is"`).
- Evaluación de formato VINDEX3: servir como ejemplo de referencia del contenedor (con PROVENANCE.md y digests) para quien quiera empaquetar otros modelos en el mismo formato.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de rendimiento es la fidelidad de log-probabilidad frente a la referencia: 2,8e-04 de error máximo en Metal y 1,5e-04 en CPU para secuencias superiores a 528 tokens.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; por tamaño (270 M en BF16) la inferencia es viable en memoria de sistema en CPU.
- GPU recomendadas: no se especifica ninguna; el soporte documentado es CPU y Metal (Apple Silicon).
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Despliegue: exclusivamente LARQL v0.7.0 o superior, con `larql run` (CPU) y `larql run --metal` (Apple Silicon). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta precisión numérica en ambos backends.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larql/gemma-3-270m | 270 M | no disponible | VINDEX3 (BF16) | Gemma Terms of Use | Hugging Face (0 descargas, 0 likes) |
| google/gemma-3-270m | 270 M | no disponible | Safetensors (checkpoint original) | Gemma Terms of Use | Hugging Face (modelo base oficial) |

No se dispone de datos de rendimiento comparativos ni de otros contenedores VINDEX3 con los que contrastar.

## Limitaciones y advertencias
- Es un modelo base: no tiene plantilla de chat ni alineamiento conversacional; genera continuaciones de texto.
- Requiere LARQL v0.7.0 o posterior; no es utilizable con runtimes convencionales sin conversión.
- Los pesos son los originales de Google sin modificar: hereda cualquier limitación, sesgo y riesgo de alucinación del modelo base.
- Licencia Gemma Terms of Use: el uso y la redistribución quedan sujetos a las restricciones de la sección 3.2 y a la Gemma Prohibited Use Policy; es obligatorio revisar ambos documentos antes de un uso comercial.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.
- El autor del repositorio no es Google; la trazabilidad está en PROVENANCE.md y los digests.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia pública de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/larql/gemma-3-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Formato VINDEX3: https://vindex3.org
- LARQL (repositorio): https://github.com/chrishayuk/larql
- Términos de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
