# millrace-ai/qwen-it-run-doom

## Resumen

qwen-it-run-doom es una release de investigación publicada por millrace-ai (proyecto independiente de Tim Osterhus) que parte del checkpoint cuantizado Ternary-Bonsai-2-4B, derivado de Qwen3.5-4B, y lo modifica para que partes de la lógica de DOOM se ejecuten dentro de los propios pesos del modelo. No es un modelo de propósito general: es un conjunto de 21 ficheros GGUF (20 "primaries" de gameplay y un companion compartido) que codifican rutinas de juego y muestreo de píxeles sobre una base ternaria de 2 bits.

La relevancia radica en la demostración: un checkpoint de visión sin modificar elige los movimientos del jugador a partir del último frame del juego, mientras que checkpoints modificados ejecutan rutinas seleccionadas y muestrean píxeles para frames de 80x50. Según la model card, Bonsai tomó 359 decisiones de juego aceptadas en dos partidas, cada una produciendo un frame que coincidió píxel a píxel con una reproducción independiente de DOOM (PrBoom+ con assets de Freedoom). Ambas partidas terminaron a mitad del nivel E1M4.

El formato de pesos declarado es PQ2_0 (ternario empaquetado a 2 bits), y la model card advierte explícitamente de que la etiqueta F16 que asigna automáticamente el Hub es incorrecta. El repositorio ocupa 14,4 GB en total y la licencia declarada es Apache-2.0, con material derivado de Freedoom sujeto a sus términos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen35`), 33 bloques en los primaries de gameplay modificados; base Prism Ternary Bonsai 2 4B derivada de Qwen3.5-4B |
| Parametros totales | Aproximadamente 4,96 mil millones de elementos de tensor almacenados por worker ensamblado, incluyendo los tensores de gameplay añadidos. Los metadatos del Hub indican 4.205.751.296, cifra que describe solo el shard compartido |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 posiciones en el puente de feedback fijado del fixture de apertura; no se declara contexto general |
| Tipos de cuantizacion | PQ2_0 (2 bits ternario empaquetado) para aproximadamente el 97,5 % de los elementos de tensor de cada worker ensamblado; el resto F32, Q4_0 e I32. Sin tensores F16. El proyector de visión upstream es Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (material derivado de Freedoom conserva sus términos upstream; cabeceras de Prism bajo MIT; el harness original no tiene licencia de código separada) |
| Formato de pesos | GGUF (PQ2_0), 20 primaries + 1 companion compartido `language-shared.gguf` |

## Arquitectura y entrenamiento

La arquitectura base es el Prism Ternary Bonsai 2 4B, derivado de Qwen3.5-4B y cuantizado a ternario de 2 bits (PQ2_0). Los primaries modificados declaran la arquitectura `qwen35` con 33 bloques. El pipeline de visión utiliza el checkpoint upstream Bonsai 2 4B PQ2_0 sin modificar junto con su proyector de visión Q8_0 separado, que se descarga aparte de los ficheros de gameplay.

La modificación no consiste en entrenamiento adicional clásico, según la información disponible: se modifican checkpoints ya cuantizados para codificar rutinas de gameplay seleccionadas y muestrear píxeles de frames de 80x50 mediante Prism stock. El runner de CPU asume la geometría del mapa, la proyección, la planificación de dibujado y parte de la lógica de gameplay; además predice cada paso y contrasta la salida devuelta por los checkpoints modificados contra esa predicción. La verificación se realiza con PrBoom+ y assets de Freedoom. No se detallan en la información proporcionada volúmenes de tokens de entrenamiento, composición de dataset ni fases de RLHF o DPO.

El runtime del fixture de apertura es Prism b12128 stock sobre Linux x86-64 con CUDA 12.8. Los tamaños de descarga son 662 MB por primary, 1.135 MB para el companion compartido (1,80 GB combinados) y 14,38 GB para los 21 GGUF de gameplay contando el companion una sola vez.

## Capacidades

- Generación de decisiones de gameplay en DOOM: selección de movimientos entre los controles ofrecidos por el runner de CPU.
- Toma de decisiones basada en visión sobre el último frame del juego, usando el checkpoint Bonsai 2 4B de visión sin modificar.
- Ejecución de rutinas de gameplay codificadas en pesos modificados (ticker de arranque, ticker de giro inicial, sampler indexado).
- Muestreo de píxeles para la generación de frames de 80x50.
- Integración con un runner de CPU que aporta geometría, proyección y lógica de juego parcial.
- Verificación de salidas contra predicciones del runner y reproducción independiente con PrBoom+.
- Capacidades generales de lenguaje, código o math: no documentadas en esta release; el artefacto está especializado en el fixture de DOOM.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de investigación sobre pesos como medio de cómputo: el fixture de apertura (`e1m4-opening-l4-b12128.tar.gz`) permite cargar un primary junto con `language-shared.gguf`, ejecutar el tic 1 con spawn normal y dejar que la política de visión elija Turn Left o Turn Right desde el frame guardado, comprobando la coincidencia con PrBoom+.
- Estudio de cuantización ternaria a 2 bits: la release permite evaluar el comportamiento real de pesos PQ2_0 en tareas de simulación, con cifras concretas de tamaño (662 MB por primary, 1,80 GB ensamblado) y de precisión de píxel frente a una referencia independiente.
- Auditoría de refutación de etiquetas del Hub: útil como caso práctico para validar la discrepancia entre la etiqueta F16 automática y el formato real PQ2_0, y para comprobar recuentos de parámetros (4,2 mil millones del Hub frente a 4,96 mil millones por worker ensamblado).
- Investigación sobre empaquetado de lógica en checkpoints cuantizados: la separación entre primaries (20) y companion compartido permite analizar qué porción de la capacidad reside en shards compartidos y cuál en primaries específicos de ruta.
- Benchmark de fidelidad de simulación determinista: los dos recorridos registrados (Route A y Route B) con 359 decisiones aceptadas ofrecen una referencia para medir deriva entre el modelo y un motor de juego independiente.
- Análisis de licencias en artefactos mixtos: la release combina Apache-2.0 para los pesos modificados, términos upstream de Freedoom para material derivado y MIT para las cabeceras de Prism, lo que la convierte en un caso de estudio de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento reportados en la model card son operativos: 359 decisiones de gameplay aceptadas en dos partidas, cada una produciendo un frame de 80x50 verificado píxel a píxel contra PrBoom+, con ambas partidas interrumpidas a mitad del nivel E1M4. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares, ni latencias o throughput medidos. Los vídeos de timing a 1.000x preservan la espera relativa entre decisiones, pero no se acompaña de valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño, un worker ensamblado ocupa 1,80 GB en disco (662 MB del primary + 1.135 MB del companion), antes de contar el checkpoint de visión upstream y su proyector Q8_0.
- GPU recomendadas: no disponibles. El fixture de apertura se documenta sobre Linux x86-64 con CUDA 12.8 ejecutando Prism b12128.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el tamaño de 1,80 GB por worker ensamblado sugiere que cabría en GPUs de consumo, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: runtime Prism (fork de llama.cpp de PrismML-Eng, revisión d7b28968306207fd176e7ff10796ccb6be607865) en versión b12128. No se mencionan vLLM, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles. Los vídeos a 1.000x muestran la espera relativa entre decisiones, pero sin valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen-it-run-doom | 4,96 mil millones de elementos de tensor por worker ensamblado (metadatos Hub: 4,2 mil millones) | 2.048 en el fixture de apertura | GGUF PQ2_0 | Apache-2.0 (con material Freedoom aparte) | 21 GGUF; especializado en ejecución de DOOM |
| prism-ml/Ternary-Bonsai-2-4B-gguf | no disponible en la información proporcionada | no disponible | GGUF, PQ2_0 | no disponible en la información proporcionada | Modelo base sin modificar; visión con proyector Q8_0 separado |
| Qwen3.5-4B | no disponible en la información proporcionada | no disponible | no disponible | no disponible | Base arquitectónica declarada de la que deriva Bonsai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta F16 que el Hub asigna automáticamente es incorrecta: el formato real es PQ2_0 y la release no contiene tensores F16.
- El recuento de parámetros del Hub (4,2 mil millones) corresponde al shard compartido `language-shared.gguf`, no a un worker completo (4,96 mil millones).
- Un worker solo es funcional si se empareja el primary elegido con `language-shared.gguf`; el tamaño de 662 MB listado cubre únicamente el primary.
- La política de visión requiere descargar el checkpoint Bonsai 2 4B PQ2_0 upstream y su proyector Q8_0, fuera de los tamaños de descarga de gameplay.
- Las dos partidas registradas terminaron a mitad del nivel E1M4: no hay evidencia de finalización completa de nivel.
- El puente de feedback del fixture de apertura está fijado a 2.048 posiciones de contexto.
- Reproducir la campaña extendida requiere tooling del host y cintas de comandos externas al fixture de apertura; solo el fixture de apertura está autocontenido.
- El harness original del proyecto se suministra sin licencia de código fuente separada, lo que limita su reutilización.
- El material derivado de Freedoom, incluidos assets codificados en modelos o en paquetes de replay, conserva los términos upstream de Freedoom y no queda cubierto por la Apache-2.0.
- Para reproducibilidad de instantánea se recomienda descargar desde una revisión de commit; el SHA-256 del manifiesto del fixture es `0ac5f63bb1a774da087016929065b01919db4c12b319ffed5a63e7ba78f583a9`.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un artefacto de investigación especializado, no se recomienda su uso como modelo de propósito general en producción.
- Riesgo de alucinación en decisiones de gameplay: el runner mitiga este punto prediciendo cada paso y contrastando la salida del checkpoint contra la predicción, pero no se documenta la tasa de rechazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/millrace-ai/qwen-it-run-doom
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Revisión fijada del base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf/tree/50ebba61be85e5be07e8083db468ace0fc1bac43
- Runtime Prism (fork de llama.cpp): https://github.com/PrismML-Eng/llama.cpp/tree/d7b28968306207fd176e7ff10796ccb6be607865
- Consola autónoma de replay: https://github.com/tim-osterhus/qwen-it-run-doom#run-or-watch-in-the-standalone-console
- Instrucciones de reproducción: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/README.md
- Manifiesto del fixture: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/manifest.json
- Archivo del fixture: https://huggingface.co/millrace-ai/qwen-it-run-doom/resolve/main/repro/e1m4-opening-l4-b12128.tar.gz
- Inventario de route workers: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/route-workers.json
- Vídeo Route A: https://huggingface.co/millrace-ai/qwen-it-run-doom/resolve/main/media/Doom-E1M4-Milestone7-Route-A.mp4
- Vídeo Route B: https://huggingface.co/millrace-ai/qwen-it-run-doom/resolve/main/media/Doom-E1M4-Milestone7-Route-B.mp4
- Vídeo Route A (timing 1.000x): https://huggingface.co/millrace-ai/qwen-it-run-doom/resolve/main/media/Doom-E1M4-Milestone7-Route-A-Actual-Timing-1000x.mp4
- Vídeo Route B (timing 1.000x): https://huggingface.co/millrace-ai/qwen-it-run-doom/resolve/main/media/Doom-E1M4-Milestone7-Route-B-Actual-Timing-1000x.mp4
- Autor: https://timosterhus.com/
