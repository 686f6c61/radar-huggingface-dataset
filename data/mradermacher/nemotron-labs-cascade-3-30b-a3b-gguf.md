# mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, del que esta ficha cubre la version cuantizada en formato GGUF publicada por el usuario mradermacher. El modelo base cuenta con aproximadamente 31.580 millones de parametros totales y unos 3.000 millones de parametros activos por token (indicado por el sufijo A3B), lo que permite un coste de inferencia propio de un modelo mucho mas pequeno que su tamano nominal.

El modelo esta orientado a tareas de razonamiento, programacion agentica y uso de herramientas (tool use), segun las etiquetas de la model card. Su relevancia practica reside en que las cuantizaciones GGUF permiten ejecutar un modelo de 30B en hardware de consumo o en GPUs de gama media con descompresion en tiempo real, algo imposible con el modelo original en precision completa.

Esta ficha se centra en la version GGUF de mradermacher, que ofrece 11 variantes de cuantizacion estaticas (desde Q2_K de 18,0 GB hasta Q8_0 de 33,7 GB), junto con una familia de cuantizaciones con imatrix disponible en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalles de capas no disponibles) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | No disponible (sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); familia i1/imatrix en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (Open Model Data Warehouse 1.1) |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts, como indica el nombre del modelo y las etiquetas del Hub (`mixture-of-experts`). El numero total de parametros ronda los 31,6B, con un subconjunto activo por token que, por la nomenclatura A3B, se estima en torno a 3B, aunque este dato no aparece explicitamente en la informacion proporcionada. No se dispone de detalles sobre el numero de capas, dimensiones de atencion, numero de expertos por capa, mecanismo de enrutamiento ni si emplea atencion lineal o decodificacion especulativa.

Tampoco hay informacion publicada en la model card sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO u otras tecnicas de alineacion. La model card de mradermacher solo documenta el proceso de cuantizacion (quantize_version 2, convert_type hf, output_tensor_quantised 1), no el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento (etiqueta `reasoning`), probablemente con modo de pensamiento mediante etiquetas think, aunque no se detalla en la informacion disponible.
- Programacion agentica (`agentic-coding`): generacion y edicion de codigo en flujos de trabajo autonomas.
- Uso de herramientas (`tool-use`): soporte de function calling / tool calling.
- Capacidad de agentes y razonamiento multi-paso, implicita en las etiquetas `agentic-coding` y `reasoning`.
- Idiomas: solo ingles segun el campo `language`.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de programacion agentica: el modelo puede integrarse en entornos como editores o CLI de agentes para resolver tareas de codigo multi-paso con llamadas a herramientas, aprovechando sus etiquetas de `agentic-coding` y `tool-use`.
- Automatizacion de flujos con function calling: en pipelines que requieran invocar APIs externas, el modelo puede decidir que herramienta usar y construir los argumentos, gracias al soporte de tool use.
- Razonamiento sobre tareas tecnicas: con la etiqueta `reasoning`, es adecuado para descomponer problemas complejos en pasos intermedios antes de dar una respuesta final.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (24,6 GB) y Q5_K_M (26,1 GB) permiten ejecutar el modelo en GPUs de consumo de 24-32 GB con llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Servicio de chat en ingles para equipos de desarrollo: con Q4_K_S (22,0 GB) se puede servir una instancia local para consultas tecnicas internas con latencia aceptable en GPUs de gama alta de consumo.
- Evaluacion y prototipado rapido de agentes: las variantes Q2_K y Q3_K (18,0-20,8 GB) permiten probar el comportamiento del modelo en hardware mas limitado antes de escalar a cuantizaciones de mayor calidad.
- Integracion en pipelines CI/CD para revision de codigo: el modelo puede analizar diffs y proponer correcciones invocando herramientas del repositorio, aunque la ventana de contexto no esta documentada y debe validarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del archivo GGUF mas overhead de contexto y KV cache):
  - Q2_K / Q3_K_S: ~18,0 GB de pesos; VRAM recomendada >= 20-22 GB.
  - IQ4_XS: ~18,3 GB; VRAM recomendada >= 20-22 GB.
  - Q3_K_M / Q3_K_L: ~19,9-20,8 GB; VRAM recomendada >= 22-24 GB.
  - Q4_K_S / Q4_K_M: ~22,0-24,6 GB; VRAM recomendada >= 24-28 GB.
  - Q5_K_S / Q5_K_M: ~23,9-26,1 GB; VRAM recomendada >= 28-32 GB.
  - Q6_K / Q8_0: ~33,6-33,7 GB; VRAM recomendada >= 36-40 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones altas; RTX 4090 (24 GB) para Q4_K_S/Q4_K_M con contexto moderado; RTX 3090 (24 GB) para Q4_K_S.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_S o inferiores; en GPUs de 16 GB no cabe ninguna variante completa (la mas pequena es de 18,0 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers o vLLM en precision original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF) | ~31,6B totales (MoE) | No disponible | openmdw-1.1 | GGUF, transformers |
| Alternativas MoE de ~30B | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad del modelo.
- La licencia openmdw-1.1 es una licencia "other" con enlace a openmdw.ai; es necesario revisar sus terminos antes de uso comercial, ya que no equivale a Apache 2.0 ni MIT.
- Las cuantizaciones Q2_K y Q3_K reducen la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S o Q4_K_M como opciones rapidas y recomendadas.
- El repositorio GGUF ocupa 258,0 GB en total por incluir todas las variantes; descargar solo el archivo de la cuantizacion deseada.
- El modelo es una cuantizacion de terceros (mradermacher), no la publicacion oficial de NVIDIA; para produccion conviene validar frente al modelo base.
- No hay informacion sobre sesgos conocidos ni sobre el proceso de alineacion del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
