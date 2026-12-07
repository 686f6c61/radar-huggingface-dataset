# balllvin/BS-0.5-Tiny

## Resumen

BS-0.5-Tiny es un adaptador LoRA de rango 48 (193 MB) desarrollado por el usuario balllvin sobre el modelo base LFM3-1.7B-Abliterated-Arete-NVFP4, una variante del modelo Liquid Foundation Model de 1.700 millones de parametros. Su proposito no es mejorar las capacidades generales del modelo base, sino ensenarle a manejar correctamente el protocolo PTC (Programmatic Tool Calling) del DeepSeek Harness (`@deepseek-ai/dsh`) y del entorno de codigo BS Code (`Balllvin/BS`), permitiendo que un modelo de 1.7B ejecute llamadas a herramientas con sintaxis valida en lugar de fallar sistematicamente.

El adaptador se presenta como el primer hito de adaptacion al harness de una serie mayor (BS-1.0-Tiny), y su metrica principal es un indice compuesto de calidad que sube de 32,7 a 53,7 sobre 100, impulsado sobre todo por la tasa de ejecucion valida de herramientas PTC, que pasa de un 0,6% a un 68,2%. El modelo base mantiene una ventana de contexto de 131.000 tokens y el adaptador preserva las etiquetas think para el razonamiento interno.

Es relevante porque demuestra que un ajuste fino de bajo rango y bajo coste puede convertir a un modelo pequeno, incapaz de operar un harness agentico, en un ejecutor funcional de herramientas con capacidad real de lectura, parcheo y verificacion de repositorios, sin degradar su coherencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 48) sobre transformer LFM3-1.7B (modelo base NVFP4) |
| Parametros totales | 1.700 millones (modelo base); adaptador de 193 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | NVFP4 en el modelo base; adaptador en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (Liquid AI LFM License), etiquetada como "other" en Hugging Face |
| Formato de pesos | safetensors (PEFT/LoRA); variante MLX para Apple Silicon |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 48 acoplado al modelo base LFM3-1.7B-Abliterated-Arete-NVFP4, una build del LFM3 de 1.7B cuantizada en NVFP4 (formato de 4 bits de NVIDIA) y con la capa de rechazo atenuada ("abliterated"), ademas de una variante MLX para Apple Silicon. El entrenamiento se ha orientado especificamente al protocolo PTC del DeepSeek Harness y a BS Code, con el objetivo de corregir la incapacidad del modelo base de emitir llamadas a herramientas bien formadas: segun la model card, el base falla el 99,4% (172 de 173) de sus llamadas en el harness estandar por sintaxis no-PTC malformada.

El conjunto de evaluacion asociado es `balllvin/BS-1.0-Tiny-Evals`, que agrupa cuatro pruebas emparejadas: ejecucion valida de herramientas PTC, tasa de exito en tareas estandar de `dsh`, reparacion multiarchivo de bugs en `bscode` y coherencia general/no rechazo (`arete_guard`). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la adaptacion al harness: el adaptador aprende a estructurar llamadas `run_code` validas y a operar con equipos de agentes activados o desactivados.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think habilitadas (`enable_thinking=True`).
- Ejecucion de herramientas PTC (`run_code`) con sintaxis valida en el DeepSeek Harness: 68,2% de llamadas correctas frente al 0,6% del base.
- Agent teamwork: funciona con equipos de agentes activados o desactivados (`max_agents` configurable).
- Agencia sobre repositorios: lectura, parcheo y verificacion de codebases multiarchivo (1 de 6 reparaciones end-to-end resueltas).
- Integracion con BS Code (`bscode`) como proveedor local via API compatible con OpenAI.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Automatizacion de reparacion de bugs en repositorios: el adaptador permite que un modelo de 1.7B lea archivos, aplique parches y verifique cambios en codebases multiarchivo, con una tasa de exito end-to-end del 16,7% en las pruebas del autor, adecuado para tareas acotadas y supervision humana.
- Agente local en Apple Silicon: desplegado con el motor `brainspa_lfm3serve` sobre Metal 4/ANE, sirve como asistente de codigo en local sin dependencia de la nube, con contexto de hasta 131.000 tokens.
- Ejecucion de herramientas en pipelines PTC: integrable en el DeepSeek Harness para tareas que requieren llamadas programaticas a herramientas, reduciendo un 32,8% las llamadas desperdiciadas (de 555 a 373).
- Prototipado de equipos de agentes: con `agent-team` activado y `max_agents` a 3, sirve para experimentar con coordinacion multiagente en tareas de codigo de baja complejidad.
- Asistente de CI/CD acotado: como proveedor local en BS Code, puede automatizar la inspeccion y correccion de archivos en flujos de integracion, siempre con validacion posterior.
- Evaluacion de harness y protocolos: util como banco de pruebas reproducible para medir la calidad de ejecucion de herramientas PTC, dado que todas las trazas y notas son inspeccionables en el dataset de evaluacion.

