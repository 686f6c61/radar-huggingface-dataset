# levossadtchi/HTLM-B-Base-8K-Fork

## Resumen

HTLM-B-Base-8K-Fork es un artefacto de investigacion publicado por el usuario levossadtchi que documenta un experimento de midtraining sobre el modelo base HTLM-B-Base-8K-Clean. El fork parte del snapshot del paso 480652 (pesos y estado del optimizador) y entrena tres ramas de 2.000 millones de tokens cada una con el mismo schedule de learning rate pero distintos flujos de datos: la mezcla de preentrenamiento (P), el dataset de midtraining `htlm-midtrain-13b` (M) y una mezcla 70/30 de ambos (R).

La rama R obtiene el mejor resultado en el conjunto de evaluacion congelado (1.852 documentos, 902.467 tokens, float32), con 0,99574 BPB frente a 1,08340 BPB del padre, una mejora de -0,08766 BPB con intervalo pareado del 95 % que excluye el cero. Un segundo fork varia el schedule de learning rate sobre el flujo de R y concluye que un segundo pico de learning rate perjudica en este volumen de datos.

El modelo usa una ventana de contexto de 8K tokens, segun indica el nombre del checkpoint. No se dispone de informacion publicada sobre arquitectura interna, numero de parametros o licencia. El coste declarado del experimento es de 14,2 horas en una RTX 5090, aproximadamente 8,3 dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer decoder-only, no confirmado en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8K tokens (segun el nombre del checkpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dictionary en bfloat16 (.pt); estado completo en resume.pt |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo (tipo de atencion, capas, dimensiones) ni sobre el numero de parametros. El entrenamiento documentado se divide en dos fases: una ejecucion previa "clean run" de la que se toma el paso 480652 como padre, y el fork descrito aqui. Cada una de las tres ramas entrena 1.999.896.576 posiciones en 7.629 actualizaciones de 262.144 tokens.

Los learning rates parten de los valores finales del padre (Muon 0,001; Adam 0,00006) y siguen un schedule coseno hasta cero. La rama M usa los primeros diez shards de `htlm-midtrain-13b`; la rama P repite la mezcla de preentrenamiento; la rama R combina el 70 % de los contextos de M con el 30 % de los de P. El forking es un investigacion pura de datos: el bucle de actualizacion es identico byte a byte al del entrenador original, solo cambia la fuente de tokens (`code/make_fork.py` deriva `fork_run.py` de `run.py`).

El segundo fork (W1 y W3) repite el flujo de R cambiando solo el schedule: subida lineal al pico durante 1.145 actualizaciones, plateau y coseno hasta cero en las ultimas 1.526. W1 usa el pico del clean run (Muon 0,01; Adam 0,0006) y W3 un tercio de ese pico (0,00333 / 0,00020). Ambos empeoran frente a R; W1 pierde incluso frente al padre en code (+0,128 BPB), formal-math (+0,045) y books (+0,024).

## Capacidades

- Generacion de texto autoregresiva mediante pipeline `text-generation` de transformers.
- Entrenado como modelo base (no instruct): no hay evidencia de fine-tuning con RLHF, DPO o SFT en la informacion disponible.
- Ventana de contexto de 8K tokens.
- Evaluacion por genero documentada: legislacion, conversacion, codigo, ciencia, documentacion tecnica, periodismo, referencia en ingles, libros y matematicas formales.
- No hay informacion sobre tool calling, function calling, agentes, multimodalidad ni capacidades multilingues.

## Casos de uso

- Simulacion de mezdas de datos para investigacion de midtraining: el artefacto permite reproducir los tres flujos de tokens (P, M, R) y analizar su efecto en BPB por genero, util como guia para disenar curricula de preentrenamiento.
- Evaluacion comparativa de schedules de learning rate: los checkpoints de W1 y W3 documentan que subir el LR tras un schedule ya anealed perjudica en volumenes de 2B tokens, util para calibrar experimentos propios.
- Generacion de texto en ingles con modelos base de 8K: integrable via `AutoModelForCausalLM` en transformers para aplicaciones de completado y analisis de documentos.
- Analisis de distribucion por genero: `progress.json` incluye NLL por documento, lo que permite estudiar que generos degradan al cambiar la mezcla de datos.
- Base para fine-tuning posterior: el checkpoint `weights.pt` en bfloat16 puede servir como inicializacion para SFT/DPO, aunque sin licencia declarada no es apto para uso comercial sin aclaracion.
- Investigacion sobre catastrophic forgetting: la comparativa padre/rama por genero (por ejemplo, M degrada code a 0,9568 frente a 0,9319 del padre) es un caso documentado de olvido por cambios de distribucion.

## Benchmarks y rendimiento

Resultados del conjunto de evaluacion congelado (1.852 documentos, 902.467 tokens, float32) en BPB (bits per byte). Se compara con el padre (paso 480652 del clean run). Metrica BPB: menor es mejor. "[...]" indica version abreviada del intervalo de confianza.

| Rama | Datos | BPB | Diferencia vs. padre | Intervalo pareado 95 % |
|---|---|---:|---:|---|
| Padre | clean run, paso 480652 | 1,08340 | — | — |
| P | mezcla de preentrenamiento (segunda pasada) | 1,01446 | -0,06894 | [-0,07203, -0,06586] |
| M | solo midtraining | 1,00791 | -0,07549 | [-0,07999, -0,07099] |
| R | 70 % midtraining + 30 % preentrenamiento | 0,99574 | -0,08766 | [-0,09157, -0,08375] |
| W3 | R con LR al pico 1/3 del clean run | 1,03344 | -0,04996 | — |
| W1 | R con LR al pico del clean run | 1,06709 | -0,01631 | — |

Diferencias entre pares: R − M = -0,01217 BPB [-0,01353, -0,01081]; R − P = -0,01871 BPB [-0,02142, -0,01601]; R − W3 = -0,03769 BPB [-0,03928, -0,03611]; R − W1 = -0,07135 BPB [-0,07371, -0,06899]; W3 − W1 = -0,03366 BPB [-0,03474, -0,03258].

BPB por genero (padre → M / P / R):

| Genero | Padre | M | P | R |
|---|---:|---:|---:|---:|
| legislation | 0,8758 | 0,7286 | 0,7691 | 0,7361 |
| conversation | 0,8773 | 0,7826 | 0,8164 | 0,7688 |
| code | 0,9319 | 0,9568 | 0,9015 | 0,9254 |
| science | 1,0368 | 0,9671 | 0,9926 | 0,9670 |
| technical-docs | 1,0536 | 0,9893 | 0,9275 | 0,9481 |
| journalism | 1,1382 | 1,0302 | 1,0996 | 1,0408 |
| reference-en | 1,1835 | 1,0575 | 1,1270 | 1,0567 |
| books | 1,3560 | 1,3227 | 1,3059 | 1,3118 |
| formal-math | 1,4575 | 1,4591 | 1,3403 | 1,3989 |

Nota del autor: M pierde mas de 0,01 BPB en code frente al padre (0,9568 vs. 0,9319) y queda descalificada por el criterio previo; R pasa en todos los generos.

## Requisitos de hardware

- Tamano del repositorio: 51,2 GB, que incluye varios checkpoints (M, P, R, W1, W3, padre y estados de reanudacion). El peso de un solo checkpoint no esta desglosado en la informacion.
- No se publican cifras del numero de parametros, por lo que no es posible estimar VRAM exacta de inferencia. Con pesos en bfloat16, una estimacion orientativa seria de 2 bytes por parametro mas overhead de activaciones y KV cache a 8K de contexto.
- Hardware usado en entrenamiento: una unica RTX 5090; 14,2 horas para las tres ramas de 2B tokens, unos 8,3 dolares.
- Opciones de despliegue: compatible con transformers (pipeline `text-generation`); el model card no menciona vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- No hay datos de latencia ni throughput de inferencia.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma familia o categoria, mas alla del propio padre HTLM-B-Base-8K-Clean. La comparativa natural es interna:

| Variante | Contexto | BPB evaluacion | Licencia | Disponibilidad |
|---|---|---:|---|---|
| HTLM-B-Base-8K-Clean (padre) | 8K | 1,08340 | no disponible | https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Clean |
| HTLM-B-Base-8K-Fork rama R | 8K | 0,99574 | no disponible | https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Fork |
| HTLM-B-Base-8K-Fork rama M | 8K | 1,00791 | no disponible | mismo repositorio |
| HTLM-B-Base-8K-Fork rama P | 8K | 1,01446 | no disponible | mismo repositorio |

No hay comparacion con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Es un modelo base (no instruct): no esta alineado con instrucciones y requerira prompts de completado o fine-tuning para tareas conversacionales.
- Cero descargas y cero likes en el momento de la consulta: artefacto de investigacion sin validacion externa.
- El segundo fork demuestra que re-subir el learning rate tras un anneal degrada el rendimiento, especialmente en code, formal-math y books; los checkpoints W1 y W3 son ejemplos negativos, no recomendados para produccion.
- La rama M empeora code frente al padre; solo R mantiene la retencion por genero.
- La evaluacion se limita a un conjunto congelado de 902.467 tokens en BPB; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos publicos.
- No hay informacion sobre sesgos, multilingue ni alucinacion; el genero `reference-en` sugiere foco en ingles.
- Los intervalos de confianza son pareados sobre 1.852 documentos; no hay validacion fuera de la particion.
- No se especifica el formato de cuantizacion ni hay GGUF, lo que complica el despliegue en GPU de consumo sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Fork
- Modelo padre (HTLM-B-Base-8K-Clean): https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Clean
- Dataset de midtraining: https://huggingface.co/datasets/levossadtchi/htlm-midtrain-13b
