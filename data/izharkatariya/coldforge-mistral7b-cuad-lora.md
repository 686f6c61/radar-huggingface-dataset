# Izharkatariya/coldforge-mistral7b-cuad-lora

## Resumen

COLDFORGE Mistral-7B-v0.1 QLoRA Adapter (CUAD Legal Contracts) es un adaptador LoRA de efectos reducidos y entrenado con QLoRA sobre el modelo base `mistralai/Mistral-7B-v0.1`, orientado especificamente a la extraccion de clausulas contractuales legales a partir de texto de contratos comerciales en ingles. Lo desarrolla Izhar Katariya como parte del proyecto COLDFORGE, un pipeline de fine-tuning, cuantizacion y despliegue con vLLM.

El adaptador actualiza unicamente 0,63 % de los parametros del modelo base (46,1 millones entrenables) y ocupa 185 MB frente a los 13,49 GB del modelo completo en FP16. Segun la model card, consigue un aumento de 3,37x en ROUGE-L respecto al modelo base (de 0,1746 a 0,5879) sobre 50 clausulas de test reservadas del Contract Understanding Atticus Dataset (CUAD).

Es relevante porque demuestra que un adaptador ligero entrenado en hardware modesto (una NVIDIA Tesla T4 de 16 GB) puede especializar un modelo de 7B en una tarea legal concreta sin necesidad de reentrenar el modelo completo, y porque incluye una version cuantizada W4A16 GPTQ de 3,84 GB destinada a servir en GPUs consumer de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT/LoRA sobre transformer causal decoder-only Mistral-7B-v0.1 |
| Parametros totales | 46,1 M entrenables en el adaptador (0,63 % del modelo base); modelo base de 7 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Mistral-7B-v0.1, no especificada en la card) |
| Tipos de cuantizacion | Base entrenado con 4-bit NF4 (QLoRA) con computo fp16; variante W4A16 GPTQ publicada aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA de 185 MB) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `mistralai/Mistral-7B-v0.1`, un transformer causal decoder-only de 7 mil millones de parametros. El ajuste se realiza con QLoRA, es decir, los pesos base se cuantizan a 4 bits en formato NF4 y se entrenan los adaptadores LoRA en precision fp16. Los parametros entrenables ascienden a 46,1 millones (0,63 % del total), y el checkpoint resultante del adaptador ocupa 185 MB.

Los datos provienen del Contract Understanding Atticus Dataset (CUAD), corpus de contratos comerciales en ingles, tras un preprocesado validado contra esquema (`data/prepare_dataset.py` y `scripts/prepare_cuad.py`). La particion empleada es de 1.080 ejemplos de entrenamiento, 120 de validacion y 50 de test reservado. El entrenamiento se completo en 78,6 minutos sobre una NVIDIA Tesla T4 de 16 GB (sm_75), con una evolucion de perdida de `train_loss` 0,2085 a 0,0078 y mejor `eval_loss` de 0,01826 en el paso 80. No se informa de tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Extraccion e identificacion de clausulas legales especificas en textos de contratos comerciales en ingles: aviso de terminacion, ley aplicable, terminos de renovacion, indemnizacion, criterios de aceptacion, entre otras.
- Generacion de texto condicionada a una instruccion en un formato concreto (etiquetas `Instruction`, `Input` y `Response`).
- Ajuste ligero mediante LoRA/QLoRA, con pesos base intactos y adaptador de pequeno tamano.
- Capacidad multilingue: limitada al ingles.
- No incluye, segun la informacion disponible, tool calling, soporte de agentes, vision, audio ni modo de razonamiento especial.

## Casos de uso

- Revision de contratos en procesos de due diligence legal: el modelo recibe el texto de un contrato y extrae clausulas clave, reduciendo el tiempo de revision manual y sirviendo como primera pasada antes de la validacion de un abogado.
- Extraccion de clausulas en pipelines de RAG: el adaptador puede integrarse como modulo de extraccion estructurada dentro de un flujo que recupera fragmentos contractuales y devuelve las clausulas relevantes.
- Automatizacion de analisis de carteras de contratos: con un formato de instruccion repetible, se puede procesar lotes de contratos para localizar avisos de terminacion, renovacion o ley aplicable de forma consistente.
- Generacion de resumentes de clausulas para herramientas legales internas: el modelo devuelve el texto de la clausula bajo etiqueta `Response`, integrable en interfaces de revisión.
- Servicio de inferencia de baja latencia en produccion: combinado con la version cuantizada W4A16 GPTQ publicada aparte (3,84 GB) y vLLM, permite desplegar en una única GPU de 16 GB.
- Prototipado academico y de investigacion: un investigador puede reproducir el pipeline de QLoRA descrito en el repositorio COLDFORGE y adaptarlo a otros dominios legales con hardware modesto, dado el bajo coste computacional reportado.
- Comprobacion de calidad en pipelines de generacion aumentada: usar el adaptador para tareas de grounding o verificacion de clausulas con herramientas como RAGAS, tal y como sugiere la propia model card.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 50 clausulas legales reservadas de CUAD:

