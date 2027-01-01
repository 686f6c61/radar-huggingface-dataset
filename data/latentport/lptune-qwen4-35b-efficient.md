# latentport/LPTune-Qwen4-35b-Efficient

## Resumen

LPTune-Qwen4-35b-Efficient es un adaptador desarrollado por LatentPort (autor en Hugging Face: `latentport`) para el modelo base Qwen/Qwen4-35B-A3B. No modifica los pesos del modelo ni el prompt: tras el primer token generado, aplica una actualización aprendida sobre la memoria recurrente en las 30 capas Gated DeltaNet del modelo, de modo que el resto de la generación se realiza con los pesos originales y sin más llamadas al adaptador.

Su objetivo es reducir el número de tokens de salida que consumen los agentes de programación al resolver tareas, lo que se traduce en menor latencia y menor coste en APIs facturadas por token. El repositorio tiene 0,1 GB, 452 descargas y 39 likes a fecha de actualización (30 de diciembre de 2026), y se distribuye como método y adaptador gratuito y de código abierto compatible con llama.cpp, vLLM y Basalt.

Es relevante porque propone una vía de optimización distinta a la del ajuste fino o al cambio de cuantización: actúa sobre el estado recurrente en tiempo de inferencia, con un coste medido de 0,255 ms de mediana por edición en una NVIDIA L40S (423 llamadas registradas), y mantiene la misma fuerza configurable (`--lptune-strength`) para los niveles de razonamiento Off, Low, High y XHigh.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre Qwen4-35B-A3B (modelo base con arquitectura recurrente Gated DeltaNet en 30 capas; el adaptador actúa sobre la memoria recurrente) |
| Parametros totales | No disponible (el modelo base se denomina Qwen4-35B-A3B; el tamaño de 0,1 GB corresponde al repositorio del adaptador, no a los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con el peso del modelo base; las evaluaciones se realizaron con Q4_K_M en llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de tipo `safetensors`; el adaptador funciona independientemente del formato de pesos del modelo base, incluido GGUF) |

## Arquitectura y entrenamiento

LPTune es un adaptador de inferencia, no un modelo entrenado desde cero. El modelo base Qwen4-35B-A3B utiliza capas Gated DeltaNet con estado recurrente. El flujo descrito es el siguiente: Qwen4 lee el prompt y muestrea el primer token de salida de forma normal; justo antes de procesar ese token, LPTune realiza una única actualización aprendida sobre la memoria recurrente en 30 capas Gated DeltaNet; a partir de ahí, Qwen4 continúa la generación con sus pesos originales y sin más invocaciones del adaptador. La edición deja intactas las claves y valores de atención, así como el historial de convolución.

No se ha publicado información en el material disponible sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se emplearon técnicas de RLHF o DPO para entrenar el adaptador. El método es libre y de código abierto, y el mismo adaptador funciona con cuatro niveles de razonamiento (Off, Low, High, XHigh), con un parámetro de fuerza configurable cuyo valor por defecto es 1.0 y que puede fijarse a 0 para desactivar el cambio de estado.

## Capacidades

- Generación y edición de código dentro de agentes de programación, orientada a la resolución de issues reales en repositorios (tareas tipo SWE-bench).
- Soporte de tool calling / function calling, con contabilización de llamadas a herramientas en las evaluaciones publicadas.
- Ejecución de agentes de múltiples pasos con razonamiento intermedio y esfuerzo de razonamiento configurable (Off, Low, High, XHigh).
- Modo de razonamiento controlable por el usuario: el esfuerzo de razonamiento permanece bajo control externo y no lo fija el adaptador.
- Eficiencia de tokens: el propósito central del adaptador es reducir los tokens de salida por tarea resuelta.
- Compatibilidad de despliegue con llama.cpp, vLLM y Basalt, con un servidor compatible con la API de OpenAI (`http://127.0.0.1:8000/v1`, modelo `qwen4`).
- Integración con OpenCode mediante `lptune serve qwen4 --opencode`.
- Capacidades adicionales del modelo base (multilingüismo, matemáticas, visión, audio): no disponibles en el material consultado.

## Casos de uso

