# namuguru/graft-1b-full

## Resumen

`namuguru/graft-1b-full` es un repositorio publicado por el usuario namuguru en Hugging Face que, por sus etiquetas (crosscoder, sparse-autoencoder, interpretability, training-dynamics), corresponde a un artefacto de interpretabilidad mecanicista y no a un modelo generativo de texto al uso. El nombre sugiere un crosscoder entrenado sobre representaciones de un modelo de aproximadamente 1.000 millones de parametros, orientado al estudio de dinamicas de entrenamiento.

El repositorio ocupa 5,7 GB y esta asociado al dataset `namuguru/canopy-crosscoder`. La licencia figura como "other" y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. No se dispone de informacion sobre arquitectura del modelo base, contexto, idiomas ni resultados de evaluacion en la informacion proporcionada.

Su relevancia es acotada: se trata de un artefacto de investigacion para analizar caracteristicas internas y su evolucion durante el entrenamiento, no de un modelo listo para produccion. Cualquier uso como generador de texto requeriria el modelo base subyacente, que no se identifica en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repositorio); arquitectura del modelo base no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (acceso restringido, gated) |
| Formato de pesos | No disponible (tamano del repo: 5,7 GB) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un crosscoder, una variante de sparse autoencoder disenada para comparar representaciones entre modelos o entre checkpoints de un mismo modelo. El objetivo declarado por las etiquetas es el estudio de dinamicas de entrenamiento ("training-dynamics") y la interpretabilidad ("interpretability").

No se proporciona informacion sobre el modelo base sobre el que se entrena el crosscoder, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. El dataset asociado, `namuguru/canopy-crosscoder`, aparece referenciado en las etiquetas, pero no se detalla su contenido.

## Capacidades

- Extraccion y analisis de caracteristicas dispersas (sparse features) de las activaciones de un modelo base.
- Comparacion de representaciones entre checkpoints para estudiar la evolucion de caracteristicas durante el entrenamiento.
- Soporte de interpretabilidad mecanicista: identificacion de direcciones o caracteristicas asociadas a conceptos concretos.
- No es un modelo generativo: no se documenta generacion de texto, codigo, matematicas, vision ni capacidades multilingues.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Analisis de dinamicas de entrenamiento: cargar el crosscoder y comparar las caracteristicas activas en distintos checkpoints del modelo base para detectar cuando emergen conceptos concretos durante el preentrenamiento.
- Auditoria de representaciones: inspeccionar que caracteristicas del modelo base se activan ante un conjunto de prompts y evaluar si existen direcciones asociadas a sesgos o contenidos sensibles.
- Investigacion academica en interpretabilidad: usar el crosscoder como herramienta de referencia en experimentos de sparse dictionary learning sobre modelos de ~1B de parametros.
- Deteccion de cambios por fine-tuning: comparar representaciones antes y despues de un ajuste supervisado para localizar que subespacios se modifican.
- Reproducibilidad de experimentos: el dataset `namuguru/canopy-crosscoder` permite replicar el entrenamiento del crosscoder si se dispone del modelo base y del pipeline original.
- Desarrollo de tecnicas de monitorizacion: integrar el crosscoder en un pipeline de evaluacion interna para detectar deriva de comportamiento entre versiones de un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un artefacto de interpretabilidad y no de un modelo generativo, las metricas habituales (MMLU, HumanEval, GSM8K) no son aplicables directamente.

## Requisitos de hardware

- El repositorio ocupa 5,7 GB; se requiere al menos ese espacio en disco para la descarga.
- VRAM estimada para inferencia: no disponible. Depende del tamano real de los tensores del crosscoder, que no se detalla.
- GPU recomendadas: no disponible. Para crosscoders de este volumen, una GPU con 16-24 GB de VRAM (RTX 4090, A10, L4) suele ser suficiente, pero no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, en funcion del tamano efectivo de los tensores; no confirmado.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje servible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada crosscoders comparables publicados con nombre, tamano y licencia verificables.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia "other": las condiciones concretas de uso comercial no se detallan; deben consultarse en el repositorio antes de cualquier uso en produccion.
- No es un modelo generativo: no debe emplearse como sustituto de un LLM para tareas de texto, codigo o razonamiento.
- Dependencia de un modelo base no identificado: sin el modelo base y la configuracion de entrenamiento, el crosscoder no es utilizable de forma autonoma.
- Sin documentacion de sesgos, alucinacion ni cobertura idiomatica: no disponible en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion y actualizacion en 2026: verificar la vigencia y el mantenimiento del repositorio antes de basar experimentos en el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-1b-full
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
