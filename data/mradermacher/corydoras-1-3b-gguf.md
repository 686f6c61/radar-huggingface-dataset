# mradermacher/Corydoras-1-3B-GGUF

## Resumen

Corydoras-1-3B-GGUF es la distribucion en formato GGUF de pesos cuantizados del modelo Corydoras-1-3B, publicado por el usuario mradermacher a partir del repositorio original de Kype720184. Se trata, por tanto, de un artefacto de conversion y cuantizacion y no de un modelo entrenado por el autor del repositorio: el trabajo de mradermacher consiste en generar versiones estaticas de los pesos en distintos niveles de precision para facilitar su ejecucion en CPU y GPU de consumo mediante llama.cpp y derivados.

El modelo subyacente es un transformer de aproximadamente 3.000 millones de parametros, segun indica el identificador, lo que lo situa en la franja de modelos pequenos aptos para inferencia local. La relevancia de este repositorio radica en que ofrece multiples cuantizaciones listas para descargar (desde Q2_K hasta Q8_0 e IQ4_XS), lo que permite elegir el equilibrio entre calidad y huella de memoria sin necesidad de ejecutar el proceso de cuantizacion.

No obstante, la informacion publicada es muy escasa: el repositorio no declara licencia, idiomas ni pipeline, y la model card solo contiene metadatos del proceso de cuantizacion. Cualquier evaluacion en produccion deberia partir de la documentacion del modelo original, no de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 3B (segun el nombre del modelo; dato no confirmado en la model card) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no aporta informacion sobre la arquitectura interna del modelo original: no se indican tipo de atencion, dimensiones, numero de capas, funcion de activacion ni uso de tecnicas como atencion lineal o decodificacion especulativa. El sufijo del identificador (1-3B) sugiere un modelo de 3.000 millones de parametros, pero este dato no viene acompanado de documentacion tecnica verificable en el repositorio.

Respecto al entrenamiento, se desconoce por completo el corpus utilizado, el numero de tokens, la composicion del dataset y si se aplicaron fases de ajuste como SFT, RLHF o DPO. La unica informacion tecnica disponible corresponde al proceso de conversion y cuantizacion: los metadatos indican `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que confirma que los pesos se convirtieron desde un checkpoint en formato Hugging Face y que los tensores de salida fueron cuantizados. El repositorio original del modelo es `Kype720184/Corydoras-1-3B`.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguajes de 3B, aunque no se documentan detalles.
- Razonamiento, codigo y matematicas: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 3B en CPU con llama.cpp usando alrededor de 2 a 2,5 GB de memoria, lo que resulta adecuado para prototipos en portatiles.
- Prototipado rapido de aplicaciones conversacionales: cargar la version Q8_0 en un servidor con una unica GPU permite validar flujos de generacion de texto antes de invertir en infraestructura.
- Despliegue en el borde (edge computing): las variantes Q2_K y Q3_K reducen la huella a aproximadamente 1,2 a 1,6 GB, utiles en dispositivos con memoria limitada.
- Pruebas de integracion con llama.cpp, Ollama o LM Studio: al ser GGUF, el modelo se integra directamente en estos runtimes para validar pipelines de inferencia.
- Evaluacion comparativa de cuantizaciones: disponer de todos los niveles de cuantizacion en un mismo repositorio permite medir la degradacion de calidad entre Q2_K y Q8_0 sobre la misma arquitectura.
- Experimentacion academica con modelos de escala pequena: util como linea base en estudios sobre eficiencia de cuantizacion o sobre el impacto del tamano en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (3B, aproximada segun cuantizacion): Q2_K en torno a 1,2-1,6 GB; Q4_K_M en torno a 1,8-2,3 GB; Q8_0 en torno a 3,1-3,6 GB; x-f16 en torno a 6-6,5 GB. Estimaciones derivadas del tamano del modelo, no publicadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano, una RTX 3060 de 8 GB o superior deberia alojar cualquier cuantizacion con holgura.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas para cuantizaciones de 4 bits o inferiores; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui). vLLM y TGI no consumen GGUF de forma nativa sin conversion previa a otro formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Corydoras-1-3B-GGUF | 3B (segun nombre) | No disponible | No disponible | GGUF | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para identificar modelos comparables fiables, dado que no se conoce la licencia, el contexto ni el rendimiento de este modelo.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario consultar el repositorio original `Kype720184/Corydoras-1-3B` antes de cualquier despliegue.
- Idiomas no especificados: no se garantiza soporte de castellano ni de otros idiomas distintos del que se haya usado en el entrenamiento.
- Sin datos de entrenamiento ni evaluaciones: no existen referencias de rendimiento, lo que impide estimar fiabilidad en tareas concretas.
- Riesgo de alucinacion: inherente a los modelos generativos de 3B; la ausencia de evaluaciones agrava la incertidumbre.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la calidad frente a Q8_0 o x-f16; conviene validar la idoneidad del nivel elegido.
- Modelo derivado: el repositorio es una conversion de terceros; los problemas de calidad o seguridad deben atribuirse al modelo original.
- Actualizacion muy reciente (2026-12-30) con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Corydoras-1-3B-GGUF
- Modelo original: https://huggingface.co/Kype720184/Corydoras-1-3B
