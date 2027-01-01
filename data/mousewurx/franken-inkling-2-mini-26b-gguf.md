# MouseWurX/Franken-Inkling-2-Mini-26B-GGUF

## Resumen

Franken-Inkling-2-Mini-26B-GGUF es una cuantización GGUF de precisión mixta ("franken") del modelo Thinking Machines Inkling-2-Mini, un transformer de mezcla de expertos (MoE) de 26.070.390.272 parámetros. Lo publica MouseWurX y no es una release oficial de Thinking Machines: el autor reunió fragmentos ya cuantizados por terceros (Xylolabs, Unsloth) y los ensambló sin recuantizar, eligiendo el nivel de compresión de cada parte.

El objetivo declarado es ocupar un hueco de tamaño concreto: 10,3 GB, por debajo del IQ3_XXS estándar de Xylolabs (11,66 GB), para equipos donde "el siguiente tamaño no cabe". Según la model card, el autor corrige la orientación de los datos y no su contenido: atribuye el trabajo de cuantización a Xylolabs (6,9 GB de su IQ3_XXS) y a Unsloth (3,4 GB de su Q2_K_XL).

Es relevante ahora porque ilustra una práctica creciente en el ecosistema GGUF: componer modelos híbridos de precisión mixta a partir de cuantizaciones existentes para optimizar la relación tamaño/error, distribuidos solo en texto, compatible con llama.cpp/llama-server y licencia Apache-2.0 según la información del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), etiquetado como "moe" en la model card; detalles de capas no disponibles |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor usado en el comando de referencia de la model card) |
| Tipos de cuantizacion | GGUF con precisión mixta: IQ3_XXS nominal, con bloques IQ3_XXS (Xylolabs) y Q2_K_XL (Unsloth) para expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único archivo de 10,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 26.070.390.272 parámetros totales, etiquetado como "MOE" en la model card. No se provide información en el material disponible sobre número de capas, expertos, dimensión oculta, datos de preentrenamiento, corpus, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. La model card confirma que el modelo es solo texto (etiqueta "Text Only").

En cuanto a la construcción de esta cuantización: no es entrenamiento, sino ensamblaje. El autor ejecutó pruebas para determinar qué partes toleran mayor compresión, eligió un tamaño para cada una, descargó únicamente esos fragmentos y los unió en menos de dos minutos. Los bloques provienen de cuantizaciones finalizadas de terceros: 6,9 GB de IQ3_XXS de Xylolabs y 3,4 GB de Q2_K_XL de Unsloth. El autor indica que no cuantizó nada por su cuenta y que la contribución propia es la elección de qué parte va en qué sitio. También advierte que la etiqueta del nombre es la más cercana estándar y que cada bloque interno conserva su propio tamaño.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Razonamiento con modo thinking: la model card usa etiquetas think en el modelo original; el archivo está orientado a modelos de razonamiento ("reasoning" en tags).
- Llamada a herramientas (tool calling): evaluado en la propia model card, con 89% de coincidencia next-token en la categoría de tool calls.
- Codificación (95%), matemáticas (91%), ciencia (91%), medicina (92%) y conocimiento general/Wikipedia (88%), según las pruebas del autor frente al modelo completo.
- Ejecución local mediante llama.cpp / llama-server con soporte de plantilla Jinja (`--jinja`).
- Capacidades de agente multi-paso y function calling específicas más allá de lo listado: no disponible.
- Multilingüismo: no disponible (idiomas no publicados).
- Visión, audio u otras modalidades: no disponibles; el modelo es solo texto.

## Casos de uso

