# manishmh1262/adaption_contract_liability_cap_analy

## Resumen

`adaption_contract_liability_cap_analy` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`, un modelo de razonamiento de 30B de parametros totales con arquitectura MoE (3B activos, segun la nomenclatura A3B del identificador). Lo publica el usuario `manishmh1262` y ha sido generado con AutoScientist, la plataforma de Adaption Labs, mediante ajuste supervisado (SFT) sobre un conjunto de datos especializado en analisis de limites de responsabilidad contractual.

El adaptador esta orientado a un dominio muy concreto: analisis legal de clausulas de limitacion de responsabilidad (liability caps) en contratos. El conjunto de entrenamiento tiene 29.759 filas con un 67% de contenido legal, complementado con datos de negocio corporativo, codigo, gobernanza y otras materias. El adaptador se distribuye en precision completa FP32 (los pesos LoRA entrenados en BF16 se guardan desde los master weights FP32), sin cuantizacion, y ocupa 0,7 GB en el repositorio.

Es relevante porque ilustra el patron actual de especializacion de modelos grandes mediante adaptadores ligeros: en lugar de reentrenar un modelo de 30B, se publica un LoRA de rango 16 que mejora el rendimiento en una tarea vertical concreta (un 63% de win rate frente al modelo base en el dominio legal) y se puede fusionar con el modelo base para inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE transformer; modulos entrenables `w_up, w_down` |
| Parametros totales | 30B (modelo base); adaptador LoRA de rango 16 (tamano de repo 0,7 GB) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizacion; el modelo base admite cuantizacion (no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (licencia del modelo base NVIDIA; consultar terminos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16`, un modelo de la familia Nemotron de NVIDIA con arquitectura MoE (Mixture of Experts) de 30B parametros totales y 3B activos, orientado a razonamiento y con capacidad "Omni" (multimodal, segun la denominacion del modelo base). El adaptador LoRA tiene rango 16, alpha 32 y dropout 0,05, y entrena unicamente los modulos `w_up` y `w_down`.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) en precision mixta BF16, con los pesos entrenables en FP32 como master weights. Los hiperparametros incluyen 1 epoca, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y batch size maximo. `train_on_inputs` esta desactivado. Los datos de entrenamiento son 29.759 filas en formato chat con la siguiente distribucion: legal 67%, corporate-business 10%, code 5%, governance 5%, writing-editing-communication 3%, science 3%, math 2%, how-to 2%, technology 2%, academic-education 2%, language 1%.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Nemotron (MoE de 30B, 3B activos).
- Analisis especializado de contratos y clausulas de limitacion de responsabilidad (liability caps), dominio principal del adaptador.
- Razonamiento multi-paso y modo de razonamiento (heredado del modelo base "Reasoning").
- Capacidades multimodales heredadas del modelo base "Omni" (vision, segun la denominacion; no detalladas en la model card).
- Soporte de tool calling / function calling: no documentado en la informacion disponible del adaptador.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma; el modelo base puede tener otras, no documentadas aqui.
- Integracion con el ecosistema PEFT: se puede fusionar con el modelo base (`merge_and_unload`) para inferencia sin sobrecarga del adaptador.

## Casos de uso

- Revision automatizada de clausulas de limitacion de responsabilidad: el adaptador esta entrenado especificamente sobre 29.759 filas con 67% de contenido legal, por lo que puede identificar y analizar liability caps en contratos, senalando riesgos y comparando con el modelo base (63% win rate en el dominio legal).
- Asistencia a equipos legales internos: analisis preliminar de contratos de proveedores o clientes para extraer limites de responsabilidad, excluir clausulas y cuantificar exposicion, reduciendo el tiempo de revision manual.
- Generacion de resumenes ejecutivos de riesgos contractuales: el modelo puede producir resumenes en ingles de los puntos criticos de un contrato para escalar a responsables de negocio.
- Clasificacion y extraccion de datos estructurados de contratos: integrado en pipelines de procesamiento documental para extraer campos como tope de responsabilidad, excepciones y plazos.
- Soporte a la negociacion contractual: generar propuestas de redaccion alternativa de clausulas de limitacion de responsabilidad y explicar el impacto de cada cambio.
- Evaluacion comparativa de contratos (benchmarking): analizar multiples contratos frente a una politica interna de responsabilidad y detectar desviaciones.
- Prototipado de asistentes legales especializados: servir de base para sistemas RAG sobre corpus contractuales, fusionando el adaptador con el modelo base para inferencia en produccion.

## Benchmarks y rendimiento

Unica metrica disponible en la model card: win rate frente al modelo base en el dominio legal.

| Dominio | Win rate vs. modelo base |
|---|---|
| legal | 63% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 30B parametros totales (3B activos). En BF16 requiere aproximadamente 60 GB de VRAM; en cuantizacion de 8 bits, unos 30 GB; en 4 bits, unos 15-18 GB. El adaptador LoRA anade 0,7 GB en FP32 (o puede fusionarse y no anadir sobrecarga).
- GPU recomendadas: A100 80GB o H100 para BF16 sin cuantizar; A100 40GB o L40S con cuantizacion 8 bits; RTX 4090 (24 GB) solo con cuantizacion 4 bits.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion de 4 bits; en GPUs de 16 GB es ajustado.
- Opciones de despliegue: transformers + PEFT (fusionando el adaptador con `merge_and_unload`), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF. La model card muestra el uso con `transformers` y `peft`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el adaptador comparte categoria con otros LoRA PEFT especializados en dominios verticales sobre modelos grandes, pero no hay metricas comparativas publicadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_contract_liability_cap_analy | 30B base (3B activos) + LoRA r16 | no disponible | 63% win rate vs. base en legal | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta especializado en analisis legal de liability caps; su rendimiento fuera del dominio legal puede degradarse respecto al modelo base.
- Idioma: solo ingles segun la etiqueta de idioma; no se garantiza calidad en castellano ni otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo aplicado a derecho, puede inventar clausulas o interpretaciones; requiere revision humana en contextos legales reales.
- Licencia "other": es necesario revisar los terminos del modelo base NVIDIA y del adaptador antes de uso comercial; no se especifican restricciones concretas en la model card.
- Entrenado con 1 sola epoca y un dataset de 29.759 filas: el ajuste es ligero y puede no cubrir variaciones amplias de contratos o jurisdicciones.
- Sin datos de contexto maximo, cuantizacion validada ni benchmarks estandar: la evaluacion se limita a un win rate del 63% en el dominio legal.
- El adaptador se guarda en FP32 sin cuantizar (0,7 GB); fusionarlo con el modelo base requiere memoria suficiente para cargar ambos.
- No hay documentacion sobre soporte de tool calling, agentes o multimodalidad especifica del adaptador (solo heredada del base).

## Enlaces

- Hugging Face: https://huggingface.co/manishmh1262/adaption_contract_liability_cap_analy
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Adaption Labs: https://adaptionlabs.ai
