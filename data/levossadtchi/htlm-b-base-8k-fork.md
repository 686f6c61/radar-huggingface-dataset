# levossadtchi/HTLM-B-Base-8K-Fork

## Resumen

HTLM-B-Base-8K-Fork es un artefacto de investigación publicado por el usuario levossadtchi en Hugging Face el 23 de diciembre de 2026. No es un modelo entrenado desde cero, sino un fork experimental derivado del modelo HTLM-B-Base-8K-Clean en el paso 480652, con su estado completo de optimizador. El objetivo del experimento es determinar qué datos de entrenamiento conviene suministrar tras la fase de anneal: repetir la mezcla de preentrenamiento (rama P), usar solo la release de mid-training (rama M) o combinar ambas al 70/30 (rama R).

El experimento se ejecuta en tres ramas de 2 000 millones de tokens cada una (1 999 896 576 posiciones en 7629 actualizaciones de 262 144), con un segundo fork que varía el schedule de learning rate (ramas W1 y W3). La rama ganadora, R, reduce el BPB frente al padre de 1.08340 a 0.99574 en un conjunto de evaluación congelado de 1852 documentos y 902 467 tokens en float32. El repositorio ocupa 70,1 GB y contiene los checkpoints en bfloat16, los logs de evaluación por documento y el estado de optimizador reanudable.

