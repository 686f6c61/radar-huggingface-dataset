# jmariasanchez/boris-qwen35-4b-linear-optshuf

## Resumen

Boris Decide Qwen3.5-4B linear es un adaptador QLoRA de rango 16 acompañado de una cabeza lineal de puntuación sin sesgo de 2.560 parámetros, montado sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). Lo publica el usuario jmariasanchez como parte del proyecto Boris Decide, un estudio sobre modelos de decisión de tipo encoder, y sirve como referencia de rendimiento en GPU de 4B frente a los encoders Ettin de 150M que lideran el proyecto.

El modelo no es un generador de texto conversacional: es un clasificador de decisiones de opción múltiple que, dado un caso con cinco preguntas y sus opciones, selecciona una respuesta por pregunta. Se entrenó con el dataset `LocalLLaMA/typed-decisions` (400 casos, 2.000 decisiones) usando los ajustes de optimizador del Smol Training Playbook (`β₂=0.95`, sin weight decay en la cabeza) y permutación aleatoria del orden de opciones en cada época.

Su relevancia es metodológica: demuestra que una cabeza lineal de 2.560 parámetros combinada con option shuffling supera de forma clara a una cabeza enrutada de 32M parámetros, y cuantifica cuánto gana un modelo de 4B frente a uno de 150M (+19 casos completos, −0,017 de KL) a costa de multiplicar por ~27 el tamaño y pasar de ~20 ms a ~193 ms de latencia en A100 con entradas pretokenizadas. La licencia es Apache-2.0, pero el autor la restringe explícitamente a investigación y aprendizaje, no a producción ni a decisiones automatizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (rango 16) sobre transformer Qwen/Qwen3.5-4B + cabeza lineal de puntuación sin sesgo de 2.560 parámetros |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3.5-4B (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (entrenamiento en NF4); el export se verificó recargando en CUDA A100 NF4 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (con restricción declarada de uso solo para investigación y aprendizaje) |
| Formato de pesos | safetensors (PEFT para el adaptador y `head.safetensors` para la cabeza) |

## Arquitectura y entrenamiento

El modelo combina dos componentes: un adaptador PEFT de rango 16 entrenado con QLoRA sobre Qwen/Qwen3.5-4B congelado, y una cabeza lineal de puntuación sin sesgo de 2.560 parámetros que produce las puntuaciones de cada opción. El entrenamiento utiliza los ajustes de optimizador del Smol Training Playbook (`β₂=0.95` y weight decay cero en la cabeza) y aplica una permutación aleatoria del orden de opciones en cada época (option shuffling), técnica que reduce la dependencia de la posición de las opciones.

El dataset de entrenamiento es `LocalLLaMA/typed-decisions`, con 400 casos y 2.000 decisiones en total. El autor señala que el split de test se había inspeccionado en experimentos anteriores y que las métricas se miden contra distribuciones suaves del profesor en plantillas familiares, con un suelo de mayoría de respuestas del 48,25 %. No se indica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Clasificación de decisiones de opción múltiple: selecciona una opción por pregunta en casos con cinco preguntas.
- Puntuación lineal de opciones mediante cabeza de 2.560 parámetros, sin generación libre de texto.
- Robustez al orden de opciones gracias al entrenamiento con permutación aleatoria (4,70 % de flips de orden de opción en `seed=42`, frente al 7,62 % del modelo sin shuffling).
- Robustez al orden de preguntas: 6,75 % de flips, frente al 8,45 % de la versión `v13` lineal.
- Calibración de probabilidades: KL calibrada de 0,06918 con `T = 1.09050773`.
- No es un modelo de chat ni de generación: el autor indica explícitamente que no es un modelo de chat/generación y que no se promete widget de inferencia alojado.
- Soporte de tool calling, agentes, visión, audio y modo de razonamiento extendido: no disponible.

## Casos de uso

- Investigación comparativa de modelos de decisión: el adaptador sirve como referencia de 4B para medir cuánta capacidad adicional aporta el pretraining frente a los encoders Ettin de 150M en el estudio Boris Decide.
- Evaluación de cabezas de clasificación: permite reproducir la comparación entre cabeza lineal de 2.560 parámetros y cabeza enrutada de 32M parámetros sobre el mismo dataset `LocalLLaMA/typed-decisions`.
- Estudio de robustez al orden de opciones: el option shuffling y las métricas de flips permiten analizar sesgos posicionales en clasificadores de opción múltiple.
- Validación de pipelines QLoRA/PEFT: el export incluye verificación de recarga en CUDA A100 NF4 con `changed_picks=0` y `max_abs_err=0.0000000`, útil como caso de prueba de reproducibilidad de adaptadores.
- Benchmark de latencia en GPU: con ~193 ms por forward-pass pretokenizado en A100, sirve para comparar coste de inferencia frente a los ~20 ms de los encoders de 150M.
- Docencia y aprendizaje: el autor lo etiqueta como material de investigación y aprendizaje, adecuado para demostrar el flujo completo de QLoRA, cabezas de clasificación y evaluación calibrada.
- No debe usarse en decisiones automatizadas con consecuencias reales: el propio autor lo desaconseja y exige supervisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `LocalLLaMA/typed-decisions` (400 casos / 2.000 decisiones):

| Metrica | Valor |
|---|---|
| Acuerdo con el profesor | 1620/2.000 (81,00 %); media de 3 semillas 80,85 %; suelo de mayoría 48,25 % |
| Casos completos (5/5 correctas) | 167/400 (41,75 %); 3 semillas: 167, 164, 161 (media 164,0; +10,7 sobre la media de 3 semillas sin shuffling de 153,3) |
| KL calibrada (`T = 1.09050773`) | 0,06918 (bruta 0,07193) |
| Flips por orden de opción (`seed=42`) | 4,70 % (94/2.000); media de 3 semillas 4,48 % frente a 7,62 % sin shuffling |
| Flips por orden de pregunta | 6,75 % (frente a 8,45 % en `v13` lineal) |
| Verificación de export (CUDA A100 NF4) | 1620/2.000 coincidencias, 167/400 completos, `changed_picks=0`, `max_abs_err=0.0000000`, `strict_pass=True` |

Comparación declarada por el autor frente al mejor encoder Ettin de 150M: +19 casos completos y −0,017 de KL, con ~193 ms frente a ~20 ms de latencia de forward-pass pretokenizado en A100.

## Requisitos de hardware

- GPU con soporte BF16 y CUDA obligatoria para el arranque rápido (`predict.py`); el modelo base congelado no se incluye en el repositorio y debe descargarse aparte.
- El export se verificó recargando el adaptador en CUDA A100 con cuantización NF4.
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B y el adaptador más la cabeza ocupan 0,1 GB en el repositorio.
- GPU recomendadas: A100 (usada en la verificación y en la medición de latencia de ~193 ms); no se documentan pruebas en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: script propio `predict.py` con `requirements.txt` y `hf download` del modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~193 ms por forward-pass pretokenizado en A100; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boris Decide Qwen3.5-4B linear | Base 4B + adaptador rango 16 + cabeza de 2.560 parámetros | No disponible | 81,00 % de acuerdo con el profesor; 167/400 casos completos; KL 0,06918 | Apache-2.0 (solo investigación) | Hugging Face, 0 descargas |
| Mejor encoder Ettin de 150M (referencia del autor) | 150M | No disponible | 148 casos completos (167 − 19); KL ~0,086 (0,06918 + 0,017) | No disponible | No disponible |
| Variante v13 lineal (mismo proyecto) | Base 4B + adaptador | No disponible | 8,45 % de flips por orden de pregunta (frente a 6,75 %) | No disponible | No disponible |
| Variante con cabeza enrutada de 32M parámetros | Base 4B + cabeza de 32M | No disponible | Peor que la cabeza lineal de 2.560 parámetros según el autor | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo falla al menos una de las cinco respuestas en 233 de 400 casos (58,25 %); el autor exige mantener a humanos responsables de las decisiones con consecuencias.
- Las métricas se midieron contra distribuciones suaves del profesor en plantillas familiares y el split de test se había inspeccionado en experimentos anteriores, por lo que pueden estar optimistas.
- Licencia Apache-2.0 con restricción declarada de uso solo para investigación y aprendizaje; no apto para producción ni para decisiones automatizadas.
- Solo soporta inglés.
- No es un modelo de chat ni de generación de texto; no dispone de widget de inferencia alojado.
- Requiere GPU CUDA con soporte BF16 y descargar el modelo base Qwen/Qwen3.5-4B por separado.
- Sesgos conocidos: no disponibles; el autor solo documenta sesgo posicional mitigado parcialmente con option shuffling (4,70 % de flips).
- Riesgo de alucinación: no aplica de forma directa al ser un clasificador, pero la calibración de probabilidades (KL 0,06918) no equivale a certeza.

## Enlaces

- Hugging Face: https://huggingface.co/jmariasanchez/boris-qwen35-4b-linear-optshuf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Dataset: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Documentos citados en la model card (sin URL pública disponible): `REPORT.md`, `SOURCES.md`, `LICENSE`, `NOTICE`, `requirements.txt`, `predict.py`, `example.json`
