# derebellon/edeus-lulu-onnx

## Resumen

Lulu 0.5B on-device (edeus-lulu-onnx) es un modelo de extraccion de informacion clinica desarrollado por David Esteban Rebellon Sanchez dentro del sistema SmartEpi EDEUS. Parte de `nuriyev/Qwen2.5-0.5B-Instruct-medical-dpo`, un modelo instructivo de aproximadamente 0,5 mil millones de parametros con un ajuste DPO de dominio medico, sobre el que se aplico un fine-tuning LoRA y una exportacion posterior a ONNX para inferencia en CPU. Su proposito es leer texto clinico desidentificado y convertirlo en JSON estructurado conforme a OMOP, FHIR, ICD-10 y CTCAE, ademas de resolver la atribucion del hallazgo (paciente frente a familiar, presente frente a negado).

El modelo es la variante de borde de una familia de dos niveles: esta version de 0,5B se ejecuta en local, sin llamada de red, mientras que la variante de servidor de 0,6B (`edeus-lulu-qwen3`) ofrece mayor precision con el mismo prompt. La relevancia actual reside en el despliegue on-device: el texto del paciente no abandona la maquina, lo que simplifica el cumplimiento normativo en entornos sanitarios.

La arquitectura subyacente es un transformer decoder-only de Qwen2.5, con contexto de entrenamiento de 1024 tokens y licencia propietaria. El repositorio ocupa 2,4 GB e incluye los pesos en formato ONNX, pensados para ONNX Runtime en CPU y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), fine-tuning LoRA y exportacion ONNX |
| Parametros totales | Aproximadamente 0,5 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_seq_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Espanol e ingles (segun etiquetas de la model card) |
| Licencia | Propietaria, todos los derechos reservados (no open source) |
| Formato de pesos | ONNX |
| Modelo base | nuriyev/Qwen2.5-0.5B-Instruct-medical-dpo |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0.05) |
| Dataset de entrenamiento | derebellon/clinical-extraction-sft (100.956 filas de entrenamiento) |
| Tamano del repositorio | 2,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se construye sobre un transformer decoder-only de la familia Qwen2.5, en su variante instructiva de 0,5B con un calentamiento DPO de dominio medico. Sobre esa base se aplico un ajuste LoRA con r=16, alpha=32 y dropout de 0,05, dirigido a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento uso tasa de aprendizaje 2e-4, batch efectivo de 16 (4 por dispositivo con acumulacion de gradiente de 4), dos epocas, scheduler coseno con warmup de 0,03, precision bf16 y gradient checkpointing activado. El adaptador resultante se fusiono y se exporto a ONNX para inferencia en CPU. La receta es identica a la de la variante de servidor de 0,6B, de modo que la unica variable entre ambos niveles es el modelo base.

Los datos de entrenamiento provienen de `derebellon/clinical-extraction-sft` e incluyen 100.956 filas unicas repartidas en tres familias de tareas: extraccion completa a OMOP/FHIR/ICD-10/CTCAE, reconocimiento de entidades con assertion y correccion, y razonamiento sobre valores seriados. La validacion consta de 600 filas reservadas con un solapamiento residual del 0,5 por ciento verificado, y existe un conjunto adversarial de 499 filas completamente reservado con errores tipograficos, terminos raros y negaciones entrelazadas con historia familiar. El script de entrenamiento es `extraction/train_extraction.py` del repositorio SmartEpi HMS, con cada ejecucion en un subproceso aislado para liberar memoria de GPU entre corridas.

## Capacidades

