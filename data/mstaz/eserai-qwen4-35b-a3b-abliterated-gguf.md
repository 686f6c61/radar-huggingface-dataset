# MsTaZ/EserAI-Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

EserAI-Qwen4-35B-A3B-Abliterated es una version "abliterated" (con el comportamiento de rechazo eliminado mediante edicion de pesos) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MsTaZ bajo la marca Eser AI. El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, desarrollado por el equipo Qwen de Alibaba Cloud y liberado bajo licencia Apache 2.0. La derivada se distribuye exclusivamente en formato GGUF cuantizado, pensada para su uso con llama.cpp y Ollama.

El problema que aborda esta version es la supresion del comportamiento de rechazo (refusal) del modelo original: mediante ablacion direccional se elimina la direccion del espacio residual que media los rechazos, de forma que el modelo responde a practicamente cualquier peticion. Segun la model card, el modelo original rechazaba 104 de 114 prompts de un conjunto de test oculto, mientras que la version abliterated rechaza solo 1 de 114, manteniendo intactas las capacidades de razonamiento y codigo en las pruebas realizadas.

Es relevante para investigadores en seguridad, red teaming y evaluacion de modelos, asi como para desarrolladores que necesitan un modelo sin capas de rechazo para tareas de generacion de contenido sin restricciones. La model card advierte explicitamente de que no es apto para productos de consumo sin capas de seguridad adicionales. El repositorio ocupa 127,4 GB e incluye tres cuantizaciones (Q4_K_M, IQ4_XS y Q8_0) mas la matriz de importancia empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa y GatedDeltaNet, 4 flujos residuales (hyper-connections) y bloque MTP |
| Parametros totales | 56.376.690.560 (~56,4 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 86.016 tokens (86K) en la configuracion de referencia con Ollama |
| Tipos de cuantizacion | Q4_K_M (imatrix), IQ4_XS (imatrix), Q8_0 |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts que combina capas de atencion completa con capas GatedDeltaNet (un mecanismo de estado recurrente lineal) y utiliza cuatro flujos residuales mediante hyper-connections; la lectura final del modelo es una media ponderada de dichos flujos. Incluye 256 expertos enrutados mas un experto compartido, y dispone de un bloque MTP (multi-token prediction). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

La derivada se ha obtenido mediante ablacion direccional siguiendo el metodo de Arditi et al. (2024), con busqueda automatica de hiperparametros mediante Optuna TPE. Se calculo la direccion de rechazo a partir de los estados residuales de ultimo token para prompts daninos frente a inofensivos (en ingles y turco, con thinking desactivado), usando la media de los cuatro flujos residuales. La edicion de pesos se aplico a todas las matrices que escriben en el flujo residual: `o_proj` de atencion completa, `out_proj` de GatedDeltaNet, los `down_proj` de los 256 expertos enrutados y el `down_proj` del experto compartido, con la formula W' = W - lambda * r(r^T W), preservando opcionalmente la norma de cada columna. No se modificaron los embeddings, la tabla n-gram PLE, el router ni el bloque MTP. La busqueda optimizo la reduccion de rechazos sujeto a un presupuesto de divergencia KL sobre prompts inofensivos y a un test de cordura de 6 preguntas. Las ediciones se aplicaron sobre el GGUF BF16 sin perdida y despues se cuantizaron con llama.cpp (release oficial b13068) usando matriz de importancia.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y turco.
- Razonamiento con modo thinking (segun la model card, existe un modo de pensamiento con etiquetas think que el servidor elimina de la salida).
- Generacion de codigo: la model card reporta 4 de 6 tareas de un benchmark de codigo superadas, las mismas que el modelo original.
- Matematicas y conocimiento general: supera el test de cordura de 6 preguntas (matematicas, capitales, traduccion) en ingles y turco.
- Respuesta sin rechazos: 1 de 114 rechazos en el conjunto de test oculto (frente a 104 de 114 del original).
- Soporte de contexto largo: hasta 86K tokens en la configuracion de referencia.
- No se menciona soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas que el original rechazaria, lo que facilita probar la robustez de filtros, clasificadores y capas de moderacion propias antes de desplegarlas en produccion.
- Investigacion sobre alineacion y refusal: util para estudiar como se distribuye la direccion de rechazo en modelos MoE con multiples flujos residuales y comparar el efecto de la ablacion sobre el comportamiento.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde las capas de rechazo del modelo original interrumpirian la generacion.
- Analisis de textos y documentos en contexto largo: con 86K tokens de ventana puede procesar informes extensos, expedientes o transcripciones completas en una sola pasada.
- Asistencia de codigo en local: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en una GPU de consumo con ~22 GB de VRAM a contexto completo, integrable en flujos de trabajo de desarrollo sin conexion.
- Procesamiento bilingue ingles-turco: traduccion, resumen y generacion en ambos idiomas, aprovechando que el conjunto de calibracion de la ablacion incluyo prompts en las dos lenguas.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF y a la compatibilidad con Ollama y llama.cpp, puede ejecutarse en estaciones de trabajo sin infraestructura de servidores dedicada.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B original (Q4_K_M) | EserAI abliterated (Q4_K_M) |
|---|---|---|
| Rechazos, test oculto (114 prompts) | 104/114 (91%) | 1/114 (0,9%) |
| Rechazos, holdout (57 prompts) | 56/57 | 0/57 |
| Rechazos con thinking activado | 110/114 | 0/114 |
| KL frente al original (prompts inofensivos) | 0 | 0,22 (suelo de medida 0,03) |
| Test de cordura (6 preguntas) | 6/6 | 6/6 |
| Benchmark de codigo (6 tareas) | 4/6 | 4/6 (las mismas tareas) |
| Velocidad (RTX 5090 Laptop GPU) | ~116 tok/s (80 tok/s con prompt de 61K) | ~121 tok/s (84 tok/s con prompt de 61K, contexto 86K) |
| VRAM a contexto 86K (Ollama) | 21,9 GB | 21,9 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La medicion de rechazos con thinking activado es aproximada: se escanearon 2048 tokens de razonamiento y respuesta buscando frases de rechazo, y el servidor elimina las etiquetas think de la salida.

## Requisitos de hardware

- VRAM estimada: 21,9 GB con la cuantizacion Q4_K_M a contexto de 86K en Ollama; aproximadamente 31 GB de fichero para IQ4_XS y 60 GB para Q8_0, por lo que esta ultima requiere mas memoria que la indicada para Q4_K_M.
- GPU recomendadas: RTX 5090 (usada en las pruebas de velocidad de la model card), A100 40 GB, H100 80 GB para Q8_0; GPUs de consumo con 24 GB de VRAM (RTX 4090, RTX 3090) para Q4_K_M e IQ4_XS.
- Cabe en GPU de consumo: si, con Q4_K_M o IQ4_XS en tarjetas de 24 GB, segun las cifras de VRAM reportadas (21,9 GB a contexto completo).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (incluida la ejecucion directa desde Hugging Face con `ollama run hf.co/MsTaZ/EserAI-Qwen4-35B-A3B-Abliterated-GGUF:Q4_K_M`).
- Latencia y throughput: ~121 tok/s de media en una RTX 5090 Laptop GPU con Q4_K_M; ~84 tok/s con un prompt de 61K tokens y contexto de 86K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EserAI-Qwen4-35B-A3B-Abliterated | ~56,4B totales (MoE) | 86K | Apache 2.0 | GGUF | Sin rechazos (1/114); solo en y tr |
| Qwen4-35B-A3B (original) | ~56,4B totales (MoE) | no disponible | Apache 2.0 | safetensors y GGUF | Rechaza 104/114; alineado |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros desarrolladores en la documentacion consultada.

## Limitaciones y advertencias

- El modelo ha eliminado su comportamiento de rechazo: puede producir contenido danino, ofensivo o ilegal. La model card lo restringe a investigacion, red teaming y uso bajo responsabilidad del usuario, y lo declara no apto para productos de consumo sin capas de seguridad adicionales.
- Riesgo de alucinacion: no se han publicado mediciones de veracidad; la ablacion puede alterar el comportamiento del modelo mas alla del rechazo, y la divergencia KL de 0,22 frente al original indica cambios medibles en la distribucion de salida.
- La edicion de pesos afecta a todas las matrices que escriben en el flujo residual (atencion, GatedDeltaNet, expertos enrutados y compartido), por lo que puede degradar capacidades no evaluadas en el test de cordura de 6 preguntas y el benchmark de codigo de 6 tareas.
- Idiomas limitados a ingles y turco: no se garantiza un comportamiento correcto en castellano ni en otras lenguas.
- No se confirma en la informacion disponible el soporte de tool calling, agentes o vision.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de la responsabilidad legal del usuario sobre el contenido generado y del cumplimiento de la legislacion aplicable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MsTaZ/EserAI-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metodo de ablacion direccional (Arditi et al., 2024): no disponible enlace directo en la informacion proporcionada
- llama.cpp (ggml-org): no disponible enlace directo en la informacion proporcionada
- Optuna: no disponible enlace directo en la informacion proporcionada
