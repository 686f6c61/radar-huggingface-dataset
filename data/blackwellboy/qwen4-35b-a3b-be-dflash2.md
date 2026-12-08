# BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2

## Resumen

Qwen4-35B-A3B-BE-DFlash2 es un modelo borrador (drafter) de decodificación especulativa del tipo DFlash2, publicado por el usuario BlackwellBoy. No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo Qwen4-35B-A3B BE (en cuantización NVFP4 o en el paquete Basalt Spark) verifica uno a uno. Por tanto, la calidad de las respuestas finales es la del modelo objetivo; lo que cambia es la velocidad de inferencia.

El modelo parte de RadixArk/Qwen4-35B-A3B-Dflash2 y se ha ajustado fino sobre las 81 tensores de esa arquitectura, manteniendo el mismo `config.json`, los mismos nombres de tensor y las mismas formas. Es, por tanto, un reemplazo directo (drop-in) del borrador original. Su tamaño es de 790 MB en BF16, con 5 capas y un bloque de 8 posiciones (7 borradores por paso de verificación).

La relevancia actual reside en que acelera la inferencia del modelo Qwen4-35B-A3B BE sin degradar la salida en modo greedy cuando se usa el motor Basalt, y con ganancias medibles en código (hasta un 15 % en tokens por segundo con Hibana `--fast`) y en cargas multiusuario con vLLM y paralelismo tensorial en dos DGX Spark (320 frente a 290 tok/s con 4 usuarios). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 (borrador de decodificación especulativa), transformer de 5 capas con bloque de 8 posiciones (7 borradores) |
| Parámetros totales | 395.158.784 (según safetensors); el autor indica 790 MB en BF16 |
| Parámetros activos | no disponible (no es MoE; el modelo objetivo sí lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos publicados); el modelo objetivo admite NVFP4 y el paquete Basalt Spark |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors), config.json |
| Librería | sglang |
| Motores compatibles | Hibana, SGLang, vLLM (allí donde cargue el DFlash2 de RadixArk) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2; BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4 |
| Tamaño del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFlash2 de 5 capas que opera con un bloque de 8 posiciones, generando hasta 7 tokens candidatos por paso de verificación. No genera texto de forma autónoma: propone tokens y el modelo objetivo Qwen4-35B-A3B BE los valida. La arquitectura, los nombres de tensor y las formas coinciden exactamente con las del borrador RadixArk del que parte, lo que permite sustituirlo sin cambios en la configuración.

