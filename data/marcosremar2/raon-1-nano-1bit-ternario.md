# marcosremar2/raon-1-nano-1bit-ternario

## Resumen

Raon-1-nano 1bit-ternario es un experimento de investigación publicado por el usuario marcosremar2 que aplica cuantización durante el entrenamiento (QAT) por autodestilación sobre el modelo base KRAFTON/Raon-1-nano. El resultado son dos variantes de pesos extremadamente comprimidos: una de 1 bit con valores {−1, +1} escalados y otra ternaria con valores {−1, 0, +1} escalados, ambas derivadas del mismo profesor BF16 congelado. El modelo está pensado como prueba de concepto para personajes no jugables (NPC) de un videojuego en portugués de Brasil, no como producto listo para producción.

La técnica emplea el esquema de cuantización Bonsai 2 de PrismML: rotación de entrada mediante señales aleatorias multiplicadas por Hadamard por bloques de 512 (256 en la tabla PLE), escala FP16 por grupo de 128 pesos y pesos latentes en punto flotante que se redondean al conjunto de valores discreto en el paso hacia delante, con gradiente propagado por estimador directo (STE). Se cuantizan el embedding de salida y la tabla PLE (1,6 B de los 3,1 B parámetros), mientras que normas, mHC, convoluciones cortas, puertas y el decaimiento de la RDA permanecen en BF16 (~43 M parámetros). El repositorio ocupa 13,9 GB e incluye código de entrenamiento y cuantización.

La relevancia es doble: por un lado demuestra que es viable llevar un modelo de ~3,1 B parámetros a representaciones de 1 bit y ternarias manteniendo un comportamiento aceptable en el dominio específico del NPC, y por otro documenta con detalle las etapas de destilación, incluyendo destilación on-policy con KL reversa para mitigar el sesgo de exposición. Los resultados muestran paridad con el modelo BF16 en el conjunto npc-p2, pero degradación en npc-v1, en memoria conversacional de 10 turnos y en benchmarks generales en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Raon-1-nano, con cuantización QAT (esquema Bonsai 2 de PrismML) |
| Parámetros totales | 3,1 B (según la model card, referencia al modelo base) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (secuencias de entrenamiento de 2.048 tokens) |
| Tipos de cuantización | 1 bit {−1, +1} × escala y ternario {−1, 0, +1} × escala; escala FP16 por grupo de 128; pesos latentes en punto flotante; ~43 M parámetros en BF16 |
| Idiomas soportados | Portugués (PT-BR) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; el repo contiene carpetas por versión (`tern-r2/`, `bin-r2/`, `tern-r3j/`, `bin-r3j/`, `tern-r4/`, `bin-r4/`) y código en `code/` |
| Tamaño del repositorio | 13,9 GB |
| Modelo base | KRAFTON/Raon-1-nano |
| Relación con el base | Quantized |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON/Raon-1-nano en BF16, que actúa como profesor congelado. La copia cuantizada es el alumno, y el entrenamiento se organiza en tres etapas secuenciales. En todas ellas la pérdida principal es la divergencia KL entre las distribuciones del profesor y del alumno sobre los 259.840 tokens del vocabulario, con temperatura 1. La cuantización usa pesos latentes en punto flotante y una escala FP16 por grupo de 128 pesos; en el paso hacia delante la entrada se rota con señales aleatorias multiplicadas por Hadamard por bloques de 512 (256 en la PLE) y el peso efectivo se obtiene multiplicando la escala por el redondeo del cociente latente/escala a {−1, +1} o {−1, 0, +1}. El gradiente atraviesa el redondeo mediante STE y también actualiza las escalas. La escala inicial es la media del valor absoluto del grupo (1 bit) o la que minimiza el error cuadrático (ternario). Se cuantizan el embedding ligado a la salida y la tabla PLE; las filas de tokens con menos de 1.000 ocurrencias en los datos de entrenamiento se congelan en su redondeo inicial para evitar divergencia (en la etapa r4, 219.000 de las 259.840 filas).

