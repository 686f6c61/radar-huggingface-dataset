# Kype720184/Corydoras-1-Nano-360M-GGUF

## Resumen

Corydoras 1 Nano 360M GGUF es la version cuantizada en formato GGUF del modelo base Corydoras 1 Nano 360M, un fine-tuning de SmolLM 2 360M desarrollado por el usuario Kype720184 bajo el paraguas de lo que el autor denomina Yukmo AI, un proyecto formado por dos adolescentes de 13 anos en Dorset (Reino Unido). El modelo se presenta como el primero de una serie de fine-tunings destinados a conversacion en ingles, segun los tags del repositorio.

El modelo cuenta con 361.822.080 parametros totales y se distribuye en un repositorio de 1,6 GB en formato GGUF, orientado a inferencia con llama.cpp y compatible con endpoints de Hugging Face. Su licencia es AGPL-3.0, lo que impone obligaciones copyleft importantes en usos en red.

La relevancia de este modelo es limitada: no tiene descargas ni likes, la model card es practicamente vacia, no se documentan datos de entrenamiento, idiomas soportados ni benchmarks. Es util como ejemplo de fine-tuning muy pequeno y como caso de estudio de licencias AGPL en modelos open source, pero no hay informacion tecnica suficiente para recomendarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM 2 360M; detalles no disponibles) |
| Parametros totales | 361.822.080 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponibles (el tag "conversational" y el contexto del autor sugieren ingles, sin confirmar) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible indica que Corydoras 1 Nano 360M esta basado en SmolLM 2 360M, un modelo transformer pequeno de la familia SmolLM 2. El autor menciona "a very short finetuning", lo que sugiere un ajuste fino breve sobre el modelo base, pero no se especifican tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni metodo de cuantizacion.

El tag "unsloth" en el repositorio sugiere que el fine-tuning se realizo con herramientas de Unsloth, pero no hay documentacion que lo confirme ni que detalle hiperparametros, datos utilizados o evaluacion del resultado. No se documenta ninguna innovacion tecnica destacable.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el repositorio).
- Inferencia local mediante llama.cpp y formatos GGUF.
- Compatibilidad con endpoints de Hugging Face (tag "endpoints_compatible").
- Razonamiento avanzado, codigo, matematicas, tool calling, agentes, vision y audio: no disponibles segun la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de chat conversacional en local: el modelo puede cargarse en llama.cpp con pocos recursos y usarse para experimentar con interfaces conversacionales basicas en equipos de gama baja, dado su tamano de 361,8 millones de parametros.
- Estudio de fine-tuning de modelos pequenos: sirve como ejemplo de como ajustar SmolLM 2 360M con Unsloth y exportar a GGUF para investigacion educativa.
- Evaluacion de licencias AGPL en IA: util para equipos que necesitan analizar las implicaciones de distribuir modelos AGPL en productos o servicios en red.
- Pruebas de integracion con llama.cpp y servidores compatibles con OpenAI: el formato GGUF y el tag endpoints_compatible permiten validar pipelines de despliegue con modelos de juguete.
- Educacion en IA open source: adecuado para talleres o cursos introductorios donde se necesita un modelo minimo que quepa en CPU.
- Banco de pruebas de cuantizacion: permite comparar el rendimiento de distintas cuantizaciones GGUF de un modelo de 360M con requisitos de memoria muy bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 361,8 millones de parametros, se espera que quepa en menos de 1 GB en cuantizaciones de 4 bits y en torno a 1-2 GB en cuantizaciones mayores, aunque no hay datos oficiales.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM deberia ser suficiente.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU moderna con 2 GB o mas, y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF confirmado), asi como servidores compatibles con llama.cpp; vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Corydoras 1 Nano 360M GGUF | 361,8 M | no disponible | AGPL-3.0 | Hugging Face, 0 descargas | Fine-tuning de SmolLM 2 360M, sin benchmarks |
| SmolLM 2 360M (HuggingFaceTB) | 360 M aprox. | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base sobre el que se construye Corydoras |
| Otros fine-tunings GGUF de tamano similar | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay datos de entrenamiento, evaluacion, idiomas ni contexto, lo que impide validar su calidad.
- Riesgo alto de alucinacion y comportamiento impredecible al ser un fine-tuning breve y sin evaluacion publicada.
- Licencia AGPL-3.0: impone obligaciones copyleft estrictas, incluida la obligacion de liberar codigo fuente modificado en servicios en red, lo que puede ser incompatible con productos comerciales cerrados.
- Sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.
- El modelo tiene 361,8 millones de parametros, por lo que su capacidad de razonamiento y conocimiento general sera muy limitada en comparacion con modelos de mayor tamano.
- No se documentan sesgos conocidos, pero al carecer de informacion sobre el dataset de fine-tuning no es posible descartarlos.
- No se recomienda su uso en produccion sin una evaluacion independiente previa.

## Enlaces

- Hugging Face: https://huggingface.co/Kype720184/Corydoras-1-Nano-360M-GGUF
- Modelo base del fine-tuning (enlace de la model card): https://huggingface.co/Kype720184/Corydoras-1-Nano-360M
- Sitio del autor (Yukmo): https://www.yukmo.com
