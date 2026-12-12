# benANONYMOUS/DoorZekor-WAN2.2-14B-Rapid-AllInOne-GGUF-NSFW-v10

## Resumen

DoorZekor-WAN2.2-14B-Rapid-AllInOne-GGUF-NSFW-v10 es una cuantizacion en formato GGUF de un modelo de la familia WAN 2.2, publicada por el usuario benANONYMOUS en Hugging Face. El modelo base declarado es Phr00t/WAN2.2-14B-Rapid-AllInOne, un derivado afinado de WAN 2.2, la familia de modelos generativos de video de Alibaba. La model card es extremadamente escueta y se limita a indicar que se trata de una conversion a GGUF realizada con las herramientas de city96 (ComfyUI-GGUF), sin aportar informacion sobre el proceso de entrenamiento, los datos utilizados ni las capacidades reales del modelo.

El repositorio tiene un tamano de 175,1 GB y declara 16.394.878.784 parametros reales en safetensors, lo que corresponde a un modelo denso de aproximadamente 16B de parametros (comercializado como "14B"). Esta etiquetado como `not-for-all-audiences`, lo que indica contenido para adultos, y esta orientado exclusivamente al idioma ingles. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada desde el punto de vista de la investigacion: no hay benchmarks publicados, no hay documentacion tecnica propia y el modelo no registra descargas ni interacciones en el momento de la consulta. Se trata, por tanto, de un artefacto derivado de un modelo de generacion de video, no de un LLM de proposito general, y debe evaluarse con cautela en cualquier contexto de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia WAN 2.2, orientada a generacion de video; detalles no publicados en la model card) |
| Parametros totales | 16.394.878.784 (segun safetensors); comercializado como 14B |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (la model card no detalla los niveles Q4, Q5, Q8, etc. incluidos) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 175,1 GB); el modelo base se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la model card. El nombre del modelo base (WAN2.2-14B-Rapid-AllInOne) remite a la familia WAN 2.2 de Alibaba, especializada en generacion de video, pero el autor no documenta si se trata de un transformer de difusion, un modelo hibrido o una variante afinada para otro tipo de tarea. El sufijo "Rapid-AllInOne" del modelo base sugiere un afinado orientado a inferencia rapida y a cubrir multiples tareas en un solo checkpoint, pero no hay documentacion que lo confirme.

Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica concreta es que la cuantizacion a GGUF se realizo con las herramientas de conversion automatica de city96 para ComfyUI, lo que vincula el modelo al ecosistema de ComfyUI y a flujos de trabajo de generacion visual. Cualquier afirmacion adicional sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.) seria especulativa y no se incluye.

## Capacidades

- Generacion de contenido visual: por herencia del modelo base WAN 2.2, presumiblemente orientado a generacion de video o imagen, aunque la model card no lo confirma explicitamente.
- Contenido para adultos: el tag `not-for-all-audiences` y el sufijo NSFW indican que el afinado esta orientado a contenido explicito.
- Integracion con ComfyUI: el formato GGUF y el uso de las herramientas de city96 permiten cargarlo en flujos de ComfyUI.
- Idioma: solo ingles declarado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo `en`).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de video o imagen en local con ComfyUI: el formato GGUF y la integracion con las herramientas de city96 permiten cargar el modelo en flujos de trabajo de ComfyUI en equipos con VRAM limitada, reduciendo el peso respecto al checkpoint original.
- Prototipado de contenido visual para adultos: el afinado NSFW lo hace adecuado para experimentacion en pipelines de generacion de contenido explicito, siempre que se cumplan los requisitos legales y eticos del entorno.
- Investigacion sobre cuantizacion: util como caso de estudio de como se comporta un modelo de ~16B cuantizado a GGUF en terminos de calidad y velocidad frente al original.
- Pruebas de compatibilidad de herramientas: sirve para validar flujos de conversion automatica de city96 y la carga de GGUF en ComfyUI antes de adoptar modelos mas grandes.
- Despliegue en hardware de consumo: al estar cuantizado, puede ejecutarse en GPUs consumer con suficiente VRAM, a diferencia del checkpoint completo.
- Evaluacion comparativa de derivados: permite comparar el rendimiento del afinado "Rapid-AllInOne" frente a otras variantes de WAN 2.2 en tareas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo denso de ~16B en GGUF suele requerir entre 8 y 12 GB de VRAM en cuantizaciones Q4, y entre 16 y 24 GB en Q8, pero el autor no publica cifras.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar que funcione en RTX 3090, RTX 4090 y GPUs profesionales (A100, H100) para cuantizaciones altas.
- GPU consumer: probablemente viable en RTX 4090 (24 GB) y, en cuantizaciones bajas, en GPUs de 12-16 GB, aunque sin confirmacion del autor.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GGUF de city96; llama.cpp u otros runners GGUF solo si el modelo es compatible con ellos (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DoorZekor-WAN2.2-14B-Rapid-AllInOne-GGUF-NSFW-v10 | ~16,4B | no disponible | Apache 2.0 | GGUF | Afinado NSFW, solo ingles, sin benchmarks |
| Phr00t/WAN2.2-14B-Rapid-AllInOne (base) | ~14B (declarado) | no disponible | no disponible | safetensors (presumible) | Modelo original del que deriva esta cuantizacion |
| WAN 2.2 (familia original de Alibaba) | variable | no disponible | no disponible | no disponible | Familia de generacion de video de referencia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como `not-for-all-audiences` y afinado para contenido explicito; su uso requiere cumplir la legislacion aplicable y las politicas de la plataforma.
- Documentacion practicamente inexistente: no hay informacion sobre arquitectura, entrenamiento, contexto ni benchmarks, lo que dificulta evaluar su calidad.
- Riesgo de alucinacion y artefactos: sin datos de evaluacion, no puede descartarse la generacion de contenido incoherente o defectuoso.
- Idioma: solo se declara ingles; el rendimiento en castellano es desconocido y probablemente deficiente.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido NSFW puede estar sujeto a restricciones adicionales segun la jurisdiccion y el modelo base podria tener condiciones propias no reflejadas.
- Sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o correccion de errores.
- Tamano del repo: 175,1 GB, lo que implica requisitos de almacenamiento considerables y descargas lentas.
- Compatibilidad: al ser un GGUF para ComfyUI, su uso fuera de ese ecosistema no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/DoorZekor-WAN2.2-14B-Rapid-AllInOne-GGUF-NSFW-v10
- Modelo base: https://huggingface.co/Phr00t/WAN2.2-14B-Rapid-AllInOne
- Herramienta de conversion: https://github.com/city96/ComfyUI-GGUF/tree/auto_convert/tools
