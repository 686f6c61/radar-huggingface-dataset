# EryriLabs/DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B es un modelo de lenguaje de 8.030.261.312 parametros (~8B) publicado por EryriLabs, un proyecto personal de investigacion abierta a cargo de Dwain Barnes. Se trata de un merge de dos modelos preentrenados realizado con mergekit mediante el metodo SLERP: por un lado, deepseek-ai/DeepSeek-R1-Distill-Llama-8B, un modelo destilado de razonamiento con etiquetas think; por otro, CopyleftCultivars/llama-3.1-natural-farmer-16bit, un ajuste de Llama 3.1 orientado a tematica agricola y de dominio natural.

El objetivo del merge es combinar las capacidades de razonamiento paso a paso del destilado de DeepSeek R1 con el conocimiento de dominio del modelo "farmer", manteniendo el tamano compacto de 8B parametros para que pueda ejecutarse en hardware de consumo. La distribucion se realiza en formato GGUF, lo que facilita su uso con llama.cpp, Ollama y otros motores de inferencia local.

Es relevante ahora porque los merges de modelos de razonamiento con modelos de dominio especifico son una tecnica de bajo coste para obtener capacidades especializadas sin reentrenamiento, y porque el formato GGUF permite desplegar un modelo con modo de razonamiento en equipos de escritorio. La informacion publicada sobre el modelo es muy limitada: no se detallan benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.1 8B, con destilado de razonamiento de DeepSeek R1) |
| Parametros totales | 8.030.261.312 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los modelos base Llama 3.1 soportan 128K, pero no se confirma en la ficha) |
| Tipos de cuantizacion | GGUF (autoquant); niveles concretos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 37,2 GB, con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Se genero con mergekit aplicando el metodo SLERP (spherical linear interpolation) con los parametros `t: [0, 0.5, 0.25]`, usando deepseek-ai/DeepSeek-R1-Distill-Llama-8B como modelo base y dtype bfloat16. Los dos modelos fusionados comparten la arquitectura Llama 3.1 de 8B parametros, lo que hace compatible la interpolacion de pesos capa por capa.

El componente DeepSeek-R1-Distill-Llama-8B aporta el comportamiento de razonamiento destilado de DeepSeek R1, que emplea etiquetas think para separar el razonamiento interno de la respuesta final. El componente llama-3.1-natural-farmer-16bit aporta un ajuste de Llama 3.1 orientado a contenido agricola y natural. No se publican datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en ninguno de los modelos base en la informacion disponible. Tras el merge, el autor aplico un proceso de autoquant para generar las cuantizaciones GGUF.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento paso a paso mediante etiquetas think heredado del destilado de DeepSeek R1.
- Conocimiento de dominio agricola y natural heredado del modelo farmer.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistente de consultas agricolas en local: el modelo puede responder preguntas sobre cultivos, practicas de campo o gestion agricola combinando el conocimiento de dominio del modelo farmer con el razonamiento estructurado del destilado R1, ejecutandose en un equipo de escritorio con GPU de consumo gracias al formato GGUF.
- Razonamiento asistido en entornos sin conexion: al distribuirse en GGUF, puede desplegarse con llama.cpp u Ollama en equipos aislados (explotaciones rurales, entornos sin acceso a internet) para tareas de analisis y planificacion con modo de razonamiento.
- Prototipado de aplicaciones conversacionales: su tamano de 8B y su compatibilidad con endpoints permiten usarlo como backend de chat en pruebas de concepto donde se quiera evaluar el efecto del merge sobre el estilo de respuesta.
- Educacion y divulgacion tecnica: util para demostrar en talleres o articulos como un merge SLERP con mergekit modifica el comportamiento de un modelo de razonamiento al combinarlo con un modelo de dominio.
- Generacion de borradores con trazabilidad de razonamiento: las etiquetas think permiten inspeccionar el proceso intermedio del modelo, util en tareas donde se quiere revisar el razonamiento antes de aceptar la respuesta final.
- Experimentacion en investigacion abierta: como punto de partida para estudiar tecnicas de merge de modelos de razonamiento y medir su impacto en tareas de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16-18 GB en cuantizacion de 16 bits (BF16); en torno a 4,5-5 GB con cuantizacion Q4_K_M y aproximadamente 8-9 GB en Q8_0. Las cifras exactas dependen de la cuantizacion concreta, no detallada en la ficha.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto largo; RTX 4090 o RTX 3090 para BF16 sin problemas; RTX 3060 12 GB, RTX 4070 o superiores para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones GGUF de 4-5 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados. vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B | ~8B | no disponible | Si (etiquetas think) | no disponible | GGUF |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | ~8B | 128K (segun model card del original) | Si (etiquetas think) | MIT (segun el original) | safetensors, GGUF |
| CopyleftCultivars/llama-3.1-natural-farmer-16bit | ~8B | 128K (Llama 3.1) | No | no disponible | safetensors |
| Llama 3.1 8B Instruct | ~8B | 128K | No | Llama 3.1 Community License | safetensors, GGUF |

La comparativa se limita a los modelos base del merge y al Llama 3.1 Instruct de referencia, ya que no hay datos de rendimiento del modelo fusionado. El modelo combinado hereda la arquitectura y el tamano de sus progenitores, pero su comportamiento especifico no esta medido en la informacion disponible.

## Limitaciones y advertencias

- Alucinaciones: el autor advierte explicitamente de que los modelos de lenguaje pueden generar contenido inexacto, incompleto o sesgado; los outputs no deben usarse como consejo legal, medico, financiero ni en decisiones de alto riesgo.
- Licencia no disponible: no se especifica la licencia del modelo fusionado; el autor indica que el usuario debe cumplir con las licencias de los modelos base, lo que introduce incertidumbre para uso comercial.
- Modelo de hobby: el autor lo declara como proyecto personal de investigacion abierta, proporcionado "AS IS" y sin garantias de ningun tipo.
- Sin datos de evaluacion: no hay benchmarks publicados que permitan verificar si el merge mejora o degrada las capacidades de razonamiento del destilado original.
- Idioma y contexto: no se confirman los idiomas soportados ni la longitud de contexto efectiva tras el merge.
- Riesgo de degradacion por merge: la interpolacion SLERP de dos modelos con ajustes distintos puede producir respuestas incoherentes o mezclar estilos; no hay evaluacion publicada que lo descarte.
- Uso en produccion: no recomendado sin evaluacion previa propia, dado que no hay garantias de calidad, soporte ni licencia clara.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/DeepSeek-R1-Distill-Llama-Thinking-Farmer-8B-GGUF
- Modelo base 1: https://huggingface.co/CopyleftCultivars/llama-3.1-natural-farmer-16bit
- Modelo base 2: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- mergekit: https://github.com/cg123/mergekit