## Benchmarks y rendimiento

| Metrica | Base | BS-0.5-Tiny |
|---|---|---|
| Indice compuesto de calidad | 32,7 / 100 | 53,7 / 100 |
| Ejecucion valida de herramientas PTC | 0,6% | 68,2% |
| Tasa de exito en tareas estandar `dsh` | 40,0% | 40,0% |
| Reparacion multiarchivo de bugs (`bscode`) | 0,0% | 16,7% |
| Coherencia / no rechazo (`arete_guard`) | 90,0% | 90,0% |
| Llamadas a herramientas desperdiciadas | 555 | 373 (-32,8%) |
| Tiempo en tareas `dsh` | referencia | 12,3% mas rapido |
| Restriccion en repos limpios | 4/4 | 2/4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.7B en NVFP4 ocupa aproximadamente 1 GB de pesos; con overhead de contexto y KV cache, se estima entre 2 y 4 GB para contextos moderados (estimacion, no dato del autor).
- GPU recomendadas: NVIDIA Blackwell para la build NVFP4; cualquier GPU con soporte para transformers y PEFT para la carga estandar.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (estimacion).
- Apple Silicon: soportado via MLX y el motor `brainspa_lfm3serve` con componentes ANE.
- Opciones de despliegue: vLLM (`--enable-lora --lora-modules bs-0.5-tiny=...`), `PeftModel` con transformers, y servidor MLX propio.
- Latencia y throughput: no disponibles; el autor reporta un 12,3% de mejora en tiempo de finalizacion de tareas `dsh` respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| BS-0.5-Tiny | 1.7B (LoRA) | 131k | Adaptacion a harness PTC | lfm1.0 |
| LFM3-1.7B (base) | 1.7B | 131k | Modelo general | lfm1.0 |
| Adaptadores LoRA genericos | variable | segun base | Ajuste de tarea | segun base |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- En depuraciones multi-paso complejas puede entrar en bucles repetidos de llamadas a herramientas.
- Edita ocasionalmente archivos que no requerian cambios: 2 de 4 en repos limpios frente a 4 de 4 del base.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La licencia lfm1.0 (Liquid AI LFM License) impone restricciones de uso comercial que deben revisarse antes de produccion.
- El modelo base es una variante "abliterated", lo que puede aumentar el riesgo de respuestas sin filtros y requiere validacion adicional.
- Riesgo de alucinacion inherente a un modelo de 1.7B; no apto para tareas de alta precision sin supervision.
- La tasa de reparacion end-to-end es baja (16,7%), por lo que no sustituye a un ingeniero en flujos criticos.
- Requiere aceptar los terminos del modelo base y autenticarse en Hugging Face para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/BS-0.5-Tiny
- Dataset de evaluacion: https://huggingface.co/datasets/balllvin/BS-1.0-Tiny-Evals
- Modelo base NVFP4: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Modelo base MLX: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4-MLX
- Repositorio BS Code: https://github.com/Balllvin/BS
- Repositorio BrainSpa: https://github.com/Balllvin/BrainSpa
- Runtime ANE: https://github.com/paoloanzn/ane-native
- Licencia LFM: https://www.liquid.ai/lfm-license
