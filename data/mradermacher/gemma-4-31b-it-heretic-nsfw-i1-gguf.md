# mradermacher/gemma-4-31B-it-heretic-NSFW-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `gemma-4-31B-it-heretic-NSFW`, un derivado "abliterated" (decensored) del Gemma 4 de 31B de Google ajustado con instrucciones. El trabajo de cuantización lo firma mradermacher, un prolífico publicador de quants GGUF, mientras que el modelo base lo publica el usuario yukiworks. El objetivo del modelo es ofrecer una variante sin los mecanismos de rechazo habituales del modelo original, orientada a generación de contenido sin restricciones, incluido contenido NSFW.

El modelo cuenta con 30.697.345.596 parámetros reales según los pesos en safetensors, lo que lo sitúa en la franja de 31B densos. La licencia declarada en el repositorio es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, una discrepancia que conviene revisar antes de un uso comercial. El repositorio pesa 334,8 GB por la cantidad de variantes de cuantización incluidas.

Es relevante ahora porque demuestra el ecosistema de derivados "heretic" aplicados a modelos de última generación, con un volumen notable de descargas (casi 20.000) pese a tener un solo "like". Para desarrolladores e investigadores, sirve como caso de estudio de cuantización con imatrix y de las implicaciones éticas y legales de los modelos decensored.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4, familia Google) |
| Parámetros totales | 30.697.345.596 (~30,7B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con enlace a licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizado con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 (31B) ajustado con instrucciones (`-it`). Sobre esa base se aplicó un proceso de tipo "heretic"/abliteration, que típicamente identifica y neutraliza las direcciones de activación asociadas al rechazo para eliminar el comportamiento de censura, dando lugar a la variante "decensored/uncensored". No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales tras el abliteration.

Las cuantizaciones de este repositorio son de tipo "i1" (imatrix), generadas con un fichero imatrix propio (`gemma-4-31B-it-heretic-NSFW.imatrix.gguf`) que pondera la importancia de los tensores durante la cuantización para mejorar la calidad a igual tamaño. El autor indica `quantize_version: 2` y `output_tensor_quantised: 1`, y ofrece también cuants estáticos en un repositorio hermano.

## Capacidades

- Generación de texto conversacional en inglés, heredada del ajuste de instrucciones de Gemma 4.
- Generación de contenido sin restricciones (uncensored/NSFW) al haberse eliminado el comportamiento de rechazo.
- Razonamiento y respuesta a instrucciones propias de un modelo `-it` de 31B.
- Capacidades de código y matemáticas presumibles por la base Gemma 4, aunque no verificadas en este repositorio.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingüe: limitado a inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: analizar cómo el proceso heretic/abliteration altera las respuestas de rechazo frente al Gemma 4 original, comparando salidas en un entorno controlado.
- Generación creativa de ficción para adultos: el modelo permite escribir narrativa sin las restricciones de contenido del original, adecuado para plataformas que exigen etiquetado NSFW.
- Evaluación de cuantizaciones GGUF: comparar la degradación de calidad entre los distintos niveles i1 (IQ2 a Q6) usando el mismo prompt y midiendo perplejidad o coherencia.
- Despliegue local en estaciones de trabajo: con cuants Q4_K_M (~18,8 GB) puede ejecutarse en GPUs de consumo de gama alta o en configuraciones con memoria unificada, para experimentación sin depender de la nube.
- Estudio de robustez de salvaguardas: medir la facilidad con la que un modelo abliterated produce contenido sensible, útil para diseñar filtros externos.
- Prototipado de chatbots de rol: para aplicaciones de角色-play o acompañamiento conversacional donde se requiere un tono sin restricciones, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~7,3 GB; Q4_K_M ~18,8 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB.
- GPU recomendadas: para Q4_K_M en adelante, RTX 3090/4090 (24 GB) o superiores; A100/H100 para servir varias instancias o contexto largo.
- Cabe en GPU de consumo: sí, los cuants IQ1 a Q4_K_S caben en GPUs de 12-16 GB; Q4_K_M en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI/OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-heretic-NSFW-i1-GGUF | ~30,7B | no disponible | apache-2.0 | GGUF | Cuantización imatrix de un derivado decensored |
| yukiworks/gemma-4-31B-it-heretic-NSFW | ~30,7B | no disponible | apache-2.0 | safetensors | Modelo base del que deriva este repo |
| Gemma 4 31B it (original de Google) | ~30,7B | no disponible | Gemma license | safetensors/GGUF | Con salvaguardas intactas |
| mradermacher/gemma-4-31B-it-heretic-NSFW-GGUF | ~30,7B | no disponible | apache-2.0 | GGUF | Cuants estáticos (no imatrix) del mismo modelo |

## Limitaciones y advertencias

- Contenido NSFW y sin filtros: no apto para menores ni para entornos sin moderación; requiere etiquetado `not-for-all-audiences`.
- Riesgo elevado de alucinación y de generar contenido dañino, ya que se han eliminado los mecanismos de rechazo.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Discrepancia de licencia: el repo declara apache-2.0 pero enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso; verificar antes de uso comercial.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, código) respecto al Gemma 4 original.
- Longitud de contexto no documentada en este repositorio; consultar el modelo base.
- Los cuants de baja precisión (IQ1, IQ2) degradan notablemente la calidad; el autor los marca como "for the desperate".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-NSFW-i1-GGUF
- Modelo base: https://huggingface.co/yukiworks/gemma-4-31B-it-heretic-NSFW
- Cuants estáticos: https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-NSFW-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-heretic-NSFW-i1-GGUF
- Solicitudes de modelo: https://huggingface.co/mradermacher/model_request
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
