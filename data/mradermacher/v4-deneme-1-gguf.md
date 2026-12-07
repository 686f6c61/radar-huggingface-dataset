# mradermacher/v4-deneme-1-GGUF

## Resumen

v4-deneme-1-GGUF es la version cuantizada en formato GGUF del modelo orcn/v4-deneme-1, publicada por mradermacher, un conocido distribuidor de cuantizaciones para la comunidad open source. El modelo base es un ajuste fino (SFT) construido sobre la arquitectura Qwen2.5-VL, segun indican las etiquetas del repositorio, con aproximadamente 3.086 millones de parametros (3,1B). El nombre "deneme" significa "prueba" en turco, lo que sugiere que se trata de un experimento de entrenamiento mas que de un modelo de proposito general pulido.

La relevancia de esta publicacion es practica: ofrece el modelo base en multiples niveles de cuantizacion (desde Q2_K hasta f16) junto con el proyector multimodal mmproj, lo que permite ejecutar un modelo de vision-lenguaje de ~3B parametros en hardware de consumo. El repositorio tiene un tamano de 30,1 GB en total por acumulacion de todas las variantes, aunque cada cuantizacion individual ocupa entre 1,4 y 6,3 GB.

No obstante, la informacion publicada es muy escasa: la model card del cuantizador es una plantilla generica sin detalles sobre el entrenamiento, los datos, el contexto o el rendimiento. Cualquier dato no verificable se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (segun etiquetas del repo) |
| Parametros totales | 3.085.938.688 (~3,1B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base orcn/v4-deneme-1 emplea la arquitectura Qwen2.5-VL, un transformer multimodal con soporte de vision por imagenes, segun las etiquetas `qwen2_5_vl` y la presencia de ficheros `mmproj` (proyector multimodal) en el repositorio cuantizado. El pipeline de entrenamiento declarado incluye `unsloth`, `trl` y `sft`, lo que indica un ajuste fino supervisado realizado con las herramientas de Unsloth y la libreria TRL de Hugging Face.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni sobre innovaciones tecnicas especificas del ajuste. El nombre "deneme" y el caracter minimalista de la model card apuntan a un experimento de entrenamiento sin documentacion tecnica publicada.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline `text-generation-inference`.
- Procesamiento multimodal de imagenes: la presencia de ficheros `mmproj` confirma soporte de entrada visual heredado de Qwen2.5-VL.
- Ajuste fino supervisado (SFT) orientado a instrucciones, segun las etiquetas `sft` y `trl`.
- Idiomas: unicamente ingles declarado en la model card.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, audio u otras capacidades especiales: no disponible (no documentado).

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: con cuantizaciones Q4_K_M de 2,0 GB, el modelo cabe en practicamente cualquier GPU de consumo y permite iterar sobre prompts sin coste de API.
- Experimentos de vision-lenguaje en equipos modestos: el proyector mmproj (0,9-1,4 GB) junto con el modelo cuantizado permite probar tareas de descripcion de imagenes o VQA en una RTX 3060 de 12 GB.
- Evaluacion de ajustes finos propios: al ser un modelo pequeno y con licencia Apache 2.0, sirve como referencia para comparar contra otros SFT de ~3B antes de escalar a modelos mayores.
- Docencia y formacion: su tamano reducido y la disponibilidad de multiples cuantizaciones lo hacen util para explicar el flujo completo de cuantizacion GGUF, despliegue con llama.cpp y diferencias de calidad entre niveles Q2-Q8.
- Pruebas de integracion con llama.cpp u Ollama: permite validar pipelines de inferencia local y medicion de latencia en hardware variado sin grandes inversiones.
- Generacion de texto en ingles para tareas auxiliares de bajo riesgo (resumenes cortos, clasificacion simple) donde el coste computacional importa mas que la precision absoluta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB con Q2_K-Q4_K_M; 2,5-3 GB con Q5-Q6; 3,5-4,5 GB con Q8_0; 6,5-7,5 GB con f16. Anadir ~1 GB si se usa el proyector multimodal.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para f16 y despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base admite transformers y text-generation-inference.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v4-deneme-1-GGUF | ~3,1B | no disponible | si (Qwen2.5-VL) | apache-2.0 | GGUF en HF |
| Qwen2.5-VL-3B-Instruct | ~3,7B | 32K (modelo original) | si | apache-2.0 | safetensors y GGUF |
| Llama 3.2 3B Instruct | ~3,2B | 128K | no (vision solo en 11B) | Llama 3.2 Community | safetensors y GGUF |
| Phi-3.5-mini-instruct | ~3,8B | 128K | no | MIT | safetensors y GGUF |

La comparacion con Qwen2.5-VL-3B-Instruct es la mas directa por compartir arquitectura, aunque no se dispone de datos que confirmen el rendimiento relativo de este ajuste frente al modelo original.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no detalla datos de entrenamiento, contexto, rendimiento ni limitaciones, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion no caracterizado: al no haber benchmarks publicados, no se puede estimar la fiabilidad del modelo en tareas factuales.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano es desconocido y probablemente deficiente.
- Origen experimental: el nombre "deneme" ("prueba" en turco) sugiere un modelo de experimentacion, no un producto validado para produccion.
- Contexto desconocido: no se puede confirmar la ventana de contexto efectiva, lo que desaconseja su uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre la calidad y los sesgos del modelo, que no han sido auditados.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para cualquier uso serio.
- Sin garantias del cuantizador: mradermacher distribuye los ficheros tal cual, sin validacion funcional del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/v4-deneme-1-GGUF
- Modelo base: https://huggingface.co/orcn/v4-deneme-1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#v4-deneme-1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Web del cuantizador: https://www.nethype.de/
