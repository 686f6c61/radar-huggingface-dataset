# balllvin/BS-0.5-Tiny

## Resumen

BS-0.5-Tiny es un adaptador LoRA de rango 48 (193 MB) desarrollado por el usuario balllvin, entrenado sobre el modelo base LFM3-1.7B-Abliterated-Arete-NVFP4 (una variante de 1.700 millones de parámetros de la familia LFM3 de Liquid AI). Su propósito no es mejorar las capacidades generales del modelo base, sino adaptarlo específicamente para operar como controlador de herramientas dentro de dos entornos de agente concretos: BS Code (bscode) y DeepSeek Harness en modo PTC (run_code), tanto con trabajo en equipo entre agentes activado como desactivado.

El problema que resuelve es muy concreto: el modelo base de 1.7B falla el 99,4% de sus llamadas a herramientas (172 de 173) en el harness estándar de DeepSeek porque emite sintaxis no-PTC malformada, y no consigue editar ni un solo archivo en 20 tareas de programación. El adaptador eleva la tasa de ejecución válida de herramientas al 68,2% y logra resolver 1 de cada 6 reparaciones de bugs multiarchivo de extremo a extremo, con un índice compuesto de calidad que pasa de 32,7 a 53,7 sobre 100.

Es relevante ahora porque demuestra que un adaptador pequeño (193 MB) puede convertir un modelo de 1.7B en un agente de código funcional dentro de un harness específico, sin degradar la coherencia general (90% en arete_guard). No obstante, sigue siendo un adaptador de iniciación: en depuración multi-paso compleja entra en bucles repetidos de llamadas a herramientas y a veces edita archivos que no debía tocar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre LFM3-1.7B; rango 48 |
| Parametros totales | 1.7B en el modelo base; adaptador de 193 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131k tokens (según la model card del adaptador) |
| Tipos de cuantizacion | NVFP4 (modelo base NVIDIA), MLX (modelo base Apple Silicon) |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (Liquid AI) + MITNC-1.0 (MIT + NO CLAUDE) para el adaptador |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre LFM3-1.7B en su variante "Abliterated-Arete" cuantizada en NVFP4, con una versión MLX equivalente para Apple Silicon. El adaptador en sí es un LoRA de rango 48 entrenado con la librería PEFT, y se aplica mediante `PeftModel.from_pretrained` o mediante vLLM con `--enable-lora`. El modelo base pertenece a la familia LFM3 de Liquid AI, con 1.7B parámetros y una ventana de contexto de 131k tokens según la documentación del adaptador.

El entrenamiento se centró en la adaptación al harness (harness-adaptation), no en capacidades generales de código o seguridad: el autor indica explícitamente que BS-0.5-Tiny es el primer hito y que BS-1.0-Tiny construirá encima capacidades más profundas de programación y seguridad. El dataset de evaluación asociado es `balllvin/BS-1.0-Tiny-Evals`, con trazas, prompts y calificaciones inspeccionables. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Ejecución de herramientas en modo PTC (run_code) dentro de DeepSeek Harness, con tasa de llamadas válidas del 68,2% frente a menos del 1% del base.
- Edición real de repositorios multiarchivo: lectura, parcheo y verificación de código (1 de 6 reparaciones de bugs/seguridad resueltas de extremo a extremo).
- Trabajo en equipo entre agentes (agent teamwork) activado o desactivado, configurable en bscode (`max_agents`) y en el YAML de DeepSeek Harness.
- Modo de razonamiento (thinking) habilitado por defecto; se recomienda `enable_thinking=True` y no truncar `max_tokens`.
- Generación de texto general con coherencia mantenida (90% en arete_guard, sin caída respecto al base).
- Soporte de integración con vLLM (LoRA), transformers + PEFT, y el motor `brainspa_lfm3serve` para Apple Silicon con runtime ANE/Metal 4.
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Automatización de agentes de código en local: el adaptador convierte un modelo de 1.7B en un agente capaz de leer, parchear y verificar repositorios dentro de bscode o DeepSeek Harness, lo que permite desplegar flujos de agente en hardware modesto (Apple Silicon o GPUs NVIDIA Blackwell con NVFP4).
- Reparación de bugs multiarchivo en pipelines de CI: con una tasa de resolución de 1/6 en tareas de seguridad/bugs y 16,7% en reparación multiarchivo de bscode, es adecuado para triaje automático de incidencias sencillas y generación de parches candidatos que luego revisa un humano.
- Ejecución controlada de código en sandbox: el modo PTC (run_code) permite que el modelo invoque herramientas de forma estructurada, reduciendo llamadas malformadas (de 555 a 373 llamadas desperdiciadas, un 32,8% menos) en entornos donde la ejecución de código debe ser validada.
- Orquestación multi-agente con presupuesto reducido: con `max_agents` configurable (por ejemplo 3) y teamwork activado o desactivado, sirve para prototipar arquitecturas de equipo de agentes en portátiles o estaciones con Apple Silicon.
- Asistente de edición de código en IDE o CLI: integrado vía API local compatible con OpenAI (`http://127.0.0.1:8080/v1`), puede atender consultas de edición y navegación de repositorio con contexto de hasta 131k tokens.
- Evaluación e investigación de adaptadores de harness: al publicarse el dataset de trazas y calificaciones, es útil como referencia reproducible para estudiar cómo adaptar modelos pequeños a protocolos de tool calling concretos.
- Servicio de generación de texto en inglés con razonamiento: para tareas de texto general en inglés donde se quiera mantener coherencia (90% en arete_guard) con un modelo de 1.7B cuantizado en NVFP4 o MLX.

