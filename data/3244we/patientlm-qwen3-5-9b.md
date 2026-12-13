# 3244we/PatientLM-Qwen3.5-9B

## Resumen

PatientLM-Qwen3.5-9B es un simulador de pacientes para consultas medicas multi-turno, desarrollado por el autor 3244we (Chen, Wang, Shi y Nakashima en el paper asociado). Se trata de un ajuste fino completo (SFT de todos los parametros) del modelo base Qwen/Qwen3.5-9B, con 9.409.813.744 parametros almacenados en bfloat16. El modelo no funciona de forma autonoma: se integra en un bucle cerrado junto a un controlador (un modelo aparte, Qwen3.6-27B en el paper) que decide en cada turno que informacion clinica puede revelar el paciente simulado.

El problema que resuelve es la evaluacion y el entrenamiento de asistentes medicos mediante interacciones con pacientes simulados controlables, en lugar de depender de pacientes reales o de simulaciones no estructuradas. Cada escenario se define como una intencion estructurada del paciente (rol, objetivo e informacion clinica a divulgar), y el controlador gestiona el estado de divulgacion mientras el modelo de lenguaje redacta el siguiente turno del paciente a partir de ese estado y del historial de dialogo.

Es relevante porque permite generar dialogos medicos reproducibles y controlados para benchmarking de asistentes clinicos, con una licencia permisiva (Apache 2.0) y un checkpoint publicado junto al paper (arXiv:2612.12583) y al codigo en GitHub. El modelo esta pensado exclusivamente para investigacion y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, tag `qwen3_5`); ajuste fino completo con VeRL/FSDP |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como spec del modelo; el entrenamiento uso max length 4.096 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (arquitectura transformer, tag `qwen3_5`) y se somete a un ajuste fino supervisado de parametros completos con VeRL/FSDP. Los pesos se almacenan en bfloat16 y el repositorio ocupa 18,8 GB. El entrenamiento consistio en una epoca con tasa de aprendizaje 1e-5, tamano de batch global 32, longitud maxima de 4.096 tokens y 8 GPUs, completando 246 pasos globales; el checkpoint publicado corresponde a `global_step_246`.

Los datos de entrenamiento son los turnos de paciente de las conversaciones de HealthChat-11K, cuyo texto proviene de LMSYS-Chat-1M y WildChat-1M, anotados con intenciones estructuradas de paciente y estados de controlador. La perdida se aplica unicamente a las intervenciones del paciente. La innovacion principal no esta en el modelo de lenguaje en si, sino en el esquema de control: el modelo espera en su contexto los bloques de estado del controlador (`<node_context>`, `<stack>`, `<action>`, `<info>`) y genera cada turno del paciente condicionado a ese estado y al historial. El controlador es un modelo con prompting (Qwen3.6-27B en el paper) y no tiene pesos propios.

## Capacidades

