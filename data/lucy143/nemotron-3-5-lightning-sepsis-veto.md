# lucy143/nemotron-3.5-lightning-sepsis-veto

## Resumen

Nemotron 3.5 Lightning Sepsis Alert Veto es un ajuste fino del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B, desarrollado por el usuario lucy143 como entrada para la competicion White Circle Halo (categoria `ft-nemotron`). El modelo esta especializado en una tarea muy concreta: actuar como veto de alertas de sepsis en unidades de cuidados intensivos (UCI). Cuando un screener tabular dispara una alerta horaria, este modelo lee un extracto de la historia clinica del paciente y decide si mantener la alerta o emitir un `hold` (retencion), acompanado de una breve justificacion anclada en los datos del registro.

El modelo parte de una arquitectura hibrida Nemotron-H (atencion y proyecciones Mamba) con 32.900 millones de parametros totales en formato safetensors, y se adapta mediante supervised fine-tuning con el framework Halo sobre datos del Hospital A, seguido de un entrenamiento offline con DAPO GRPO guiado por puntuaciones de politica clinica. El resultado es un modelo que mejora la utilidad oficial de PhysioNet 2019 en datos retrospectivos del Hospital B, reduciendo falsas alarmas sin degradar de forma apreciable las habilidades generales del modelo base.

