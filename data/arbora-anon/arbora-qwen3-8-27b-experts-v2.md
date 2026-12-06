# arbora-anon/arbora-qwen3.8-27b-experts-v2

## Resumen

Arbora Qwen3.8-27B Experts v2 es un modelo drafter de decodificacion especulativa publicado por el autor arbora-anon en Hugging Face. No es un modelo de lenguaje generalista, sino un componente auxiliar disenado para acelerar la inferencia de un modelo objetivo mayor (Qwen3.8-27B) mediante la generacion anticipada de tokens candidatos que el modelo principal verifica. Forma parte del codigo asociado al paper "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters", actualmente en revision anonima.

El modelo se construye sobre el drafter congelado z-lab/Qwen3.8-27B-DFlash2 y anade ocho expertos Arbora por capa, implementados como MLPs de un octavo de ancho, junto con un path scorer que sustituye al path selector original. Los pesos reales declarados en safetensors suman 3.261.543.720 parametros (aproximadamente 3,26 mil millones), lo que refleja que se trata de un drafter de menor tamano que el modelo objetivo de 27B, no de un modelo completo de 27B pese al nombre.

La relevancia de esta publicacion es acotada pero tecnica: ofrece un artefacto reproducible (pesos en safetensors, configuracion en formato SGLang y script de servicio) para investigar decodificacion especulativa con mezcla de expertos aplicada a drafters de difusion por bloques. La licencia Apache 2.0 facilita su reutilizacion, aunque el ecosistema de herramientas y la documentacion publica son todavia muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter con ocho expertos Arbora por capa (MLPs de un octavo de ancho) y path scorer; layout SGLang |
| Parametros totales | 3.261.543.720 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y config.json |

## Arquitectura y entrenamiento

La arquitectura parte de un drafter de difusion por bloques (block diffusion drafter) congelado, identificado como z-lab/Qwen3.8-27B-DFlash2, sobre el que se anaden ocho expertos Arbora por capa. Cada experto es un MLP de un octavo de ancho, y el conjunto incorpora un path scorer que reemplaza al path selector del diseno original. El modelo se distribuye en el layout de SGLang, lo que indica que esta pensado para servirse con ese stack de inferencia y no como un modelo autonomo de proposito general.

El entrenamiento se realizo con entropia cruzada hasta el paso 1.000, segun la model card. Los datos de entrenamiento consisten en respuestas generadas por el propio modelo objetivo, y el repositorio de codigo asociado describe la receta y los scripts que construyen el dataset a partir de un fichero de prompts. No se detalla el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF o DPO; esa informacion no esta disponible. La innovacion principal es la mezcla de especuladores consciente de candidatos (candidate-aware mixture of speculators) aplicada a un drafter de difusion por bloques.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos que el modelo objetivo Qwen3.8-27B verifica, con el objetivo de reducir la latencia de inferencia.
- Mezcla de expertos en el drafter: ocho expertos por capa con un path scorer que enruta o puntua las trayectorias candidatas.
- Integracion con SGLang: el layout de pesos y la configuracion estan preparados para el servidor de SGLang mediante el script arbora/serving/serve.sh.
- Generacion de texto: heredada del drafter base, aunque su funcion es proponer continuaciones, no servir respuestas finales de forma autonoma.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el drafter junto al modelo objetivo Qwen3.8-27B en SGLang para reducir la latencia por token mediante verificacion especulativa, siempre que el pipeline acepte el coste de verificacion.
- Investigacion en decodificacion especulativa: usar los pesos y el codigo del paper para reproducir experimentos de mezcla de especuladores en drafters de difusion por bloques.
- Evaluacion de enrutamiento con path scorer: comparar el rendimiento del path scorer frente al path selector original en tareas controladas de generacion.
- Experimentos de destilacion desde el modelo objetivo: el dataset de entrenamiento se construye a partir de respuestas del propio Qwen3.8-27B, por lo que el flujo sirve para estudiar destilacion de drafters.
- Benchmarking de stacks de servicio: medir throughput y tasa de aceptacion de tokens en SGLang con distintas cargas y longitudes de prompt.
- Base para fine-tuning de drafters especializados: al estar en Apache 2.0 y en safetensors, puede servir como punto de partida para adaptar el drafter a dominios concretos, aunque requerira trabajo de integracion no documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos suman aproximadamente 3,26 mil millones de parametros; en FP16/BF16 el modelo ronda los 6,5 GB (coincide con el tamano del repo), y en FP32 superaria los 13 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer con 8-12 GB de VRAM en precision reducida, pero debe convivir con el modelo objetivo de 27B, que domina los requisitos reales del sistema.
- Cabe en GPU consumer: el drafter por si solo si; el sistema completo con el modelo objetivo de 27B no cabe en GPUs consumer habituales.
- Opciones de despliegue: SGLang mediante arbora/serving/serve.sh; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbora Qwen3.8-27B Experts v2 | 3,26 B (drafter) | no disponible | Drafter especulativo con MoE | Apache 2.0 | Hugging Face (97 descargas) |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Drafter base de difusion por bloques | no disponible | Hugging Face (modelo base) |
| Qwen3.8-27B (modelo objetivo) | 27 B (por nombre) | no disponible | Modelo generativo objetivo | no disponible | Referenciado como objetivo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido como drafter acoplado al modelo objetivo Qwen3.8-27B y al stack SGLang; usarlo de forma aislada producira resultados sin garantias.
- Documentacion minima: la model card no detalla contexto, idiomas, cuantizaciones ni composicion del dataset de entrenamiento.
- Paper en revision anonima: los resultados y la metodologia no estan validados por revision publica en el momento de la ficha.
- Riesgo de alucinacion: no evaluado; al ser un drafter, los tokens propuestos pasan por verificacion del modelo objetivo, lo que mitiga pero no elimina errores.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los avisos de terceros incluidos en NOTICE y las condiciones del modelo base z-lab/Qwen3.8-27B-DFlash2.
- Advertencia de produccion: el nombre del repositorio sugiere 27B, pero los pesos reales son de 3,26 B; conviene verificar la integracion completa antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3.8-27b-experts-v2
- Modelo base: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Codigo del paper (revision anonima): https://anonymous.4open.science/r/arbora-7ABE