- Extraccion de informacion clinica a JSON estructurado en los estandares OMOP, FHIR, ICD-10 y CTCAE.
- Clasificacion y atribucion de hallazgos: determina si un diagnostico corresponde al paciente o a un familiar, y si esta presente o negado.
- Reconocimiento de entidades nombradas con assertion y correccion.
- Razonamiento sobre valores seriados de laboratorio o constantes vitales.
- Generacion de texto conversacional e instructiva heredada del modelo base.
- Inferencia on-device en CPU y en navegador mediante ONNX Runtime, sin llamada de red.
- Soporte bilingue en espanol e ingles segun las etiquetas de la model card.
- No dispone de soporte documentado de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Estructuracion de notas clinicas en el punto de atencion: el modelo convierte texto desidentificado en JSON valido (tasa de validez entre 0,97 y 1,00 en la evaluacion) que alimenta un mapeador determinista a OMOP, sin que el texto salga del dispositivo.
- Atribucion de diagnosticos en historia clinica electronica: distingue entre patologia del paciente y antecedentes familiares, lo que evita que la enfermedad de un progenitor acabe registrada en el expediente del paciente.
- Deteccion de negaciones en informes: identifica hallazgos negados frente a confirmados, adecuado para pipelines de codificacion que no deben facturar diagnosticos descartados.
- Triaje de valores analiticos: procesa series de resultados de laboratorio y razona sobre su evolucion para generar estructuras CTCAE de eventos adversos.
- Preprocesamiento en entornos con restricciones de privacidad: al ejecutarse en CPU con ONNX Runtime, encaja en portatiles y equipos de consulta donde no se permite enviar datos a la nube.
- Etiquetado asistido para investigacion clinica: genera estructuras FHIR preliminares sobre cohortes que un revisor humano valida despues, aprovechando la sensibilidad de 1,00 del modelo para no perder hallazgos reales.
- Escalado por niveles en produccion: el mismo prompt se usa en esta variante de borde y en la de servidor de 0,6B, de modo que se puede enrutar segun la precision requerida y la sensibilidad del dato.

## Benchmarks y rendimiento

Resultados en datos reservados, comparados con la variante de servidor de 0,6B usando el mismo prompt (n=200):

| Modelo | Exactitud | Balanceada | Sensibilidad | Especificidad | Subject-grounding |
|---|---|---|---|---|---|
| 0.5B on-device (este modelo) | 0,805 | 0,867 | 1,00 | 0,735 | 0,678 |
| 0.6B server (edeus-lulu-qwen3) | 0,895 | 0,929 | 1,00 | 0,857 | 0,978 |

En estructuracion texto a JSON sobre `sft_eval` (n=60): tasa de JSON valido entre 0,97 y 1,00, con F1 de ICD-10 de 0,688.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un modelo de 0,5B exportado a ONNX, el peso de los pesos ronda 1 GB en precision de 16 bits y aproximadamente 2,4 GB de repositorio total.
- GPU recomendadas: no requiere GPU; esta disenado para CPU mediante ONNX Runtime. Puede ejecutarse en cualquier GPU consumer si se dispone de ella.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime en CPU, navegador o dispositivo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|
| Lulu 0.5B on-device | ~0,5B | 1024 | Propietaria | ONNX, CPU/on-device | Exactitud 0,805; subject-grounding 0,678 |
| edeus-lulu-qwen3 (0.6B server) | ~0,6B | No disponible | Propietaria | Servidor | Exactitud 0,895; subject-grounding 0,978 |
| Qwen2.5-0.5B-Instruct | ~0,5B | No disponible en esta ficha | No disponible | Multiples | No disponible |

La comparativa con modelos generalistas de proposito similar en extraccion clinica estructurada no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La especificidad es de 0,735, inferior a la de la variante de servidor (0,857), lo que implica mas falsos positivos en la atribucion de hallazgos.
- El subject-grounding de 0,678 es notablemente inferior al 0,978 de la variante de 0,6B: la atribucion de a quien pertenece un hallazgo es el punto debil de este nivel.
- No es adecuado para reescritura o resumen de notas clinicas; el autor lo declara explicitamente fuera de tarea para este tamano.
- Contexto limitado a 1024 tokens, insuficiente para documentos clinicos largos sin troceado previo.
- Licencia propietaria con todos los derechos reservados: no es open source y el uso comercial requiere atencion a los terminos del archivo LICENSE.
- La orquestacion completa de Athenea y el postprocesado de produccion son propietarios y no se documentan, por lo que el comportamiento descrito corresponde al modelo aislado.
- Riesgo de alucinacion inherente a un modelo de 0,5B; la validacion del JSON y la revision humana siguen siendo necesarias en produccion.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de los conjuntos de validacion y adversarial descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/derebellon/edeus-lulu-onnx
- Dataset de entrenamiento: https://huggingface.co/datasets/derebellon/clinical-extraction-sft
- Modelo base: https://huggingface.co/nuriyev/Qwen2.5-0.5B-Instruct-medical-dpo
- Variante de servidor: https://huggingface.co/derebellon/edeus-lulu-qwen3