La relevancia actual del modelo reside en su enfoque: no es un modelo clinico general, sino un componente de decision binaria (alerta o retencion) integrado en un pipeline de deteccion de sepsis, con un umbral de veto calibrado sobre la probabilidad del primer token. Es un modelo de investigacion sobre datos retrospectivos, no un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida (atencion + Mamba), ajuste fino sobre NVIDIA Nemotron 3.5 Lightning 30B-A3B |
| Parametros totales | 32.913.266.240 (32,9 B) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el script de evaluacion usa `--mamba-fp32`) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (tamano del repo: 65,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del modelo base de NVIDIA, que combina capas de atencion con proyecciones Mamba. El ajuste fino adapta especificamente las proyecciones de atencion y Mamba mediante supervised fine-tuning con el framework Halo sobre datos clinicos del Hospital A. Posteriormente se aplica un entrenamiento offline con DAPO GRPO, usando puntuaciones de timing clinico y de politica de White Circle como senal de recompensa.

La tarea de entrenamiento consiste en leer un extracto de historia clinica de UCI cuando un screener tabular eleva una alerta horaria, y devolver una decision (alerta o `hold`) con una razon breve fundamentada en el registro. El evaluador veta la alerta cuando la probabilidad del primer token `hold` es al menos `--tau`, fijado en 0,6 para ambos modelos comparados. El umbral se selecciono sobre las extracciones 0 a 2 tras una primera evaluacion con 0,5 que vetaba demasiadas alertas (utilidad 0,0743); las extracciones 3 y 4 se ejecutaron despues sobre pacientes nuevos.

## Capacidades

- Decision binaria de veto de alertas de sepsis: dado un extracto de historia clinica de UCI, devuelve `hold` o mantiene la alerta.
- Generacion de una razon breve anclada en el contenido del registro clinico.
- Razonamiento sobre datos clinicos tabulares y textuales presentados en el contexto del prompt.
- Conservacion de habilidades generales del modelo base: la puntuacion de habilidades generales de 200 items paso de 94,5 % a 94,0 % tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Veto de alertas de sepsis en UCI: el modelo se integra como segunda etapa tras un screener tabular; cuando este dispara una alerta horaria, el modelo lee el extracto de la historia clinica y decide si retenerla, reduciendo falsos positivos (de 4,69 a 3,09 por paciente-dia en la evaluacion del autor).
- Reduccion de fatiga de alarmas: al filtrar alertas con baja probabilidad de sepsis real, disminuye la carga de avisos sobre el personal clinico sin eliminar todas las alertas, manteniendo el 76,9 % de pacientes septicemicos alertados antes de la aparicion mas tres horas.
- Investigacion en deteccion temprana de sepsis: sirve como componente evaluable en pipelines de investigacion sobre PhysioNet/CinC 2019, con utilidad oficial medible y comparaciones por extraccion de pacientes.
- Punto de partida para ajustes finos en dominios clinicos similares: el framework Halo y el codigo asociado permiten adaptar el modelo a otras tareas de decision clinica con senales de recompensa basadas en politica.
- Evaluacion de estrategias de calibracion de umbrales: el modelo documenta el efecto del umbral `tau` sobre la utilidad y el numero de vetos, util para estudiar el compromiso entre sensibilidad y falsas alarmas.
- Benchmark de tecnicas de RL aplicadas a modelos hibridos: el uso de DAPO GRPO sobre proyecciones Mamba y atencion ofrece un caso reproducible para estudiar el efecto del RL en arquitecturas Nemotron-H.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre cinco extracciones de 3.000 pacientes del Hospital B (PhysioNet 2019):

| Metrica | Base Nemotron | Modelo ajustado |
|---|---|---|
| Utilidad oficial PhysioNet 2019 (media) | 0,0990 | 0,1328 |
| Falsas alarmas por paciente-dia | 4,69 | 3,09 |
| Pacientes septicemicos alertados antes de aparicion + 3 h | 80,7 % | 76,9 % |
| Puntuacion de habilidades generales (200 items) | 94,5 % | 94,0 % |
| Extraccion 3 (utilidad) | 0,1007 | 0,1462 |
| Extraccion 4 (utilidad) | 0,1338 | 0,1567 |

El modelo ajustado gano en las cinco extracciones. La primera evaluacion con umbral 0,5 produjo una utilidad de 0,0743 por veto excesivo de alertas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 32,9 B de parametros en BF16 el peso ronda los 65,8 GB, por lo que se requiere al menos una GPU de 80 GB (A100/H100) para inferencia en precision completa.
- Cuantizacion: no se documentan pesos GGUF ni cuantizaciones oficiales; el script de evaluacion usa `--mamba-fp32`, lo que incrementa los requisitos de memoria.
- GPU recomendadas: A100 80 GB o H100 para BF16; no se confirma que quepa en GPUs de consumo (RTX 4090 de 24 GB) sin cuantizacion adicional no publicada.
- Opciones de despliegue: el autor proporciona `competition/sepsis/judge_eval.py` con soporte para `--trust-remote-code` y `--mamba-fp32`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Utilidad PhysioNet 2019 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Lightning Sepsis Alert Veto | 32,9 B | no disponible | 0,1328 (media, 5 extracciones) | OpenMDW 1.1 | Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 32,9 B (aprox.) | no disponible | 0,0990 (media, 5 extracciones) | no disponible en la informacion | Hugging Face (nvidia) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion sobre datos retrospectivos de PhysioNet/CinC 2019; no es un dispositivo medico ni debe usarse para decision clinica en produccion.
- El ajuste se realizo sobre datos del Hospital A y la evaluacion sobre el Hospital B; el comportamiento en otras instituciones o poblaciones no esta validado.
- El umbral `tau` = 0,6 se selecciono sobre un subconjunto de extracciones; su generalizacion a otros entornos requiere recalibracion.
- La sensibilidad cae del 80,7 % al 76,9 % en pacientes alertados antes de aparicion mas tres horas, lo que implica un compromiso entre reduccion de falsas alarmas y deteccion temprana.
- Riesgo de alucinacion en las razones generadas: el modelo produce justificaciones en lenguaje natural que pueden no estar perfectamente ancladas en el registro clinico.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; la tarea esta planteada en ingles clinico.
- Restricciones de licencia: OpenMDW 1.1; consultar los terminos para uso comercial, ya que el modelo base de NVIDIA puede imponer condiciones adicionales.
- El modelo requiere `--trust-remote-code` y `--mamba-fp32` en la evaluacion oficial, lo que condiciona el despliegue y el consumo de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucy143/nemotron-3.5-lightning-sepsis-veto
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup de la competicion: https://huggingface.co/spaces/lucy143/halo-nemotron-sepsis-veto
- Datos de entrenamiento: https://huggingface.co/datasets/lucy143/halo-nemotron-sepsis-veto-training
- Codigo: https://github.com/lucyellu/halo/tree/work-nemotron/competition
- Licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