La etapa 1 (r2) destila sobre conversaciones y texto web en inglés y portugués (smoltalk, Tucano-SFT, FineWeb-2 pt, FineWeb-Edu), sin diálogos del juego, durante 4.000 pasos × 32.768 tokens = 131 M tokens con LR 5e-5. La etapa 2 (r3j) sustituye el 40 % de las secuencias por diálogos del dataset parle-dialogos-ptbr (partes 000–079, 3.197 secuencias, 6,5 M tokens) y añade 344 M (ternario) o 369 M (1 bit) tokens de entrenamiento con LR 4e-5. La etapa 3 (r4) aplica destilación on-policy: el alumno genera respuestas a 64 prompts del NPC con temperatura 1 y hasta 64 tokens, el profesor las evalúa y se optimiza la KL reversa KL(alumno ‖ profesor) sobre los 259.840 logits de cada token generado, combinada con la destilación de la etapa 2. La optimización usa AdamW de 8 bits (β = 0,9/0,95, sin weight decay), calentamiento lineal y decaimiento coseno hasta el 10 % del LR, recorte de gradiente en norma 1, secuencias de 2.048 tokens, checkpoint de activación por capa y una H100 por versión.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés, orientada a diálogos de personajes no jugables.
- Interpretación de system prompt de personaje y contexto conversacional multi-turno (hasta 10 turnos evaluados).
- Destilación de logits del modelo base: el alumno reproduce las distribuciones del profesor sobre el vocabulario completo.
- Dos modos de pesos: 1 bit y ternario, con checkpoints separados por etapa (`r2`, `r3j`, `r4`).
- Razonamiento general y matemáticas: capacidad limitada, con degradación respecto al BF16 en benchmarks generales en inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- NPC de videojuego en portugués de Brasil: es el uso principal para el que se entrenó. Se desplegaría la variante `bin-r4/` o `tern-r4/` como generador de respuestas de personaje, alimentando el system prompt del personaje y el historial de conversación recortado antes de la siguiente intervención del NPC, tal como se hizo en la destilación on-policy.
- Prototipado de diálogos con requisitos de memoria muy ajustados: al reducir los pesos a 1 bit o ternario, el modelo permite experimentar con despliegues de huella mínima en entornos de investigación donde el espacio es crítico.
- Investigación en cuantización extrema: el repositorio incluye `qat.py`, `raon_quant.py`, scripts `prep_*.py` y un job de Slurm (`train.sbatch`), lo que permite reproducir y extender el pipeline de QAT por autodestilación sobre otros modelos base.
- Evaluación de técnicas de mitigación de exposure bias: la etapa r4 documenta el uso de KL reversa sobre muestras on-policy, útil como referencia metodológica para otros proyectos de destilación.
- Generación de diálogos con contexto de conversación corto: para escenas de juego con historial de hasta 10 turnos, aunque la model card advierte degradación en memoria conversacional frente al BF16.
- Estudio comparativo 1 bit vs ternario: los checkpoints `bin-*` y `tern-*` permiten medir el compromiso entre compresión y calidad (KL general de 0,7156 en 1 bit frente a 0,3911 en ternario en r4).
- Fine-tuning posterior sobre dominio específico: al estar bajo Apache 2.0 y con código incluido, se puede adaptar a otros dominios conversacionales, aunque la model card indica que el uso previsto es el NPC en PT-BR.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de destilación (KL y top-1 contra el profesor BF16) y resultados en conjuntos del dominio del NPC, no benchmarks estándar tipo MMLU o HumanEval.

