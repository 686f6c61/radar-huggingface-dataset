# doubtsjohn/zils-mini-w52-d1

## Resumen

zils-mini-w52-d1 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, publicado por el usuario doubtsjohn en Hugging Face bajo licencia Apache-2.0. Segun la model card, se trata de un "decision body" para Zils (`d3-mini`), es decir, un componente orientado a la toma de decisiones dentro de un sistema denominado Zils. El repositorio tiene un tamano de 9,1 GB y contiene pesos en formato safetensors con codigo personalizado (`custom_code`), lo que implica que la carga del modelo requiere confiar en codigo remoto del repositorio.

El modelo hereda la arquitectura y el conocimiento base de Qwen3.5-4B, un transformer de aproximadamente 4.539 millones de parametros totales segun los metadatos del Hub. Al ser un fine-tune reciente (creado el 23 de diciembre de 2026) con cero descargas y cero likes, no existe evidencia publica de rendimiento, benchmarks ni validacion por parte de la comunidad. Su relevancia es, por tanto, limitada y experimental: resulta interesante unicamente como ejemplo de ajuste fino sobre la familia Qwen3.5 para tareas de decision, pero no hay datos que respalden su uso en produccion.

La informacion disponible es muy escasa: la model card apenas contiene una linea descriptiva, no se especifican idiomas, datos de entrenamiento, contexto ni cuantizaciones. Esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-4B, por lo que su arquitectura subyacente es la de un transformer de aproximadamente 4,54 mil millones de parametros. El repositorio incluye la etiqueta `custom_code`, lo que sugiere que el autor ha modificado o extendido el codigo de modelado respecto al modelo base; no se detalla en que consiste esa personalizacion ni si afecta a la cabeza de salida, a la tokenizacion o a la logica de inferencia.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de alineacion como RLHF, DPO o SFT supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento. La unica pista sobre el proposito del ajuste es la descripcion "decision body for Zils (`d3-mini`)", que sugiere un uso orientado a la toma de decisiones dentro de un pipeline o agente llamado Zils, pero no hay documentacion tecnica que lo respalde.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base Qwen3.5-4B, aunque no hay evaluacion publicada del fine-tune.
- Toma de decisiones: segun la model card, el modelo esta orientado a actuar como "decision body" dentro del sistema Zils (`d3-mini`); no se especifica el formato de entrada ni de salida.
- Razonamiento y codigo: presumiblemente heredados de Qwen3.5-4B, pero no verificados en este fine-tune.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el proposito declarado apunta a decision, pero sin detalles).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Prototipado de agentes de decision: el modelo puede integrarse como componente de seleccion de acciones en un pipeline Zils (`d3-mini`), siempre que el desarrollador defina y valide el formato de entrada y salida, ya que no esta documentado.
- Experimentacion academica con fine-tuning de Qwen3.5-4B: sirve como referencia para estudiar como se comporta un ajuste fino de bajo presupuesto sobre un modelo base de 4,5 mil millones de parametros.
- Evaluacion de seguridad de codigo remoto: al requerir `custom_code`, el repositorio es un caso practico para probar flujos de carga segura de modelos con codigo personalizado en entornos aislados.
- Generacion de texto general en entornos de prueba: al heredar el modelo base, puede usarse para tareas de texto generico en fase de exploracion, aunque sin garantias de calidad.
- Comparacion de fine-tunes comunitarios: util como punto de partida para comparar variantes de ajuste sobre la misma familia Qwen3.5-4B en tareas de decision.
- Docencia sobre licencias y trazabilidad de modelos: el caso ilustra como un fine-tune con metadatos minimos y sin benchmarks debe tratarse con cautela antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9-10 GB para los 4,54 mil millones de parametros, mas memoria para el contexto y el codigo personalizado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones teoricas, no verificadas porque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para inferencia comoda en fp16; RTX 3090 o RTX 4080 como alternativas consumer.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB o mas si se cuantiza; en fp16 completo conviene al menos 12 GB.
- Opciones de despliegue: vLLM, TGI o transformers con `trust_remote_code=True`; llama.cpp y Ollama requeririan convertir los pesos a GGUF, algo no publicado por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-mini-w52-d1 | 4,54 mil millones | no disponible | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | aprox. 4 mil millones | no disponible en esta ficha | documentado por el autor original | Apache-2.0 (segun el fine-tune) | Hugging Face, ampliamente usado |
| Fine-tunes comunitarios de Qwen3.5-4B | aprox. 4 mil millones | variable | habitualmente no disponible | variable | Hugging Face |

La comparativa se limita al modelo base y a otros fine-tunes comunitarios, ya que no hay datos de rendimiento del fine-tune que permitan una comparacion cuantitativa. Frente al modelo base, zils-mini-w52-d1 anade una especializacion declarada hacia decision, pero carece de evaluacion publica y de documentacion sobre el proceso de ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el modelo base, es probable que arrastre los sesgos de Qwen3.5-4B, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni validacion, el riesgo es desconocido y potencialmente alto en tareas de decision.
- Limitaciones de contexto o idioma: no se especifican ni la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio incluye `custom_code`, por lo que conviene revisar el codigo antes de desplegarlo y verificar que no introduce dependencias o restricciones adicionales.
- Caveat de produccion: el modelo tiene cero descargas y cero likes, fue creado en diciembre de 2026 y su model card es de una sola linea; no hay evidencia de calidad, estabilidad ni mantenimiento.
- Dependencia de `trust_remote_code`: cargar el modelo exige ejecutar codigo del autor, lo que supone un riesgo de seguridad si no se audita.
- Ausencia de versiones cuantizadas: no hay GGUF ni formatos optimizados para llama.cpp u Ollama, lo que complica el despliegue en entornos consumer.

## Enlaces

- Hugging Face: https://huggingface.co/doubtsjohn/zils-mini-w52-d1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
