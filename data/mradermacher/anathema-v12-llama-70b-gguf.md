# mradermacher/Anathema-V12-LLaMA-70B-GGUF

## Resumen

Anathema-V12-LLaMA-70B-GGUF es la version cuantizada en formato GGUF de Anathema-V12-LLaMA-70B, un modelo de 70.553.706.560 parametros (~70,5 mil millones) creado por el usuario TareksGraveyard mediante tecnicas de fusion de modelos con mergekit. La cuantizacion la realiza mradermacher, un conocido proveedor de versiones GGUF para inferencia local, y se distribuye a traves de Hugging Face.

El modelo esta etiquetado como conversacional y orientado al idioma ingles, lo que sugiere un uso principal en generacion de texto y dialogos. Al tratarse de una fusion de modelos LLaMA de 70B, su proposito es combinar capacidades de distintos modelos base para obtener un rendimiento equilibrado en tareas de conversacion general.

Su relevancia radica en que permite ejecutar un modelo de ~70B en hardware local o en infraestructura con memoria limitada gracias a las cuantizaciones GGUF disponibles, desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que facilita su despliegue con herramientas como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en LLaMA (fusion de modelos via mergekit) |
| Parametros totales | 70.553.706.560 (~70,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es una fusion (merge) de modelos, segun las etiquetas `mergekit` y `merge` de la model card. El modelo base declarado es `TareksGraveyard/Anathema-V12-LLaMA-70B`, sobre el cual mradermacher ha generado cuantizaciones estaticas (no se indica que existan versiones con imatrix o ponderadas en el momento de la publicacion).

No se dispone de informacion sobre la arquitectura interna concreta (dependencia del modelo LLaMA subyacente), el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica mas alla del proceso de fusion con mergekit.

## Capacidades

- Generacion de texto y conversacion en ingles (etiqueta `conversational`).
- Uso como modelo de proposito general para tareas de lenguaje natural derivadas de la fusion de modelos LLaMA.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede desplegarse localmente con llama.cpp u Ollama usando cuantizaciones Q4_K_M (~42,6 GB), adecuadas para entornos con GPU de 48 GB o con descarga parcial en CPU.
- Investigacion sobre fusion de modelos: util para comparar el comportamiento de una fusion de 70B frente a sus componentes originales en tareas de generacion de texto.
- Generacion de texto en entornos de privacidad estricta: al ejecutarse en local mediante GGUF, permite procesar datos sensibles sin exponerlos a servicios en la nube, siempre que se valide la licencia.
- Evaluacion comparativa de cuantizaciones: el rango de cuantizaciones de Q2_K a Q8_0 permite estudiar el impacto de la compresion en la calidad de salida en un modelo de 70B.
- Experimentacion educativa en modelos de gran tamano: permite a investigadores sin acceso a clusters de gran capacidad cargar un 70B en configuraciones de memoria moderada.
- Servicio de chat de baja concurrencia en ingles: con Q4_K_S o Q4_K_M en una GPU de 48 GB o en configuracion mixta CPU-GPU, puede servir un chatbot de uso interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~26,5 GB (Q2_K) hasta ~75,1 GB (Q8_0), sin contar el overhead de contexto y de memoria del runtime.
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0 con contexto completo; A6000 48 GB o L40S 48 GB para Q4_K_M con margen ajustado; en configuracion mixta CPU-GPU, cualquier GPU consumer con 24 GB puede ejecutar cuantizaciones bajas (Q2_K/Q3_K_S) con descarga parcial a RAM.
- Cabe en consumer GPU: solo cuantizaciones muy bajas (Q2_K, ~26,5 GB) y con descarga parcial a memoria del sistema; no cabe integramente en una RTX 4090 (24 GB) ni en consumer GPUs de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; los archivos Q6_K y Q8_0 estan divididos en dos partes (`part1of2`, `part2of2`) que deben concatenarse antes de usar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Anathema-V12-LLaMA-70B-GGUF | 70,5B | no disponible | no disponible | GGUF | Fusion via mergekit, solo ingles |
| TareksGraveyard/Anathema-V12-LLaMA-70B | 70,5B | no disponible | no disponible | safetensors (según base) | Modelo base del GGUF |
| Otros LLaMA-70B GGUF (mradermacher) | ~70B | depende del modelo base | segun el modelo base | GGUF | Misma familia de cuantizaciones de mradermacher |
| Modelos 70B de referencia (Llama 2/3 70B) | 66-70B | 4K-8K o superior | licencia Llama | GGUF, safetensors | No disponible comparacion de rendimiento para esta fusion |

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; no se puede confirmar el uso comercial sin consultar el modelo base `TareksGraveyard/Anathema-V12-LLaMA-70B`.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Al ser una fusion de modelos, puede presentar sesgos y artefactos heredados de los modelos originales, no documentados.
- Riesgo de alucinacion inherente a modelos de lenguaje de 70B sin datos de evaluacion disponibles.
- No hay resultados publicados de benchmarks que validen su calidad frente a alternativas.
- La ausencia de cuantizaciones con imatrix o ponderadas implica que las versiones Q2_K a Q3_K pueden degradar notablemente la calidad.
- El repositorio ocupa 481,3 GB en total; las cuantizaciones Q6_K y Q8_0 requieren concatenar dos partes antes de su uso.

## Enlaces

- [Hugging Face: mradermacher/Anathema-V12-LLaMA-70B-GGUF](https://huggingface.co/mradermacher/Anathema-V12-LLaMA-70B-GGUF)
- [Modelo base: TareksGraveyard/Anathema-V12-LLaMA-70B](https://huggingface.co/TareksGraveyard/Anathema-V12-LLaMA-70B)
- [Pagina de descarga y vision general](https://hf.tst.eu/model#Anathema-V12-LLaMA-70B-GGUF)
- [README de referencia para GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Grafica comparativa de cuantizaciones (ikawrakow)](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas sobre cuantizaciones (Artefact2)](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [FAQ y peticiones de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [nethype GmbH](https://www.nethype.de/)
