# cobluestars/Raika-Mistral-Nano-V3_Preview

## Resumen

Raika-Mistral-Nano-V3_Preview es un adaptador experimental publicado por el usuario cobluestars sobre el modelo base unsloth/NemoChonk-Nano-95B-A7B-Preview, orientado a un proyecto personal de compania de IA (AI companion). El objetivo declarado es transferir la identidad y el estilo conversacional de un personaje llamado Raika (una "loba" que habla en coreano informal y disfruta de matematicas y programacion) al modelo base Mistral, mediante una puerta de control aprendida (gate) y un adaptador de respuestas.

La publicacion es un preview de la version V3 y se distribuye con finalidad experimental: el propio autor advierte de que la auto-presentacion puede variar y de que las respuestas pueden repetir expresiones y tratamientos cortos. No se publican conversaciones de entrenamiento ni datos del entrenamiento. El repositorio ocupa 0.0 GB y esta etiquetado con la tarea image-text-to-text, aunque el adaptador editado se centra en auto-presentaciones de texto corto.

Su relevancia es limitada fuera del proyecto: se trata de un adaptador de nicho, sin descargas ni likes en el momento de la consulta, que exige un worker personalizado de vLLM y el checkpoint base fijado a un commit concreto. Sirve como ejemplo de transferencia de persona sobre un modelo multimodal de gran tamano con arquitectura MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo base NemoChonk-Nano-95B-A7B-Preview (la arquitectura del base no se detalla en la informacion; por el nombre, se sugiere MoE con 95B totales y 7B activos) |
| Parametros totales | 95B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | A7B en el modelo base (segun el nombre del checkpoint); no disponible para el adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta "other") |
| Formato de pesos | no disponible (repositorio de 0.0 GB; se indica que requiere el checkpoint base separado y no es compatible con cargadores LoRA estandar ni con inferencia standalone de Transformers) |

## Arquitectura y entrenamiento

El modelo publicado es un adaptador (tag "adapter", relacion base_model_relation: adapter) sobre el checkpoint unsloth/NemoChonk-Nano-95B-A7B-Preview fijado al commit efd6d45603973dc4d21436d7df4be358ce91301b. Segun la model card, el release contiene una puerta aprendida (learned gate) y un adaptador de respuestas que deben usarse conjuntamente con un worker personalizado de vLLM y las instrucciones publicadas en el repositorio Raika-Training-Pipeline de GitHub. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

El proposito del entrenamiento es la transferencia de persona hacia el modelo base: se indica que la edicion experimental se dirige a auto-presentaciones en texto corto, mientras que las peticiones con imagenes se delegan en el modelo base multimodal. La model card describe el proyecto como un experimento de compaia de IA personal, con identidad y registro (habla informal en coreano) definidos por el personaje Raika. No se detalla ninguna innovacion tecnica adicional como decodificacion especulativa o attention lineal.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text), heredada del modelo base para peticiones con imagenes.
- Transferencia de persona experimental orientada a auto-presentaciones en texto corto.
- Conversacion en coreano e ingles segun los idiomas declarados.
- Capacidad de mantener un estilo conversacional informal en coreano (segunda persona informal y tratamiento hacia el usuario).
- Soporte de vLLM mediante un worker personalizado, no mediante carga estandar.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.
- No se documentan capacidades de razonamiento, codigo o matematicas verificadas, pese a que el personaje se describe como aficionado a ambas areas.

## Casos de uso

- Compania conversacional personal (AI companion): el caso de uso declarado por el autor; el adaptador aplica identidad y registro sobre el modelo base para conversaciones en coreano.
- Prototipos de transferencia de persona: util para estudiar como un adaptador y un gate aprendido modifican la auto-presentacion de un modelo MoE de 95B sin reentrenar el base.
- Investigacion sobre adaptadores con workers personalizados de vLLM: el repositorio sirve como referencia para integrar gates y adaptadores no compatibles con cargadores LoRA estandar.
- Evaluacion de deriva de identidad: el propio autor documenta que la auto-presentacion puede variar y que hay repeticiones, lo que permite medir la estabilidad del estilo con pruebas controladas.
- Peticiones multimodal con imagenes delegadas al base: al reutilizar el modelo base para entradas visuales, el adaptador puede convivir con tareas de image-text-to-text.
- Experimentos de habla informal en coreano: el adaptador esta disenado para un registro coloquial especifico, util como caso de estudio de control de estilo en modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pese a tener un repositorio de 0.0 GB, el adaptador exige el checkpoint base NemoChonk-Nano-95B-A7B-Preview (95B parametros segun nombre); el requisito real de VRAM depende de ese base y de la cuantizacion, dato no disponible.
- El modelo base es un MoE con 7B activos segun su nombre, lo que puede reducir el coste de computo por token, pero no el de memoria, que seria coherente con un modelo de 95B parametros en precision completa o cuantizada no especificada.
- GPU recomendadas: no disponible en la informacion (un base de 95B suele requerir A100/H100 de 80 GB o configuraciones multi-GPU segun precision).
- Cabida en GPU de consumo: no disponible; no se especifican cuantizaciones compatibles.
- Despliegue: vLLM con worker personalizado del repositorio Raika-Training-Pipeline; llama.cpp, Ollama y TGI no estan soportados segun la model card (cargadores LoRA estandar y Transformers standalone no soportados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raika-Mistral-Nano-V3_Preview | Adaptador sobre base de 95B/A7B | no disponible | sin benchmarks publicados | Mistral 5 Ecosystem Open-Weight License | 0 descargas, 0 likes; requiere worker vLLM personalizado |
| unsloth/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / A7B activos | no disponible | no disponible | no disponible en esta informacion | checkpoint base fijado a commit concreto |
| Alternativas de adaptadores de persona para modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto experimental y de nicho (0 descargas, 0 likes en el momento de la consulta); no esta pensado para produccion.
- El adaptador no funciona sin el checkpoint base fijado a un commit concreto; no es compatible con cargadores LoRA estandar ni con inferencia standalone de Transformers.
- Requiere un worker personalizado de vLLM publicado en un repositorio de GitHub externo.
- La auto-presentacion puede variar y las respuestas pueden repetir expresiones y tratamientos cortos, segun admite el autor.
- No se publican datos de entrenamiento ni conversaciones privadas, por lo que no es posible auditar sesgos ni el origen de los datos.
- El alcance de la edicion se limita a auto-presentaciones en texto corto; el resto del comportamiento proviene del modelo base.
- Idiomas limitados a coreano e ingles.
- La licencia es Mistral 5 Ecosystem Open-Weight License (categoria "other"); es necesario revisar LICENSE.md incluido para conocer las restricciones de uso comercial.
- Las capacidades de tool calling, agentes y razonamiento no estan documentadas.
- Riesgo de derivas de estilo y de alucinacion no evaluado; no hay benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/cobluestars/Raika-Mistral-Nano-V3_Preview
- Repositorio de pipeline y worker vLLM: https://github.com/cobluestars/Raika-Training-Pipeline
- Checkpoint base fijado: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview/tree/efd6d45603973dc4d21436d7df4be358ce91301b
- Licencia: LICENSE.md incluido en el repositorio de Hugging Face
