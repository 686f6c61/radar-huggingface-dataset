# jk200201/open-glasswing-8b

## Resumen

Open-Glasswing-8B (v1) es un modelo de lenguaje afinado a partir de Qwen/Qwen3-8B (arquitectura transformer densa, 8.190.735.360 parametros) y especializado en ciberseguridad defensiva: analisis de vulnerabilidades CVE y generacion automatica de parches. Lo desarrolla el usuario jk200201 y se distribuye bajo licencia Apache 2.0. Su proposito es actuar como agente local y offline capaz de inspeccionar repositorios privados, identificar vulnerabilidades y proponer correcciones quirurgicas junto con pruebas de regresion, sin enviar datos a servicios en la nube.

El modelo se ha obtenido mediante SFT con LoRA (r=32, alpha=64, 3 epocas, lr=0.00015) sobre trayectorias multi-turno de parcheo de CVE verificadas en sandbox, destiladas del profesor "Inkling 2 Small" (594B MoE con RL). El conjunto de datos consta de 282 conversaciones multi-turno con tool calling, procedentes de CVE de OSV verificados con Modal y sin solapamiento con ByteDance/PatchEval.

Es relevante porque propone un flujo de trabajo completamente local para parchear vulnerabilidades con herramientas como Ollama y una CLI dedicada, evitando el envio de codigo propietario a APIs externas. El soporte de idiomas indicado es unicamente ingles. La longitud de contexto no esta documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M citado en la model card; no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal, 16.4 GB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen/Qwen3-8B y se ha ajustado mediante LoRA SFT con perdida solo en turnos del asistente (assistant-only loss), con rango 32, alpha 64, 3 epocas, tasa de aprendizaje 0.00015 y una train_loss final de 0.4199. El entrenamiento parte de un conjunto de datos de distilacion compuesto por 282 conversaciones multi-turno de parcheo de CVE con llamadas a herramientas, verificadas en un entorno Modal y con un 0% de solapamiento con el benchmark ByteDance/PatchEval.

Las trayectorias proceden de un profesor denominado "Inkling 2 Small", descrito como un MoE de 594B entrenado con RL, y se centran en la generacion de parches minimos y pruebas de regresion. No se documenta la composicion completa del dataset, el numero total de tokens de entrenamiento ni fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles orientada a analisis de seguridad.
- Razonamiento multi-turno para diagnosticar vulnerabilidades CVE.
- Generacion de parches quirurgicos y minimos para corregir codigo vulnerable.
- Generacion de pruebas de regresion asociadas al parche.
- Tool calling / function calling en el flujo agente de parcheo.
- Comportamiento de agente con razonamiento multi-paso (scan, analisis, propuesta de parche).
- Restriccion de diseno: enfoque estrictamente defensivo, orientado a parcheo y no a generacion de exploits ofensivos.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso

- Escaneo y parcheo local de repositorios privados: usando la CLI `open-glasswing` contra un servidor Ollama local, el modelo recorre el codigo, identifica vulnerabilidades y genera parches sin que el codigo salga de la maquina.
- Integracion en CI/CD como GitHub Action: la accion del repositorio puede invocar al modelo para analizar pull requests y proponer correcciones automatizadas antes del merge.
- Auditoria de dependencias y CVE heredados: el modelo ha sido entrenado con trayectorias de parcheo de CVE de OSV, por lo que puede analizar dependencias vulnerables y sugerir actualizaciones o correcciones.
- Asistencia a desarrolladores en revisiones de codigo: dado su soporte de tool calling y razonamiento multi-turno, puede incorporarse como asistente de revision dentro del flujo local.
- Generacion de pruebas de regresion tras un parche: el modelo produce comprobaciones que pueden anadirse a la suite de tests para validar la correccion.
- Despliegue en entornos air-gapped: dado que la model card enfatiza cero claves de API en la nube y operacion 100% offline, es adecuado para organizaciones con restricciones de fuga de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repo principal en safetensors: 16.4 GB en disco; inferencia en precision completa requiere aproximadamente 16-18 GB de VRAM (estimacion habitual para 8B en bf16, no confirmada por el autor).
- Version GGUF Q4_K_M: aproximadamente 5 GB segun la model card, apta para GPUs de consumo con 8-12 GB de VRAM.
- GPU recomendadas: no documentadas por el autor; por tamano son razonables RTX 3090/4090 (24 GB) para fp16 o GPUs de 8-12 GB para Q4_K_M.
- Despliegue soportado: Ollama y llama.cpp via GGUF; no se documentan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-glasswing-8b | 8,19B | no disponible | Parcheo defensivo de CVE | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen3-8B | ~8B | no disponible | Generalista | Apache 2.0 | HF |
| ByteDance/PatchEval (benchmark) | no aplica | no aplica | Evaluacion de parcheo | no disponible | citado como referencia |

No se dispone de comparativas publicadas con otros modelos especializados en parcheo de seguridad.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: sin validacion comunitaria.
- Entrenado solo en ingles; rendimiento en castellano u otros idiomas no garantizado.
- Distilado de un profesor con "Inkling 2 Small" en solo 282 conversaciones: cobertura limitada del espacio de vulnerabilidades.
- Riesgo de alucinacion en codigo y parches no verificados; la model card indica verificacion en sandbox durante el entrenamiento, pero no garantiza la correccion de los parches generados en uso real.
- Diseno estrictamente defensivo: no debe emplearse para generacion de exploits ofensivos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda posibles sesgos y limitaciones de Qwen3-8B.
- Longitud de contexto no documentada; puede ser un factor limitante en repositorios extensos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/jk200201/open-glasswing-8b
- Hugging Face (GGUF): https://huggingface.co/jk200201/open-glasswing-8b-GGUF
- Dataset: https://huggingface.co/datasets/jk200201/open-glasswing-trajectories
- GitHub (CLI y GitHub Action): https://github.com/jenishk20/open-glasswing
- Demo: https://huggingface.co/spaces/jk200201/open-glasswing
- Hosting de modelos para GitHub Copilot (referencia de la busqueda web): https://docs.github.com/en/copilot/reference/ai-models/model-hosting
