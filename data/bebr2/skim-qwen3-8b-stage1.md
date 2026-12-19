# bebr2/SKIM-Qwen3-8B-Stage1

## Resumen

SKIM-Qwen3-8B-Stage1 es el checkpoint de la primera etapa (*stage1_reconstruction*) del proyecto SKIM (*Adaptive Multi-Resolution Procedural Knowledge Compression for Large Language Models*), un trabajo de investigacion asociado a ICLR 2027 y publicado por el autor bebr2. El modelo no es un LLM generativo al uso, sino un componente de compresion de conocimiento procedimental: un compresor basado en Qwen3-8B que transforma habilidades o procedimientos extensos en representaciones compactas (soft prompts) que luego se inyectan en un modelo objetivo. La arquitectura es un transformer Qwen3-8B (aproximadamente 8.200 millones de parametros) acompanado de un proyector MLP de 3 capas con `hidden_size=8192` y `max_q=512`, que permite operar con longitudes de prefijo K de 256 o 512 mediante truncado de prefijo.

El checkpoint se distribuye en BF16 (16,7 GB en el repositorio) e incluye el compresor entrenado y el proyector, pero no los pesos del modelo objetivo ni el pipeline completo de inferencia. Su relevancia radica en que libera la etapa mas costosa en computo del pipeline de tres fases de SKIM, de modo que otros investigadores pueden inicializar directamente las fases de ajuste fino (Stage 2 y Stage 3) sin repetir el entrenamiento de reconstruccion. Se entrena sobre el dataset `LittleDinoC/agent-skills` (licencia MIT), filtrado a entradas de al menos 500 caracteres, y hereda la licencia Apache-2.0 de Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-8B (compresor) + proyector MLP de 3 capas |
| Parametros totales | ~8.200 millones (Qwen3-8B); parametros del proyector no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 para el compresor y el proyector; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El componente principal es un Qwen3-8B completo en BF16 utilizado como compresor de conocimiento procedimental. Sobre sus representaciones se anade un proyector `q_projector` implementado como MLP de 3 capas con dimension oculta de 8192 y `max_q=512`; el sistema admite dos configuraciones de longitud de prefijo, K=256 y K=512, obtenidas por truncado del prefijo. El pipeline SKIM completo consta de tres etapas: reconstruccion (Stage 1, liberada aqui), y dos etapas posteriores de ajuste fino y alineacion cuyo dataset de alineacion se publica por separado (`bebr2/SKIM-Data`).

El entrenamiento de esta etapa utiliza el dataset `LittleDinoC/agent-skills` (licencia MIT), filtrado para conservar solo ejemplos de 500 caracteres o mas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica central es la compresion adaptativa multi-resolucion de conocimiento procedimental: convertir descripciones extensas de habilidades en soft prompts de longitud controlable (256 o 512 tokens) que se inyectan en el modelo objetivo, reduciendo el coste de contexto en tareas agenticas.

## Capacidades

- Compresion de conocimiento procedimental: transforma descripciones de habilidades o procedimientos en soft prompts compactos de longitud K=256 o K=512.
- Reconstruccion de habilidades (Stage 1): genera representaciones intermedias que sirven de inicializacion para las etapas 2 y 3 del pipeline SKIM.
- Proyeccion mediante MLP de 3 capas con dimension 8192 y max_q=512, con soporte de truncado de prefijo.
- Integracion con el ecosistema transformers y con el repositorio de codigo `bebr2/SKIM` para las etapas posteriores de entrenamiento.
- No es un modelo de proposito general: no se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en compresion de contexto: el checkpoint permite reproducir o extender el Stage 1 de SKIM sin repetir el entrenamiento completo, inicializando experimentos propios de compresion de conocimiento procedimental.
- Desarrollo de agentes con contexto reducido: los soft prompts generados por el compresor pueden inyectarse en un modelo objetivo para representar habilidades extensas en 256 o 512 tokens, liberando ventana de contexto en tareas agenticas de varios pasos.
- Ajuste fino de etapas posteriores: usar el checkpoint como `PRIOR_CHECKPOINT` en los scripts de Stage 2 y Stage 3 del repositorio `bebr2/SKIM` para continuar el pipeline de alineacion.
- Benchmarking de metodos de compresion: servir como linea base frente a otras tecnicas de compresion de prompts o destilacion de procedimientos, comparando la calidad de reconstruccion a longitudes K=256 y K=512.
- Experimentos academicos reproducibles: al publicarse el dataset de alineacion (`bebr2/SKIM-Data`) y el codigo, permite replicar resultados del paper ICLR 2027 en entornos de investigacion.
- Integracion en pipelines de formacion de agentes: generar representaciones reutilizables de habilidades que se almacenan y reutilizan entre distintas tareas sin reenviar el texto completo de cada procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el compresor Qwen3-8B en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos; el repositorio completo ocupa 16,7 GB en disco.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y cargas completas; una RTX 4090 (24 GB) es suficiente para cargar el compresor en BF16 en inferencia, con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) para el compresor en BF16; el proyector MLP anade una carga minima.
- Opciones de despliegue: transformers (libreria declarada); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y al ser un checkpoint de investigacion con componentes personalizados (proyector MLP), el despliegue estandar no esta garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKIM-Qwen3-8B-Stage1 | ~8.200 M (compresor) | No disponible | Compresion de conocimiento procedimental (soft prompts) | Apache-2.0 | Hugging Face, repo de codigo |
| Qwen/Qwen3-8B | ~8.200 M | No disponible en esta ficha | LLM generativo de proposito general | Apache-2.0 | Hugging Face |
| Alternativas de compresion de prompts | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros metodos de compresion de conocimiento procedimental no esta disponible en la informacion proporcionada. El modelo base Qwen3-8B comparte arquitectura y licencia, pero SKIM anade el compresor entrenado y el proyector MLP para la tarea especifica de compresion.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (Stage 1 de 3): no esta pensado para uso en produccion ni como modelo generativo autonomo.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-8B y entrenarse sobre un dataset concreto de habilidades agenticas, puede heredar los sesgos del modelo base y del dataset.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo no genera texto libre, sino representaciones comprimidas.
- Limitaciones de contexto e idioma: no disponibles; el dataset de entrenamiento esta filtrado a entradas de 500 caracteres o mas, lo que puede limitar la calidad en habilidades muy breves.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el dataset `LittleDinoC/agent-skills` es MIT y el dataset de alineacion `bebr2/SKIM-Data` tiene condiciones propias no detalladas aqui.
- Caveat para produccion: requiere el codigo del repositorio `bebr2/SKIM` y componentes personalizados (proyector MLP, truncado de prefijo); no es un checkpoint plug-and-play en pipelines estandar de transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bebr2/SKIM-Qwen3-8B-Stage1
- Codigo del proyecto SKIM: https://github.com/bebr2/SKIM
- Dataset de alineacion Stage 3: https://huggingface.co/datasets/bebr2/SKIM-Data
- Dataset de entrenamiento: https://huggingface.co/datasets/LittleDinoC/agent-skills
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