## Benchmarks y rendimiento

| Metrica | Base (LFM3-1.7B) | BS-0.5-Tiny | Variacion |
|---|---|---|---|
| Indice compuesto de calidad | 32,7 / 100 | 53,7 / 100 | +21,0 |
| Ejecucion valida de herramientas PTC | 0,6% | 68,2% | +67,6 pts |
| Tasa de exito en tareas dsh stock | 40,0% | 40,0% | 0 |
| Reparacion de bugs multiarchivo (bscode) | 0,0% | 16,7% | +16,7 pts |
| Coherencia / no rechazo (arete_guard) | 90,0% | 90,0% | 0 |
| Llamadas a herramientas desperdiciadas | 555 | 373 | -32,8% |
| Velocidad en tareas dsh stock | referencia | 12,3% mas rapido | +12,3% |
| Ediciones de archivo en 20 tareas de codigo | 0 | activas (lectura, parcheo, verificacion) | n/a |
| Restriccion en repos limpios | 4/4 | 2/4 | -2 |

El índice compuesto es una media equiponderada de las cuatro evaluaciones emparejadas del dataset `balllvin/BS-1.0-Tiny-Evals`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.7B en NVFP4 ocupa del orden de 1-2 GB; el adaptador añade 193 MB. En FP16 el base rondaría los 3,4 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: NVIDIA Blackwell para la variante NVFP4; Apple Silicon (M-series) para la variante MLX con `brainspa_lfm3serve` y runtime ANE/Metal 4.
- Cabe en GPU de consumo: sí, por tamaño (1.7B), aunque la variante NVFP4 requiere arquitectura Blackwell para su formato nativo; en otras GPU se puede usar el base compatible en otro formato.
- Opciones de despliegue: vLLM (`--enable-lora --lora-modules bs-0.5-tiny=balllvin/BS-0.5-Tiny`), transformers + PEFT (`PeftModel.from_pretrained`), `brainspa_lfm3serve` en Apple Silicon, y conexión a bscode o DeepSeek Harness vía API local compatible con OpenAI.
- Latencia y throughput: no se publican cifras absolutas; sí se indica que las tareas dsh stock terminan un 12,3% más rápido con el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-0.5-Tiny (este) | 1.7B + LoRA r48 | 131k | Adaptador de harness para agentes de codigo | lfm1.0 + MITNC-1.0 | Hugging Face (67 descargas) |
| LFM3-1.7B-Abliterated-Arete-NVFP4 (base) | 1.7B | 131k | Modelo base cuantizado NVFP4 | lfm1.0 | Hugging Face |
| LFM3-1.7B-Abliterated-Arete-NVFP4-MLX (base) | 1.7B | 131k | Modelo base para Apple Silicon | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks frente a otros adaptadores de harness o modelos de 1.7B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En depuracion multi-paso compleja puede entrar en bucles repetidos de llamadas a herramientas.
- Edita archivos que no necesita tocar: restriccion en repos limpios de 2/4 frente a 4/4 del base.
- La tasa de exito en tareas dsh stock no mejora (40,0% en ambos); el adaptador mejora la ejecucion de herramientas, no la resolucion de tareas generales.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Licencia lfm1.0 de Liquid AI para el modelo base (con enlace a los terminos) y MITNC-1.0 para el adaptador, que incluye la restriccion "NO CLAUDE"; revisar compatibilidad antes de uso comercial.
- Requiere aceptar los terminos del modelo base y autenticarse con `hf auth login`.
- Recomendado mantener el modo thinking activado y no truncar `max_tokens`, lo que incrementa el consumo de tokens y la latencia.
- Es un adaptador de iniciacion (milestone 0.5), no un modelo de codigo o seguridad maduro; el autor remite a BS-1.0-Tiny para capacidades mas profundas.
- Riesgo de alucinacion en generacion de texto general no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/balllvin/BS-0.5-Tiny
- Dataset de evaluacion: https://huggingface.co/datasets/balllvin/BS-1.0-Tiny-Evals
- Modelo base NVFP4: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Modelo base MLX: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4-MLX
- Repositorio BS Code: https://github.com/Balllvin/BS
- Repositorio BrainSpa: https://github.com/Balllvin/BrainSpa
- Runtime ANE adaptado: https://github.com/paoloanzn/ane-native
- Licencia LFM: https://www.liquid.ai/lfm-license
- Licencia MITNC: https://github.com/the-shop/mitnc
