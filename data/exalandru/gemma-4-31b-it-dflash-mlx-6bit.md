# exalandru/Gemma-4-31B-IT-DFlash-MLX-6bit

## Resumen

Gemma-4-31B-IT-DFlash-MLX-6bit es una cuantizacion en formato MLX (Apple Silicon) de un modelo borrador (drafter) para decodificacion especulativa sobre Gemma-4-31B-IT. No es un modelo conversacional autonomo: es un acelerador que propone bloques de hasta 16 tokens que el modelo objetivo verifica en una sola pasada, manteniendo exactamente las mismas respuestas que la inferencia sin especulacion. Lo publica el usuario exalandru como empaquetado listo para usar con oMLX 0.8.6 o superior.

El modelo base, z-lab/gemma-4-31B-it-DFlash, es un drafter de difusion por bloques (DFlash) de 5 capas y 1.540 millones de parametros que lee capas intermedias del objetivo (1, 12, 23, 35, 46 y 57) y reutiliza sus embeddings, cabeza de salida y tokenizador. Esta version concreta aplica cuantizacion afin de 6 bits con grupo de 64 sobre las 36 capas lineales, reduciendo el peso de 3.072 MB en BF16 a 1.248 MB.

Su relevancia es practica: en pruebas con oMLX sobre un M3 Ultra ofrece aceleraciones de 2,15x a 2,75x en decodificacion segun el nivel de cuantizacion del objetivo, con picos de hasta 3,6x en codigo y matematicas. El repositorio tiene 1,2 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter DFlash (difusion por bloques) con 5 capas: 4 de ventana deslizante y 1 de atencion completa |
| Parametros totales | 1.535.967.488 (1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda el contexto del modelo objetivo Gemma-4-31B-IT) |
| Tipos de cuantizacion | Afin 6 bits, grupo de 64 (capas lineales); normas en BF16 |
| Idiomas soportados | No disponible (depende del tokenizador y modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter sigue el esquema DFlash de difusion por bloques: en lugar de generar token a token, propone un bloque de 16 tokens de una vez que el modelo objetivo valida en una unica pasada de verificacion. Consta de 5 capas (4 con atencion de ventana deslizante y 1 con atencion completa) que consumen las activaciones de las capas 1, 12, 23, 35, 46 y 57 del objetivo, y reutiliza los embeddings, la cabeza de salida y el tokenizador de Gemma-4-31B-IT. El modelo fue entrenado sobre el Gemma-4-31B-IT original; segun la model card, funciona con fine-tunes del mismo (incluidas versiones abliterated o sin censura), aunque la tasa de aceptacion puede ser inferior a las cifras reportadas por z-lab.

Esta version cuantizada aplica cuantizacion afin de 6 bits con grupo de 64 a las 36 capas lineales (fc, atencion q/k/v/o y MLP gate/up/down), manteniendo las normas en BF16. Como casi todo el peso reside en capas lineales, el tamano escala de forma casi lineal con el nivel de bits. El autor reporta que el drafter en BF16 es el mas rapido y que las versiones cuantizadas decodifican entre un 3 % y un 17 % mas lento, a cambio de 1,4 a 2,2 GB menos de memoria. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en una pasada, sin alterar la salida final.
- Aceleracion de inferencia de Gemma-4-31B-IT y sus fine-tunes en Apple Silicon mediante MLX y oMLX.
- Longitud de aceptacion reportada por z-lab de 4,2 tokens por paso (MT-Bench) a 8,6 (MATH-500).
- Compatibilidad con cualquier nivel de cuantizacion del objetivo (oQ8e, oQ6e, oQ4e y equivalentes de google/gemma-4-31B-it).
- No soporta tool calling, agentes ni razonamiento propio: es un componente auxiliar de inferencia, no un modelo generativo autonomo.
- Capacidades multilingues y de vision no disponibles de forma independiente; dependen del modelo objetivo.

## Casos de uso

- Aceleracion de asistentes de codigo en local: con objetivos cuantizados a 6 o 4 bits se observan hasta 3,6x de velocidad en prompts de codigo, lo que hace viable un asistente interactivo en un Mac con memoria unificada.
- Razonamiento matematico interactivo: la longitud de aceptacion mas alta (8,6 en MATH-500) se da en este dominio, por lo que resulta adecuado para tutoria o resolucion paso a paso con baja latencia.
- Despliegue de Gemma-4-31B-IT en estaciones de trabajo Apple: reduce el tiempo de respuesta de un modelo de 31B sin necesidad de GPU NVIDIA ni de infraestructura en la nube.
- Servicio de generacion de texto largo: en prosa la ganancia es de 1,5x a 2x, suficiente para mejorar la experiencia en resumenes y redaccion asistida.
- Fine-tunes especializados: al emparejarse con versiones abliterated o ajustadas del objetivo, permite mantener el rendimiento de esos fine-tunes con menor latencia, aceptando una posible bajada de aceptacion.
- Evaluacion y prototipado de tecnicas de decodificacion especulativa: sirve como referencia reproducible para comparar DFlash frente al drafter asistente de Google (VLM MTP) en oMLX.

## Benchmarks y rendimiento

Datos de decodificacion (tok/s) medidos en oMLX 0.8.6rc1 sobre M3 Ultra, peticion unica, greedy, 3 prompts, media sobre 448 tokens, una ejecucion por configuracion, objetivo Gemma-4-31B-IT-Heretic-ARA:

| Configuracion | oQ8e | oQ6e | oQ4e |
|---|---:|---:|---:|
| Sin especulacion | 18 (1,0x) | 21 (1,0x) | 26 (1,0x) |
| Sin especulacion, KV sin comprimir | 19 | 23 | 29 |
| Drafter asistente de Google (VLM MTP) | 45 (2,35x) | 50 (2,2x) | 53 (1,8x) |
| DFlash, drafter BF16 | 50 (2,85x) | 57 (2,7x) | 62 (2,4x) |
| DFlash, drafter 8 bits | 48 (2,75x) | 51 (2,4x) | 57 (2,2x) |
| DFlash, drafter 6 bits | 49 (2,75x) | 48 (2,25x) | 56 (2,15x) |
| DFlash, drafter 4 bits | 48 (2,7x) | 49 (2,35x) | 54 (2,1x) |

Cifras reportadas por z-lab para el modelo original en vLLM sobre NVIDIA B300: aceptacion de 4,2 tokens por paso en MT-Bench y 8,6 en MATH-500, con hasta 5,8x de aceleracion a concurrencia 1. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el drafter cuantizado ocupa 1.248 MB (frente a 3.072 MB en BF16); debe sumarse la memoria del modelo objetivo de 31B en su cuantizacion correspondiente.
- Hardware objetivo: Apple Silicon con MLX; las mediciones se realizaron en un M3 Ultra.
- No esta pensado para GPU NVIDIA ni CUDA; para ese entorno existe el modelo base z-lab/gemma-4-31B-it-DFlash en vLLM.
- Despliegue: requiere oMLX 0.8.6 o superior, con DFlash activado, VLM MTP desactivado y la cuantizacion del drafter desactivada (el checkpoint ya viene cuantizado).
- Latencia y throughput: 48 a 49 tok/s con objetivo oQ8e y drafter de 6 bits; 56 tok/s con objetivo oQ4e, segun la tabla anterior.
- El drafter en BF16 es entre un 3 % y un 17 % mas rapido que las versiones cuantizadas, a cambio de 1,4 a 2,2 GB mas de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DFlash MLX 6 bits) | 1,54B | No disponible | 2,15x a 2,75x (hasta 3,6x en codigo y matematicas) | Apache 2.0 | Hugging Face, MLX/oMLX |
| z-lab/gemma-4-31B-it-DFlash (BF16) | 1,54B | No disponible | Hasta 5,8x en vLLM sobre B300 | No disponible | Hugging Face, vLLM |
| Drafter asistente de Google (VLM MTP) | No disponible | No disponible | 1,8x a 2,35x | No disponible | Integrado en oMLX |
| DFlash con drafter de 4 u 8 bits | 1,54B | No disponible | 2,1x a 2,75x | Apache 2.0 | Hugging Face, MLX/oMLX |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Gemma-4-31B-IT no genera respuestas utiles.
- La aceptacion puede degradarse al emparejarlo con fine-tunes distintos del Gemma-4-31B-IT original, segun advierte la propia model card.
- Las versiones cuantizadas del drafter son mas lentas que la BF16 (3 % a 17 %), por lo que la ganancia de memoria tiene coste en velocidad.
- oMLX no permite combinar el drafter asistente de Google con compresion de cache KV, lo que afecta a las comparaciones entre metodos.
- Las mediciones provienen de una unica ejecucion por configuracion en un M3 Ultra; la variabilidad entre equipos y cargas puede ser significativa.
- Licencia Apache 2.0 para el drafter, pero el uso comercial depende tambien de la licencia del modelo objetivo Gemma-4-31B-IT, que debe verificarse por separado.
- Riesgo de alucinacion y sesgos: heredados integramente del modelo objetivo, ya que la especulacion no altera la distribucion de salida.
- Idiomas soportados no documentados; dependen del tokenizador del objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-DFlash-MLX-6bit
- Modelo base: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo objetivo de referencia (oQ6e): https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Modelo objetivo de referencia (oQ8e): https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Modelo objetivo de referencia (oQ4e): https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Gemma-4-31B-IT original: https://huggingface.co/google/gemma-4-31B-it
- oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
