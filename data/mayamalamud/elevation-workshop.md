# MayaMalamud/elevation-workshop

## Resumen

`MayaMalamud/elevation-workshop` no es un modelo de lenguaje completo, sino un repositorio de materiales auxiliares para un taller de ajuste fino con LoRA. Contiene conjuntos de datos sinteticos en formato JSONL (`train_set.jsonl`, `golden_set.jsonl`), scripts de puntuacion y generacion de datos (`score.py`, `synth_notes.py`, `pirate_data.py`) y adaptadores LoRA organizados por clave de modelo base bajo `adapters/<model key>/`, cada uno acompanado de un `results.json`.

El repositorio no incluye los pesos del modelo base: la model card indica explicitamente que las pesos base NO estan en este repositorio. El tamano total del repo es de 0,3 GB, coherente con adaptadores LoRA y datos sinteticos, no con pesos completos. La licencia declarada es `llama3.2`, lo que sugiere que los adaptadores se entrenaron sobre un modelo de la familia Llama 3.2, aunque el modelo base concreto no se identifica en la informacion disponible.

La relevancia de este repositorio es limitada como modelo desplegable: se trata de material didactico para un taller, con una tarea de juguete ("Toy task, not clinical software" segun el autor). No debe confundirse con un modelo listo para produccion ni con software clinico. Su interes es como ejemplo reproducible de pipeline de ajuste fino LoRA y de generacion de datos sinteticos para evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptadores LoRA sobre modelo base no identificado; licencia sugiere familia Llama 3.2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptadores LoRA); datos en JSONL; scripts en Python |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base. Por la licencia (`llama3.2`) y por la estructura `adapters/<model key>/`, se deduce que se entrenaron adaptadores LoRA sobre uno o varios modelos de la familia Llama 3.2, pero la informacion proporcionada no especifica cual, ni el rango de LoRA, ni los hiperparametros de entrenamiento.

Los datos de entrenamiento son sinteticos: `train_set.jsonl` y `golden_set.jsonl` contienen "synthetic notes" generadas por `synth_notes.py` y `pirate_data.py`. El autor describe la tarea como de juguete ("Toy task, not clinical software"), por lo que no hay evidencia de un corpus real, de RLHF/DPO ni de un proceso de alineamiento. `score.py` implementa la puntuacion de los adaptadores, y cada carpeta de adaptador incluye un `results.json` con los resultados correspondientes. No se dispone de informacion sobre numero de tokens, composicion del dataset ni innovaciones tecnicas.

## Capacidades

- Ajuste fino parametrizado eficiente (LoRA) sobre modelos base de la familia Llama 3.2, segun la licencia declarada.
- Generacion de datos sinteticos mediante `synth_notes.py` y `pirate_data.py`.
- Evaluacion reproducible mediante `score.py` y los ficheros `results.json` por adaptador.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.
- El proposito es didactico (taller), no el despliegue de un modelo con capacidades de producto.

## Casos de uso

- Reproduccion de un taller de LoRA: descargar el repositorio sin cuenta y ejecutar los notebooks sobre los adaptadores y datos incluidos para entender el flujo completo de ajuste fino.
- Aprendizaje de generacion de datos sinteticos: usar `synth_notes.py` y `pirate_data.py` como plantilla para crear conjuntos de entrenamiento y evaluacion propios.
- Evaluacion de adaptadores: emplear `score.py` y comparar los `results.json` de cada modelo base para estudiar el efecto del ajuste fino.
- Prototipado de pipelines de evaluacion: reutilizar la estructura `adapters/<model key>/results.json` como convencion para organizar experimentos.
- Docencia y formacion interna: material listo para explicar LoRA, datasets sinteticos y metricas de evaluacion en un curso de IA.
- Base para experimentos controlados: partir de los datos de juguete para comparar variantes de LoRA antes de escalar a datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos resultados son los `results.json` por adaptador, cuyo contenido numerico no se detalla en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base sobre el que se apliquen los adaptadores, no identificado.
- GPU recomendadas: no disponible por la misma razon.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base; los adaptadores LoRA son ligeros (repo de 0,3 GB), pero requieren cargar los pesos base completos.
- Opciones de despliegue: los adaptadores en safetensors son compatibles con librerias estandar de PEFT (por ejemplo, transformers + peft); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo comparable a otros modelos de lenguaje, sino un conjunto de adaptadores LoRA y material de taller; no se identifican alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene los pesos del modelo base: no es desplegable por si solo.
- Tarea de juguete segun el autor: "Toy task, not clinical software"; no apto para uso clinico ni para produccion.
- Datos sinteticos: los resultados no son extrapolables a dominios reales.
- Licencia `llama3.2`: el uso comercial queda sujeto a los terminos de la licencia de Llama 3.2, que deben verificarse antes de cualquier despliegue.
- Modelo base no identificado: no se puede evaluar sesgo, alucinacion ni limitaciones de contexto o idioma del sistema final.
- Sin informacion sobre idiomas soportados ni sobre calidad multilingue.
- Repositorio con 0 descargas y 1 like: sin validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MayaMalamud/elevation-workshop
- Perfil del autor en LinkedIn: https://linkedin.com/in/maya-malamud
- Sitio web del autor: https://malamudai.com
