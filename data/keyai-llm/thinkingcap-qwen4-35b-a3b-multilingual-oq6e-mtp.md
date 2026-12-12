# KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ6e-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ6e-mtp es una distribucion cuantizada y optimizada del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por KeyAI-LLM. Se trata de un modelo de lenguaje y vision (image-text-to-text) con arquitectura Mixture of Experts (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. La release esta especificamente orientada a Apple Silicon, empleando el framework MLX y la libreria oMLX para inferencia con memoria unificada.

El modelo combina tres lineas de trabajo: la base ThinkingCap, que reduce la verbosidad de las trazas de razonamiento en torno a un 29% de media manteniendo precision competitiva; un parche permanente a nivel de pesos para corregir la fuga multilingue (caracteres Hanzi y fragmentos de otros alfabetos en salidas no chinas), integrado directamente en lm_head y en las capas de salida MTP mediante regresion Ridge en forma cerrada; y la preservacion de las cabezas nativas de Multi-Token Prediction (MTP) para decodificacion especulativa, con una media de aproximadamente 2,55 tokens borrador aceptados por paso.

La cuantizacion oQ6e, guiada por una importance matrix (imatrix) calibrada sobre tool calling agentico, sintaxis de codigo y espacios de tokens multimodales, busca proteger la precision en tareas de agente y codigo. La licencia es Apache 2.0. El modelo esta pensado para desarrolladores que despliegan inferencia local en hardware Apple con requisitos de razonamiento eficiente y estabilidad multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal (vision + texto), con cabezas MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (aproximado) |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (cuantizacion guiada por imatrix); existen variantes oQ4e en el ecosistema de modelos base |
| Idiomas soportados | 58+ idiomas explicitos en 7 regiones (segun la model card, mediante el parche multilingue); lista detallada no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (pesos cuantizados para Apple Silicon); safetensors no confirmado |
| Libreria | mlx (compatible con oMLX y MLX-VLM) |
| Pipeline | image-text-to-text |
| Modelo base | bottlecapai/ThinkingCap-Qwen4-35B-A3B; Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch; LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE multimodal con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Sobre esa base, ThinkingCap incorpora un ajuste orientado a reducir la verbosidad de las trazas de razonamiento (etiquetas think) sin degradar la precision en tareas complejas. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La release anade dos innovaciones tecnicas destacables. Primero, un parche permanente a nivel de pesos para la fuga multilingue: mediante regresion Ridge en forma cerrada sobre las activaciones ocultas (sin descenso de gradiente), se corrige el desequilibrio del tokenizer de Qwen4 (55.328 tokens Hanzi frente a asignaciones mucho menores para otros alfabetos), integrando el ajuste directamente en output.weight con cero sobrecoste en inferencia. Como la cabeza MTP comparte output.weight, la decodificacion especulativa hereda la misma estabilizacion multilingue. Segundo, se preservan y alinean las cabezas nativas de Multi-Token Prediction para decodificacion especulativa, con una media de aproximadamente 2,55 tokens borrador aceptados por paso. La cuantizacion oQ6e se calibro con imatrix sobre tool calling agentico, sintaxis de codigo y espacios multimodales.

## Capacidades

- Generacion de texto y razonamiento profundo con trazas de pensamiento (etiquetas think) optimizadas en longitud.
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text), con evaluacion en benchmarks como RealWorldQA y ERQA.
- Generacion y comprension de codigo, con soporte para tareas de ingenieria de software (SWE-bench Pro, Terminal-Bench 2.1, DeepSWE).
- Tool calling y function calling, con calibracion de cuantizacion especifica para espacios de tokens de herramientas.
- Capacidades agenticas y razonamiento multi-paso (evaluado en τ²-bench).
- Estabilidad multilingue corregida a nivel de pesos: supresion de caracteres Hanzi residuales, glifos Unicode rotos y filtraciones de ingles en prosa latina (reduccion del 38,5% al 0,0% en pruebas de latin europeo).
- Decodificacion especulativa nativa mediante cabezas MTP.
- Razonamiento eficiente en tokens: reduccion media del 28,9% en tokens de salida frente al modelo base.

## Casos de uso

