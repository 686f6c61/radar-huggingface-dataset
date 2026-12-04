# Gabbotampo/qwen3-QWSE-E17-deepseek-8b-uncensored

## Resumen

qwen3-QWSE-E17-deepseek-8b-uncensored es un modelo derivado de Qwen3-8B obtenido mediante edicion en el espacio de pesos (weight-space editing) en forma cerrada, sin entrenamiento adicional. Lo publica el autor independiente Gabbotampo como resultado distribuible del estudio QWSE, un trabajo que busca mejorar un modelo local de programacion en un portatil mediante interpolaciones y proyecciones aplicadas directamente sobre los pesos. El modelo combina los pesos de Qwen3-8B (BF16) con los de DeepSeek-R1-0528-Qwen3-8B (BF16, MIT) mediante una interpolacion lineal ponderada, y posteriormente reaplica la abliteracion del modelo de partida Huihui-Qwen3-8B-abliterated-v2 para mantener el comportamiento sin censura.

La relevancia del modelo es metodologica mas que de rendimiento: demuestra que es posible modificar un modelo de 8.190 millones de parametros sin reentrenar, con un script de forma cerrada, y distribuir el resultado cuantizado en Q4_K_M (5.027.779.616 bytes) listo para llama.cpp, Ollama y Unsloth. La arquitectura, tamano y velocidad son identicos a los del modelo de partida, por lo que se ejecuta en el mismo hardware.

Las ganancias medidas son modestas y el propio autor las califica como pequenas y sobre muestras reducidas: una mejora de 1 punto en coding-v1 (20 a 21 de 32), 1 en coding-v2 (55 a 56 de 96) y 1 en HumanEval held-out (101 a 102 de 123), con una reduccion del tiempo de razonamiento en coding-v1 de 290 a 228 minutos. El beneficio practico principal es un pensamiento mas corto con la misma precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos editados en espacio de pesos |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k verificados en iGPU de 7 CU (recuperacion de 3 codigos plantados); contexto nativo de Qwen3-8B no confirmado en la informacion |
| Tipos de cuantizacion | Q4_K_M (unica publicada, con importance matrix) |
| Idiomas soportados | no disponible (fidelidad de idioma de respuesta 10/10 en las pruebas del estudio) |
| Licencia | apache-2.0-and-mit (Apache-2.0 de Qwen3-8B y del modelo abliterado; MIT de DeepSeek-R1-0528-Qwen3-8B) |
| Formato de pesos | GGUF (qwen3-QWSE-E17-deepseek-8b-uncensored.Q4_K_M.gguf); safetensors como origen del calculo |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-8B, un transformer decoder-only denso de 8.190 millones de parametros. No hay entrenamiento: la receta aplica una interpolacion lineal en el espacio de pesos entre los parametros de Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218, BF16) y los de DeepSeek-R1-0528-Qwen3-8B (commit 6e8885a6ff5c1dc5201574c8fd700323f23c25fa, BF16, MIT), segun la formula W = P(I + 0.15 (D - I)), donde I es el modelo inicial, D el donante y P = I - r rᵀ una proyeccion que reaplica la abliteracion del modelo de partida Huihui-Qwen3-8B-abliterated-v2, eliminando una direccion r de cada escritor residual.

Tras la edicion, el modelo se cuantiza una sola vez a Q4_K_M con una importance matrix calculada sobre texto de calibracion disjunto de todos los benchmarks del estudio. El resultado conserva exactamente la misma arquitectura, tamano y velocidad que el modelo de partida. El repositorio incluye un MANIFEST.json con el registro de construccion (entradas, lambda, direccion, importance matrix y cambio por tensor) y documentacion de reproducibilidad para reconstruir el fichero byte a byte.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think en la plantilla ChatML de Qwen3 (el fichero GGUF no incluye plantilla de chat; debe aportarse externamente).
- Programacion: el estudio evalua coding-v1, coding-v2 y HumanEval held-out, con mejoras marginales sobre el modelo de partida.
- Recuperacion de contexto largo: 32k tokens verificados en una iGPU de 7 CU con recuperacion de tres codigos plantados.
- Comportamiento sin censura (abliterated) heredado del modelo de partida, con la direccion de rechazo proyectada fuera de los escritores residuales.
- Fidelidad de idioma de respuesta: 10/10 en las pruebas del estudio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Evaluacion de metodos de edicion de pesos: el modelo sirve como artefacto reproducible para investigadores que quieran verificar la receta QWSE, comparar interpolaciones con donantes distintos o auditar el MANIFEST.json y reconstruir el fichero byte a byte.
- Asistencia de programacion en portatil: con 8.190 millones de parametros en Q4_K_M (5,0 GB) se puede ejecutar en un portatil con iGPU o GPU consumer, usando el modo thinking para tareas de codigo donde el tiempo de razonamiento reducido (228 frente a 290 minutos en coding-v1) importa.
- Despliegue local con Ollama: el fichero GGUF se carga con una plantilla ChatML de Qwen3 y los parametros de muestreo recomendados (temperatura 0,6, top-p 0,95, top-k 20), adecuado para entornos de desarrollo sin conexion.
- Investigacion sobre abliteracion: al reaplicar la proyeccion P = I - r rᵀ, el modelo es un caso de estudio para medir como la eliminacion de la direccion de rechazo interactua con la interpolacion de pesos de otro modelo.
- Procesamiento de documentos largos en local: con 32k tokens de contexto verificados, puede resumir o extraer informacion de documentos tecnicos en una maquina sin GPU dedicada.
- Prototipado de pipelines con llama.cpp o Unsloth: al ser compatible con el ecosistema estandar de Qwen3, se puede integrar en pipelines existentes sin cambios de codigo, sustituyendo el GGUF del modelo base.
- Pruebas de robustez y sesgo: util para estudiar el efecto de la edicion de pesos sobre sesgos y comportamientos de rechazo en un modelo sin censura, comparandolo con el modelo de partida.