- Agentes de resolución de issues en GitHub: LPTune se ha evaluado con 28 issues de GitHub emparejados; en 100 evaluaciones igualadas el adaptador resolvió 64 casos frente a 63 del modelo nativo, con un 37,0 % menos de tokens de salida y un 42,1 % menos de tiempo, lo que lo hace adecuado para pipelines que procesan issues de forma masiva.
- Reparación de código en producción con presupuesto de tokens: en SWE-bench Pro V2 HARD-51, LPTune redujo un 20,4 % los tokens de salida totales y un 9,3 % los tokens por tarea resuelta frente a Qwen4 nativo (36.795 frente a 40.581 tokens por tarea resuelta), lo que permite operar agentes de código con menor coste variable.
- Integración en IDE y agentes locales como OpenCode: mediante `lptune serve qwen4 --opencode` se expone un endpoint OpenAI-compatible en localhost, apto para asistentes de código que corren contra una sola GPU NVIDIA.
- Evaluación comparativa de agentes de código: el adaptador permite medir el mismo agente y el mismo banco de pruebas con y sin optimización de estado recurrente, aislando el efecto de la estrategia de tokens sobre el número de casos resueltos.
- Despliegue con llama.cpp y GGUF propios: la edición del estado recurrente es independiente del formato de pesos, de modo que se puede aplicar sobre cualquier cuantización Qwen4-35B que el backend cargue (por ejemplo, Q4_K_M en una L40S).
- Servido con vLLM o Basalt: `lptune serve vllm` y `lptune serve basalt` (este último en una GPU NVIDIA SM120, con compilación local del motor fijado en la primera ejecución) permiten integrar la optimización en infraestructuras de inferencia de mayor escala.
- Ajuste fino de la agresividad de la optimización: con `--lptune-strength 0.5` se aplica media fuerza y con `0` se deja el estado sin cambios, útil para entornos donde interesa un compromiso entre número de tokens y tasa de éxito.

## Benchmarks y rendimiento

Resultados publicados por el autor en SWE-bench Pro V2 HARD-51, con Qwen4-35B-A3B, esfuerzo de razonamiento High, llama.cpp, Q4_K_M, una NVIDIA L40S, el mismo agente de código y las mismas pruebas por issue, con una ejecución por modelo:

| Modelo | Resueltas | Tasa de éxito | Tokens de salida totales | Tokens de salida por tarea resuelta |
|---|---:|---:|---:|---:|
| Qwen4 nativo | 41/51 | 80,4 % | 1.663.827 | 40.581 |
| Qwen4 + LPTune | 36/51 | 70,6 % | 1.324.615 | 36.795 |
| Swift | 33/51 | 64,7 % | 1.270.308 | 38.494 |

Comparativa adicional en 100 evaluaciones igualadas sobre 28 issues de GitHub (rendimiento nativo del modelo base, tabla parcialmente disponible en la model card):

| Razonamiento | Modelo | Resueltas | Éxito | Tokens totales | Tokens por éxito | Llamadas a herramientas | Tiempo total | Ahorro de tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Off | Nativo | 8/16 | 50,0 % | 57.857 | 7.232 | 132 | 37 min 40 s | — |
| Off | LPTune | 9/16 | 56,3 % | 38.139 | no disponible | no disponible | no disponible | no disponible |