El entrenamiento siguió la receta de Blackfrost-AI/Cyber-Frost-35B-DFlash2 adaptada al modelo BE. Se usaron 19.875 respuestas escritas por el propio BE (on-policy), con 23 millones de tokens de prosa, chat y código, y un 30 % de las respuestas incluyen modo thinking. El entrenamiento empleó los estados ocultos del modelo objetivo capturados desde la versión NVFP4. La pérdida combina una LK-lambda token loss que mezcla divergencia KL y variación total, calculada sobre los 64 tokens más probables del objetivo, más una pérdida de selector de candidatos top-16 y pesos de posición basados en la raíz cuadrada de la probabilidad de que el verificador alcance cada posición del borrador. Se usaron 256 anclas por respuesta, batch efectivo de 32 respuestas, AdamW con lr 1,5e-4, decaimiento coseno, 5 % de warmup, recorte de gradiente 1,0 y pesos EMA. El entrenamiento duró 1.400 pasos (unas 2,25 épocas) en una sola DGX Spark; los pesos publicados corresponden al mejor checkpoint EMA (paso ~1.340), y la aceptación en validación se estabilizó a partir del paso ~420.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B BE (NVFP4 o Basalt Spark) y sobre el Qwen4-35B-A3B estándar.
- Aceleración de inferencia en modo greedy con verificación por el modelo objetivo; la calidad de respuesta es la del objetivo.
- Mejora de la tasa de aceptación en código: 0,78 frente a 0,75 del borrador original en Basalt; 0,61 frente a 0,56 en prosa.
- Mayor longitud aceptada por paso en evaluación offline: 2,865 tokens/paso frente a 2,845 del original (2,034 en prosa, 2,422 en chat, 4,632 en código).
- Compatibilidad con Hibana (`--fast` y `--exact`), SGLang (algoritmo DFLASH con verificación por bloques) y vLLM con paralelismo tensorial.
- Soporte de salida determinista con un borrador fijo en Hibana; en Basalt la salida greedy es idéntica byte a byte con cualquiera de los dos borradores (48/48).
- No soporta tool calling, agentes ni capacidades multimodales por sí mismo: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Servicio de generación de código en producción: el borrador aporta la mayor ganancia en código (148 tok/s frente a 129 con Hibana `--fast`, +5 % en tokens por ronda), por lo que es adecuado para asistentes de programación y autocompletado donde predominan bloques de tokens predecibles.
- Despliegue multiusuario con vLLM: con paralelismo tensorial en dos DGX Spark, el rendimiento agregado sube a 320 tok/s con 4 usuarios (frente a 290 del borrador original) y a 580 tok/s con 16 usuarios (frente a 552).
- Sustitución directa en infraestructuras SGLang existentes: al compartir arquitectura, nombres de tensor y `config.json` con el DFlash2 de RadixArk, se puede cambiar el borrador sin modificar los flags del servidor (`--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, etc.).
- Inferencia en hardware de borde o estación de trabajo: con 790 MB en BF16 y 5 capas, cabe en una DGX Spark y se ejecuta junto al modelo objetivo NVFP4 en el mismo dispositivo.
- Reducción de latencia en asistentes conversacionales: en prosa la ganancia es modesta (74 frente a 71 tok/s, +2 % en tokens por ronda), pero suficiente para recortar la latencia percibida en respuestas de 400 tokens.
- Evaluación y benchmarking de decodificación especulativa: sirve como referencia reproducible para medir tasas de aceptación y tokens por paso sobre las 260 respuestas de validación del modelo BE.
- Experimentación con recetas de borradores ajustados: el modelo documenta la receta completa (LK-lambda, selector top-16, pesos de posición, EMA) y puede servir de base para adaptar borradores a otros modelos objetivo.

## Benchmarks y rendimiento

Rendimiento con un usuario, modo greedy, thinking desactivado, respuestas de 400 tokens, 8 prompts de código y 8 de prosa por 3 rondas, pesos BE NVFP4 en una DGX Spark:

| Motor | Tipo | Este borrador (tok/s) | Original (tok/s) | Tokens/ronda (este vs original) |
|---|---|---:|---:|---|
| Hibana `--fast` | código | 148 | 129 | 5,16 vs 4,90 (+5 %) |
| Hibana `--fast` | prosa | 74 | 71 | 2,40 vs 2,35 (+2 %) |
| Hibana `--exact` | código | 109 | 104 | 4,88 vs 4,71 (+4 %) |
| Hibana `--exact` | prosa | 58 | 56 | 2,40 vs 2,39 (+0,5 %) |
| Basalt (paquete BE-Spark) | código | 199 | 197 | mismo nivel |
| Basalt (paquete BE-Spark) | prosa | 124 | 122 | mismo nivel |

Rendimiento multiusuario con vLLM y paralelismo tensorial en dos DGX Spark (tok/s totales):

| Usuarios | Este borrador | Original |
|---:|---|---|
| 1 | 167-173 | 167-172 |
| 4 | 320 | 290 |
| 16 | 580 | 552 |

Evaluación offline sobre 260 respuestas de validación del modelo BE (longitud aceptada, tokens/paso):

| Categoría | Este borrador | Original |
|---|---:|---:|
| Global | 2,865 | 2,845 |
| Prosa | 2,034 | 2,001 |
| Chat | 2,422 | 2,381 |
| Código | 4,632 | 4,504 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que la calidad corresponde al modelo objetivo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8 GB en BF16 para el borrador; debe sumarse a la del modelo objetivo Qwen4-35B-A3B BE en NVFP4 o Basalt Spark.
- GPU recomendadas: DGX Spark (probado por el autor), y cualquier GPU compatible con Hibana, SGLang o vLLM que ya ejecute el DFlash2 de RadixArk.
- Cabe en GPU de consumo: no disponible (no se especifican modelos concretos ni requisitos de VRAM del objetivo).
- Opciones de despliegue: Hibana (`hibana serve qwen4 --fast --draft ...`), SGLang (`python -m sglang.launch_server` con `--speculative-algorithm DFLASH`), vLLM con paralelismo tensorial.
- Latencia y throughput: 148 tok/s en código y 74 tok/s en prosa con Hibana `--fast` en una DGX Spark; 320 tok/s agregados con 4 usuarios en vLLM sobre dos DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas / bloque | Licencia | Rendimiento (código, Hibana `--fast`) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-DFlash2 (este) | 395.158.784 | 5 / 8 (7 borradores) | no disponible | 148 tok/s; 5,16 tokens/ronda | Hugging Face (0 descargas) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | 129 tok/s; 4,90 tokens/ronda | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referencia de receta) |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo propone tokens; requiere siempre el modelo objetivo Qwen4-35B-A3B BE o el Qwen4-35B-A3B estándar para verificar y producir la salida final.
- La ganancia en prosa es marginal (2,40 frente a 2,35 tokens/ronda con Hibana `--fast`); un borrador de 5 capas no puede anticipar mucho en texto libre.
- En Hibana, el texto greedy cambia al cambiar de borrador (incluso frente a no usar borrador), porque sus kernels de verificación no son invariantes al batch y los empates cercanos pueden invertirse. Con un borrador fijo la salida es determinista.
- En Basalt la salida greedy es idéntica byte a byte con cualquiera de los dos borradores (48/48), pero el autor mantiene el borrador original en el paquete Basalt publicado porque los tokens por ronda son iguales.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del modelo objetivo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un borrador verificado, estos riesgos recaen sobre el modelo objetivo.
- El repositorio no tiene descargas ni likes y se creó el 2026-12-08, por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2
- Modelo base (borrador original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo NVFP4: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4
- Receta de referencia: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