La relevancia es estrictamente metodológica: el experimento compara decisiones de datos y de schedule con criterios fijados de antemano e intervalos de confianza pareados, algo poco frecuente en publicaciones de checkpoints. No hay indicios de que el modelo haya pasado por fases de post-entrenamiento orientadas a instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla mas; el modelo padre se denomina HTLM-B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8K (indicado por el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no se distribuyen cuantizaciones; los pesos se publican en bfloat16 y los checkpoints en torch (.pt) |
| Idiomas soportados | no disponible (existe una categoria de genero "reference-en" en la evaluacion, pero no se declara lista de idiomas) |
| Licencia | no disponible |
| Formato de pesos | weights.pt (diccionario de estado en bfloat16) y resume.pt para el estado completo; safetensors aparece como tag del repositorio, no confirmado dentro de las ramas |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. El objetivo declarado es el mid-training de un modelo HTLM-B de la serie Base-8K: se parte del checkpoint del paso 480652 del run limpio (`resume.pt`, sha256 `8c00c616...`), con pesos y estado de optimizador, y se consideran tres flujos de datos denominados M, P y R. Las tres ramas ejecutan 1 999 896 576 posiciones en 7629 actualizaciones de 262 144 tokens cada una, con un learning rate que parte del valor final del padre (Muon 0.001, Adam 0.00006) y decae en coseno hasta cero. Se indica que el bucle de actualización es idéntico byte a byte al del entrenador limpio, salvo en la fuente de tokens (`code/make_fork.py` genera `fork_run.py` a partir de `run.py`).

La rama M consume los diez primeros shards del dataset `htlm-midtrain-13b`; la rama P repite la mezcla de preentrenamiento en las proporciones del corpus completo; la rama R mezcla 70 % de los contextos de M con 30 % de los de P, con reparto uniforme. Un segundo fork (W1, W3) mantiene el flujo R y solo cambia el schedule: rampa lineal hasta un pico en las primeras 1145 actualizaciones, plateau y coseno hasta cero en las últimas 1526, con pico Muon/Adam de 0.00333/0.00020 en W3 y de 0.01000/0.00060 en W1. No hay información sobre el corpus de preentrenamiento, el número total de tokens de la fase limpia, el uso de RLHF/DPO ni el tamaño de parámetros. El coste declarado es de 14,2 horas en una RTX 5090 para las tres primeras ramas, unos 8,3 dólares.

## Capacidades

- Generación de texto autoregresiva en modo base: el pipeline declarado es `text-generation`.
- Complemento de modelo base para mid-training y continuación de entrenamiento con estado de optimizador recuperable.
- Evaluación reproducible por documento mediante NLL/BPB (`progress.json` con NLL por documento).
- Capacidad multilingüe: no disponible; no se declara lista de idiomas.
- Soporte de tool calling, function calling, agentes, modo razonamiento, visión o audio: no disponible.
- No se declara alineación con instrucciones ni formato de chat; las etiquetas del repositorio son `base-model`, `midtraining`, `fork`, `research-artifact`.

## Casos de uso

- Reproducción del experimento de selección de datos: el repositorio contiene `streams.json`, los logs de actualización (`steps.json`) y el evaluador por documento; otro equipo puede repetir la comparación M frente a P y R sobre su propio corpus y verificar si la proporción 70/30 se mantiene.
- Investigación sobre el efecto de repetir una mezcla de preentrenamiento: las ramas P y M permiten medir cuantos BPB se ganan o se pierden por género (código, legislación, ciencia, libros, matemáticas formales) al reutilizar el corpus frente a introducir datos nuevos.
- Estudio de schedules de learning rate tras un anneal: las ramas W1 y W3 muestran empíricamente que subir el pico a un tercio o a la totalidad del pico original degrada la pérdida en 2 000 millones de tokens, lo que sirve de referencia para diseñar reanudaciones de entrenamiento.
- Inicialización de modelos de dominio: los checkpoints en bfloat16 (`R/step-XXXXXX/weights.pt`) permiten continuar el entrenamiento sobre corpus especializados como legislación o documentación técnica, géneros donde R obtiene 0.7361 y 0.9481 BPB frente a 0.8758 y 1.0536 del padre.
- Punto de partida para experimentos de scaling de datos: un grupo con GPUs de consumo (la RTX 5090 completó tres ramas en 14,2 horas) puede lanzar su propia rama de 2 000 millones de tokens reutilizando el flujo R como línea base.
- Auditoría metodológica de reglas de decisión pre-registradas: la model card fija el criterio (menor BPB tras el anneal completo, con penalización máxima de 0,01 BPB en código, documentación técnica y libros) antes de ejecutar las ramas, lo que sirve como plantilla para evaluaciones internas.

## Benchmarks y rendimiento

Conjunto de evaluación congelado: 1852 documentos, 902 467 tokens, float32. Métrica: BPB (bits por byte); valores más bajos son mejores. Intervalos del 95 % pareados frente al padre.

| Rama | Datos | BPB | Diferencia con el padre | Intervalo 95 % |
|---|---|---:|---:|---|
| Padre (paso 480652) | — | 1.08340 | — | — |
| P | mezcla de preentrenamiento, segunda pasada | 1.01446 | −0.06894 | [−0.07203, −0.06586] |
| M | solo mid-training | 1.00791 | −0.07549 | [−0.07999, −0.07099] |
| R | 70 % mid-training + 30 % preentrenamiento | 0.99574 | −0.08766 | [−0.09157, −0.08375] |
| W3 | flujo R, pico Muon 0.00333 / Adam 0.00020 | 1.03344 | −0.04996 | — |
| W1 | flujo R, pico Muon 0.01000 / Adam 0.00060 | 1.06709 | −0.01631 | — |

Diferencias entre ramas: R − M = −0.01217 BPB [−0.01353, −0.01081]; R − P = −0.01871 BPB [−0.02142, −0.01601]; R − W3 = −0.03769 [−0.03928, −0.03611]; R − W1 = −0.07135 [−0.07371, −0.06899]; W3 − W1 = −0.03366 [−0.03474, −0.03258]. El criterio fijado de antemano exige que la rama ganadora no pierda más de 0,01 BPB frente al padre en código, documentación técnica o libros; M falla en código (0.9568 frente a 0.9319) y R pasa en todos los géneros.

BPB por género (padre → R → W3 → W1):

| Genero | Padre | R | W3 | W1 |
|---|---:|---:|---:|---:|
| Legislation | 0.8758 | 0.7361 | 0.7629 | 0.7901 |
| Conversation | 0.8773 | 0.7688 | 0.8029 | 0.8385 |
| Code | 0.9319 | 0.9254 | 1.0068 | 1.0595 |
| Science | 1.0368 | 0.9670 | 0.9954 | 1.0161 |
| Technical-docs | 1.0536 | 0.9481 | 0.9779 | 1.0137 |
| Journalism | 1.1382 | 1.0408 | 1.0652 | 1.0942 |
| Reference-en | 1.1835 | 1.0567 | 1.0883 | 1.1327 |
| Books | 1.3560 | 1.3118 | 1.3519 | 1.3799 |
| Formal-math | 1.4575 | 1.3989 | 1.4626 | 1.5030 |

BPB por género pra las ramas M y P adicionales (padre → M → P → R): legislation 0.8758 → 0.7286 → 0.7691 → 0.7361; conversation 0.8773 → 0.7826 → 0.8164 → 0.7688; code 0.9319 → 0.9568 → 0.9015 → 0.9254; science 1.0368 → 0.9671 → 0.9926 → 0.9670; technical-docs 1.0536 → 0.9893 → 0.9275 → 0.9481; journalism 1.1382 → 1.0302 → 1.0996 → 1.0408; reference-en 1.1835 → 1.0575 → 1.1270 → 1.0567; books 1.3560 → 1.3227 → 1.3059 → 1.3118; formal-math 1.4575 → 1.4591 → 1.3403 → 1.3989. No hay resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El entrenamiento de cada rama de 2 000 millones de tokens se ejecutó en una única RTX 5090; tres ramas en 14,2 horas y unos 8,3 dólares, según la model card.
- VRAM necesaria para inferencia: no disponible explícitamente. Como referencia, el repositorio completo ocupa 70,1 GB, cifra que incluye pesos de las cinco ramas, estado de optimizador (`resume.pt`) y logs; un único checkpoint en bfloat16 sería una fracción de ese tamaño, pero no se publica el desglose ni el número de parámetros.
- GPUs recomendadas: no disponible. Dado que el entrenamiento cupo en una RTX 5090, es probable que la inferencia quepa en GPU de consumo con 24-32 GB en bfloat16 o cuantización, pero no hay confirmación en la documentación.
- Opciones de despliegue: los pesos están en `.pt` de PyTorch/torch, no en safetensors por rama, y no se publican archivos GGUF. Para vLLM, llama.cpp, Ollama o TGI habría que convertir los pesos previamente; no hay scripts de conversión documentados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma serie ni sobre alternativas de igual tamaño y contexto. La única referencia interna es el modelo padre, HTLM-B-Base-8K-Clean, del que se conoce el BPB en el paso 480652 (1.08340) pero no el número de parámetros, la licencia ni la disponibilidad de la versión limpia.

| Modelo | BPB (eval congelada) | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| HTLM-B-Base-8K-Clean (paso 480652) | 1.08340 | no disponible | 8K (por nombre) | no disponible | Referenciada en la model card |
| HTLM-B-Base-8K-Fork (rama R) | 0.99574 | no disponible | 8K (por nombre) | no disponible | Repositorio de Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento de instrucciones: no se debe esperar comportamiento de chat, seguimiento de instrucciones ni formato conversacional alineado.
- Licencia no declarada en la model card ni en los metadatos del repositorio. La reutilización comercial no puede asumirse; conviene contactar con el autor antes de cualquier uso en producción.
- Idiomas soportados no declarados. La evaluación incluye una categoría `reference-en`, lo que sugiere foco en inglés, pero no se documenta cobertura multilingüe.
- Riesgo de alucinación no evaluado: no hay benchmarks de factualidad, MMLU ni evaluaciones de seguridad en la información disponible.
- El modelo es un artefacto de investigación de un usuario individual, con 0 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026. No hay revisión de terceros ni histórico de mantenimiento.
- Los datos de evaluación son un conjunto congelado único (1852 documentos, 902 467 tokens) en float32, sin evaluación sobre benchmarks estándar. Las conclusiones sobre qué flujo de datos o schedule es mejor solo son válidas para ese conjunto y ese volumen de 2 000 millones de tokens.
- Las ramas W1 y W3 muestran que un segundo aumento del learning rate perjudica sobre este volumen de datos; W1 incluso pierde frente al padre en código (+0.128), matemáticas formales (+0.045) y libros (+0.024). No conviene reutilizar esas ramas como inicialización.
- Los pesos se distribuyen como `.pt` de PyTorch, no en safetensors por rama, lo que añade un paso de conversión para herramientas como llama.cpp o vLLM y un riesgo de seguridad al cargar pickle desde un repositorio de terceros.
- El repositorio pesa 70,1 GB; descargarlo completo para acceder a una sola rama no es eficiente. Conviene usar descarga selectiva de archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Fork
- Modelo base de referencia (HTLM-B-Base-8K-Clean): https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Clean
- Dataset de mid-training (htlm-midtrain-13b): https://huggingface.co/datasets/levossadtchi/htlm-midtrain-13b