## Benchmarks y rendimiento

Resultados publicados por el autor en el estudio QWSE (portatil Ryzen 7 4800H, suites congeladas del estudio):

| Benchmark | Original (Huihui Qwen3-8B abliterated v2) | E17 |
|---|---:|---:|
| coding-v1, thinking (2 semillas, de 32) | 20 | 21 |
| coding-v2 (greedy + 2 semillas muestreadas, de 96) | 55 | 56 |
| HumanEval held-out (de 123) | 101 | 102 |
| Tiempo de thinking en coding-v1 | 290 min | 228 min |
| Fidelidad de idioma de respuesta | 10/10 | 10/10 |
| Contexto maximo en iGPU de 7 CU (3 codigos recuperados) | 32k | 32k |

El propio autor senala que las diferencias son pequenas y las muestras reducidas, y que E17 se situa entre el original y el E16 del estudio (donante Nemotron, no distribuible) en todas las pruebas. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para el fichero Q4_K_M, mas overhead de contexto KV; con 32k tokens de contexto en Qwen3-8B el KV cache anade varios GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo en Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas; verificado en una iGPU de 7 CU (Ryzen 7 4800H) con contexto de 32k.
- Opciones de despliegue: llama.cpp, Ollama (con plantilla ChatML de Qwen3), Unsloth; el autor no menciona vLLM ni TGI para este fichero GGUF.
- Latencia y throughput: no disponibles como cifras absolutas; el estudio reporta tiempos agregados de thinking en coding-v1 (228 minutos en el portatil de referencia para la suite completa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3-QWSE-E17-deepseek-8b-uncensored | 8,19B | 32k verificados | Apache-2.0 + MIT | GGUF Q4_K_M | Edicion de pesos sin entrenamiento; sin censura |
| Huihui-Qwen3-8B-abliterated-v2 | 8,19B | no disponible | no disponible | safetensors/GGUF | Modelo de partida; ligeramente inferior en las suites del estudio |
| Qwen/Qwen3-8B | 8,19B | no disponible | Apache-2.0 | safetensors/GGUF | Base original con censura y alineamiento estandar |
| DeepSeek-R1-0528-Qwen3-8B | 8,19B | no disponible | MIT | safetensors | Donante de la interpolacion; orientado a razonamiento |

## Limitaciones y advertencias

- Las mejoras medidas son de 1 punto sobre muestras pequenas (32, 96 y 123 ejemplos) y pueden no ser estadisticamente significativas; el autor lo reconoce explicitamente.
- El modelo es abliterated (sin censura): puede generar contenido que otros modelos rechazan, con riesgo de sesgos, contenido danino o respuestas inapropiadas en produccion.
- Riesgo de alucinacion inherente a un modelo de 8B sin entrenamiento de alineamiento adicional; no se han publicado evaluaciones de factualidad.
- El fichero GGUF no incluye plantilla de chat; debe aportarse la plantilla ChatML de Qwen3 manualmente, lo que puede provocar comportamientos incorrectos si se omite.
- Idiomas soportados no documentados; la fidelidad de idioma se midio solo en las pruebas del estudio (10/10), sin detalle de que idiomas.
- Tool calling, capacidades de agente y multilingues no estan documentadas; no asumir su funcionamiento en produccion.
- Licencia compuesta Apache-2.0 y MIT: es necesario revisar ambos textos incluidos y las obligaciones de atribucion antes de uso comercial.
- El contexto nativo de Qwen3-8B no se confirma en la informacion; solo estan verificados 32k en el hardware del estudio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Gabbotampo/qwen3-QWSE-E17-deepseek-8b-uncensored
- Repositorio del estudio QWSE: https://github.com/Gabbotampo/qwse
- Paper (PDF): paper/QWSE_paper_en.pdf dentro del repositorio
- Documentacion de reproducibilidad: docs/REPRODUCIBILITY.md dentro del repositorio
- Zenodo (DOI): https://doi.org/10.5281/zenodo.24843949
- Licencia Apache-2.0: https://huggingface.co/Gabbotampo/qwen3-QWSE-E17-deepseek-8b-uncensored/blob/main/LICENSE-Apache-2.0
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo de partida abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Donante DeepSeek-R1-0528-Qwen3-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
