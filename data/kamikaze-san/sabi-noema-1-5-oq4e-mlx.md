# kamikaze-san/sabi-noema-1.5-oQ4e-mlx

## Resumen

Sabi-Noema-1.5 oQ4e MLX es una cuantización de 4 bits en formato MLX del modelo sabicap/sabi-noema-1.5, un fine-tune de Qwen3.8-27B con el adaptador LoopRes (arXiv 2611.31094), preparada por kamikaze-san para ejecución en Apple Silicon. El repositorio reduce el peso de 51-55 GB a 15,5 GB mediante cuantización afín de 4 bits (grupo 64) con 161 módulos sensibles mantenidos a 5 o 6 bits, seleccionados mediante una matriz de importancia calculada sobre 128 muestras de código y multilingües (esquema oMLX oQ4e).

El punto crítico del modelo es que LoopRes hace que las capas 16-47 se ejecuten dos veces (R=2). Un cargador MLX estándar (mlx-lm, oMLX, LM Studio) no reconoce el bucle y ejecuta los pesos como un Qwen3.5 normal con el bucle desactivado: carga y genera, pero no es el modelo Sabi. Para ejecutarlo correctamente hace falta un motor con soporte de LoopRes, como el fork Splash de kamikaze-san o llama.cpp con el parche de los autores.

La relevancia práctica es que permite ejecutar un modelo de 27B con bucle recurrente en equipos Apple Silicon de gama alta (M4 Pro de 48 GB) a 34,3 tok/s de decodificación con especulación DFlash2, con una fidelidad frente al Q8_0 oficial (KL medio 0,121) equivalente a la del Q4_K_M oficial (0,146) pero 1,1 GB más pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (Qwen3.8-27B) con bucle LoopRes en capas 16-47 (R=2) |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; el modelo base se denomina Qwen3.8-27B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se han probado prompts de hasta 8.192 tokens) |
| Tipos de cuantizacion | MLX 4-bit afín, grupo 64; 161 módulos sensibles a 5 o 6 bits (oQ4e) |
| Idiomas soportados | No disponible (la matriz de importancia se calculó con muestras de código y multilingües) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más `loopres_adapter/adapter.safetensors` y `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.8-27B que incorpora LoopRes, un mecanismo de recurrencia por el que las capas 16 a 47 se aplican dos veces (R=2). El adaptador de enrutamiento del bucle se incluye sin modificar en `loopres_adapter/`. La cuantización se generó con el esquema oMLX oQ4e: pesos afines de 4 bits con tamaño de grupo 64, excepto 161 módulos sensibles que conservan 5 o 6 bits, elegidos a partir de una matriz de importancia sobre 128 muestras de código y multilingües; el informe `oq_imatrix_report.json` lista dichos módulos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta ficha es la cuantización selectiva por importancia y el requisito de un motor que ejecute el bucle: el fork Splash con LoopRes o llama.cpp con el parche de los autores. El efecto medido del bucle dentro de MLX con este checkpoint es KL(R=2 || R=1) de 0,077 de media.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y modo de pensamiento: la evaluación de la cuantización incluye secuencias de razonamiento; la model card no detalla etiquetas think ni modo thinking explícito.
- Generación de código: la matriz de importancia y la evaluación KL cubren código.
- Uso de herramientas (tool use / function calling): incluido en la evaluación de fidelidad de la cuantización.
- Contexto largo: se han medido prompts de hasta 8.192 tokens; la longitud máxima de contexto no está indicada.
- Capacidades multilingües: no detalladas; las muestras de calibración incluyen contenido multilingüe.
- Ejecución en Apple Silicon mediante MLX, con decodificación especulativa DFlash2 en el fork Splash.
- No se mencionan capacidades de visión, audio ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en un equipo Apple Silicon de 48 GB gracias a sus 15,5 GB de pesos y a la plantilla de chat incluida, sin depender de la nube.
- Generación de código en local: la cuantización conserva fidelidad en la categoría de código (KL medio 0,016 frente al Q8_0 oficial) y soporta tool use, lo que permite integrarlo en flujos de autocompletado y revisión de código en el propio portátil.
- Razonamiento con contexto largo: con prompts de hasta 8.192 tokens medidos y un prefill de unos 162-165 tok/s en M4 Pro, es adecuado para analizar documentos extensos o registros de conversación.
- Agentes con llamada a herramientas: la evaluación incluye tool use con KL medio 0,015, por lo que puede usarse como planificador que invoca APIs o funciones locales.
- Experimentación con arquitecturas recurrentes: investigadores que quieran reproducir el efecto del bucle LoopRes (KL(R=2 || R=1) = 0,077) pueden usar este checkpoint en el fork Splash sin necesitar 51-55 GB de memoria.
- Servidor de inferencia local con especulación: el fork Splash permite servir el modelo con `./splash serve --model <carpeta> --loop-adapter <carpeta>/loopres_adapter` a 34,3 tok/s de media en M4 Pro, útil para prototipos de aplicaciones en red local.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el informe de matriz de importancia y datos KL frente al Q8_0, lo que lo hace útil como referencia para estudiar cuantización selectiva en MLX.

## Benchmarks y rendimiento

Rendimiento medido en un M4 Pro (GPU de 20 núcleos, 48 GB) con el fork Splash y especulación DFlash2:

| Metrica | Valor |
|---|---|
| Decodificación (3 prompts x 900 tokens) | 32,8-35,3 tok/s (media 34,3), unos 4,0 tokens por paso, aceptación 0,51-0,52 |
| Decodificación sin especulación | 9-10 tok/s |
| Prefill (2.048-8.192 tokens) | unos 162-165 tok/s (prompt de 8.192 tokens: 50 s) |
| Referencia con el bucle desactivado (una pasada) | prefill unos 330-355 tok/s, decodificación unos 59 tok/s (ejecución anterior al cambio de router) |

Fidelidad frente al Q8_0 oficial (KL por token, 25.406 posiciones on-policy sobre 126 secuencias, probabilidades logarítmicas de vocabulario completo):

| Candidato | Tamano | KL medio | Mediana | Percentil 99 | Acuerdo top-1 |
|---|---|---|---|---|---|
| Q4_K_M oficial | 16,6 GB | 0,146 | 0,0028 | 3,17 | 94,3% |
| Este modelo (oQ4e, MLX) | 15,5 GB | 0,121 | 0,0037 | 2,13 | 93,4% |

KL medio por categoría (Q4_K_M / oQ4e): chat 0,023 / 0,028; código 0,018 / 0,016; contexto largo 0,62 / 0,49; razonamiento 0,015 / 0,023; tool use 0,014 / 0,015. Los prompts de contexto largo concentran la mayor parte de la media en ambos casos (8 secuencias); la mediana por token apenas se altera (0,003-0,004). Las dos cuantizaciones no son distinguibles en esta prueba (los intervalos bootstrap se solapan) y esta es 1,1 GB más pequeña.

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 15,5 GB de pesos en 4 bits, más overhead de contexto y del adaptador LoopRes; el modelo base en BF16 ocupaba 51-55 GB.
- GPU recomendadas: Apple Silicon de gama alta; las mediciones se hicieron en un M4 Pro con GPU de 20 núcleos y 48 GB de memoria unificada.
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA/AMD porque el formato es MLX; en Apple Silicon cabe en equipos con al menos 24-32 GB de memoria unificada (estimación basada en el tamaño de los pesos, no medida).
- Opciones de despliegue: fork Splash con LoopRes (`https://github.com/kamikaze-san/splash/tree/sabi-loopres`, no fusionado en upstream) mediante `./splash serve --model <carpeta> --loop-adapter <carpeta>/loopres_adapter`; llama.cpp con el parche de los autores y los GGUF oficiales (sabicap/sabi-noema-1.5-GGUF). Los cargadores MLX estándar (mlx-lm, oMLX, LM Studio) cargan los pesos pero desactivan el bucle.
- Latencia y throughput: 34,3 tok/s de decodificación con especulación DFlash2 y 9-10 tok/s sin ella; prefill de unos 162-165 tok/s; las ejecuciones con el mismo binario varían entre un 4% y un 8%.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema-1.5 oQ4e MLX (este) | 15,5 GB | No disponible | KL medio 0,121 frente a Q8_0; 34,3 tok/s en M4 Pro con especulación | Apache-2.0 | Hugging Face, requiere motor con LoopRes |
| Sabi-Noema-1.5 Q4_K_M oficial (GGUF) | 16,6 GB | No disponible | KL medio 0,146 frente a Q8_0 | Apache-2.0 | Hugging Face, llama.cpp con parche de los autores |
| Sabi-Noema-1.5 Q8_0 oficial (GGUF) | No disponible | No disponible | Referencia de fidelidad | Apache-2.0 | Hugging Face, llama.cpp con parche de los autores |
| Sabi-Noema-1.5 base (BF16) | 51-55 GB | No disponible | No disponible | Apache-2.0 | Hugging Face (sabicap/sabi-noema-1.5) |