| Versión | Modo | Tokens de entrenamiento | KL / top-1 vs BF16 (validación general) | KL en diálogos del juego | Datos del juego |
|---|---|---|---|---|---|
| `tern-r2/` | Ternario {−1, 0, +1} | 131 M | 0,3858 / 75,2 % | — | 0 % de las secuencias |
| `bin-r2/` | 1 bit {−1, +1} | 131 M | 0,7424 / 67,2 % | — | 0 % de las secuencias |
| `tern-r3j/` | Ternario {−1, 0, +1} | 344 M | 0,3661 / 75,8 % | 0,1649 | 40 % de las secuencias |
| `bin-r3j/` | 1 bit {−1, +1} | 369 M | 0,699 / 68,4 % | 0,2234 | 40 % de las secuencias |
| `tern-r4/` | Ternario {−1, 0, +1} | 22 M | 0,3911 / 75,0 % | 0,2009 | 40 % de las secuencias |
| `bin-r4/` | 1 bit {−1, +1} | 19 M | 0,7156 / 68,1 % | 0,2643 | 40 % de las secuencias |

Resultados adicionales citados en la model card: en npc-p2, el ternario r2 obtiene 3,75 y el 1 bit r2 obtiene 2,95, frente a 4,09 del BF16. Con destilación on-policy (r4), el 1 bit y el ternario empatan con el Raon BF16 en npc-p2. En npc-v1, en memoria de conversación de 10 turnos y en benchmarks generales en inglés, ambas variantes quedan por debajo del BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3,1 B parámetros, los pesos en 1 bit o ternario más escalas FP16 por grupo de 128 y los ~43 M parámetros en BF16 implican una huella teórica muy reducida, pero la model card no publica cifras medidas.
- GPU recomendadas: el entrenamiento se realizó con una H100 por versión. Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño y la compresión, pero no se confirma en la información disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El repositorio incluye el código de cuantización (`raon_quant.py`) y entrenamiento (`qat.py`), lo que sugiere que se requiere un runtime compatible con el esquema de pesos latentes + escala del formato Bonsai 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano 1bit-ternario (este) | 3,1 B | No disponible | 1 bit y ternario (QAT, Bonsai 2) | Apache 2.0 | Hugging Face (marcosremar2) |
| KRAFTON/Raon-1-nano (base) | 3,1 B | No disponible | BF16 | No disponible en la información | Hugging Face (KRAFTON) |
| marcosremar2/raon-1-nano-1bit-ternario-ptbr | No disponible | No disponible | 1 bit y ternario | No disponible | Hugging Face (marcosremar2) |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría (cuantización extrema 1 bit/ternaria con QAT) en la información proporcionada.

## Limitaciones y advertencias

- Es un proyecto de investigación, no un producto: la propia model card lo declara explícitamente.
- Degradación frente al BF16 en npc-v1, en memoria conversacional de 10 turnos y en benchmarks generales en inglés.
- El 1 bit es consistentemente peor que el ternario en KL general (0,7156 frente a 0,3911 en r4) y en top-1 (68,1 % frente a 75,0 %).
- Riesgo de alucinación: no cuantificado en la información disponible, pero esperable en un modelo de 3,1 B con cuantización extrema.
- Sesgos conocidos: no documentados. El entrenamiento usa datos web (FineWeb-2 pt, FineWeb-Edu) y conversacionales (smoltalk, Tucano-SFT), con los sesgos que ello implica.
- Limitaciones de idioma: solo portugués (PT-BR) e inglés; las filas del embedding de tokens poco frecuentes (incluido coreano) quedaron congeladas en el redondeo inicial, lo que limita idiomas no cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que el uso previsto es el NPC en PT-BR y que no es un producto.
- Caveat para producción: el formato de pesos (latentes + escalas + rotación Hadamard) no es estándar; requiere runtime compatible y no se documentan integraciones con servidores de inferencia habituales.
- El contexto máximo no está especificado; el entrenamiento usó secuencias de 2.048 tokens, lo que puede limitar el rendimiento en contextos más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcosremar2/raon-1-nano-1bit-ternario
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Versión orientada a portugués con más memoria: https://huggingface.co/marcosremar2/raon-1-nano-1bit-ternario-ptbr
- Dataset de diálogos: https://huggingface.co/datasets/marcosremar2/parle-dialogos-ptbr
