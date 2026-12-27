# ExclusiveMoviesOfficial/phi-2-GGUF

## Resumen

Este repositorio publica serializaciones GGUF de phi-2, el modelo de 2.700 millones de parámetros desarrollado por Microsoft, reencodificado para su ejecución con llama.cpp en máquinas sin framework de GPU. No se trata de un modelo nuevo ni de un fine-tune: son los mismos pesos de `microsoft/phi-2` (revisión `810d367871c1d460086d9f82db8696f2e0a0fcd0`) convertidos a formato GGUF, tal como indica la model card del autor.

El interés del repositorio es práctico: ofrece tres ficheros con distintos niveles de compresión (fp16, q4_0 y q2_k) que permiten desplegar phi-2 en equipos de consumo con entre 1,1 GB y 5,6 GB de pesos. La model card advierte explícitamente de que no se han publicado evaluaciones propias para estas cuantizaciones y de que los resultados de benchmarks del modelo original no deben extrapolarse a los ficheros cuantizados.

Resulta relevante ahora por la combinación de tamaño reducido (2.779.683.840 parámetros según los metadatos del Hub), licencia MIT heredada del modelo base y compatibilidad con endpoints y con el ecosistema llama.cpp, aunque la información sobre el proceso de conversión y sobre la procedencia del tokenizer no está documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (phi-2 de Microsoft; la model card del mirror no detalla la arquitectura) |
| Parametros totales | 2.779.683.840 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16 (16 bits), q4_0 (4 bits), q2_k (2 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | other / proprietary-exclusive-movies-ltd declarada en el repo; la model card reproduce la licencia MIT de `microsoft/phi-2` como licencia upstream |
| Formato de pesos | GGUF (llama.cpp); tambien existen pesos originales en `microsoft/phi-2` y un espejo `ExclusiveMoviesOfficial/phi-2` |
| Tamano del repo | 8,3 GB |
| Ficheros | `phi-2-fp16.gguf` (5.563.095.936 bytes), `phi-2-q4_0.gguf` (1.602.468.736 bytes), `phi-2-q2_k.gguf` (1.109.719.936 bytes) |
| Libreria | gguf (llama.cpp) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es phi-2 de Microsoft, un transformer decoder-only de 2.700 millones de parámetros. La model card de este repositorio no aporta detalles sobre la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; se limita a declarar que los pesos son idénticos a los de `microsoft/phi-2` y que no se ha entrenado ni modificado el comportamiento del modelo.

No se registra qué versión del conversor ni qué comando produjeron los ficheros GGUF. La model card indica además que la procedencia del backbone es "not recorded" y que el export del tokenizer tampoco está documentado. Tampoco consta ninguna verificación de descarga y carga ("Not yet verified"). En cuanto a innovaciones técnicas (decodificación especulativa, atención lineal, etc.), no se menciona ninguna en la información proporcionada.

## Capacidades

- Generación de texto en inglés (el tag de idioma del repositorio es únicamente `en`).
- Ejecución local mediante llama.cpp a partir de ficheros GGUF.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Tres niveles de cuantización para adaptar el uso a distintos presupuestos de memoria (fp16, q4_0, q2_k).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Generación de texto local en portátiles sin GPU dedicada: el fichero `phi-2-q4_0.gguf` (1,6 GB) permite cargar el modelo en CPU con llama.cpp para tareas de redacción y autocompletado sin depender de servicios externos.
- Despliegue en equipos con muy poca memoria: `phi-2-q2_k.gguf` (1,1 GB) reduce el requisito de RAM a costa de pérdida de calidad, adecuado para prototipos y pruebas rápidas.
- Referencia de precisión en evaluación: `phi-2-fp16.gguf` (5,6 GB) permite reproducir en formato GGUF el comportamiento del modelo original sin las pérdidas de la cuantización.
- Integración en pipelines de texto en inglés: el modelo puede usarse para clasificación, resumen o reescritura de documentos en inglés mediante la API de llama.cpp o servidores compatibles con endpoints.
- Experimentación académica con modelos pequeños: sirve para estudiar el efecto de la cuantización (fp16 frente a q4_0 y q2_k) sobre la calidad de las salidas en un modelo de 2,7B parámetros.
- Entornos aislados sin acceso a red: al ser ficheros estáticos descargables, el modelo puede distribuirse en intranets y ejecutarse offline con llama.cpp.
- Base para comparativas de cuantización: los tres ficheros con hashes SHA-256 publicados permiten auditar la integridad de los pesos y comparar salidas entre niveles de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que este repositorio no publica cifras de benchmark, precisión ni calidad propias, y advierte de que las métricas publicadas para phi-2 describen los pesos originales, no estas cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,6 GB de pesos para `phi-2-fp16.gguf`, 1,6 GB para `phi-2-q4_0.gguf` y 1,1 GB para `phi-2-q2_k.gguf`, más el sobrecoste de contexto y de runtime de llama.cpp.
- GPU recomendadas: no disponibles en la información proporcionada; el repositorio está orientado a llama.cpp, que permite ejecución en CPU.
- Cabe en GPU de consumo: sí, en principio, con los ficheros q4_0 y q2_k en tarjetas con 4 GB o más de VRAM; el fichero fp16 requiere alrededor de 6 GB o más. No se especifican modelos concretos (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y servidores compatibles con endpoints; no se documentan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (`ExclusiveMoviesOfficial/phi-2-GGUF`) | 2.779.683.840 | no disponible | other / proprietary-exclusive-movies-ltd declarada; MIT upstream reproducida | GGUF (fp16, q4_0, q2_k) | Mirror cuantizado de phi-2; sin benchmarks propios |
| `microsoft/phi-2` | 2.700 millones (2,7B) | no disponible en esta ficha | MIT | safetensors (pesos originales) | Modelo base original |
| `ExclusiveMoviesOfficial/phi-2` | 2.779.683.840 | no disponible | no disponible | no disponible | Espejo byte-identico de los pesos fuente segun la model card |

No se dispone de datos de rendimiento comparado en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Las cuantizaciones q4_0 y q2_k son con pérdida: las salidas difieren del modelo a precisión completa y no deben evaluarse con las cifras publicadas para phi-2 original.
- No se han ejecutado verificaciones de descarga y carga del artefacto ("Not yet verified").
- No se registra la versión del conversor ni el comando usado para generar los GGUF, lo que dificulta la reproducibilidad.
- La procedencia del backbone y del export del tokenizer está marcada como no registrada.
- No se declara el modo de medición (eval/train) para las cifras de metadatos.
- Solo se soporta inglés según los tags del repositorio.
- La licencia es ambigua: el Hub declara `other` con nombre `proprietary-exclusive-movies-ltd`, mientras la model card reproduce la licencia MIT de `microsoft/phi-2` como upstream y afirma que la licencia propietaria de EXCLUSIVE MOVIES LTD no se aplica a este mirror. Antes de un uso comercial conviene revisar ambos ficheros de licencia (`LICENSE` y `LICENSE-UPSTREAM`) del repositorio.
- No hay datos de sesgos, riesgo de alucinación ni límites de contexto documentados en la información proporcionada.
- La model card contiene afirmaciones contradictorias sobre la titularidad de la licencia (dos secciones "Licence" con textos distintos), lo que supone un riesgo adicional para el cumplimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/phi-2-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-2
- Licencia del modelo base: https://huggingface.co/microsoft/phi-2/blob/main/LICENSE
- Espejo de pesos: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
