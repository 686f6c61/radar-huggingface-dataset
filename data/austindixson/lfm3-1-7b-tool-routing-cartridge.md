# austindixson/lfm3-1.7b-tool-routing-cartridge

## Resumen

LFM3-1.7B Tool Routing Skill Cartridge es un artefacto de ajuste fino sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario austindixson. No se trata de un modelo completo con pesos independientes, sino de una máscara dispersa de "deletion tuning" (0,5166 % de los parámetros de las capas `feed_forward.w1` eliminados) empaquetada con compresión `packbits_zstd`, que se aplica en tiempo de ejecución sobre el modelo base para especializarlo en enrutamiento de herramientas (tool routing) sobre un conjunto de 35 APIs.

El problema que aborda es concreto: dado un conjunto fijo de herramientas y una consulta de usuario, seleccionar la herramienta correcta de forma fiable, incluyendo casos de herramientas no vistas durante el entrenamiento, descripciones ambiguas y distractores múltiples plausibles. El autor reporta una mejora de precisión del 69,0 % (base) al 76,0 % (cartucho, semilla 0) en un conjunto de test retenido de 200 ejemplos, con una reducción drástica de tokens por problema resuelto (de 153,4 a 12,8) y de tiempo por problema resuelto (de 2,52 s a 0,50 s).

