# Microck/nemotron-3-nano-4b-incident-patch-lora

## Resumen

Nemotron-3-Nano-4B IncidentPatch LoRA es un adaptador LoRA (r=32, alpha=64) entrenado sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. Lo desarrolla el usuario Microck en el contexto de la competicion WhiteCircle Halo (pista `ft-nemotron`) y esta especializado en el diagnostico de causa raiz de incidentes en microservicios y en la sintesis de parches de configuracion minimos (tarea que el autor denomina `IncidentPatch`). El adaptador se entrena con la herramienta Halo 1.3.0 y se combina con anclas de replay de razonamiento general destiladas y verificadas.

El modelo resuelve un problema concreto: dado un incidente ejecutable en un microservicio, identificar la causa raiz y generar un parche de configuracion minimo que lo resuelva. Para ello se apoya en las capacidades del modelo base Nemotron-3-Nano-4B, una arquitectura hibrida que combina atencion y capas Mamba-2, y anade un ajuste fino supervisado (SFT) sobre datos especificos de diagnostico de incidentes.

La relevancia actual reside en su enfoque de evaluacion reproducible: el autor publica una evaluacion emparejada con vLLM sobre tres semillas, mostrando mejoras de entre +43 y +47 puntos porcentuales en familias de incidentes no vistas, manteniendo el rendimiento en controles generales como GSM8K e IFEval. El repositorio es pequeno (0,1 GB), lo que corresponde al adaptador y no al modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer hibrido con atencion y Mamba-2 (modelo base Nemotron-3-Nano-4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 32 y alpha 64 aplicado sobre modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), la proyeccion de entrada de Mamba-2 (`in_proj`) y el MLP denso (`up_proj`, `down_proj`). El autor omite deliberadamente la `out_proj` de Mamba para mantener la compatibilidad con PEFT estandar y con el despliegue de LoRA en vLLM mediante `--enable-lora`. El modelo base es NVIDIA-Nemotron-3-Nano-4B-BF16, una arquitectura hibrida que combina mecanismos de atencion con capas de espacio de estados Mamba-2.

El entrenamiento es un ajuste fino supervisado (SFT) realizado con Halo 1.3.0 sobre el dataset Microck/halo-incident-patch-nemotron, que contiene tareas de diagnostico de causa raiz y sintesis de parches de configuracion en microservicios. El dataset se mezcla con anclas de replay de razonamiento general destiladas y verificadas, construidas a partir del conjunto de entrenamiento de openai/gsm8k y restricciones de instruccion disjuntas. No se menciona el uso de RLHF ni DPO. La innovacion destacable es la evaluacion emparejada con tres semillas sobre el mismo servidor y decodificacion, que aisla el efecto del adaptador.

## Capacidades

- Diagnostico de causa raiz de incidentes en microservicios a partir de datos ejecutables.
- Sintesis de parches de configuracion minimos para resolver el incidente diagnosticado.
- Razonamiento general preservado mediante anclas de replay (GSM8K).
- Seguimiento de instrucciones (control IFEval).
- Generacion de texto y razonamiento heredados del modelo base Nemotron-3-Nano-4B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Diagnostico automatico de incidentes en produccion: el adaptador recibe la descripcion ejecutable de un fallo en un microservicio y devuelve la causa raiz, lo que permite integrarlo en pipelines de observabilidad para triaje inicial.
- Generacion de parches de configuracion: tras el diagnostico, el modelo sintetiza un parche minimo de configuracion, adecuado para revision humana antes de aplicarlo en entornos de staging.
- Asistente para equipos SRE: se puede desplegar como servicio interno que ayuda a ingenieros de fiabilidad a identificar configuraciones erroneas en sistemas distribuidos.
- Automatizacion de runbooks: el modelo puede alimentar sistemas de respuesta automatica que proponen correcciones de configuracion ante alertas conocidas.
- Formacion y simulacion de incidentes: sirve para generar escenarios de diagnostico y parches de referencia en entornos de entrenamiento de equipos.
- Investigacion en adaptacion de dominio: al ser un LoRA pequeno y reproducible, es util como caso de estudio para evaluar SFT sobre tareas tecnicas especificas con controles de regresion (GSM8K, IFEval).
- Evaluacion comparativa de tecnicas de ajuste: su metodologia de evaluacion emparejada con tres semillas lo hace adecuado como referencia para comparar adaptadores en tareas de diagnostico.

## Benchmarks y rendimiento

Evaluacion emparejada con vLLM, tres semillas, mismo servidor y decodificacion:

| Conjunto | Base | Adaptador | Delta | Notas |
|---|---|---|---|---|
| Combined held-out (320 x 3) | 27,71% | 73,33% | +45,62 pp | 0,0% truncamiento |
| Organizer-fresh unseen families (160 x 3) | 35,62% | 83,12% | +47,50 pp | IC 95% [+40,21, +54,58]; 0,0% truncamiento |
| Held-out test unseen families (160 x 3) | 19,79% | 63,54% | +43,75 pp | IC 95% [+37,08, +50,21]; 0,0% truncamiento |
| GSM8K (200) | 95,5% | 95,5% | +0,00 pp | Control general |
| IFEval control (120) | 97,5% | 100,0% | +2,50 pp | Control de instrucciones |

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB, por lo que el requisito real depende del modelo base Nemotron-3-Nano-4B.
- VRAM estimada para el modelo base en BF16: aproximadamente 8 GB solo para pesos, mas memoria de activaciones y cache KV; se recomienda al menos 16 GB para inferencia comoda.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) es viable para el modelo base en BF16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantizacion del modelo base (no se especifican cuantizaciones del adaptador).
- Opciones de despliegue: vLLM con `--enable-lora` (compatibilidad explicitamente buscada por el autor), PEFT estandar; llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B IncidentPatch LoRA | Adaptador sobre 4B | no disponible | SFT para diagnostico de incidentes | no disponible | Hugging Face (0 descargas) |
| Modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | Modelo general hibrido atencion/Mamba-2 | no disponible | Hugging Face (NVIDIA) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 para funcionar.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base y del adaptador.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento correcto fuera del idioma de entrenamiento.
- Longitud de contexto no disponible: no se puede planificar su uso en incidentes con trazas muy largas sin verificar el limite del modelo base.
- Riesgo de alucinacion inherente al modelo base; los parches generados deben revisarse antes de aplicarse en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El adaptador se entrena para una tarea muy especifica (diagnostico y parcheo de incidentes); su uso fuera de ese dominio puede degradar el rendimiento general.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni soporte documentado mas alla de la model card.
- La evaluacion se limita a los conjuntos descritos por el autor; no hay benchmarks publicos independientes.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Microck/nemotron-3-nano-4b-incident-patch-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Dataset: https://huggingface.co/datasets/Microck/halo-incident-patch-nemotron
- Codigo y evaluacion reproducible: rama `ft/nemotron-nano-sprint` de https://github.com/Microck/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