## Limitaciones y advertencias

- El bucle LoopRes solo funciona en motores que lo soportan: con mlx-lm, oMLX o LM Studio los pesos se ejecutan como un Qwen3.5 normal sin el bucle, lo que cambia el comportamiento del modelo (KL(R=2 || R=1) = 0,077).
- El fork Splash con LoopRes no está fusionado en upstream (discusión abierta en incoai/splash#1316); su mantenimiento no está garantizado.
- La evaluación de fidelidad es solo KL con teacher forcing: no hay afirmaciones sobre la calidad de muestreo.
- La referencia es el Q8_0 oficial, no los pesos BF16, y la fila oQ4e compara MLX contra llama.cpp, por lo que incluye diferencias de implementación entre motores.
- Los prompts de contexto largo concentran la mayor parte del error KL (0,49-0,62 de media en esa categoría frente a 0,014-0,028 en el resto).
- Los datos de rendimiento son de una sola ejecución informados por el servidor, con variación del 4-8% entre ejecuciones con el mismo binario.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud máxima de contexto.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el adaptador proceden de terceros (sabicap y autores de arXiv 2611.31094) y conviene verificar sus condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamikaze-san/sabi-noema-1.5-oQ4e-mlx
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- GGUF oficiales: sabicap/sabi-noema-1.5-GGUF
- Fork Splash con LoopRes: https://github.com/kamikaze-san/splash/tree/sabi-loopres
- Discusión upstream de Splash: https://github.com/incoai/splash/issues/1316
- Primer port de LoopRes para Splash en M1/M2: paperniuk/splash#183
- Paper LoopRes: arXiv 2611.31094
