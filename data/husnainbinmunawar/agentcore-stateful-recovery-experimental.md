# husnainbinmunawar/agentcore-stateful-recovery-experimental

## Resumen

AgentCore Stateful Recovery Policy es un modelo experimental de tipo policy (politica de decision) desarrollado por el usuario husnainbinmunawar. No es un modelo de lenguaje generativo, sino una red neuronal recurrente basada en celdas GRU que opera sobre caracteristicas numericas derivadas de trayectorias de agentes de codigo anotadas en el benchmark AgentLens-Bench (licencia CC-BY-4.0). Su proposito es aprender a decidir acciones, activar rutas de recuperacion y verificacion, y aplicar control de costes dentro de un bucle de agente.

El modelo se presenta como una "flagship safety-calibrated": incorpora una cabeza especifica de respuesta de seguridad que alcanza un valor de 0.9949, frente a 0.9130 del checkpoint anterior, a costa de reducir la precision de accion en trayectorias limpias de 0.9693 a 0.9533. Este compromiso entre seguridad y rendimiento se declara de forma explicita en la model card.

Con solo 10.936 parametros totales en formato safetensors, se trata de un artefacto de investigacion de muy bajo coste computacional, orientado a experimentacion reproducible y evaluacion de politicas de agente, no a despliegue como modelo de lenguaje. La evaluacion se realiza sobre trayectorias held-out disjuntas por tarea con un protocolo de inyeccion de fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente GRU con multiples cabezas (accion, recuperacion/verificacion, control de costes, seguridad) |
| Parametros totales | 10.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (opera sobre caracteristicas numericas, no texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente basada en celdas GRU que procesa caracteristicas numericas extraidas de trayectorias de agentes de codigo. Dispone de varias cabezas de salida: una cabeza de accion (que decide la siguiente accion del agente), una cabeza de recuperacion y verificacion (que detecta y corrige fallos) y una cabeza de control de costes. La model card menciona ademas una respuesta de seguridad calibrada que se evalua de forma separada.

El entrenamiento se realiza sobre caracteristicas numericas derivadas de las anotaciones del benchmark AgentLens-Bench, que contiene trayectorias de agentes de codigo bajo licencia CC-BY-4.0. El autor advierte explicitamente que las etiquetas son supervision derivada del benchmark y no telemetria de acciones humanas. La evaluacion emplea un protocolo de inyeccion de fallos sobre trayectorias held-out disjuntas por tarea, lo que permite medir la capacidad de recuperacion ante errores inducidos. No se detalla el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de policy). El estado de la matriz cientifica del proyecto figura como NEEDS_IMPROVEMENT.

## Capacidades

- Prediccion de acciones dentro de un bucle de agente de codigo a partir de caracteristicas numericas del estado.
- Deteccion y recuperacion ante fallos inyectados mediante la cabeza de recuperacion y verificacion.
- Control de costes computacionales o de pasos mediante una cabeza dedicada.
- Respuesta de seguridad calibrada con un valor de 0.9949 en el checkpoint actual.
- Evaluacion reproducible sobre trayectorias held-out disjuntas por tarea.
- No soporta generacion de texto, tool calling en sentido estricto, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion sobre politicas de recuperacion en agentes: el modelo sirve como banco de pruebas para estudiar como una policy aprende a detectar y corregir fallos en trayectorias de agente, gracias a su cabeza de recuperacion y al protocolo de inyeccion de fallos.
- Evaluacion comparativa de checkpoints: al ser un artefacto de 10.936 parametros, permite iterar rapidamente y comparar variantes de calibracion de seguridad frente a precision de accion.
- Estudio del compromiso seguridad-rendimiento: util para analizar el coste en precision (0.9533 frente a 0.9693) que supone elevar la respuesta de seguridad a 0.9949.
- Reproduccion de experimentos: el ledger de experimentos y el artefacto de evaluacion V3 permiten replicar el harness de evaluacion en procesos limpios.
- Docencia y formacion en evaluacion de agentes: como ejemplo minimalista de policy con multiples cabezas y protocolo de fallos para cursos de investigacion en IA.
- Control de costes en simulaciones de agentes: la cabeza de costes puede estudiarse como mecanismo para limitar pasos o recursos en entornos simulados.
- Validacion de metodologia de benchmarks: sirve para probar harness de evaluacion sobre trayectorias held-out antes de aplicarlos a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Checkpoint actual | Checkpoint anterior |
|---|---|---|
| Respuesta de seguridad | 0.9949 | 0.9130 |
| Precision de accion en trayectorias limpias | 0.9533 | 0.9693 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (10.936 parametros en safetensors); el coste real depende del entorno de ejecucion en PyTorch.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas GPU integradas o CPU; no requiere aceleradores de datacenter.
- Cabe en cualquier GPU de consumo e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de una GRU de ~11k parametros, la latencia sera del orden de microsegundos a milisegundos por paso en hardware moderno, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (policies de recuperacion para agentes de codigo con este tamano y protocolo de evaluacion).

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto ni mantiene conversaciones; opera sobre caracteristicas numericas.
- Las etiquetas de entrenamiento son supervision derivada del benchmark, no telemetria humana, lo que puede introducir sesgos del propio benchmark.
- El autor declara explicitamente que esta release no constituye certificacion de seguridad, ni aplica permisos de herramientas, ni autoriza ejecucion autonoma.
- El estado de la matriz cientifica es NEEDS_IMPROVEMENT, lo que indica que el proyecto no se considera maduro.
- El compromiso entre seguridad y precision es intencionado y declarado; no debe interpretarse como mejora global.
- No se republican las anotaciones crudas de las trayectorias, lo que limita la reproducibilidad completa del dataset.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor no ofrece garantias de idoneidad para produccion.
- Riesgo de alucinacion no aplicable en el sentido habitual; el riesgo relevante es de falsos negativos o positivos en la deteccion de fallos.
- No se documentan idiomas, contexto ni cuantizaciones, por lo que no es adecuado para tareas de procesamiento de lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/agentcore-stateful-recovery-experimental
- Research & Experimentation Lab: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-05-agentcore
- Tarjeta de investigacion del proyecto: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab#project-05-agentcore
- Registro legible por maquina del portfolio: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/research_data.json
- Ledger completo de experimentos: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/experiment_ledger.jsonl
- Artefacto de evaluacion V3: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab/resolve/main/evidence/agentcore_recovery_harness_evaluation.json
