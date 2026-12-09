# mradermacher/gemma4-e4b-vi-unslop-i1-GGUF

## Resumen

`mradermacher/gemma4-e4b-vi-unslop-i1-GGUF` es una publicacion de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `manh231/gemma4-e4b-vi-unslop`. No se trata de un modelo entrenado desde cero, sino de un derivado de pesos convertidos y cuantizados con la herramienta de imatrix, orientado a su despliegue en entornos de inferencia local con llama.cpp y compatibles.

El modelo de origen parte de la familia Gemma 4 (variante E4B, presumiblemente una version eficiente de 4B) y ha sido ajustado con la tecnica "unsloth" para el idioma vietnamita, segun se deduce del sufijo `vi` y del nombre del repositorio. El repositorio GGUF incluye multiples niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite adaptar el consumo de memoria a hardware muy diverso.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantizacion listo para produccion en CPU/GPU de consumo; por otro, advierte de la escasez de informacion publica sobre el modelo base, su licencia y sus capacidades reales, lo que obliga a tratar los datos con cautela. El tamano total declarado en safetensors es de 7.518.069.290 parametros, aunque el nombre comercial "E4B" sugiere una arquitectura con parametros activos reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles no disponibles |
| Parametros totales | 7.518.069.290 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre sugiere arquitectura eficiente, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible (el sufijo `vi` sugiere vietnamita, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base `manh231/gemma4-e4b-vi-unslop`. Por el nombre se infiere que deriva de la familia Gemma 4 de Google, en una variante denominada E4B, y que fue ajustado con Unsloth, una libreria de entrenamiento optimizada en memoria que acelera el fine-tuning de modelos grandes. El sufijo `vi` apunta a un ajuste orientado al vietnamita, aunque no se confirma en la model card.

El repositorio actual no contiene informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la presencia de RLHF/DPO ni innovaciones tecnicas del modelo base. La model card solo documenta metadatos de la cuantizacion: version de quantize (2), tipo de conversion (hf), uso de imatrix ponderada y la lista de cuantizaciones generadas. El campo `skip_mmproj: 1` indica que no se ha incluido el proyector multimodal en el paquete GGUF, por lo que las capacidades de vision, si existieran en el modelo base, no estarian disponibles en estas cuantizaciones.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto para dialogos multi-turno.
- Razonamiento y generacion de codigo: no confirmado para este derivado concreto; depende del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: presumiblemente vietnamita por el sufijo `vi`, sin confirmar otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el flag `skip_mmproj` sugiere que el proyector multimodal no se ha incluido.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs de consumo con 8-16 GB de VRAM mediante llama.cpp u Ollama, adecuado para prototipado y pruebas offline.
- Asistentes conversacionales en vietnamita: si se confirma el ajuste linguistico, el modelo puede emplearse en chatbots de atencion al cliente en ese idioma, con la ventaja de un despliegue ligero en comparacion con modelos mayores.
- Generacion de texto en entornos con recursos limitados: las variantes IQ2 e IQ1 permiten ejecucion en CPU o GPUs con poca memoria, utiles para integracion en dispositivos edge o portatiles sin GPU dedicada.
- Fine-tuning adicional sobre el modelo base: el formato safetensors del modelo original permite reentrenamientos con Unsloth antes de recuantizar, mientras que las GGUF sirven para evaluacion rapida del comportamiento.
- Investigacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que facilita estudios sobre la degradacion de calidad segun el nivel de cuantizacion.
- Pipeline de generacion de contenido asistida: integrable mediante endpoints compatibles (tag `endpoints_compatible`) en servicios de inferencia que acepten la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para un modelo de ~7.5B parametros, Q4_K_M ronda los 4,5-5 GB; Q6_K alrededor de 6-6,5 GB; IQ2_M en torno a 2,5-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100/H100 solo si se busca throughput elevado con lotes grandes.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 e inferiores; las Q5/Q6 requieren 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF experimental), TGI (con conversion a safetensors), servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma4-e4b-vi-unslop-i1-GGUF (este) | 7.518.069.290 | no disponible | no disponible | GGUF | Cuantizaciones imatrix de un ajuste vietnamita |
| Gemma 2 9B (referencia de familia) | 9B | 8K | Gemma Terms | safetensors, GGUF | Modelo oficial de Google, ampliamente soportado |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Alternativa open weights con contexto largo |
| Qwen2.5 7B | 7B | 128K | Apache 2.0 | safetensors, GGUF | Buena cobertura multilingue y licencia permisiva |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que la eleccion frente a alternativas debe basarse en pruebas propias.

## Limitaciones y advertencias

- Informacion muy escasa: no hay model card detallada, ni licencia, ni idiomas declarados, ni benchmarks; el uso en produccion requiere validacion previa.
- Licencia desconocida: al no especificarse, no se puede garantizar el uso comercial; es imprescindible contactar con el autor del modelo base antes de desplegarlo.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de evaluacion no se puede acotar su magnitud.
- Sesgos: no documentados; un ajuste en un solo idioma puede degradar el rendimiento en otros.
- Capacidades multimodales ausentes en el paquete: el flag `skip_mmproj` excluye el proyector de vision, si el modelo base lo tuviera.
- Cuantizaciones muy agresivas (IQ1, IQ2): pueden degradar notablemente la coherencia y la calidad del texto; se recomienda Q4_K_M o superior para uso real.
- Repositorio sin descargas ni likes: sin senales de validacion por parte de la comunidad, lo que aumenta el riesgo de artefactos defectuosos o abandonados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-i1-GGUF
- Modelo base: https://huggingface.co/manh231/gemma4-e4b-vi-unslop
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
- Unsloth (libreria de entrenamiento mencionada en el nombre): https://github.com/unslothai/unsloth
- llama.cpp (runtime para GGUF): https://github.com/ggerganov/llama.cpp
