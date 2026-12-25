# KOHENOOR-AI/kai-nano-v0

## Resumen

kai-nano-v0 es un modelo de generacion de texto de muy pequeno tamano (60.310.016 parametros, aproximadamente 60 millones) desarrollado por KOHENOOR-AI y publicado en Hugging Face bajo licencia Apache 2.0. El modelo esta orientado a su uso como chatbot en dispositivos locales, con enfasis explicito en inferencia offline sobre CPU, segun las etiquetas de su model card (small-language-model, on-device, offline, cpu). El repositorio ocupa apenas 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para entornos con recursos muy limitados.

Su relevancia radica precisamente en esa restriccion: un modelo de ~60M de parametros distribuido en formato GGUF y con soporte para Ollama permite desplegar un asistente conversacional basico sin acceso a red ni GPU dedicada, algo poco habitual en modelos medianos o grandes. El acceso al repositorio es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

La informacion publicada sobre el modelo es escasa en cuanto a arquitectura interna, datos de entrenamiento y resultados de evaluacion, por lo que la mayoria de las especificaciones tecnicas detalladas aparecen como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje de tipo transformer segun la pipeline text-generation; detalles no publicados) |
| Parametros totales | 60.310.016 (aproximadamente 60 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefactos publicados en GGUF; niveles concretos no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (etiqueta gguf); otros formatos no disponibles |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su etiquetado como small-language-model y su pipeline de text-generation, por lo que no se puede confirmar si emplea un transformer estandar, mecanismos de atencion lineal u otra variante. Con 60.310.016 parametros totales, el modelo se situa en el rango de los modelos ultraligeros y encaja en la categoria de generacion de texto para dispositivos (on-device) y ejecucion en CPU.

Tampoco se han publicado datos sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, proceso de alineamiento (RLHF, DPO u otros) o tecnicas de optimizacion como decodificacion especulativa. El modelo se distribuye en formato GGUF, lo que sugiere un flujo de trabajo orientado a llama.cpp y Ollama para inferencia quantizada, aunque los niveles concretos no se especifican.

## Capacidades

- Generacion de texto en ingles, segun el unico idioma declarado en los metadatos del Hub.
- Orientacion a chatbot conversacional, segun las etiquetas chatbot y text-generation.
- Diseno para ejecucion local y sin conexion (offline) sobre CPU, segun las etiquetas on-device, offline y cpu.
- Compatibilidad con APIs estilo endpoints, segun la etiqueta endpoints_compatible.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Asistente conversacional sin conexion en equipos de bajos recursos: con ~60M de parametros y artefactos GGUF, el modelo puede ejecutarse en CPU sin red, lo que permite integrar un chatbot en portatiles, puestos de trabajo aislados o entornos con conectividad intermitente.
- Prototipado rapido de aplicaciones de chat en local: la compatibilidad con Ollama y el reducido tamano del repositorio (0,1 GB) facilitan levantar un endpoint de generacion de texto para pruebas de integracion antes de migrar a modelos mayores.
- Filtro o preprocesado textual en pipelines ligeros: su coste de inferencia bajo lo hace apto para tareas de generacion de etiquetas breves, reformulacion o resumenes cortos en sistemas donde no es viable cargar modelos de varios miles de millones de parametros.
- Educacion y aprendizaje de despliegue de LLM: al ser ejecutable en CPU y estar licenciado bajo Apache 2.0, sirve como caso practico para estudiar cuantizacion GGUF, tokenizacion e inferencia local en un entorno controlado.
- Aplicaciones embebidas o edge computing: equipos sin GPU dedicada pueden ejecutar inferencia de texto con un modelo de 60M de parametros para respuestas basicas o completado de texto en interfaces locales.
- Evaluacion de seguridad y reproducibilidad: el acceso restringido (gated) y la licencia permisiva permiten auditar el comportamiento de un modelo pequeno en escenarios de generacion de texto antes de incorporarlo a un flujo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 60.310.016 parametros, la inferencia en FP16 requeriria aproximadamente 120 MB solo de pesos, y en cuantizaciones GGUF de 4 bits alrededor de 30-40 MB, valores estimados a partir del numero de parametros y no publicados por el autor.
- GPU recomendadas: no disponibles; el modelo esta orientado a CPU segun sus etiquetas.
- Compatibilidad con GPU de consumo: no declarada. Por tamano, cualquier GPU de consumo seria suficiente en terminos de memoria, pero no hay datos de rendimiento que lo confirmen.
- Opciones de despliegue: GGUF y Ollama son los formatos y herramientas sugeridos por las etiquetas del Hub; llama.cpp es el ejecutor natural para GGUF; soporte en vLLM o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-nano-v0 (KOHENOOR-AI) | 60.310.016 | no disponible | no disponible | Apache 2.0 | Hugging Face, acceso restringido (gated), formato GGUF |
| Alternativas comparables de ~60M-100M para on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; un modelo de 60M de parametros entrenado en ingles tiende a presentar sesgos y conocimientos limitados, pero no hay documentacion al respecto en la ficha.
- Riesgo de alucinacion: alto por su reducido tamano y por la ausencia de evaluaciones publicadas; no se recomienda su uso en tareas que exijan exactitud factual sin supervision.
- Limitaciones de idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar conversaciones multi-turno largas con garantias.
- Restriccion de acceso: el repositorio es gated; es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que afecta a la automatizacion de pipelines de descarga.
- Licencia: Apache 2.0, permisiva para uso comercial y modificacion, con obligacion de conservar avisos de licencia y atribucion.
- Caveat de produccion: la ausencia de benchmarks publicados y de documentacion sobre contexto y cuantizacion hace recomendable una evaluacion propia antes de usar el modelo en cualquier entorno productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KOHENOOR-AI/kai-nano-v0
- DOI asociado: doi:10.57967/hf/12800 (https://doi.org/10.57967/hf/12800)
- Repositorio o paper adicional, blog o demo: no disponible en la informacion proporcionada.