Datos adicionales de la model card: en el conjunto de 28 issues, LPTune resolvió 64 casos frente a 63 del nativo, con un 37,0 % menos de tokens de salida y un 42,1 % menos de tiempo. En la demo de búsqueda en Open Library, ambos agentes superaron las mismas pruebas y LPTune consumió 14.197 tokens de salida frente a 23.608 del nativo. En SWE-bench Pro V2 HARD-51, LPTune superó a Swift resolviendo 3 issues más con un 4,4 % menos de tokens por tarea resuelta, aunque Swift usó menos tokens en total. El coste de la edición del estado recurrente fue de 0,255 ms de mediana en 423 llamadas registradas en una NVIDIA L40S, medido solo para la edición, sin procesamiento de prompt ni generación.

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de bancos generales de conocimiento o matemáticas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio del adaptador ocupa 0,1 GB, pero la memoria necesaria depende del modelo base Qwen4-35B-A3B, del contexto y del espacio de trabajo; el autor indica que debe haber una GPU NVIDIA con espacio suficiente para el modelo, el contexto y el espacio de trabajo.
- GPUs recomendadas: las evaluaciones se realizaron en una NVIDIA L40S; Basalt se documenta para una GPU NVIDIA SM120. No se especifican modelos alternativos en el material consultado.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: llama.cpp (con GGUF propio mediante `lptune serve qwen4 -m /path/to/model.gguf` y el flag `--lptune` en configuraciones existentes), vLLM (`lptune serve vllm`), Basalt (`lptune serve basalt`), servidor OpenAI-compatible en `http://127.0.0.1:8000/v1` con modelo `qwen4`, e integración con OpenCode (`--opencode`). El paquete se instala desde PyPI (`pip install -U lptune`) y requiere Python 3.11 o superior.
- Latencia y throughput: la edición del estado recurrente añade una mediana de 0,255 ms por llamada en L40S. Respecto al modelo nativo, el adaptador reporta un 42,1 % menos de tiempo total en las 100 evaluaciones igualadas de GitHub. No se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en SWE-bench Pro V2 HARD-51 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (nativo) | Modelo base y adaptador opcional (LPTune) | No disponible | 41/51 (80,4 %), 40.581 tokens por tarea resuelta | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B + LPTune | Adaptador de estado recurrente | Depende del modelo base | 36/51 (70,6 %), 36.795 tokens por tarea resuelta | Apache 2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B (`ukisai/Swift-Qwen4-35B-A3B`) | Variante del mismo modelo base | No disponible | 33/51 (64,7 %), 38.494 tokens por tarea resuelta | No disponible | Hugging Face (también en GGUF Q4_K_M) |

Los tres comparados comparten el modelo base Qwen4-35B-A3B, por lo que las diferencias se centran en la estrategia de optimización y en el compromiso entre tasa de éxito y consumo de tokens: el nativo maximiza la tasa de éxito, LPTune reduce tokens y tiempo a cambio de 5 issues menos resueltos en esa ejecución, y Swift usa el menor total de tokens pero resuelve menos issues en menos esfuerzo de razonamiento.

## Limitaciones y advertencias

- En SWE-bench Pro V2 HARD-51, LPTune resolvió menos issues que el modelo nativo (36 frente a 41); la reducción de tokens viene acompañada de una caída de la tasa de éxito en ese banco.
- Las cifras provienen de una única ejecución por modelo y configuración, según la propia model card, lo que limita la robustez estadística de las comparaciones.
- La evaluación se realizó con un agente de código concreto, un único tipo de cuantización (Q4_K_M), una única GPU (L40S) y esfuerzo de razonamiento High; el comportamiento en otras condiciones no está documentado.
- El adaptador depende de la arquitectura recurrente de Qwen4-35B-A3B (30 capas Gated DeltaNet); no es aplicable a modelos que no compartan esa arquitectura.
- Sesgos conocidos del modelo base o del dataset de entrenamiento: no disponibles.
- Riesgo de alucinación: no cuantificado en el material disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, siempre que se respeten las obligaciones de atribución y avisos de la licencia.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 0,1 GB no debe interpretarse como tamaño de los pesos del modelo.
- Para uso en producción, conviene fijar explícitamente la fuerza (`--lptune-strength`) y validar con datos propios la relación entre ahorro de tokens y tasa de éxito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del proyecto LPTune: https://latentport.com/lptune
- Sitio del autor: https://latentport.com
- Contacto: mailto:simon@latentport.com
- Paquete en PyPI: https://pypi.org/project/lptune/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/lptune/README.md
- Repositorio LatentPort: https://github.com/LatentPort/latentport
- Integración Basalt: https://github.com/LatentPort/latentport/tree/lptune-v1.3.0/integrations/basalt
- Datos de evaluación (CSV general): https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/blob/main/evaluation.csv
- Resultados por issue de SWE-bench Pro V2 HARD-51: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/resolve/main/swe-bench-pro-v2-hard-51.csv
- Dataset SWE-bench Pro V2 HARD-51: https://github.com/scaleapi/SWE-bench_Pro-os/tree/66f92766bba642462d4bbe5479e83f91f9211862/v2
- Demo en vídeo: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/resolve/main/coding-demo.mp4
- Swift Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Swift Qwen4-35B-A3B GGUF Q4_K_M: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Banner: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/resolve/main/lptune-banner.png
