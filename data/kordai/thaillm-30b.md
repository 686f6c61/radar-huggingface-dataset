# KordAI/ThaiLLM-30B

## Resumen

KordAI/ThaiLLM-30B es un ajuste fino (finetune) del modelo base ThaiLLM/ThaiLLM-30B, publicado por KordAI en Hugging Face. Los metadatos del Hub indican que la arquitectura subyacente es `qwen3_moe`, es decir, un transformer con mezcla de expertos (MoE) de la familia Qwen 3, con 30.532.122.624 parametros totales y un repositorio de 61,1 GB en formato safetensors.

El modelo se distribuye para generacion de texto conversacional mediante la libreria transformers y es compatible con text-generation-inference. El autor declara que el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un proceso de ajuste supervisado eficiente en memoria. La model card es minima: no documenta dataset, hiperparametros, licencia ni resultados de evaluacion.

Su relevancia practica es limitada por ahora: el repositorio tiene 0 descargas y 0 likes, la licencia no esta disponible y el unico idioma declarado en los metadatos es ingles, pese al nombre "ThaiLLM". Cualquier evaluacion seria exige verificar el modelo base y la licencia antes de considerarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen3_moe`, familia Qwen 3) |
| Parametros totales | 30.532.122.624 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se enumeran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card y en los metadatos) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La etiqueta `qwen3_moe` y el campo `base_model: ThaiLLM/ThaiLLM-30B` indican que el modelo hereda la arquitectura de mezcla de expertos de Qwen 3 y que KordAI ha realizado un ajuste fino sobre el checkpoint de ThaiLLM. No se dispone de informacion sobre el numero de expertos, el numero de expertos activos por token, la dimension oculta, el numero de capas ni el mecanismo de atencion empleado.

El unico dato de entrenamiento disponible es que se utilizo Unsloth junto con TRL, lo que habitualmente corresponde a un ajuste supervisado (SFT) o a un ajuste con tecnicas de bajo rango sobre el modelo base. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF o DPO, ni ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Ajuste fino sobre un modelo base de la familia Qwen 3 MoE, con el que comparte las capacidades heredadas de dicha familia (no verificadas en esta ficha).
- Compatibilidad con text-generation-inference y con el ecosistema transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; el nombre del modelo sugiere tailandes, pero no hay ninguna evidencia documentada en la model card.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Generacion de texto en ingles en entornos de prototipado: el modelo puede invocarse con la API de transformers o con text-generation-inference para producir respuestas conversacionales, siempre que se valide primero su calidad frente al modelo base, dado que no hay evaluaciones publicadas.
- Ajuste fino adicional con Unsloth y TRL: al haber sido entrenado con ese stack y publicado con la etiqueta `unsloth`, sirve como punto de partida para nuevos finetunes de bajo coste de memoria sobre la arquitectura MoE de Qwen 3.
- Base para experimentos academicos de comparacion de finetunes: permite contrastar el efecto del ajuste de KordAI frente al checkpoint original ThaiLLM/ThaiLLM-30B en tareas de generacion de texto en ingles.
- Integracion en pipelines de generacion por lotes: mediante text-generation-inference, el modelo se puede desplegar como servicio HTTP para tareas de resumen, reescritura o clasificacion generativa, sujeto a verificacion previa de licencia y calidad.
- Evaluacion de despliegue MoE en infraestructura propia: con 30,5 mil millones de parametros totales en safetensors, el repositorio permite medir requisitos de VRAM, throughput y latencia reales de un MoE de este tamano antes de adoptarlo en produccion.
- Servidor de chat interno en ingles para equipos de desarrollo: util como endpoint conversacional experimental si se confirma una licencia compatible con el uso interno, extremo actualmente no documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia de calculo, 30,5 mil millones de parametros en FP16 requieren aproximadamente 61 GB solo de pesos, es decir, mas de 70 GB contando cache KV y activaciones.
- En cuantizacion de 8 bits (int8) los pesos ocuparian en torno a 30,5 GB; en 4 bits, en torno a 15-16 GB (estimaciones derivadas del numero de parametros, no datos del autor).
- GPU recomendadas: para FP16/BF16, GPU de 80 GB como A100 80GB, H100 80GB, o configuraciones multi-GPU; para cuantizacion de 4 bits, GPU de 24 GB como RTX 4090 o RTX 3090 pueden ser suficientes tecnicamente (estimacion).
- Cabe en GPU de consumo: probable en cuantizaciones de 4-8 bits en GPU de 24 GB, aunque no hay confirmacion del autor ni ficheros GGUF publicados.
- Opciones de despliegue: text-generation-inference (etiqueta oficial del repo) y transformers (libreria declarada); llama.cpp, Ollama y vLLM no estan confirmados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| KordAI/ThaiLLM-30B | 30.532.122.624 (MoE) | no disponible | no disponible | 0 descargas, 0 likes |
| ThaiLLM/ThaiLLM-30B (modelo base) | no disponible | no disponible | no disponible | Referenciado como base |
| Otros modelos Qwen 3 MoE de ~30B | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con alternativas de la misma categoria; la comparacion anterior se limita a los metadatos disponibles.

## Limitaciones y advertencias

- La model card es practicamente una plantilla de Unsloth: no describe datos de entrenamiento, hiperparametros ni proceso de evaluacion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar primero las condiciones del modelo base ThaiLLM/ThaiLLM-30B.
- Solo se declara ingles como idioma; a pesar del nombre "ThaiLLM", no hay evidencia de soporte de tailandes en la documentacion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de calidad publicadas.
- Hay que verificar su procedencia: el campo `base_model` apunta a un repositorio ThaiLLM/ThaiLLM-30B, cuyo propietario y licencia deben comprobarse antes de cualquier despliegue.
- Riesgo de sesgos y de contenido inapropiado desconocido: no hay documentacion sobre filtrado del dataset ni sobre politicas de seguridad.
- El repositorio es muy reciente (creado y actualizado el 2027-01-01) y con 0 descargas: la reproducibilidad y la estabilidad del servicio no estan contrastadas por la comunidad.
- El tamao de 61,1 GB en safetensors implica necesidades de almacenamiento y VRAM considerables para un uso en inferencia sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/KordAI/ThaiLLM-30B
- Modelo base referenciado: https://huggingface.co/ThaiLLM/ThaiLLM-30B (no verificado)
- Unsloth (repositorio): https://github.com/unslothai/unsloth
