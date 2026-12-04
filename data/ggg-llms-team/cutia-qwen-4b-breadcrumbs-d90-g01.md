# ggg-llms-team/CutIA-Qwen-4B-Breadcrumbs-d90-g01

## Resumen

CutIA-Qwen-4B-Breadcrumbs-d90-g01 es un modelo de lenguaje de 4.410.057.216 parametros (aproximadamente 4,4 mil millones) publicado por el colectivo ggg-llms-team en Hugging Face. Se trata de un modelo derivado de Qwen3-4B-Instruct-2507, fusionado mediante mergekit con otra variante denominada CutIA-Qwen-4B-InstructInit-TF, del usuario g4me. El identificador "Breadcrumbs-d90-g01" y la etiqueta "mergekit" indican que es el resultado de una fusion de pesos (weight merging) entre ambos modelos base, no un entrenamiento desde cero.

El modelo hereda la arquitectura transformer de Qwen3 y esta orientado a generacion de texto conversacional. Su relevancia es limitada y experimental: registra cero descargas y cero likes en el momento de la consulta, el repositorio tiene acceso restringido (gated) y no se publican datos de entrenamiento, benchmarks ni licencia. Debe tratarse, por tanto, como un artefacto de investigacion de trazabilidad incierta mas que como un modelo listo para produccion.

La ficha siguiente recoge unicamente lo verificable a partir de los metadatos disponibles; cualquier dato ausente se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3) |
| Parametros totales | 4.410.057.216 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B-Instruct-2507 soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision original; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 8,8 GB |
| Acceso | restringido (gated) |
| Modelos base | Qwen/Qwen3-4B-Instruct-2507 y g4me/CutIA-Qwen-4B-InstructInit-TF |
| Metodo de creacion | fusion de pesos con mergekit |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4,4 mil millones de parametros. Sobre esa base, el modelo se ha generado mediante mergekit, una herramienta de fusion de pesos que combina los tensores de dos checkpoints (aqui Qwen3-4B-Instruct-2507 y CutIA-Qwen-4B-InstructInit-TF) segun una receta de mezcla. El sufijo "d90-g01" sugiere una configuracion concreta de esa receta, pero no se documenta el metodo exacto (SLERP, TIES, DARE, linear, etc.) ni los hiperparametros empleados.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos, ni sobre si hubo etapas de RLHF o DPO posteriores a la fusion. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento explicitos) mas alla de las que ya incorpora el modelo base Qwen3. La ausencia de model card detallada impide atribuir al merge ninguna mejora medible respecto a sus progenitores.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste instructivo de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones en formato chat, presumiblemente con la plantilla de Qwen3.
- Generacion de codigo y matematicas basicas, en la medida en que lo soporte el modelo base.
- Soporte de tool calling / function calling: no confirmado en esta ficha (el base Qwen3 lo soporta, pero el merge no lo documenta).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Modo "thinking" con etiquetas think: no confirmado para este merge concreto.

## Casos de uso

- Experimentacion con tecnicas de fusion de modelos: sirve como ejemplo practico de mergekit aplicado a Qwen3-4B, util para investigadores que estudien como afecta la mezcla de pesos al comportamiento del modelo base.
- Evaluacion comparativa de merges: puede emplearse como punto de comparacion frente a Qwen3-4B-Instruct-2507 original en tareas de instruccion, para medir si la fusion aporta o degrada calidad.
- Prototipado de asistentes conversacionales en local: con 4,4 mil millones de parametros cabe en GPUs de consumo y permite iterar rapidamente en demos de chat, siempre que se acepten las condiciones de acceso.
- Generacion de texto asistida en entornos de investigacion: redaccion, resumen o reescritura en flujos internos donde la licencia y trazabilidad no sean criticas.
- Base para ajuste fino posterior (fine-tuning): al ser un checkpoint safetensors estandar de transformers, puede servir de inicializacion para experimentos de LoRA o SFT.
- Pruebas de robustez y sesgos: util para auditar como un merge sin documentar altera el comportamiento etico y factual respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 12-16 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 5-6 GB; en 4 bits, alrededor de 3-4 GB (aunque no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 sin cuantizar; RTX 3090/4080 y superiores para cuantizaciones.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en 8 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta presente), vLLM y llama.cpp/Ollama previa conversion a GGUF (no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CutIA-Qwen-4B-Breadcrumbs-d90-g01 | 4,41 B | no disponible | no disponible | Gated en HF | Merge experimental, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | ~4,4 B | contexto largo (segun model card oficial) | Apache 2.0 (segun Qwen) | Publico en HF | Modelo base original, documentado |
| g4me/CutIA-Qwen-4B-InstructInit-TF | ~4,4 B | no disponible | no disponible | HF | Segundo progenitor del merge |
| Llama 3.2 3B Instruct | 3,2 B | 128 K | Llama 3.2 Community License | Publico en HF | Alternativa de tamano similar, con benchmarks publicos |

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, receta de merge, hiperparametros ni evaluaciones.
- Licencia no disponible: no puede asumirse uso comercial; la licencia del merge puede verse condicionada por las de sus modelos base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su reproducibilidad.
- Riesgo de alucinacion y degradacion: las fusiones de pesos sin evaluacion pueden producir regresiones en coherencia, factualidad y seguimiento de instrucciones respecto al modelo base.
- Sesgos heredados: al no documentarse, se asumen los sesgos del corpus de Qwen3 y de la variante CutIA, sin auditoria conocida.
- Idiomas no declarados: no se garantiza un rendimiento multilingue concreto.
- Sin cuantizaciones oficiales ni benchmarks: dificil justificar su eleccion frente al Qwen3-4B-Instruct-2507 original en produccion.
- Cero adopcion registrada (0 descargas, 0 likes): sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggg-llms-team/CutIA-Qwen-4B-Breadcrumbs-d90-g01
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Segundo modelo base (CutIA-Qwen-4B-InstructInit-TF): https://huggingface.co/g4me/CutIA-Qwen-4B-InstructInit-TF
- Repositorio de mergekit: https://github.com/arcee-ai/mergekit
- Paper de referencia sobre model merging (arxiv:2312.06795): https://arxiv.org/abs/2312.06795
