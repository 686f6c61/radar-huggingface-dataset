# huggingface12341/zsf3-h26

## Resumen

zsf3-h26 es un modelo de lenguaje de 8.392 millones de parametros (8,39 B) publicado por el usuario huggingface12341 en Hugging Face. No se trata de un entrenamiento desde cero, sino de un *merge* de pesos derivado de la tecnica DARE (Drop And REscale) aplicada sobre un conjunto de modelos base: la "soup" uniforme de jwcwn/zl-flash-body-1 y edinlong83/zils-flash-e2, mas un vector de tarea calculado como la diferencia entre apertixai/cerno-9b-v1.2 y Qwen/Qwen3.5-9B. El modelo padre declarado es Qwen/Qwen3.5-9B, lo que situa la arquitectura en la familia Qwen3.5 con torre de vision heredada del base.

El modelo se presenta con la etiqueta "decision-model" y "d3-flash", lo que sugiere un uso orientado a tareas de decision o clasificacion dentro del ecosistema Zils (subnet 127, pool d3-flash). La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors con un tamano de repositorio de 16,8 GB, coherente con pesos en precision bf16/fp16 para 8,39 B de parametros.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un merge experimental sin descargas ni likes en el momento de la consulta, sin model card detallada mas alla de la receta de merge, y sin datos de benchmarks ni de idiomas. Resulta util como ejemplo de pipeline de merging con DARE y como caso de estudio de modelos derivados de Qwen3.5-9B, pero no como modelo listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B, con torre de vision heredada del base) |
| Parametros totales | 8.392.695.024 (8,39 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9 B de parametros del que este modelo hereda la estructura. El proceso de construccion no es un entrenamiento, sino un merge en tres etapas: primero se calcula una "soup" uniforme (media aritmetica de pesos) de jwcwn/zl-flash-body-1 y edinlong83/zils-flash-e2; despues se calcula el vector de tarea como la diferencia entre apertixai/cerno-9b-v1.2 y Qwen/Qwen3.5-9B sobre los pesos de lenguaje; finalmente se aplica DARE con tasa de drop 0,5 y semilla 26, sumando a la soup 0,5 veces el vector de tarea enmascarado y reescalado. La torre de vision se mantiene intacta respecto al modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO o cualquier etapa de alineacion adicional en los modelos fuente. La innovacion tecnica destacable es el uso de DARE para reducir el ruido del vector de tarea antes de aplicarlo, una tecnica habitual para combinar modelos finetuneados sin degradar el rendimiento del base. El resultado es un modelo de 8,39 B que combina el comportamiento del pool d3-flash con la direccion de ajuste aportada por cerno-9b-v1.2.

## Capacidades

- Generacion de texto y modelado de lenguaje, heredadas de la familia Qwen3.5-9B.
- Procesamiento de vision: la torre de vision del modelo base se conserva sin modificar, por lo que se mantiene la capacidad multimodal del padre.
- Razonamiento multi-paso: no confirmado en la informacion disponible; depende de las capacidades del base Qwen3.5-9B.
- Tool calling / function calling: no confirmado explicitamente; probable si el base lo soporta, pero no hay documentacion que lo acredite en este merge.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Capacidad especial: etiquetado como "decision-model", lo que sugiere un uso orientado a toma de decisiones o clasificacion dentro del pool Zils, aunque no se detalla el mecanismo.

## Casos de uso

- Experimentacion con merging de modelos: el caso mas solido es reproducir o extender la receta DARE descrita (drop 0,5, seed 26) para estudiar como afecta la combinacion de vectores de tarea al rendimiento del base Qwen3.5-9B.
- Evaluacion comparativa de merges: usar zsf3-h26 como punto de referencia frente a la soup original y frente a cerno-9b-v1.2 para medir el efecto del vector de tarea en tareas concretas del pool d3-flash.
- Tareas de decision o clasificacion: dada la etiqueta "decision-model", puede probarse en tareas de seleccion entre opciones, enrutamiento o puntuacion, siempre con validacion previa porque no hay benchmarks publicados.
- Prototipado multimodal: al conservar la torre de vision del base, permite experimentar con entradas imagen-texto en entornos de investigacion, aunque sin garantias de calidad documentadas.
- Base para finetuning ligero: al ser Apache-2.0 y safetensors, puede servir como punto de partida para LoRA o QLoRA en dominios especificos, con la ventaja de partir de un modelo ya mezclado.
- Investigacion sobre licencias y trazabilidad: util como caso de estudio de modelos derivados con multiples bases y obligaciones de NOTICE, para equipos que necesiten auditar la cadena de procedencia de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos, con overhead adicional; en 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) para inferencia en bf16 con contexto limitado; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido en bf16; llama.cpp u Ollama solo si se generan conversiones GGUF, que no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zsf3-h26 | 8,39 B | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Merge DARE experimental |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo padre declarado |
| apertixai/cerno-9b-v1.2 | ~9 B | no disponible | Apache-2.0 (segun fuentes del merge) | Hugging Face | Fuente del vector de tarea |
| jwcwn/zl-flash-body-1 | no disponible | no disponible | Apache-2.0 (segun fuentes del merge) | Hugging Face | Parte de la soup |
| edinlong83/zils-flash-e2 | no disponible | no disponible | Apache-2.0 (segun fuentes del merge) | Hugging Face | Parte de la soup |

## Limitaciones y advertencias

- Modelo sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento frente al base ni frente a los modelos fuente.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria ni reportes de uso.
- Model card minima: solo describe la receta de merge; no documenta contexto, idiomas, alineacion ni limitaciones.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de alineacion no puede acotarse.
- Sesgos: no documentados; al derivar de Qwen3.5-9B y de finetunes desconocidos, hereda los sesgos de todos ellos sin que se hayan medido.
- Idiomas: no declarados; no debe asumirse soporte multilingue mas alla del que ofrezca el base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo incluye un NOTICE con atribuciones a las fuentes; es obligatorio conservarlo y verificar que las licencias de los modelos base sean compatibles en la cadena completa.
- El merge DARE con drop 0,5 puede degradar capacidades del base si el vector de tarea introduce ruido; conviene comparar contra Qwen3.5-9B antes de cualquier uso en produccion.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas; el despliegue eficiente requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface12341/zsf3-h26
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Fuente del vector de tarea: https://huggingface.co/apertixai/cerno-9b-v1.2
- Parte de la soup: https://huggingface.co/jwcwn/zl-flash-body-1
- Parte de la soup: https://huggingface.co/edinlong83/zils-flash-e2
