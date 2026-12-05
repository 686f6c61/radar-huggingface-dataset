# expedient-ai/CTRL-15B-A2.5B-NPU

## Resumen

CTRL-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 15.002.556.640 parámetros totales y 2.500 millones de parámetros activos por token, derivado de MiniCPM5-15B-A2.5B de OpenBMB y post-entrenado por expedient-ai para responder preguntas sobre historia documentada a partir del registro fechado. Emplea atención completa en todas las capas y una ventana de contexto de 512.000 tokens, lo que lo sitúa en la gama alta de contexto entre los modelos de su tamaño.

La ficha que nos ocupa corresponde a una revisión cuantizada específica para la NPU Hexagon de Qualcomm (SoC Snapdragon X), publicada en formato GGUF con un único fichero Q4_0 de 10,4 GB. Esta variante no es un modelo nuevo: es el mismo checkpoint CTRL-15B-A2.5B empaquetado con los formatos de bloque que implementan los kernels HTP de Hexagon (`q4_0` y `q8_0`), de modo que pueda ejecutarse en hardware de PC con Snapdragon sin GPU dedicada.

Su relevancia actual es doble: por un lado, demuestra la viabilidad de servir un MoE de 15B con 512K de contexto en un equipo con 16 GB de memoria unificada; por otro, el propio autor advierte de que este checkpoint responde peor que su modelo base a las preguntas de conocimiento de Expedient y que será sustituido por un ajuste posterior, conservándose esta revisión como etiqueta histórica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa en todas las capas (28 capas, 2 cabezas KV de 128 dimensiones) |
| Parámetros totales | 15.002.556.640 |
| Parámetros activos | 2.500 millones por token |
| Longitud de contexto | 512.000 tokens (entrenamiento); 32.768 tokens en el ejemplo de despliegue |
| Tipos de cuantización | Q4_0 (mayoría de expertos enrutados y embedding), Q8_0 (atención, compuerta de salida, expertos compartidos, primera capa densa, cabeza de salida y 16 de los 81 tensores de expertos enrutados); familia completa BF16 a 1-bit en el repo GGUF hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero único `CTRL-15B-A2.5B-Q4_0.gguf`, 10,4 GB, con digest en `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B de OpenBMB: un transformer de mezcla de expertos con 15B de parámetros totales y 2,5B activos por token, atención completa en cada una de sus 28 capas y un contexto de 512K tokens. La variante CTRL añade un post-entrenamiento orientado a preguntas sobre historia documentada a partir del registro fechado, con datos y método descritos en la model card del checkpoint principal. El autor cita como materiales de entrenamiento y evaluación Arete y Propaganda_Eval de Nous Research, además de los layouts de cuantización publicados por Unsloth.

La innovación técnica de esta revisión concreta no está en el entrenamiento sino en el empaquetado: se limita a los dos formatos de bloque que los kernels HTP de Hexagon implementan (`q4_0` y `q8_0`, los mismos del backend `ggml-hexagon` de llama.cpp), asignando Q8_0 a todos los tensores que el layout `LB-Q4_K_XL` mantiene a 6 bits o más y Q4_0 al resto. Frente a los pesos BF16 del modelo, la cuantización presenta una divergencia KL de 0,180 en texto mixto y 0,018 en WikiText, con una coincidencia del token más probable del 92,0 % y 93,6 % respectivamente; el GGUF `LB-Q4_K_XL` del mismo tamaño, que usa formatos no ejecutables en la NPU, obtiene 0,161 y 0,012. El modo de razonamiento (etiquetas think) está activado por defecto y puede desactivarse pasando `enable_thinking: false` en los argumentos de la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 512K tokens en el modelo base).
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think) y respuesta directa si se desactiva.
- Respuesta a preguntas sobre historia documentada a partir del registro fechado, el dominio para el que fue post-entrenado.
- Ejecución en NPU Hexagon de Qualcomm mediante el backend `ggml-hexagon` de llama.cpp, con caída automática a CPU para las operaciones no implementadas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de plantilla de chat Jinja (`--jinja`) con parámetros de muestreo recomendados (`--temp 1.0 --top-p 0.95`).
- Capacidades multilingües: no disponible.
- Tool calling, function calling y uso agéntico: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Asistente histórico local en PC Snapdragon: el modelo responde preguntas sobre hechos documentados y fechados ejecutándose íntegramente en la NPU Hexagon de un equipo con 16 GB de memoria unificada, sin GPU dedicada ni conexión a la nube.
- Análisis de documentos largos en el dispositivo: con 512K tokens de contexto en el modelo base y 28 KB por token a f16 (0,9 GB para 32K tokens), permite resumir o interrogar corpus extensos manteniendo todo el material en memoria local.
- Despliegue de bajo consumo en portátiles Windows on Snapdragon: el fichero de 10,4 GB cabe en 16 GB de memoria y deja margen para contexto en configuraciones de 32 GB, lo que habilita inferencia sostenida sin ventilación de GPU.
- Prototipado y evaluación de pipelines MoE en hardware NPU: sirve para medir latencia, consumo y fidelidad de la cuantización Q4_0/Q8_0 frente a BF16 en un entorno real de Snapdragon (el autor aún no ha publicado cifras de velocidad ni potencia).
- Generación de texto conversacional con control de razonamiento: la plantilla de chat permite alternar entre respuestas razonadas (etiquetas think) y respuestas directas según la tarea, útil en asistentes de consulta factual.
- Base para experimentos de cuantización en el backend `ggml-hexagon`: al estar limitado a `q4_0` y `q8_0`, es un banco de pruebas reproducible para comparar layouts y divergencia KL en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta métricas de fidelidad de la cuantización frente a los pesos BF16 del propio modelo (16 × 2.048 tokens por conjunto):

| Métrica | Texto mixto | WikiText |
|---|---|---|
| Divergencia KL (Q4_0 NPU) | 0,180 | 0,018 |
| Coincidencia del token más probable (Q4_0 NPU) | 92,0 % | 93,6 % |
| Divergencia KL (LB-Q4_K_XL, referencia) | 0,161 | 0,012 |

El autor indica que las cifras de velocidad y consumo se añadirán después de ejecutar el build en hardware Snapdragon real; hasta la fecha, esta compilación no se ha probado en dicha plataforma.

## Requisitos de hardware

- VRAM/memoria: 10,4 GB para el fichero Q4_0; el autor indica que funciona en un sistema Snapdragon X con 16 GB de memoria, y que 32 GB dejan margen para contexto largo.
- Coste de contexto: 28 KB por token a f16 (28 capas, 2 cabezas KV de 128 dimensiones); 32K tokens ocupan 0,9 GB.
- GPU recomendadas: no aplica; el destino es la NPU Hexagon (HTP) de Qualcomm. Para otras plataformas, el repo GGUF hermano (`CTRL-15B-A2.5B-GGUF`) cubre de BF16 a 1-bit con formatos estándar de llama.cpp.
- GPU de consumo: no disponible para esta variante; el modelo base de 15B en Q4_0 podría caber en GPUs de consumo con 12-16 GB de VRAM, pero no se aportan datos al respecto.
- Opciones de despliegue: `llama-server` con el backend Hexagon (`--device HTP0 -ngl 99 --jinja`); operaciones no implementadas caen automáticamente a CPU. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; pendientes de medición en hardware Snapdragon.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-15B-A2.5B-NPU (esta ficha) | 15,0B / 2,5B | 512K (modelo base) | GGUF Q4_0/Q8_0 para NPU Hexagon | Apache-2.0 | Hugging Face (expedient-ai) |
| CTRL-15B-A2.5B (BF16) | 15,0B / 2,5B | 512K | safetensors BF16 | Apache-2.0 | Hugging Face (expedient-ai) |
| CTRL-15B-A2.5B-GGUF | 15,0B / 2,5B | 512K | GGUF de BF16 a 1-bit (incluye LB-Q4_K_XL) | Apache-2.0 | Hugging Face (expedient-ai) |
| MiniCPM5-15B-A2.5B | 15,0B / 2,5B | 512K | no disponible | no disponible | Hugging Face (openbmb) |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de fidelidad de cuantización recogidas en la sección anterior.

## Limitaciones y advertencias

- El propio autor advierte de que este checkpoint responde peor que su modelo base a las preguntas de conocimiento de Expedient; será sustituido por un ajuste posterior y esta revisión se conservará como etiqueta.
- El build no se ha ejecutado todavía en hardware Snapdragon: no hay cifras verificadas de velocidad ni de consumo.
- La cuantización introduce degradación medible: divergencia KL de 0,180 en texto mixto y coincidencia del token más probable del 92,0 %, peor que el layout `LB-Q4_K_XL` de referencia (0,161 y 0,012).
- Solo se ejecutan los formatos `q4_0` y `q8_0` en la NPU; las operaciones no implementadas por el backend Hexagon caen a CPU, lo que puede degradar la latencia de forma no uniforme.
- Riesgo de alucinación: no cuantificado en la información disponible; es especialmente relevante en un modelo orientado a preguntas históricas factuales.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera del idioma de entrenamiento.
- Tool calling y uso agéntico: no documentados en esta variante.
- Licencia Apache-2.0, que permite uso comercial; deben respetarse las obligaciones de atribución de la licencia y las de los componentes de terceros citados (OpenBMB, Nous Research, Unsloth, Qualcomm, llama.cpp).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B-NPU
- Pesos BF16 del modelo base: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Repositorio GGUF (BF16 a 1-bit): https://huggingface.co/expedient-ai/CTRL-15B-A2.5B-GGUF
- Modelo original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Backend `ggml-hexagon` de llama.cpp: no disponible (enlace no incluido en la información proporcionada)
