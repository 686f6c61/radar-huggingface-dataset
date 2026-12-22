# mradermacher/wag-2b-GGUF

## Resumen

wag-2b es un modelo de lenguaje conversacional de 1.880 millones de parametros (aproximadamente 2B) afinado para roleplay y personajes, con enfasis en tematicas puppygirl, femboy y transfem segun las etiquetas del repositorio. El modelo original fue publicado por el usuario skyuu72 y esta variante GGUF ha sido cuantizada por mradermacher para su uso en entornos con recursos limitados.

La relevancia de esta ficha radica en que se trata de una cuantizacion practica de un modelo pequeno orientado a conversacion y roleplay, con formatos que van desde 1,1 GB (Q2_K) hasta 3,9 GB (f16), lo que permite ejecutarlo en GPU de consumo e incluso en CPU. El modelo esta etiquetado con la familia Qwen 3.5 y emplea formato de chat ChatML, lo que facilita su integracion en frontends como SillyTavern.

La informacion disponible es limitada: no se publican detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento mas alla de dos datasets citados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como Qwen 3.5 / transformers) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en repositorio separado) |
| Idiomas soportados | en (ingles) |
| Licencia | wtfpup-1.0 (categoria "other"; enlace a LICENSE en GitHub) |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base skyuu72/wag-2b. Las etiquetas del repositorio lo asocian a la familia Qwen 3.5 y a la libreria transformers, lo que sugiere una arquitectura transformer decoder-only, pero no se confirma en la documentacion disponible. Tampoco se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas.

En cuanto a los datos de entrenamiento, la model card cita dos datasets: OpenAssistant/oasst1 y yahma/alpaca-cleaned. No se indica el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. El modelo esta orientado a conversacion y roleplay, con etiquetas que mencionan ChatML como formato de chat y compatibilidad con SillyTavern.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a chat multi-turno.
- Roleplay y adopcion de personajes, con enfasis en personajes puppygirl, femboy y transfem segun las etiquetas.
- Formato de chat ChatML, compatible con frontends de roleplay como SillyTavern.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: el modelo esta etiquetado unicamente como ingles.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Roleplay conversacional en local: el modelo puede gestionar conversaciones de personaje en frontends como SillyTavern gracias a su formato ChatML, y su tamano reducido permite ejecutarlo en GPU de consumo.
- Chat de personaje en aplicaciones de escritorio: con cuantizaciones Q4_K_S o Q4_K_M (1,3-1,4 GB) puede integrarse en aplicaciones ligeras con llama.cpp u Ollama sin requerir hardware dedicado.
- Prototipado de asistentes conversacionales: util para experimentar con pipelines de chat en ingles antes de escalar a modelos mayores, dado su bajo coste de inferencia.
- Generacion de dialogos creativos: adecuado para producir conversaciones y guiones de ficcion en ingles con tono de personaje.
- Despliegue en CPU o dispositivos de baja memoria: las cuantizaciones Q2_K y Q3_K_S (1,1 GB) permiten inferencia en equipos sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece un rango amplio de cuantizaciones (de Q2_K a f16) que permite comparar calidad y rendimiento en un modelo pequeno.
- Fine-tuning ligero o experimentacion academica: al ser un modelo de ~1,88B parametros, es viable para experimentos de ajuste en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,4 GB en cuantizaciones Q2_K a Q4_K_M; 1,5-1,7 GB en Q5_K_S a Q6_K; 2,1 GB en Q8_0; 3,9 GB en f16 (solo pesos, sin contar overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. En GPUs de datacenter (A100, H100) el modelo queda muy sobredimensionado en hardware.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el cuantizador.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wag-2b (esta ficha) | ~1,88B | no disponible | wtfpup-1.0 | GGUF | Roleplay en ingles, Qwen 3.5 |
| Modelos Qwen 2.5 de ~1,5-3B | ~1,5-3B | hasta 32K en algunas variantes | Apache 2.0 / Qwen | safetensors, GGUF | Generales, multilingues |
| Llama 3.2 1B / 3B | 1,2-3,2B | 128K | Llama Community License | safetensors, GGUF | Generales, multilingues |

No se dispone de datos de rendimiento comparativo para wag-2b, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el entrenamiento con datasets generales (oasst1, alpaca-cleaned) y el enfoque en roleplay pueden introducir sesgos de estilo y contenido no evaluados.
- Riesgo de alucinacion: no evaluado; al ser un modelo de ~1,88B, la fiabilidad factual es limitada.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia wtfpup-1.0 es una licencia personalizada ("other"); es imprescindible revisar el enlace a la LICENSE en GitHub antes de cualquier uso comercial, ya que no se garantiza permiso comercial.
- Caveats para produccion: no hay benchmarks publicados, no se documenta soporte de tool calling ni de agentes, y el modelo esta orientado a roleplay, no a tareas tecnicas o de razonamiento.
- El contenido tematico (puppygirl, femboy, transfem, "uwu") puede no ser adecuado para todos los entornos o audiencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/wag-2b-GGUF
- Modelo base: https://huggingface.co/skyuu72/wag-2b
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/wag-2b-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#wag-2b-GGUF
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
