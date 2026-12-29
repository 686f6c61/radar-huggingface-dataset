# MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B

## Resumen

CodeSmith DeepSeek 1214 es una variante podada por expertos de DeepSeek V4.1 Flash 1214, un transformer MoE de 280.050.558.064 parametros totales y 16B activos (denominacion A16B). La desarrolla MouseWurX y se publica el 29 de diciembre de 2026 como archivo GGUF para llama.cpp. Parte del cuantizado IQ1_M de ISTA DASLab sobre el modelo original de DeepSeek, publicado el 22 de diciembre de 2026.

El modelo elimina la mitad de los expertos de cada una de las 40 capas: de 384 expertos por capa se conservan 192, seleccionados por frecuencia de activacion y contribucion sobre cinco dominios (codigo, correccion de errores, seguridad, terminal y demostraciones Lean/matematicas). El resultado reduce el peso de 121,0 GB a 63,5 GB, lo que permite ejecutar una ventana de 384 expertos por capa en hardware de consumo con memoria unificada o mixta.

Su relevancia actual es practica: no añade capacidades nuevas, sino que hace operable en local un MoE de escala 280B en un rango de 64 GB, a cambio de sacrificar cobertura general. Es un modelo especializado de codificacion y verificacion formal, no un modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos por capa, 6 activos por token en el modelo original; 192 expertos por capa tras la poda) |
| Parametros totales | 280.050.558.064 |
| Parametros activos | 16B (denominacion A16B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (pesos del modelo); IQ4_NL para el archivo Engram auxiliar del modelo base |
| Idiomas soportados | no disponible (la model card no declara idiomas; el entrenamiento de seleccion de expertos esta en ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (requiere llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y 384 expertos enrutados por capa, de los que 6 se activan por token en el original. MouseWurX no lo entrena: aplica una poda tipo REAP (expert pruning) sobre el cuantizado IQ1_M de ISTA DASLab, que a su vez deriva del DeepSeek V4.1 Flash 1214 original. Se eliminan expertos completos, sin reentrenamiento ni ajuste fino posterior, y los pesos conservados se copian sin modificar del cuantizado de ISTA DASLab.

La seleccion de expertos se hizo contabilizando activaciones sobre cinco conjuntos de datos propios publicos de MouseWurX: lecciones de codigo, correccion de errores, seguridad y CVE, terminal y Lean/matematicas. En cada capa se retuvieron los 192 expertos mas utilizados para esas cinco tareas. Adicionalmente, el modelo necesita un archivo Engram (DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL.gguf, 110,6 GB) que no se ha modificado y se toma directamente de la pagina de ISTA DASLab; se lee de forma progresiva desde SSD y no necesita caber en memoria. No hay datos publicados de tokens de entrenamiento, composicion del dataset ni de ajuste por RLHF/DPO del modelo original en la informacion disponible.

## Capacidades

- Generacion de codigo de produccion, con enfasis en la escritura de implementaciones completas.
- Correccion de errores (bug fixing) sobre bases de codigo existentes.
- Analisis de seguridad y razonamiento sobre vulnerabilidades y CVE.
- Uso de terminal y generacion de comandos de shell.
- Demostraciones formales en Lean y resolucion de problemas matematicos.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Inferencia en llama.cpp con archivos GGUF.

No hay evidencia en la informacion disponible de soporte de vision, audio, tool calling, function calling ni de modo de razonamiento con etiquetas think. Los tags del repositorio no los declaran.

## Casos de uso

- Correccion automatica de fallos en CI: se puede integrar el modelo en un paso de pipeline que reciba logs de test y traces de stack, sugiera un parche y lo proponga como pull request, aprovechando que los expertos retenidos fueron seleccionados precisamente sobre datos de bug fixing.
- Revisiones de seguridad en pull requests: el modelo puede analizar diffs en busca de patrones de vulnerabilidad (inyeccion, desbordamientos, manejo de secretos) porque los expertos retenidos incluyen los mas activados sobre el conjunto de seguridad y CVE de MouseWurX.
- Asistente de terminal en estaciones de trabajo sin GPU de datacenter: con 63,5 GB y la ventana de 192 expertos por capa, encaja en equipos con 64-96 GB de memoria unificada o VRAM mas RAM, lo que permite autocompletar y explicar comandos y scripts de shell en local.
- Generacion de pruebas formales en Lean: es el caso mas especializado; los expertos de Lean/matematicas se conservaron por su uso en demostraciones, por lo que el modelo puede proponer y revisar pruebas en un bucle asistido (proponer tactica, compilar con `lake`, iterar).
- Automatizacion de tareas de refactorizacion acotada: renombrado, extraccion de funciones, migracion de APIs pequenas, con validacion posterior mediante compilador y tests para mitigar el riesgo de alucinacion.
- Formacion y evaluacion de tecnicas de poda de MoE: sirve como referencia reproducible para investigar la relacion entre expertos dominantes por dominio y degradacion de la distribucion de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha medido la divergencia KL (KLD) respecto al modelo completo y que, con la mitad de los expertos eliminados, se espera deriva en la distribucion de siguiente token. Tampoco se publican resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con el modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: 63,5 GB para el archivo IQ1_M del modelo, mas los 110,6 GB del archivo Engram en SSD (lectura parcial, no residente).
- Configuracion tipo: GPU con >=64 GB de VRAM (A100 80 GB, H100 80 GB) o memoria unificada de al menos 64-96 GB.
- En consumer: requerira GPU de 24-48 GB mas RAM del sistema suficiente para volcar expertos, o mac con memoria unificada de 64 GB o mas; no es ejecutable en una RTX 4090 (24 GB) en solitario.
- Opciones de despliegue: llama.cpp (formato GGUF nativo). No se indica compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Los tags incluyen `endpoints_compatible`, lo que sugiere uso via Inference Endpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B (este) | 280B totales, 16B activos, 192 expertos/capa | no disponible | GGUF IQ1_M | MIT | Poda de expertos para codigo y dominios afines |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | 280B originales, 384 expertos/capa | no disponible | GGUF (IQ1_M + Engram IQ4_NL) | no disponible | Cuantizado del original, sin poda; uso general |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 280B originales | no disponible | safetensors (original) | no disponible en la ficha | Referencia de calidad; 121 GB en cuantizado |

## Limitaciones y advertencias

- No se ha medido la divergencia KL respecto al modelo completo; con la mitad de expertos eliminados se espera degradacion en tareas no cubiertas por los cinco dominios usados para la seleccion.
- El modelo esta sesgado hacia sesiones de datos en ingles y hacia cinco dominios; el rendimiento en otros idiomas o en conversacion general puede ser notablemente inferior al modelo base.
- La model card recomienda el archivo completo de ISTA DASLab si se dispone de 121 GB o si el uso es de chat, ciencia o mixto.
- Es un cuantizado IQ1_M de 1 bit sobre pesos de un modelo podado: los errores se acumulan, por lo que la inferencia debe ir acompañada de verificacion (compilador, tests, ejecucion).
- Es un lanzamiento comunitario de MouseWurX, no oficial de DeepSeek ni de ISTA DASLab; no hay garantia de soporte.
- La licencia MIT aplicada al archivo podado no necesariamente cubre las condiciones del modelo original de DeepSeek si estas difieren; no se detalla en la informacion disponible.
- No hay evidencia de soporte de tool calling, agentes o modos de razonamiento; su uso como motor de agentes no esta validado.
- Riesgo de alucinacion presente como en cualquier modelo de la familia; la model card no documenta mitigaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B
- Archivo principal: https://huggingface.co/MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B/resolve/main/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B-63.5GB-IQ1_M.gguf
- Modelo base cuantizado (ISTA DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio Lightsmith: https://github.com/MouseWurX/Lightsmith
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Licencia: https://huggingface.co/MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B/blob/main/LICENSE
- Datasets de seleccion: https://huggingface.co/datasets/MouseWurX/coding-lessons-machine-gradable, https://huggingface.co/datasets/MouseWurX/bug-fix-lessons-machine-gradable, https://huggingface.co/datasets/MouseWurX/security-and-cve-lessons-machine-gradable, https://huggingface.co/datasets/MouseWurX/terminal-lessons-machine-gradable, https://huggingface.co/datasets/MouseWurX/lean-and-math-lessons-machine-gradable
- Historial de subidas: https://huggingface.co/MouseWurX/CodeSmith-DeepSeek-V4.1-Flash-1214-280B-A16B/commits/main
- Referencias arXiv citadas en los tags: arxiv:2609.19969, arxiv:2601.07372, arxiv:2604.18556, arxiv:2605.00649, arxiv:2510.13999
