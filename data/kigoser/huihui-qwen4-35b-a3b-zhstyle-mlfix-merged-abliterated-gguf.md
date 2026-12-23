# Kigoser/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF es una version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged, publicado por el usuario Kigoser. Se trata de un modelo derivado de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura A3B, indicativa de una arquitectura MoE), estilizado para chino (ZhStyle) y sin capacidades de rechazo tras aplicar tecnicas de abliteration.

El objetivo del modelo es ofrecer una variante sin censura de un modelo multimodal conversacional (pipeline image-text-to-text), pensada para entornos de investigacion y pruebas controladas. Su relevancia actual radica en que combina un modelo de gran tamano con cuantizacion GGUF para facilitar su ejecucion en llama.cpp, y en que la abliteration elimina los mecanismos de rechazo tipicos de los modelos alineados.

El repositorio tiene un tamano de 211,8 GB, lo que refleja la presencia de multiples cuantizaciones del modelo. La licencia declarada es Apache 2.0, si bien el autor advierte explicitamente sobre riesgos legales y eticos derivados de la ausencia de filtrado de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura 35B-A3B; no detallada en la model card) |
| Parametros totales | 35B (segun nomenclatura del nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del nombre del modelo; sin verificar) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF (Q4_K_M referenciado en el ejemplo; otras cuantizaciones no detalladas) |
| Idiomas soportados | No disponible (estilizado para chino segun el nombre ZhStyle) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards multiples, p. ej. 00001-of-00002) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Por la nomenclatura del identificador (35B-A3B) se infiere que se trata de un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, aunque no hay confirmacion explicita en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de imagen y texto.

El modelo deriva de huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged, que a su vez es un merge de LoRA (etiquetas LoRA y Merged). Sobre ese modelo base se ha aplicado abliteration mediante el metodo remove-refusals-with-transformers, una implementacion de prueba de concepto para eliminar los rechazos de un LLM sin utilizar TransformerLens. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Estilizacion en chino (ZhStyle) segun el nombre del modelo.
- Modelo sin censura: los mecanismos de rechazo han sido eliminados deliberadamente.
- No se detalla soporte de tool calling, function calling, agentes ni modos de razonamiento en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: analisis de como la abliteration afecta al comportamiento del modelo, comparando respuestas frente al modelo base alineado.
- Pruebas de robustez en entornos controlados: evaluacion de la generacion de contenido sensible para estudiar sesgos y riesgos antes de desplegar sistemas.
- Experimentacion multimodal en laboratorio: pruebas de generacion image-text-to-text con cuantizacion GGUF en llama.cpp.
- Evaluacion de cuantizacion: comparar la calidad de distintas cuantizaciones GGUF (como Q4_K_M) frente a pesos de mayor precision.
- Desarrollo de prototipos conversacionales en chino: generacion de texto estilizado en chino para pruebas internas.
- Estudios de interpretabilidad: analisis de direcciones de rechazo y su eliminacion mediante abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; para un modelo MoE de 35B totales y 3B activos en Q4_K_M se requiere una cantidad de memoria proporcional a los pesos cuantizados, pero el autor no indica cifras y no se debe inferir a partir del tamano del repo.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el requisito depende de la cuantizacion concreta.
- Opciones de despliegue: llama.cpp (ejemplo oficial con llama-cli) y compatibilidad con transformers (libreria declarada); otras opciones (vLLM, Ollama, TGI) no estan confirmadas.
- Latencia y throughput: no disponible.
- Nota de ejecucion: el ejemplo oficial usa `llama-cli -m ...Q4_K_M-00001-of-00002.gguf -c 262144`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Kigoser GGUF abliterated) | 35B totales / 3B activos (segun nombre) | 262.144 | Apache 2.0 | GGUF, sin censura, multimodal |
| huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B (segun nombre) | No disponible | No disponible | Modelo base, alineado |
| Alternativas Qwen de tamano similar | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente; el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para todos los publicos: no debe usarse en entornos publicos, con usuarios menores de edad ni en aplicaciones que requieran alta seguridad.
- El usuario asume la responsabilidad legal y etica de los contenidos generados.
- Recomendado solo para investigacion, pruebas o entornos controlados; evitar su uso directo en produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizar las salidas y revisarlas manualmente.
- No hay garantias de seguridad por defecto; el autor declina responsabilidad por consecuencias derivadas de su uso.
- Riesgo de alucinacion presente como en cualquier LLM; sin datos de evaluacion disponibles.
- La abliteration es una implementacion de prueba de concepto y puede degradar la calidad general del modelo.
- Los idiomas soportados oficialmente no estan declarados; el estilizado en chino es una indicacion del nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kigoser/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Metodo de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ko-fi del autor original: https://ko-fi.com/huihuiai
