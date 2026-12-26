# mradermacher/Wayfarer_Eris_Noctis-12B-GGUF

## Resumen

Wayfarer_Eris_Noctis-12B-GGUF es la version cuantizada en formato GGUF del modelo Nitral-AI/Wayfarer_Eris_Noctis-12B, un modelo de lenguaje de 12.247.782.400 parametros publicado por el usuario mradermacher el 25 de enero de 2025. El modelo original es un merge generado con mergekit, segun las etiquetas de la model card, lo que indica que combina pesos de varios modelos base para obtener un comportamiento afinado para conversacion general en ingles.

La relevancia de esta ficha radica en que ofrece los pesos en 11 variedades de cuantizacion GGUF (desde Q2_K de 4,9 GB hasta Q8_0 de 13,1 GB), lo que permite ejecutar un modelo de 12B parametros en GPU de consumo, CPU con llama.cpp u Ollama, sin necesidad de infraestructura de datacenter. El repositorio ocupa 84,7 GB y acumula 574 descargas y 4 likes en el momento de la consulta.

El dato clave para evaluar el modelo es que se trata de un merge sin model card tecnica propia: no hay publicada informacion sobre contexto, datos de entrenamiento ni benchmarks, por lo que cualquier decision de uso en produccion debe apoyarse en pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (merge con mergekit; detalles internos no disponibles) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones imatrix (i1) en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (original en transformers/safetensors) |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que el modelo base, Nitral-AI/Wayfarer_Eris_Noctis-12B, es un merge producido con mergekit, una herramienta que combina tensores de varios checkpoints mediante tecnicas como SLERP, TIES, passthrough o DARE. Las etiquetas del repositorio confirman `mergekit` y `merge`. No se han publicado detalles sobre la arquitectura interna (tipo de atencion, GQA, RoPE, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Las cuantizaciones publicadas por mradermacher se han generado con la version 2 de su pipeline, que emplea tensores cuantizados y conversion al formato Hugging Face antes de serializar a GGUF. Existe ademas un repositorio complementario con cuantizaciones ponderadas o imatrix (mradermacher/Wayfarer_Eris_Noctis-12B-i1-GGUF), que suelen ofrecer mejor calidad a igual tamano al calibrar con datos de ejemplo.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` del repositorio.
- Ejecucion local mediante transformadores compatibles con GGUF: llama.cpp, Ollama, LM Studio, text-generation-webui y similares.
- Compatibilidad con endpoints del Hub (etiqueta `endpoints_compatible`).
- No se ha documentado soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles declarado; el comportamiento en otros idiomas no esta documentado.
- Compatibilidad con el ecosistema OpenAI-compatible cuando se sirve a traves de llama.cpp o Ollama.

## Casos de uso

- Asistente conversacional local en cuadernos de desarrollo: cargando la cuantizacion Q4_K_M (7,6 GB) en una GPU de 8 GB, el modelo puede mantener conversaciones multi-turno en ingles sin enviar datos a la nube; es adecuado por su tamano manejable en hardware de consumo.
- Prototipos de chatbots para interne: con la cuantizacion Q5_K_M (8,8 GB) sobre una RTX 4070 Ti o superior se obtiene latencia interactiva para pruebas de producto antes de invertir en un modelo mayor.
- Evaluacion comparativa de merges: investigadores que estudian el efecto de distintas recetas de mergekit pueden usar estas cuantizaciones para medir perplejidad y calidad percibida con menor huella de memoria.
- Generacion de texto offline en entornos air-gapped: el formato GGUF y la ausencia de dependencias de red permiten desplegar el modelo en servidores aislados con llama.cpp en CPU si no hay GPU disponible.
- Fine-tuning ligero downstream: partirel del checkpoint original Nitral-AI/Wayfarer_Eris_Noctis-12B (no de los GGUF) para LoRA o QLoRA sobre tareas especificas de dominio en ingles.
- Experimentos de cuantizacion e imatrix: comparar los quants estaticos de este repositorio con los quants i1 del repo complementario para analizar trade-offs entre tamano y calidad en un modelo de 12B.
- Base para pipelines de evaluacion de modelos abiertos: la disponibilidad de 11 niveles de cuantizacion facilita medir degradacion de perplejidad en funcion de los bits por peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del modelo cuantizado ni los metadatos del Hub incluyen puntuaciones de MMLU, HumanEval, GSM8K, ARC, HellaSwag ni perplejidad comparativa. Tampoco hay verificaciones de mediciones en el repositorio base Nitral-AI/Wayfarer_Eris_Noctis-12B. Cualquier cifra de rendimiento debe obtenerse por evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia, en funcion de la cuantizacion (pesos + espacio para contexto y KV cache):
  - Q2_K (4,9 GB): ~6 GB de VRAM.
  - Q3_K_M (6,2 GB): ~7,5 GB.
  - IQ4_XS (6,9 GB) y Q4_K_S (7,2 GB): ~8-9 GB.
  - Q4_K_M (7,6 GB): ~9-10 GB.
  - Q5_K_M (8,8 GB): ~11 GB.
  - Q6_K (10,2 GB): ~12-13 GB.
  - Q8_0 (13,1 GB): ~15 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 / 4070 Ti, RTX 4090, A10, L4, A100 y H100.
- Compatibilidad con GPU de consumo: si. Q4_K_M cabe en una RTX 3060 12 GB y en una RTX 4070; las cuantizaciones mayores requieren 16-24 GB.
- Ejecucion en CPU: viable con llama.cpp en CPU con 16-32 GB de RAM para los quants mas bajos (Q2_K a Q4_K_M), con throughput reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp y cualquier backend compatible con GGUF. vLLM y TGI admiten GGUF de forma limitada y no se ha documentado soporte especifico para este modelo.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wayfarer_Eris_Noctis-12B-GGUF (este) | 12,25B | No disponible | No disponible | No disponible | GGUF en HF (mradermacher) |
| Nitral-AI/Wayfarer_Eris_Noctis-12B | 12,25B | No disponible | No disponible | No disponible | Checkpoint original en HF |
| Wayfarer_Eris_Noctis-12B-i1-GGUF | 12,25B | No disponible | No disponible | No disponible | GGUF imatrix en HF (mradermacher) |
| Modelos de 12B comparables (Mistral-Nemo-12B, Gemma-2-9B) | 9B-12B | 128K / 8K | Publicados por sus autores | Apache-2.0 en el caso de Gemma-2; Mistral-Nemo bajo licencia Mistral | HF, GGUF en varios repos |

La comparativa con modelos de referencia se incluye a titulo orientativo porque el repositorio no declara benchmarks ni contexto, de modo que la eleccion entre este merge y modelos establecidos con documentacion completa exige evaluacion propia. No se conocen otros merges de 12B directamente comparables con resultados publicados.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre dataset, contexto efectivo, metodologia de merge ni evaluacion, lo que dificulta predecir el comportamiento en dominios concretos.
- Solo ingles confirmado: no hay datos de calidad en castellano ni en otros idiomas.
- Licencia no disponible: la ausencia de una licencia explicita en el repositorio impide asumir derechos de uso comercial de forma segura; hay que consultar la licencia del modelo base Nitral-AI/Wayfarer_Eris_Noctis-12B y de los modelos que se combinaron en el merge.
- Riesgo de alucinacion propio de modelos de 12B sin evaluacion publicada; no se ha documentado ninguna mitigacion.
- Al ser un merge con mergekit, puede heredar sesgos y peculiaridades de los modelos originales no identificados en la informacion.
- Los quants Q2_K y Q3_K_S tienen degradacion notable de calidad segun la propia guia del autor; para produccion se recomienda Q4_K_M o superior.
- El repositorio original ocupa 84,7 GB por el numero de cuantizaciones; si solo se necesita una, conviene descargar unicamente el archivo correspondiente.
- No hay garantia de compatibilidad con endpoints del Hub mas alla de la etiqueta generica `endpoints_compatible`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wayfarer_Eris_Noctis-12B-GGUF
- Repositorio imatrix (i1-GGUF): https://huggingface.co/mradermacher/Wayfarer_Eris_Noctis-12B-i1-GGUF
- Modelo base original: https://huggingface.co/Nitral-AI/Wayfarer_Eris_Noctis-12B
- Vista de conveniencia y lista de descargas del autor: https://hf.tst.eu/model#Wayfarer_Eris_Noctis-12B-GGUF
- Guia de uso de ficheros GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web del autor (nethype GmbH): https://www.nethype.de/
- Perfil del colaborador de imatrix: https://huggingface.co/nicoboss