- Asistente de razonamiento en equipos con VRAM o RAM restringida: con 10,3 GB, el modelo cabe en GPUs de 12 GB y en muchos portátiles con suficiente RAM en modo CPU. Es utilizable para tareas de análisis paso a paso y depuración de problemas técnicos donde no se quiera levantar una maquinaria de mayor tamaño.
- Integración en pipelines de CI/CD como revisor de código: la cobertura del 95% en muestras de código y el soporte de tool calling permiten usarlo como validador de cambios o generador de tests, siempre con guardrails por la compresión agresiva.
- Automatización de consultas sobre documentación interna (RAG de tamaño medio): con contexto de 16.384 tokens puede indexar y resumir fragmentos de documentación en un entorno local sin salida a la nube.
- Despliegue de agentes personales en portátiles: llama-server con `--jinja` y `--ngl 99` funciona con tarjetas de ~12 GB; para portátiles con 6 GB el autor recomienda usar CPU (`--device none`), aceptando latencia mayor.
- Punto de partida para cuantización adicional en entornos embebidos: el archivo GGUF puede recuantizarse o paralelizarse si en el futuro se necesita un tamaño aún menor, manteniendo la licencia Apache-2.0.
- Uso de laboratorio para evaluar cuantizaciones mixtas: el autor publica el plan y el programa de unión en la carpeta `make/`, útil para reproducir el método o adaptarlo a otros modelos MoE.
- Chat local de baja latencia sin GPU dedicada: en CPU el modelo funciona (el autor lo probó así en un equipo con tarjeta de 6 GB sin integración), aunque la tarea de 51 minutos de pruebas sugiere velocidad limitada.

## Benchmarks y rendimiento

Los resultados provienen de la comparativa del propio autor en la model card. Las métricas son: porcentaje de acierto next-token frente al modelo completo (mayor es mejor) y error KL divergence frente al modelo completo (menor es mejor). Pruebas sobre textos cortos: seis piezas de 80 a 100 palabras por categoría, por lo que el autor advierte que diferencias de uno o dos puntos tienen poco significado.

| Archivo | GB | Wikipedia | Código | Medicina | Ciencia | Matemáticas | Tool calls | Error (KL, 6 categorías) |
|---|---|---|---|---|---|---|---|---|
| ISTA-DASLab Q2_K_XL | 9,79 | 85% | 95% | 90% | 88% | 90% | 84% | 0,074 |
| Franken 10.3GB-IQ3_XXS (este modelo) | 10,29 | 88% | 95% | 92% | 91% | 91% | 89% | 0,042 |
| bartowski IQ2_XXS | 10,32 | 86% | 93% | 89% | 87% | 89% | 88% | 0,072 |
| ISTA-DASLab IQ3_XXS | 10,61 | 88% | 94% | 93% | 91% | 92% | 88% | 0,050 |
| Xylolabs IQ3_XXS | 11,66 | 93% | 97% | 95% | 95% | 94% | 93% | 0,021 |

Conclusiones que el autor extrae: frente a bartowski IQ2_XXS (tamaño casi idéntico) el error baja un 43%; frente a ISTA-DASLab Q2_K_XL (medio GB menor) el error también baja un 43%; frente a ISTA-DASLab IQ3_XXS (0,3 GB mayor) baja un 18%; frente a Xylolabs IQ3_XXS (1,4 GB mayor) el error es aproximadamente el doble. El autor recomienda descargar el IQ3_XXS de Xylolabs si hay espacio para 11,7 GB.

No hay benchmarks publicados (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 10,3 GB de pesos más margen para KV cache y buffer. Para contexto de 16.384 tokens conviene prever entre 11 y 12 GB en GPU; en CPU, igual cantidad de RAM libre aproximadamente.
- GPU recomendadas: tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 3080 12 GB, RTX 4070 Ti, Tesla T4 con `--device none` para CPU). Para un rendimiento cómodo con contexto largo, se recomienda 16 GB o más.
- Consumo en consumer: sí, cabe en GPUs de 12 GB; en la prueba del autor no abrió en una tarjeta de 6 GB, y en ese caso usó CPU con `--device none`.
- Opciones de despliegue: llama.cpp / llama-server (recomendado), builds de MouseWurX "Lamplight" release 59. Se requiere llama.cpp release b12611 o posterior según la página de Xylolabs, porque versiones anteriores omiten un factor de escala necesario para algunos bloques.
- Comando de referencia del autor: `llama-server -m Franken-Inkling-2-Mini-26B-10.3GB-IQ3_XXS.gguf --jinja -ngl 99 -c 16384 --temp 1.0 --top-p 1.0 --top-k 0 --min-p 0`.
- Latencia y throughput: no disponibles. El autor solo indica que la ejecución en CPU es lenta; las pruebas de calidad tardaron 51 minutos en cuatro núcleos.
- Otros backends (vLLM, TGI, Ollama): no probados por el autor; compatibilidad con Ollama no confirmada. llama.cpp estándar debería abrirlo, pero el autor declara que no lo ha verificado.

