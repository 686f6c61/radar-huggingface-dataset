# bheruu/adaption_india_derm_triage_prompts

## Resumen

`bheruu/adaption_india_derm_triage_prompts` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-31B-it`. Lo publica el usuario `bheruu` y se ha generado con la plataforma AutoScientist de Adaption Labs mediante ajuste supervisado (SFT) sobre un conjunto de datos denominado `india_derm_triage_prompts`, orientado al triaje dermatologico en el contexto de India.

El adaptador no es un modelo autonomo: requiere cargar el modelo base Gemma 4 de 31.000 millones de parametros y aplicar los pesos LoRA encima. Su relevancia es acotada y experimental: el repositorio tiene 0 descargas y 0 likes, ocupa 0,1 GB y fue creado en diciembre de 2026. Resulta util como ejemplo de adaptacion de bajo rango (r=8, alpha=16) sobre un modelo grande para una tarea medica muy especifica, pero no cuenta con benchmarks publicados ni con validacion clinica documentada.

La ficha se limita a los datos disponibles en la informacion proporcionada; muchos campos tecnicos del modelo base no estan detallados y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso `google/gemma-4-31B-it` |
| Parametros totales | 31B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; cuantizacion del base no disponible |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT sobre el modelo base `google/gemma-4-31B-it`, que es un transformer denso de 31.000 millones de parametros. El ajuste se realiza con LoRA de rango 8 y alpha 16, dropout 0,05, aplicado unicamente a los modulos `q_proj` y `v_proj` de la atencion. Se usa BF16 en precision mixta con pesos maestros FP32, y el adaptador se guarda desde esos pesos maestros en FP32 sin cuantizacion.

Los hiperparametros registrados en la configuracion de AutoScientist incluyen: 1 epoca, batch size "max", learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max grad norm 1, `train_on_inputs=false` y 5 evaluaciones. El conjunto de entrenamiento tiene 1.205 filas de datos adaptados, con distribucion de dominio 100 % medical. No se detallan la composicion del dataset, el numero de tokens ni si hubo tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas del modelo base Gemma 4 31B.
- Ajuste especifico para triaje dermatologico en el contexto de India (prompts de triaje dermatologico).
- Capacidad multilingue limitada al ingles segun los metadatos del repositorio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base).
- Modo de razonamiento extendido (thinking) o vision: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje dermatologico asistido: el adaptador puede clasificar y priorizar consultas dermatologicas en ingles siguiendo el esquema de prompts del dataset de entrenamiento, util como capa de preevaluacion en entornos clinicos con supervision humana.
- Formacion de personal sanitario: generar respuestas estructuradas sobre casos dermatologicos para simulaciones o material docente, aprovechando el ajuste sobre 1.205 ejemplos medicos.
- Investigacion en adaptacion de bajo rango: sirve como referencia reproducible de un entrenamiento LoRA (r=8, q_proj/v_proj) con AutoScientist sobre un modelo de 31B para una tarea vertical.
- Prototipado de asistentes medicos en India: base para experimentar con pipelines de triaje en ingles antes de invertir en datos y evaluacion clinica.
- Evaluacion de generalizacion de adaptadores: el autor reporta evaluacion en un conjunto held-out in-distribution y en un conjunto de dominio mas amplio; util para estudiar el sobreajuste en tareas medicas.
- Integracion en pipelines de inferencia con PEFT: el adaptador se puede fusionar con `merge_and_unload()` para reducir latencia y desplegar el modelo fusionado en servidores con GPU.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona evaluacion en un conjunto held-out in-distribution y en un conjunto de dominio mas amplio, con graficas de metricas de entrenamiento y win rates, pero no se proporcionan valores concretos.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base de 31B en BF16: aproximadamente 62 GB solo para pesos, mas overhead de activaciones y KV cache; el adaptador anade una cantidad despreciable.
- En cuantizacion de 8 bits: aproximadamente 31-35 GB de VRAM; en 4 bits: aproximadamente 16-20 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para BF16; una RTX 4090 de 24 GB solo es viable con cuantizacion agresiva a 4 bits.
- No cabe en GPUs consumer de gama media sin cuantizacion.
- Opciones de despliegue: transformers + peft (como muestra la model card), con posibilidad de fusionar el adaptador; vLLM, llama.cpp u Ollama no estan confirmados para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_india_derm_triage_prompts (este) | 31B base + LoRA r=8 | No disponible | Sin benchmarks publicados | other | Hugging Face, 0 descargas |
| google/gemma-4-31B-it (base) | 31B | No disponible | No disponible en esta ficha | Gemma (no confirmada aqui) | Hugging Face |
| Adaptadores LoRA medicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada no incluye benchmarks ni modelos comparables concretos.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base `google/gemma-4-31B-it` y la libreria PEFT para funcionar.
- Entrenado con solo 1.205 filas y 1 epoca, lo que limita la cobertura y la robustez frente a casos fuera de distribucion.
- Sesgos conocidos: no documentados; al estar orientado a India y en ingles, puede no generalizar a otras poblaciones o idiomas.
- Riesgo de alucinacion relevante en un dominio medico: no hay validacion clinica ni advertencias de uso profesional en la model card.
- Licencia "other": las condiciones de uso comercial no estan detalladas y deben consultarse antes de cualquier despliegue productivo.
- Idioma limitado al ingles segun los metadatos; no se garantiza soporte de castellano.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o mantenimiento por parte de la comunidad.
- No se especifican requisitos de contexto, tool calling ni capacidades de vision; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/bheruu/adaption_india_derm_triage_prompts
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaption Labs: https://adaptionlabs.ai
