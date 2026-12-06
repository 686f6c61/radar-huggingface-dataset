# bgg1996/Melirrhoe-Ornith-35B-A3B-VL-NVFP4-FP8-GGUF

## Resumen

Melirrhoe-Ornith-35B-A3B-VL-NVFP4-FP8-GGUF es una cuantizacion en formato GGUF del modelo bgg1996/Melirrhoe-Ornith-35B-A3B-VL-NVFP4-FP8, un fine-tuning de caracter conversacional y orientado a un publico adulto construido sobre el modelo base Ornith-1.5. El autor, bgg1996, publica esta variante en GGUF para facilitar su ejecucion en herramientas de inferencia local como llama.cpp u Ollama, partiendo de una version ya cuantizada en NVFP4 y FP8. El modelo cuenta con 35.505.312.896 parametros totales (aproximadamente 35,5 mil millones) y la nomenclatura A3B sugiere una arquitectura de mezcla de expertos con unos 3 mil millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion disponible.

El modelo se distribuye bajo licencia MIT, lo que permite uso comercial y modificacion, y esta etiquetado como conversacional y compatible con endpoints. El repositorio ocupa 24,3 GB, coherente con una cuantizacion de un modelo de este tamano. La model card advierte de que el modelo esta disenado para una audiencia adulta y que su fine-tuning puede haber reducido las alineaciones de seguridad del modelo base, por lo que no es adecuado para asistencia medica, legal o financiera ni para decisiones de alto riesgo.

La relevancia de esta ficha radica en que permite evaluar rapidamente una variante GGUF de un fine-tuning conversacional de gran tamano, con capacidades declaradas de vision y lenguaje (VL), pensada para despliegue local. No obstante, la informacion publicada es escasa: no hay datos de benchmarks, composicion del dataset de entrenamiento ni detalles de arquitectura mas alla de lo inferible del nombre y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura A3B sugiere mezcla de expertos; sin confirmar) |
| Parametros totales | 35.505.312.896 (aproximadamente 35,5 mil millones) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere aproximadamente 3 mil millones activos; sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (derivado de una version NVFP4 y FP8) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El nombre del repositorio incluye el sufijo A3B, habitual en modelos de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos, y el sufijo VL, que indica capacidades de vision y lenguaje. El modelo base declarado es bgg1996/Melirrhoe-Ornith-35B-A3B-VL-NVFP4-FP8, a su vez un fine-tuning de Ornith-1.5 segun la model card. Esta version concreta es una cuantizacion GGUF de ese modelo base, no un entrenamiento nuevo.

Respecto al entrenamiento, la model card no especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Solo indica que el fine-tuning puede haber alterado las alineaciones de seguridad del modelo base y que el modelo adopta una personalidad programada orientada a un publico adulto. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational del repositorio.
- Capacidades de vision y lenguaje inferidas del sufijo VL del nombre, aunque no se detallan en la model card.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles.
- Capacidad especial de personalidad programada orientada a audiencia adulta.
- Compatibilidad con endpoints de inferencia, segun la etiqueta endpoints_compatible.

## Casos de uso

- Prototipado de asistentes conversacionales locales: al estar en formato GGUF, puede cargarse en llama.cpp u Ollama para experimentar con dialogos multi-turno sin depender de servicios en la nube.
- Investigacion sobre fine-tunings conversacionales: permite estudiar como un fine-tuning de caracter adulto modifica el comportamiento del modelo base Ornith-1.5 en tareas de dialogo.
- Evaluacion de cuantizaciones GGUF de modelos de 35 mil millones de parametros: util para medir la degradacion de calidad frente a las versiones NVFP4 y FP8 originales.
- Generacion de ficcion y narrativa para adultos: el modelo esta explicitamente disenado para contenido maduro, por lo que encaja en escritura creativa de ese tono.
- Despliegue en entornos con GPU de consumo: el tamano del repositorio (24,3 GB) sugiere que puede ejecutarse en equipos con VRAM limitada mediante cuantizacion adicional, aunque no se confirma.
- Experimentacion con modelos multimodales de vision y lenguaje en local: si se confirman las capacidades VL, podria usarse para describir imagenes o responder preguntas sobre ellas en flujos offline.
- Base para nuevos fine-tunings: la licencia MIT permite derivar y redistribuir variantes, lo que facilita su uso como punto de partida en proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 24,3 GB, por lo que una cuantizacion GGUF de ese tamano requeriria al menos esa cantidad de memoria, mas overhead.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar que requiera GPUs de gama alta o multiples GPU, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; con 24,3 GB de pesos, solo cabria en GPUs con 24 GB o mas de VRAM si se aplica cuantizacion adicional.
- Opciones de despliegue: llama.cpp, Ollama y otras herramientas compatibles con GGUF; la etiqueta endpoints_compatible sugiere soporte de endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para una audiencia madura y puede generar lenguaje, temas o escenarios explicitos.
- Alucinaciones: como todo LLM, puede fabricar informacion incorrecta; la model card recomienda verificar siempre los datos criticos.
- Sesgos heredados: puede reflejar sesgos sociales y de datos presentes en el modelo base Ornith-1.5 y en el dataset de fine-tuning, reforzando estereotipos.
- Seguridad reducida: el fine-tuning puede haber eliminado parte de las alineaciones de seguridad del modelo base.
- Usos fuera de alcance: no debe emplearse para orientacion medica, legal o financiera, decisiones de alto riesgo ni aplicaciones donde la exactitud factica sea critica sin verificacion humana.
- Riesgo de apego emocional: al tratarse de una personalidad programada, los usuarios podrian desarrollar vinculos afectivos con el modelo.
- Idiomas: solo se declara ingles, sin soporte confirmado de castellano.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/bgg1996/Melirrhoe-Ornith-35B-A3B-VL-NVFP4-FP8-GGUF
- Modelo base: https://huggingface.co/bgg1996/Melirrhoe-Ornith-35B-A3B-VL-NVFP4-FP8