## Comparativa con modelos similares

| Modelo / archivo | Parámetros | Contexto | Tamaño archivo | Error KL | Licencia | Notas |
|---|---|---|---|---|---|---|
| Franken-Inkling-2-Mini-26B (este) | 26,07 B | 16.384 | 10,29 GB | 0,042 | Apache-2.0 | Ensamblaje IQ3_XXS/Q2_K_XL |
| Xylolabs Inkling-2-Mini IQ3_XXS | ~26 B | 16.384 (no confirmado) | 11,66 GB | 0,021 | Apache-2.0 (según base) | Recomendado por el autor si hay espacio |
| ISTA-DASLab IQ3_XXS | ~26 B | 16.384 (no confirmado) | 10,61 GB | 0,050 | Apache-2.0 (según base) | Mismo nivel de calidad que este archivo |
| bartowski IQ2_XXS | ~26 B | 16.384 (no confirmado) | 10,32 GB | 0,072 | Apache-2.0 (según base) | Tamaño casi idéntico, peor error |
| ISTA-DASLab Q2_K_XL | ~26 B | 16.384 (no confirmado) | 9,79 GB | 0,074 | Apache-2.0 (según base) | Medio GB menor, peor error |

Todos los archivos comparados cuantizan el mismo modelo base (Thinking Machines Inkling-2-Mini), por lo que la diferencia principal es la huella en disco y el error de reconstrucción.

## Limitaciones y advertencias

- Error de cuantización aproximadamente el doble que Xylolabs IQ3_XXS; el autor recomienda explícitamente no usar este archivo si hay espacio para 11,7 GB.
- Es un ensamblaje no oficial: ni Thinking Machines ni los cuantizadores citados (Xylolabs, Unsloth) lo respaldan ni lo revisionan.
- Riesgo de incompatibilidad con versiones antiguas de llama.cpp: usar b12611 o posterior; de lo contrario faltan factores de escala y las respuestas son incorrectas.
- Sin datos publicados de idiomas soportados ni de sesgos; el material de entrenamiento y la metodología de alineamiento del base no se detallan en la información disponible.
- Riesgo de alucinación inherente a un modelo de 26 B con compresión agresiva: el error KL de 0,042 frente al maestro implica desviaciones reales en la distribución de salida.
- Contexto máximo no documentado formalmente; 16.384 es el valor empleado por el autor en pruebas, no necesariamente el máximo del modelo base.
- La evaluación publicada se basa en textos cortos (seis muestras de 80-100 palabras por categoría); los porcentajes de acierto tienen ruido significativo y no sustituyen a benchmarks estandarizados.
- Uso comercial permitido por Apache-2.0, pero sin garantías del autor ni responsabilidad sobre los datos de entrenamiento del base.
- El modelo es solo texto; no soporta visión, audio ni interacción multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/Franken-Inkling-2-Mini-26B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Carpeta con el programa y plan de unión: https://huggingface.co/MouseWurX/Franken-Inkling-2-Mini-26B-GGUF/tree/main/make
- Paper del método (Franken-Quanta): https://huggingface.co/spaces/MouseWurX/Franken-paper
- Repositorios del autor: https://github.com/MouseWurX/lamplight y https://github.com/MouseWurX/Lightsmith
- Cuantizaciones de referencia citadas: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF, https://huggingface.co/unsloth/Inkling-2-Mini-GGUF, https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF, https://huggingface.co/bartowski/Inkling-2-Mini-GGUF
- Licencia: https://huggingface.co/MouseWurX/Franken-Inkling-2-Mini-26B-GGUF/blob/main/LICENSE