- Razonamiento agentico local en Mac: el modelo puede ejecutar bucles de agente multi-paso (planificacion, tool calling, verificacion) sobre memoria unificada de Apple Silicon gracias a su decodificacion especulativa MTP y a su bajo numero de parametros activos.
- Asistencia de codigo en produccion: soporta tool calling y esta calibrado con imatrix sobre sintaxis de codigo, lo que permite integrarlo en pipelines de revision, generacion de parches y automatizacion de tareas de terminal.
- Analisis de documentos con imagen: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales para extraccion y resumen.
- Atencion al cliente multilingue: el parche de fuga multilingue elimina la aparicion de caracteres Hanzi y filtraciones de ingles en respuestas en lenguas europeas, lo que lo hace adecuado para conversaciones multi-turno en 58+ idiomas.
- Automatizacion de tareas de ingenieria (terminal y repositorio): los resultados en Terminal-Bench 2.1 y SWE-bench Pro indican idoneidad para agentes que operan sobre entornos de linea de comandos y parcheo de codigo.
- Razonamiento cientifico y matemático asistido: su rendimiento en GPQA-Diamond (84,22% en ThinkingCap) con un 47,4% menos de tokens de salida lo hace util para asistentes de investigacion que necesitan respuestas razonadas con coste de tokens contenido.
- Despliegue en portatiles y estaciones Apple: la cuantizacion oQ6e y la ejecucion zero-copy en memoria unificada permiten inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por BottleCap AI comparando el modelo base Qwen/Qwen4-35B-A3B con ThinkingCap-Qwen4-35B-A3B:

| Benchmark | Precision (base) | Precision (ThinkingCap) | Tokens salida (base) | Tokens salida (ThinkingCap) | Reduccion |
|---|---|---|---|---|---|
| GPQA-Diamond | 86,99 ±1,10 | 84,22 ±1,59 | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88 ±0,63 | 82,14 ±0,53 | 826 | 625 | 24,3% |
| ERQA | 67,19 ±0,84 | 67,05 ±0,78 | 3.798 | 2.780 | 26,8% |
| τ²-bench | 82,30 ±1,23 | 82,40 ±0,94 | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83 ±3,10 | 84,55 ±1,71 | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35 ±9,74 | 84,31 ±14,61 | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07 ±5,32 | 52,21 ±3,64 | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9% | 76,7% | 49.547 | 35.161 | 28,9% |

Comparativa de esfuerzo de razonamiento (extracto):

| Modelo y esfuerzo | Precision | Delta vs base xhigh | Tokens salida medios | Reduccion vs base xhigh |
|---|---|---|---|---|
| Base · xhigh | 77,94% | — | 49.547 | — |
| Base · high | 75,27% | -2,68 pp | 38.945 | 36,9% |

No se han publicado en la informacion disponible resultados de benchmarks especificos de la cuantizacion oQ6e ni del parche multilingue sobre los mismos conjuntos.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon con memoria unificada (zero-copy); no se documentan requisitos para GPU NVIDIA o AMD.
- VRAM/RAM estimada: no disponible de forma explicita; con 35.000 millones de parametros totales en cuantizacion de 6 bits, la huella de pesos ronda los 26-28 GB, por lo que se requiere un Mac con al menos 32 GB de memoria unificada (valor estimado, no confirmado en la model card).
- GPU recomendadas: no aplica en el diseno original; el modelo esta empaquetado para MLX. Para hardware Apple, se recomienda Mac Studio o MacBook Pro con chip M-series de gama alta y 32 GB o mas.
- Cabe en GPU de consumo: no confirmado para NVIDIA; en Apple Silicon, si en equipos con memoria unificada suficiente.
- Opciones de despliegue: MLX, oMLX, MLX-VLM. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; se indica una media de ~2,55 tokens borrador aceptados por paso en decodificacion especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ6e-mtp | 35B (MoE) | ~3B | no disponible | Apache 2.0 | MLX / Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | ~3B | no disponible | no disponible en la informacion | Multiples frameworks |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B (MoE) | ~3B | no disponible | no disponible en la informacion | Multiples frameworks |

No se dispone en la informacion proporcionada de datos de contexto, rendimiento comparado ni licencia de las alternativas mas alla de lo indicado. La comparativa con modelos de otros fabricantes no esta disponible.

## Limitaciones y advertencias

- La cuantizacion oQ6e puede introducir degradaciones de precision no medidas en los benchmarks publicados; estos corresponden al modelo ThinkingCap sin cuantizar.
- El parche multilingue corrige filtraciones a nivel de pesos, pero no se documenta su comportamiento en todos los 58+ idiomas declarados; la lista completa no esta disponible.
- DeepSWE muestra una caida de precision de 59,07% a 52,21% en ThinkingCap, lo que sugiere menor robustez en tareas de ingenieria de software de alta dificultad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad.
- El modelo esta empaquetado exclusivamente para MLX/oMLX; no hay confirmacion de pesos en safetensors o GGUF para otros runtimes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar las condiciones de los modelos base encadenados.
- La fecha de creacion del repositorio (diciembre de 2026) y el ecosistema Qwen4 sugieren que la informacion puede ser prospectiva o no verificable de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/ThinkingCap-Qwen4-35B-A3B-Multilingual-oQ6e-mtp
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Parche multilingue (oQ4e): https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Investigacion y demo interactiva: https://lost.plus/qwen4-lora?lang=en
