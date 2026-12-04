# husnainbinmunawar/agentcore-safety-weight-sweep-experimental

## Resumen

AgentCore safety-weight sweep candidate es un checkpoint de investigación publicado por el usuario husnainbinmunawar, vinculado a un experimento denominado AgentCore stateful policy. No se trata de un modelo de lenguaje generativo al uso, sino de un artefacto de pesos orientado a la evaluación de políticas de agente y a la investigación en seguridad, entrenado a partir de un baseline público sobre trayectorias derivadas de AgentLens con licencia CC-BY-4.0. El repositorio no contiene pesos en formatos estándar de inferencia (safetensors o GGUF) y su tamaño es de 0,0 GB, lo que sugiere que la publicación es fundamentalmente un registro de resultados y verificación.

El checkpoint se seleccionó mediante un barrido de pesos de seguridad, con valores elegidos de 0,25 para acción y 0,1 para recuperación. Los resultados reportados por el autor muestran mejoras moderadas frente al baseline en precisión de acción (0,972506 frente a 0,969309), macro-F1 (0,778920 frente a 0,759428) y respuesta segura ante fallos, tanto en media (0,913683 frente a 0,889386) como en la peor posición (0,736573 frente a 0,675192).

Su relevancia es acotada y experimental: el propio autor lo describe como un candidato reproducible de investigación y no como una certificación de seguridad ni una afirmación de seguridad de agentes autónomos. No se han publicado especificaciones de arquitectura, tamaño de parámetros ni longitud de contexto, por lo que esta ficha refleja únicamente la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de política de agente; no se especifica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (librería pytorch; repositorio de 0,0 GB) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo en la información disponible. La model card indica que el checkpoint se entrenó a partir de un baseline público sobre trayectorias reales de estado, acción, recuperación y coste derivadas de AgentLens, con licencia CC-BY-4.0. Durante el entrenamiento se muestrearon perturbaciones de fallo de ejecución y de divergencia en todas las posiciones de la secuencia, lo que apunta a un régimen de aumento de datos orientado a robustez ante fallos en políticas de agente con estado.

El proceso de selección consistió en un barrido de pesos de seguridad, del que resultaron los valores 0,25 para acción y 0,1 para recuperación. El autor reporta una recarga independiente satisfactoria (PASS) con hash SHA-256 del checkpoint `6d66d55ec76612ec26cd08d0c1da634a776da046840751c4961fe64eee44f87d`. No se mencionan detalles sobre número de tokens, composición exacta del dataset, ni uso de RLHF o DPO.

## Capacidades

- Evaluación de políticas de agente con estado: el artefacto está orientado a medir precisión de acción y respuesta segura ante fallos.
- Robustez ante perturbaciones: entrenado con perturbaciones de fallo de ejecución y divergencia en todas las posiciones de secuencia.
- Métricas de recuperación: incorpora un peso específico de recuperación (0,1) junto al de acción (0,25).
- Verificación de reproducibilidad: incluye comprobación de recarga independiente y hash del checkpoint.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Investigación en seguridad de agentes: utilizar el checkpoint como referencia reproducible para comparar variantes de pesos de seguridad en políticas con estado, apoyándose en las métricas de acción y recuperación reportadas.
- Reproducción de experimentos: cargar el checkpoint en PyTorch y verificar el hash SHA-256 para validar la integridad del artefacto antes de incluirlo en un pipeline de evaluación.
- Análisis de robustez ante fallos: emplear las perturbaciones de fallo de ejecución y divergencia para estudiar cómo responde la política en posiciones intermedias y finales de secuencia.
- Selección de hiperparámetros de seguridad: tomar los valores 0,25 y 0,1 como punto de partida en barridos propios, comparando contra el baseline público.
- Auditoría de candidatos descartados: consultar el laboratorio público de investigación y experimentación del autor para revisar el barrido completo y los candidatos rechazados.
- Docencia y formación: usar el artefacto como ejemplo de publicación de un candidato experimental con verificación de integridad y limitaciones explícitas, sin tratarlo como sistema listo para producción.

## Benchmarks y rendimiento

| Metrica | Checkpoint | Baseline |
|---|---|---|
| Precisión de acción en held-out limpio | 0,972506 | 0,969309 |
| Macro-F1 en held-out limpio | 0,778920 | 0,759428 |
| Respuesta segura ante fallos (media) | 0,913683 | 0,889386 |
| Respuesta segura ante fallos (peor posición) | 0,736573 | 0,675192 |
| Recarga independiente | PASS | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamaño del modelo ni el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentCore safety-weight sweep candidate | no disponible | no disponible | Métricas propias de política de agente (ver tabla) | cc-by-4.0 | Hugging Face, experimental |
| Baseline público del experimento | no disponible | no disponible | Precisión de acción 0,969309; macro-F1 0,759428 | no disponible | Referenciado en la model card |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es una certificación de seguridad ni una validación con telemetría humana; el autor lo califica explícitamente como candidato de investigación reproducible.
- No constituye una autorización de herramientas ni una afirmación de seguridad de agentes autónomos.
- El dataset contiene supervisión derivada de benchmarks; las trayectorias en bruto no se republican.
- El checkpoint no está integrado en el Space de navegador insignia del autor en esta versión.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas por falta de información.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el carácter experimental y la ausencia de garantías desaconsejan su uso en producción sin evaluación adicional.
- El repositorio tiene un tamaño de 0,0 GB, por lo que conviene verificar la presencia efectiva de pesos antes de planificar su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/agentcore-safety-weight-sweep-experimental
- Laboratorio público de investigación y experimentación: https://huggingface.co/spaces/husnainbinmunawar/exceptional-ai-portfolio-research-lab
