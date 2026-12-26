# curieous/penpaper-v01-qwen3vl-2b-dora

## Resumen

PenPaper v0.1 es un adaptador LoRA de posentrenamiento sobre el modelo base Qwen3-VL-2B-Instruct en cuantizacion 4 bits (repositorio `mlx-community/Qwen3-VL-2B-Instruct-4bit`). Lo desarrolla el usuario `curieous` y se publica con el identificador `curieous/penpaper-v01-qwen3vl-2b-dora`. El objetivo declarado es dotar a un modelo vision-lenguaje pequeno de capacidades orientadas a agentes: interaccion con interfaces graficas (GUI), llamada a herramientas mediante MCP, procesamiento de voz, generacion de parches de codigo y un protocolo propio denominado D2.

El entrenamiento se realizo localmente sobre hardware Apple M4 con Metal y MLX, en tres fases: SFT con LoRA, RL online con GRPO sobre un entorno dual ("Online Dual-Gym GRPO") y finalmente DPO. Solo se entrena el decodificador de lenguaje, con LoRA de rango 16 en las 28 capas y el tower de vision congelado, produciendo un adaptador de 61,29 MB. El repo ocupa 0,1 GB.

Su relevancia es metodologica: muestra un pipeline completo de posentrenamiento para agentes ejecutado en un portatil Apple Silicon, sin GPUs dedicadas, y publica una progresion de recompensas en test held-out por etapa (composite de 0,0850 en zero-shot a 0,7963 tras GRPO+DPO). Es un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como material preliminar, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL-2B) con adaptador LoRA rango 16 sobre las 28 capas del decodificador; vision tower congelado |
| Parametros totales | No disponible de forma explicita; el modelo base es de 2B. El adaptador publicado mide 61,29 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX 4-bit); no se documentan otras cuantizaciones para el adaptador |
| Idiomas soportados | No disponible |
| Licencia | No disponible (no declarada en la model card ni en los metadatos) |
| Formato de pesos | Adaptador LoRA para MLX; no se indica si se distribuyen pesos fusionados en safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-VL-2B-Instruct-4bit`, un transformer vision-lenguaje cuantizado a 4 bits para el runtime MLX de Apple. Sobre esa base se aplica un LoRA de rango 16 en las 28 capas del decodificador de lenguaje, manteniendo congelado el tower de vision. El adaptador resultante ocupa 61,29 MB, coherente con un ajuste de bajo rango sobre un backbone de 2B.

El pipeline de posentrenamiento tiene tres etapas ejecutadas en local sobre Apple M4 con Metal y MLX: (1) SFT con LoRA; (2) RL online con GRPO sobre un "Dual-Gym" que evalúa recompensas por tarea; (3) DPO sobre el resultado de la etapa anterior. Las recompensas medidas en test held-out evolucionan así: en GUI de 0,1000 a 0,6750 (SFT) y 0,9250 (GRPO y GRPO+DPO); en MCP de 0,1000 a 0,9000 (SFT), cae a 0,5000 en GRPO y recupera a 1,0000 con DPO; en Voice alcanza 1,0000 ya en SFT; en Patch llega a 0,8250 con GRPO+DPO; el componente D2 Protocol permanece en 0,0000 en todas las etapas. El composite final es 0,7963. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de anotacion.

## Capacidades

- Interaccion con interfaces graficas: recompensa GUI de 0,9250 en held-out tras GRPO y GRPO+DPO, frente a 0,1000 en zero-shot.
- Llamada a herramientas mediante MCP: recompensa MCP de 1,0000 tras la etapa GRPO+DPO.
- Procesamiento de voz: recompensa Voice de 1,0000 desde la etapa SFT.
- Generacion de parches de codigo: recompensa Patch de 0,8250 con GRPO+DPO.
- Razonamiento multimodal vision-lenguaje heredado del modelo base Qwen3-VL-2B-Instruct (no se detallan capacidades especificas adicionales).
- Protocolo D2: definido en el pipeline pero con recompensa 0,0000 en todas las etapas, por lo que no puede considerarse una capacidad funcional.
- Tool calling y agentes multi-paso: implicitos en la recompensa MCP, sin documentacion adicional sobre esquemas de llamada o formato de salida.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede interpretar capturas de pantalla y emitir acciones sobre la GUI, respaldado por una recompensa de 0,9250 en el entorno de evaluacion. Es adecuado para prototipos de agentes de escritorio en Mac con MLX, aunque no para entornos de produccion sin validacion adicional.
- Orquestacion de herramientas via MCP: la recompensa de 1,0000 en la tarea MCP sugiere que el adaptador aprende a invocar herramientas externas. Util en pipelines internos donde un agente de 2B deba encadenar llamadas a APIs locales.
- Asistencia por voz en local: con recompensa Voice de 1,0000 desde SFT, es un candidato para prototipos de interfaz por voz ejecutados integramente en un Mac, sin enviar audio a la nube.
- Generacion de parches sobre repositorios: la recompensa Patch de 0,8250 permite experimentar con un agente que propone diffs de codigo a partir de un problema descrito. Apto para investigacion sobre reparacion automatica de bugs en proyectos pequenos.
- Investigacion sobre posentrenamiento en Apple Silicon: el repositorio documenta un pipeline reproducible de SFT + GRPO + DPO en MLX, util como referencia metodologica para equipos que quieran replicar RL sobre modelos de 2B en hardware de consumo.
- Evaluacion comparativa de etapas de entrenamiento: la tabla de progresion por etapa permite estudiar el efecto de GRPO y DPO sobre distintas recompensas, incluida la regresion observada en MCP durante GRPO y su recuperacion con DPO.

## Benchmarks y rendimiento

La model card publica recompensas en test held-out por etapa, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Etapa | GUI | MCP | Voice | Patch | D2 Protocol | Composite |
|---|---|---|---|---|---|---|
| Stage 0: base zero-shot | 0,1000 | 0,1000 | 0,1000 | 0,1000 | 0,0000 | 0,0850 |
| Stage 1: LoRA SFT | 0,6750 | 0,9000 | 1,0000 | 0,6500 | 0,0000 | 0,6738 |
| Stage 2: Online GRPO | 0,9250 | 0,5000 | 1,0000 | 0,6500 | 0,0000 | 0,6362 |
| Stage 3: GRPO + DPO | 0,9250 | 1,0000 | 1,0000 | 0,8250 | 0,0000 | 0,7963 |

No se han publicado resultados de benchmarks estandar ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory: no se especifica una cifra concreta. El modelo base es de 2B en 4 bits y el adaptador pesa 61,29 MB; en la practica debe caber en memoria unificada de un Mac con al menos 8 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: ninguna declarada. El entrenamiento se ejecuto en Apple M4 con Metal y MLX.
- Compatibilidad con GPU de consumo: el formato es MLX, por lo que el despliegue natural es Apple Silicon. Para NVIDIA seria necesario convertirlo, y no se documenta el proceso.
- Opciones de despliegue: MLX y `mlx-lm`/`mlx-vlm` (inferidos por el formato y el origen del modelo base). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PenPaper v0.1 (este modelo) | Adaptador LoRA sobre 2B | No disponible | Agente multimodal (GUI, MCP, voz, parches) | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible en la informacion | Vision-lenguaje generalista | No disponible en la informacion | Publico en Hugging Face |
| Qwen3-VL-2B-Instruct-4bit (mlx-community) | 2B, 4 bits | No disponible en la informacion | Vision-lenguaje cuantizado para MLX | No disponible en la informacion | Publico en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Estado experimental: repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-26. No hay evidencia de validacion externa.
- Recompensa D2 Protocol en 0,0000 en todas las etapas: esa capacidad no funciona.
- Regresion en MCP durante GRPO (de 0,9000 a 0,5000) y recuperacion posterior con DPO: el ajuste por RL puede degradar tareas ya aprendidas.
- Se desconoce la licencia del modelo y la del modelo base: no puede asumirse uso comercial sin verificarlo.
- No se documenta el contexto maximo ni el idioma; no se recomienda asumir comportamiento multilingue.
- Al ser un adaptador LoRA sobre una base cuantizada a 4 bits, la calidad puede ser inferior a la de la misma base en precision completa; no hay datos que lo cuantifiquen.
- Riesgo de alucinacion no evaluado: no consta ninguna prueba de veracidad ni de robustez.
- Las metricas son recompensas por tarea definidas por el autor en su propio entorno; no son comparables con benchmarks publicos.
- El despliegue esta ligado a MLX y Apple Silicon salvo conversion manual del adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/curieous/penpaper-v01-qwen3vl-2b-dora
- Modelo base citado en la model card: `mlx-community/Qwen3-VL-2B-Instruct-4bit` (no se ha proporcionado URL directa)
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de codigo) en la informacion disponible.
