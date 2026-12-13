# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3

## Resumen

Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3 es un adaptador PEFT de tipo QLoRA desarrollado por el usuario ahmedelgebaly sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptadores de bajo rango (LoRA) que se cargan junto al modelo base para especializarlo en tareas de respuesta a preguntas (question answering) sobre contenido cientifico y de comprension lectora. El adaptador forma parte del denominado "AAST Scenario 4.2" y se entrena de forma secuencial: primero sobre SciQ y despues sobre SQuAD v1, partiendo de un adaptador padre ya entrenado en SciQ.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens en el modelo base. El adaptador en si anade un conjunto reducido de parametros entrenables mediante LoRA con rango 32 y alpha 64. La relevancia de esta ficha es acotada: se trata de un experimento academico con 19 descargas y 0 likes, cuyo interes principal radica en documentar el flujo de entrenamiento secuencial con QLoRA y el uso de Axolotl, mas que en ofrecer un modelo listo para produccion.

La model card advierte explicitamente de que la perdida de validacion mas baja se alcanzo en el paso 500 y que el checkpoint final no es el de menor perdida, por lo que el autor recomienda la variante e1 (epoch 1) como opcion preferente dentro de la familia de adaptadores. Esta advertencia es clave para cualquier evaluacion del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre modelo base |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; entrenamiento con secuencias de 512) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (la model card no especifica; el modelo base soporta 8 idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con cuantizacion de 4 bits en formato NF4, utilizando la libreria Axolotl 0.17.0.dev0 junto con PEFT 0.19.1. La configuracion LoRA emplea rango 32, alpha 64 y dropout 0.05. El entrenamiento parte del adaptador padre ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e3 mediante el parametro lora_model_dir, lo que constituye un entrenamiento secuencial en dos etapas: primero SciQ y despues SQuAD v1. La segunda etapa consta de 3 epocas, 8.370 pasos, longitud de secuencia 512, tasa de aprendizaje 2e-4 con scheduler coseno y tamano de lote efectivo 16.

El dataset de entrenamiento es un fichero local en formato Alpaca denominado seq_sciq_then_squad.jsonl, y la validacion se realiza sobre SQuAD v1 (squad_val.jsonl). La perdida de validacion final es 1,2528 con una perplejidad de 3,5002, aunque la perdida mas baja registrada durante el entrenamiento fue 0,9715 en el paso 500, lo que indica sobreajuste a partir de ese punto. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa ni atencion lineal; el interes tecnico reside en la estrategia de entrenamiento secuencial con replay del 10 por ciento (segun el nombre de la coleccion).

## Capacidades

- Generacion de texto y respuesta a preguntas extractivas y generativas, especialmente sobre dominios cientificos (SciQ) y comprension lectora (SQuAD).
- Razonamiento basico y respuesta conversacional heredados del modelo base Llama 3.1 8B Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado especificamente en el adaptador).
- Capacidades multilingues heredadas del modelo base (ocho idiomas oficiales de Llama 3.1), aunque el adaptador se entrena unicamente con datos en ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Respuesta a preguntas cientificas en entornos educativos: el adaptador se entrena sobre SciQ, por lo que puede responder preguntas de ciencia a nivel escolar y universitario basico, aprovechando el contexto de 128.000 tokens del modelo base para incluir material de referencia extenso.
- Comprension lectora automatizada: entrenado sobre SQuAD v1, es adecuado para tareas de extraccion de respuestas a partir de un parrafo de contexto, util en sistemas de evaluacion automatica de examenes.
- Prototipado de asistentes de documentacion tecnica: puede integrarse en pipelines de respuesta sobre manuales y articulos cientificos, con la salvedad de que su rendimiento no esta validado mas alla de los conjuntos de entrenamiento.
- Investigacion academica sobre QLoRA y entrenamiento secuencial: sirve como referencia reproducible del flujo Axolotl + PEFT para estudiar olvido catastrofico y replay de datos.
- Generacion de preguntas y respuestas para aumento de datos: puede utilizarse para sintetizar pares pregunta-respuesta a partir de corpus cientificos, alimentando otros pipelines de entrenamiento.
- Base para fine-tuning adicional: al ser un adaptador PEFT ligero (0,4 GB), es facil de combinar o continuar entrenando en escenarios de investigacion con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de validacion interna:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 1,2528 |
| Perplejidad de validacion final | 3,5002 |
| Perdida de validacion minima durante entrenamiento | 0,9715 (paso 500) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,4 GB, pero requiere cargar el modelo base Llama 3.1 8B. En precision fp16 se necesitan aproximadamente 16 GB de VRAM; en cuantizacion 4-bit, alrededor de 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para inferencia en fp16; RTX 3090 o RTX 4060 Ti 16 GB para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM usando cuantizacion, o en 24 GB en fp16.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, llama.cpp tras fusionar el adaptador, Ollama y TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2 e3) | 8B base + LoRA r32 | 128.000 | llama3.1 | Hugging Face, 19 descargas |
| Llama-3.1-8B-Instruct (base) | 8B | 128.000 | llama3.1 | Hugging Face, ampliamente usado |
| Adaptador hermano e1 (recomendado por el autor) | 8B base + LoRA r32 | 128.000 | llama3.1 | Hugging Face |
| Adaptador padre SciQ-QLoRA-v2-e3 | 8B base + LoRA r32 | 128.000 | llama3.1 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion; el autor advierte de sobreajuste a partir del paso 500 y recomienda la variante e1.
- El adaptador se entrena exclusivamente con datos en ingles (SciQ y SQuAD v1), por lo que su rendimiento en castellano no esta validado.
- Riesgo de alucinacion inherente al modelo base, agravado por el sobreajuste a los conjuntos de entrenamiento.
- Sesgos conocidos del modelo base Llama 3.1, no mitigados especificamente en el adaptador.
- Uso comercial restringido por la Llama 3.1 Community License; es necesario aceptar la licencia de Meta en el modelo base antes de descargar los pesos con acceso restringido.
- El repositorio tiene un tamano de 0,4 GB y solo 19 descargas, lo que indica escasa validacion por parte de la comunidad.
- La model card no documenta evaluacion en tareas fuera de SQuAD v1, por lo que no hay garantias de generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e3
- Variante e1 (recomendada): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Variante e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Variante e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Paper SciQ: no disponible en la informacion proporcionada
- Paper SQuAD: no disponible en la informacion proporcionada
