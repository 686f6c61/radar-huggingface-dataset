# francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed455

## Resumen

El modelo `francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed455` es un ajuste fino (fine-tuning) del modelo base `goldfish-models/rus_cyrl_100mb`, un modelo de lenguaje de tipo GPT-2 entrenado especificamente sobre texto en ruso con alfabeto cirilico. El autor del ajuste es el usuario de Hugging Face `francesca9805`, vinculado a un proyecto de investigacion de la Universidad de Groningen segun la URL del run de Weights & Biases referenciada en la model card.

El ajuste se ha realizado mediante SFT (Supervised Fine-Tuning) usando la libreria TRL 0.23.0, sobre un dataset no especificado en la informacion disponible. El nombre del modelo sugiere un experimento de tokenizacion o segmentacion estructural ("ppt-mp-struct-core", "bottomsplit", "seed455"), probablemente parte de un estudio comparativo de tokenizadores o estrategias de entrenamiento, mas que un modelo destinado a produccion.

Con 124.770.816 parametros (aproximadamente 125M), se trata de un modelo pequeno de la familia GPT-2, adecuado para experimentacion, investigacion sobre tokenizacion y tareas de generacion de texto en ruso a pequena escala. No cuenta con descargas ni likes en el momento de la consulta, lo que indica que es un artefacto de investigacion mas que un modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 124.770.816 (~125M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base GPT-2 suele usar 1024 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ruso (alfabeto cirilico), segun el modelo base |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Tamano del repo | 0,3 GB |
| Framework de entrenamiento | TRL 0.23.0, Transformers 4.56.2, PyTorch 2.5.1+cu121 |
| Metodo de ajuste | SFT (Supervised Fine-Tuning) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de tipo GPT-2, heredada del modelo base `goldfish-models/rus_cyrl_100mb`. Este modelo base forma parte de la familia Goldfish, una coleccion de modelos pequenos entrenados en distintos idiomas y alfabetos para fines de investigacion linguistica y comparativa. El tamano de 100MB en el nombre del modelo base hace referencia al volumen de datos de entrenamiento original, no al numero de parametros.

El ajuste fino se realizo con SFT mediante TRL, con un run registrado en Weights & Biases bajo el proyecto "new-tokenizers". El nombre del modelo incluye terminos como "ppt", "mp", "struct-core" y "bottomsplit", que apuntan a un experimento sobre estrategias de tokenizacion o segmentacion estructural del texto. No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ruso (alfabeto cirilico), heredada del modelo base.
- Ajuste supervisado para seguir instrucciones en formato de conversacion (la model card muestra un ejemplo con rol "user").
- Compatible con el pipeline `text-generation` de Transformers.
- Compatible con Text Generation Inference (TGI) y endpoints de Hugging Face, segun los tags.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ruso cirilico segun el modelo base; no se confirman otros idiomas.
- No se documenta soporte de etiquetas think ni modos de pensamiento.

## Casos de uso

- Experimentacion academica sobre tokenizacion: el modelo forma parte de un estudio comparativo de tokenizadores (proyecto "new-tokenizers"), por lo que su uso principal es reproducir o extender experimentos de investigacion sobre segmentacion y vocabulario.
- Generacion de texto en ruso a pequena escala: puede emplearse para completar o generar fragmentos de texto en cirilico en entornos de prueba, dado su tamano reducido y su entrenamiento especifico en ese alfabeto.
- Fine-tuning adicional como punto de partida: al ser un modelo de 125M parametros, sirve como base para experimentos de ajuste con recursos limitados (una sola GPU consumer).
- Pruebas de pipelines de SFT con TRL: util para validar flujos de entrenamiento supervisado, integracion con Weights & Biases y configuracion de hiperparametros antes de escalar a modelos mayores.
- Evaluacion de tecnicas de segmentacion estructural: el nombre del modelo sugiere variantes de "bottomsplit" y "struct-core", por lo que puede usarse para comparar el efecto de distintas estrategias de tokenizacion en la calidad de generacion.
- Docencia y demostraciones: su tamano (0,3 GB) permite desplegarlo en entornos con recursos minimos para ilustrar conceptos de ajuste fino y generacion de texto.
- Generacion de texto de bajo coste en CPU: al ser un modelo pequeno, puede ejecutarse en CPU para pruebas de latencia o integracion basica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB (125M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB, mas overhead.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6GB, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 2 GB de VRAM es suficiente. Para entrenamiento adicional, una RTX 3060 o superior es adecuada.
- Opciones de despliegue: Transformers (`pipeline`), Text Generation Inference (TGI) segun los tags, y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera baja latencia en GPU y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-...-seed455 | ~125M | no disponible | ruso (cirilico) | no disponible | Hugging Face |
| goldfish-models/rus_cyrl_100mb (base) | ~125M | no disponible | ruso (cirilico) | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | ingles | MIT | Hugging Face |
| Otros modelos Goldfish (por idioma) | ~125M | no disponible | varios idiomas/alfabetos | no disponible | Hugging Face |

La comparacion mas directa es con el modelo base `goldfish-models/rus_cyrl_100mb`, del que este es un ajuste fino. Frente a GPT-2 small, comparte arquitectura y tamano, pero se especializa en ruso cirilico en lugar de ingles. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo de investigacion sin descargas ni validacion comunitaria: no hay evidencia de calidad en produccion.
- Sesgos conocidos: no documentados; al entrenarse sobre texto en ruso, puede heredar sesgos del corpus del modelo base.
- Riesgo de alucinacion: alto, dado el reducido tamano (125M) y la falta de evaluacion publicada.
- Limitaciones de contexto e idioma: contexto no confirmado (probablemente 1024 tokens por herencia de GPT-2) y uso restringido al ruso cirilico.
- Licencia no especificada: la model card indica "licence: license" sin detallar terminos, por lo que no se puede confirmar el uso comercial.
- El nombre del modelo sugiere un experimento de tokenizacion; puede no estar optimizado para generacion de texto general.
- No se documentan limitaciones de seguridad, filtros de contenido ni evaluaciones de toxicidad.
- Fecha de creacion futura (2026-12-07) en los metadatos: posible inconsistencia en el registro, a verificar antes de citar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed455
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Run de Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/rp1voyls
- Repositorio TRL: https://github.com/huggingface/trl