La relevancia actual reside en su enfoque: en lugar de publicar un checkpoint completo, el autor distribuye un "cartucho" de habilidad de 3,86 MB comprimido que se aplica y expulsa en caliente (19,6 ms para aplicar, 0,10 ms para expulsar, con restauración bit-exacta), lo que permite alternar especializaciones sin reescribir el modelo en disco. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB, coherente con un artefacto de máscara y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B); el artefacto es una máscara dispersa de deletion tuning sobre capas feed-forward |
| Parametros totales | 1,7 B (modelo base); parámetros eliminados por la máscara: 1.950.030 de 377.487.360 (0,5166 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto se distribuye como máscara empaquetada con `packbits_zstd`, no como pesos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (máscara empaquetada con `packbits_zstd`); librería MLX |

## Arquitectura y entrenamiento

El artefacto se construye sobre LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parámetros. La intervención consiste en una máscara dispersa de deletion tuning aplicada a las 24 capas `feed_forward.w1`, con una tasa de eliminación del 0,5166 % (1.950.030 de 377.487.360 parámetros). La máscara se comprime con `packbits_zstd` hasta 3,86 MB. No se especifica en la información disponible la arquitectura interna detallada del modelo base (tipo de atención, número de capas totales, dimensión oculta) más allá de las 24 capas `feed_forward.w1` mencionadas.

El entrenamiento se realiza sobre el dataset Team-ACE/ToolACE, con cuatro regímenes de evaluación: herramientas conocidas, herramientas estrictamente no vistas, descripciones ambiguas y distractores múltiples plausibles. El autor compara el cartucho contra varias líneas base: modelo base sin tocar, prompt-only, eliminación aleatoria con la misma dispersión, poda por magnitud con la misma dispersión y LoRA con r=8 en las mismas capas. La innovación técnica destacable es el mecanismo de "live-dial swap": la máscara se aplica en 19,6 ms y se expulsa en 0,10 ms con restauración bit-exacta y sin escrituras en disco, lo que permite alternar entre especializaciones en caliente. El coste en capacidad general se mide con WikiText-2 (32×512): KL = 0,02168 nats/token y perplejidad de 31,574 a 31,538 (ratio 0,9989).

## Capacidades

- Enrutamiento de herramientas (tool routing) sobre un conjunto fijo de 35 APIs, incluyendo selección de la herramienta correcta ante consultas de usuario.
- Generalización a herramientas no vistas durante el entrenamiento: 48/60 (80 %) en base, 52/60 (87 %, semilla 0) y 53/60 (88 %, semilla 1) con el cartucho.
- Manejo de descripciones ambiguas y de distractores múltiples plausibles, según los regímenes de evaluación del dataset ToolACE.
- Aplicación y expulsión en caliente de la especialización (live-dial swap) con restauración bit-exacta del modelo base.
- Generación de texto y capacidades generales heredadas del modelo base LFM3-1.7B (no detalladas en la información disponible).
- Soporte de tool calling / function calling: orientado específicamente a la selección de herramienta, no se detalla el formato de llamada en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de consultas a APIs en asistentes conversacionales: el cartucho selecciona la herramienta adecuada entre 35 APIs con un 76,0 % de precisión en test retenido, adecuado para asistentes con catálogo de herramientas acotado y estable.
- Despliegue de agentes con catálogo de herramientas que cambia con frecuencia: la generalización a herramientas no vistas (87-88 %) permite añadir APIs nuevas sin reentrenar, siempre que se acepte cierta pérdida de precisión.
- Alternancia de especializaciones en un mismo servidor: el live-dial swap (19,6 ms aplicar, 0,10 ms expulsar) permite cambiar entre el modelo base y la especialización de routing sin reiniciar el proceso ni reescribir pesos en disco.
- Evaluación de técnicas de compresión de modelos: el artefacto sirve como referencia reproducible para comparar deletion tuning frente a poda por magnitud, eliminación aleatoria y LoRA r=8 en la misma tarea y con la misma dispersión.
- Reducción de coste por consulta en pipelines de routing: la reducción de 153,4 a 12,8 tokens por problema resuelto y de 2,52 s a 0,50 s por problema resuelto abarata el enrutamiento en producción frente al modelo base.
- Investigación sobre edición de modelos sin reentrenamiento: la máscara de 3,86 MB y la restauración bit-exacta facilitan experimentos de intervención sobre capas feed-forward con bajo coste de almacenamiento.
- Clasificación de intención con catálogo de acciones: el modelo puede usarse para mapear una consulta a una de 35 acciones predefinidas, con la salvedad de que la licencia y el tamaño del artefacto limitan su uso a entornos controlados.

## Benchmarks y rendimiento

Resultados en test retenido (n=200, greedy, max_tokens=25.000, 0 bucles), según la model card:

| Linea base | Precision | McNemar vs base (b/c/p) | Tokens/resuelto | Segundos/resuelto |
|---|---:|---|---:|---:|
| Base (sin tocar) | 138/200 (69,0 %) | — | 153,4 | 2,52 s |
| Prompt-only | 136/200 (68,0 %) | b=13, c=15, p=0,851 | 256,8 | 3,41 s |
| Eliminacion aleatoria (misma dispersion) | 140/200 (70,0 %) | b=3, c=1, p=0,625 | 151,3 | 2,37 s |
| Poda por magnitud (misma dispersion) | 137/200 (68,5 %) | b=0, c=1, p=1,000 | 156,2 | 2,24 s |
| DT Cartridge (semilla 0) | 152/200 (76,0 %) | b=24, c=10, p=0,0243 | 12,8 | 0,50 s |
| DT Cartridge (semilla 1) | 149/200 (74,5 %) | b=27, c=16, p=0,126 | 13,1 | 0,56 s |
| LoRA r=8 (mismas capas) | 153/200 (76,5 %) | b=24, c=9, p=0,0135 | 12,7 | 0,50 s |

Generalización a herramientas no vistas: 48/60 (80 %) en base, 52/60 (87 %, semilla 0) y 53/60 (88 %, semilla 1). Coste en capacidad general (WikiText-2, 32×512): KL = 0,02168 nats/token, perplejidad 31,574 → 31,538 (ratio 0,9989). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El artefacto es una máscara de 3,86 MB comprimida; los requisitos de cómputo corresponden al modelo base LFM3-1.7B, no al cartucho.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del modelo base, no especificada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del modelo base y de su cuantización, no detallada.
- Opciones de despliegue: la librería declarada es MLX, lo que orienta el artefacto a entornos Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 0,50 s por problema resuelto con el cartucho (semilla 0) frente a 2,52 s con el modelo base, y 12,8 tokens por problema resuelto frente a 153,4, en el hardware de evaluación no especificado.
- El live-dial swap requiere 19,6 ms para aplicar la máscara y 0,10 ms para expulsarla, con restauración bit-exacta y sin escrituras en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en routing (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DT Cartridge (este) | 1,7 B base + máscara 3,86 MB | No disponible | 76,0 % (semilla 0) | lfm-open-license-v1.0 | Hugging Face (0 descargas) |
| LoRA r=8 (mismas capas) | 1,7 B base + adaptador | No disponible | 76,5 % | No disponible | Referencia interna del autor, no publicada como repo |
| Modelo base LFM3-1.7B | 1,7 B | No disponible | 69,0 % | lfm-open-license-v1.0 | Hugging Face (LiquidAI) |
| Poda por magnitud (misma dispersion) | 1,7 B base + máscara | No disponible | 68,5 % | No disponible | Referencia interna del autor |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para comparar con modelos de la misma categoría; la comparación se limita a las líneas base del propio autor en la tarea de tool routing.

## Limitaciones y advertencias

- El artefacto no es un modelo autónomo: requiere el modelo base LiquidAI/LFM3-1.7B y la librería MLX para aplicarse; no funciona como checkpoint independiente.
- La mejora de precisión es modesta y con significación estadística parcial: p=0,0243 en semilla 0 y p=0,126 en semilla 1, por lo que la semilla 1 no alcanza significación convencional.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11); no hay evidencia de validación independiente.
- El tamaño del repo es de 0,0 GB y la model card no detalla el formato exacto de aplicación de la máscara ni el procedimiento de reproducción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el autor solo reporta el coste en perplejidad sobre WikiText-2 (KL = 0,02168 nats/token).
- Idiomas soportados no disponibles; no se puede garantizar comportamiento multilingüe.
- Longitud de contexto no disponible; los resultados se obtuvieron con max_tokens=25.000 y 0 bucles, pero no se especifica la ventana del modelo base.
- Licencia lfm-open-license-v1.0: es necesario revisar sus términos para uso comercial, ya que se etiqueta como `other` y no se detallan restricciones en la información disponible.
- El rendimiento se midió en un conjunto de 200 ejemplos y 60 ejemplos de herramientas no vistas; muestras pequeñas que limitan la generalización de las conclusiones.
- El soporte se limita a MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/austindixson/lfm3-1.7b-tool-routing-cartridge
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Team-ACE/ToolACE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