| Variante del modelo | Tamano de pesos | ROUGE-1 | ROUGE-2 | ROUGE-L | Domain F1 | Perplejidad | Latencia media |
|---|---|---|---|---|---|---|---|
| Base (Mistral-7B-v0.1) | 13,49 GB | 0,2046 | 0,1254 | 0,1746 | 0,9100 | 19,13 | 15.374,5 ms |
| Fine-Tuned (QLoRA FP16, adaptador fusionado) | 13,49 GB | 0 | | | | | |

Nota: la model card en la informacion proporcionada aparece truncada en la fila de la variante Fine-Tuned, por lo que solo se dispone del valor de ROUGE-1 parcial y de la referencia textual a una mejora de ROUGE-L de 0,1746 a 0,5879. El resto de metricas de la variante afinada, asi como la variante W4A16 GPTQ (3,84 GB, descrita como 5,55x mas rapida), no figuran completos en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision base (adaptador sobre Mistral-7B-v0.1 en FP16): aproximadamente 13,49 GB de pesos segun la card, mas memoria operativa para el adaptador y el contexto; se recomienda GPU de al menos 16 GB.
- Variante cuantizada W4A16 GPTQ publicada aparte: 3,84 GB de pesos, apta para GPU consumer de 16 GB.
- GPU recomendadas: NVIDIA Tesla T4 (usada en entrenamiento, 16 GB), A100, H100 para mayor throughput; RTX 4090 o similar de 24 GB para despliegues de investigacion.
- Cabe en GPU consumer de 16 GB (por ejemplo, RTX 4080, RTX 4060 Ti 16GB, Tesla T4) si se usa la version cuantizada W4A16 o una cuantizacion equivalente.
- Opciones de despliegue: vLLM (mencionado en la card para la version W4A16), Transformers con PEFT, y cualquier runtime compatible con LoRA/safetensors.
- Entrenamiento: 78,6 minutos en una NVIDIA Tesla T4 de 16 GB con QLoRA 4-bit NF4.
- Latencia y throughput: la card reporta una latencia media de 15.374,5 ms para el modelo base en la comparativa frente a una version afinada no completada en la informacion; para la variante W4A16 se indica una mejora de 5,55x en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COLDFORGE Mistral-7B-CUAD LoRA (este) | 46,1 M adaptador sobre 7 B | No disponible | ROUGE-L 0,5879 en CUAD (50 ejemplos) | Apache 2.0 | Hugging Face |
| Base `mistralai/Mistral-7B-v0.1` | 7 B | No especificado en la informacion | ROUGE-L 0,1746 en CUAD | Apache 2.0 | Hugging Face |
| `Izharkatariya/coldforge-mistral7b-cuad-w4a16` | 7 B cuantizado W4A16 | No disponible | Descripcion de 5,55x mas rapido; metricas no completas | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos genericos de extraccion de clausulas de otros desarrolladores, por lo que dicha comparacion se considera no disponible.

## Limitaciones y advertencias

- El autor indica explicitamente que las salidas no constituyen asesoramiento legal y deben ser verificadas por un abogado cualificado antes de usarse en transacciones vinculantes o decisiones de cumplimiento.
- Entrenado con contratos comerciales en ingles de CUAD; el rendimiento puede degradarse en jurisdicciones no estandar, textos OCR de baja calidad o contratos en otros idiomas.
- Al estar construido sobre Mistral-7B-v0.1, un modelo causal base, la generacion puede continuar mas alla de la clausula extraida si no se aplican secuencias de parada (por ejemplo `"\n\n"`) o `eos_token_id` en inferencia.
- El adaptador solo esta especializado en una tarea concreta; no es adecuado para chat generico, generacion creativa no legal ni contratos en otros idiomas.
- La model card recomienda emparejar la extraccion con revision humana o comprobaciones automaticas de fidelidad (por ejemplo RAGAS) en produccion.
- Riesgo de alucinacion inherente a todo modelo de lenguaje; la evaluacion se limita a 50 ejemplos reservados, lo que da poca potencia estadistica.
- Licencia Apache 2.0, compatible con uso comercial, siempre que se respeten las condiciones heredadas del modelo base.
- No se detalla el numero de tokens de contexto efectivo ni la composicion completa del dataset de entrenamiento (solo el numero de ejemplos).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Izharkatariya/coldforge-mistral7b-cuad-lora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Version cuantizada W4A16: https://huggingface.co/Izharkatariya/coldforge-mistral7b-cuad-w4a16
- Repositorio COLDFORGE: https://github.com/IzharKatariya/coldforge
- Registros de entrenamiento en Weights & Biases: https://wandb.ai/agentrev47-personal/coldforge/runs/6kahuats
- Perfil del autor: https://github.com/IzharKatariya