- Generacion de texto conversacional en el rol de paciente simulado dentro de consultas medicas multi-turno.
- Simulacion controlada de divulgacion de informacion clinica: el modelo produce su turno segun el estado del controlador (mantener, liberar o terminar la divulgacion de un item).
- Seguimiento de intenciones estructuradas de paciente (rol, objetivo y datos clinicos a revelar).
- Generacion condicionada a contexto estructurado mediante bloques de estado (`<node_context>`, `<stack>`, `<action>`, `<info>`).
- Capacidad multimodal declarada por el tag `image-text-to-text` en el repositorio (entrada imagen-texto), aunque la model card solo describe uso de dialogo textual.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso como agente autonomo.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Evaluacion de asistentes medicos: el modelo actua como paciente simulado en conversaciones multi-turno, permitiendo medir la calidad de las respuestas de un asistente clinico de forma reproducible sobre conjuntos como HealthBench, tal como muestra el script de evaluacion del repositorio.
- Entrenamiento de asistentes mediante interaccion: generar trayectorias de dialogo controladas para entrenar o afinar modelos de asistencia medica sin exponer a pacientes reales.
- Pruebas de robustez clinica: simular pacientes con distintos objetivos e informacion a revelar para comprobar si el asistente solicita los datos correctos en el orden adecuado.
- Investigacion en simulacion de usuarios: estudiar como la estrategia de divulgacion de informacion (mantener, liberar o terminar) afecta a la calidad del dialogo, usando el controlador para variar el comportamiento.
- Generacion de datos sinteticos de dialogo medico: producir conversaciones anotadas con estados de controlador para ampliar corpus de investigacion, respetando los terminos de LMSYS-Chat-1M y WildChat-1M.
- Benchmarking comparativo de asistentes: ejecutar el mismo conjunto de escenarios contra varios asistentes y comparar resultados con el pipeline de evaluacion incluido en el repositorio.
- Analisis de seguridad clinica: detectar si un asistente induce al paciente simulado a revelar informacion fuera del orden previsto o si pasa por alto datos criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (MMLU, HumanEval, GSM8K ni metricas especificas de dialogo medico) y remite al paper arXiv:2612.12583 para los resultados, que no se detallan en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,8 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para inferencia comoda a contexto moderado.
- Cuantizacion: no se publican pesos cuantizados; seria necesario generarlos (por ejemplo, a 8 o 4 bits) para reducir requisitos, con la perdida de calidad correspondiente.
- GPU recomendadas: A100 (40/80 GB) o H100 para el pipeline completo con el controlador Qwen3.6-27B; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado, y GPUs de 16 GB requeririan cuantizacion.
- El despliegue real requiere ademas el controlador (Qwen3.6-27B en el paper), lo que eleva sustancialmente los requisitos totales de VRAM si se ejecuta en la misma maquina.
- Opciones de despliegue: transformers (libreria declarada); el repositorio de codigo usa scripts de evaluacion con `local_files_only=True`, por lo que conviene descargar previamente con `hf download`. No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PatientLM-Qwen3.5-9B | 9,41 B | no disponible (entrenado a 4.096) | Simulador de paciente medico con controlador | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | Modelo generalista | no disponible | Hugging Face |
| Qwen/Qwen3.6-27B (controlador en el paper) | 27 B (aprox.) | no disponible | Modelo generalista usado como controlador con prompting | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, enfoque y licencia; los datos de contexto y benchmarks de los modelos alternativos no estan disponibles en el material consultado.

## Limitaciones y advertencias

- Herramienta de investigacion: las intervenciones del paciente son simuladas, no constituyen consejo medico y pueden contener contenido clinicamente inexacto.
- Dependencia del controlador: el modelo no funciona de forma autonoma; requiere los bloques de estado del controlador en el contexto y los scripts de bucle cerrado del repositorio.
- Idiomas: solo se declara ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: el entrenamiento uso una longitud maxima de 4.096 tokens; no se especifica la ventana de contexto nativa del modelo base.
- Datos de origen: las conversaciones provienen de LMSYS-Chat-1M y WildChat-1M, por lo que se deben respetar los terminos de esos datasets, que pueden imponer restricciones adicionales al uso comercial aunque la licencia del modelo sea Apache 2.0.
- Riesgo de alucinacion: al ser un modelo de dialogo medico simulado, puede generar sintomas, historiales o peticiones clinicamente incoherentes; no debe usarse para decisiones clinicas reales.
- Sesgos: no se documentan analisis de sesgos; los corpus de origen (chats web) pueden introducir sesgos demograficos y de estilo.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la naturaleza de investigacion y los terminos de los datasets de entrenamiento aconsejan revision legal antes de un despliegue productivo.
- Madurez: repositorio con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validacion externa ni de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3244we/PatientLM-Qwen3.5-9B
- Paper: https://arxiv.org/abs/2612.12583
- Codigo: https://github.com/3244we/PatientLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Controlador usado en el paper: https://huggingface.co/Qwen/Qwen3.6-27B
