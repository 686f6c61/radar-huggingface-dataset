# Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4

## Resumen

Qwen3-ASR-0.6B-zh-TW-W4 es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a cambios de codigo mandarin-ingles. Lo desarrolla el usuario Maxkuo y esta pensado para servir con vLLM en entornos donde la memoria de GPU es limitada. El modelo base tiene 0,6B parametros, por lo que la cuantizacion ahorra poco: el archivo de pesos pasa de 1,9 GB a 1,3 GB y la latencia mejora entre un 7 y un 9 % en una compilacion anterior.

La cuantizacion se aplica solo al decodificador de texto: las capas lineales q/k/v/o y gate/up/down de las 28 capas se cuantizan con GPTQ, mayoritariamente a 4 bits, manteniendo un 20 % de los grupos de capas mas sensibles a 8 bits, en formato compressed-tensors. El codificador de audio, los embeddings y lm_head permanecen en BF16. El coste en precision es de 0,23 puntos porcentuales de tasa de error frente al modelo sin cuantizar en la media de mandarin de Taiwan, code-switching y reuniones.

Es relevante porque demuestra que un ASR especializado en mandarin de Taiwan con cambios de codigo puede ejecutarse en GPUs de consumo (probado en una RTX 3060 Ti) con vLLM y sin flag de cuantizacion explicito, a cambio de una degradacion medible y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (codificador de audio + decodificador de texto tipo transformer, 28 capas en el decodificador) |
| Parametros totales | 0,6B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits con 20 % de grupos de capas a 8 bits (mixed precision), formato compressed-tensors |
| Idiomas soportados | zh (mandarin, incluido mandarin de Taiwan), en; cambios de codigo mandarin-ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (compressed-tensors); existe version GGUF en otro repo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-ASR-0.6B especializado en mandarin de Taiwan y code-switching mandarin-ingles, cuantizado posteriormente a 4 bits. La cuantizacion cubre las proyecciones q/k/v/o y gate/up/down de las 28 capas del decodificador de texto (196 capas lineales, 112 grupos: q/k/v juntas, gate/up juntas, o y down). El codificador de audio, los embeddings y lm_head se mantienen en BF16 porque vLLM no cuantiza el codificador de audio de Qwen3-ASR. El esquema GPTQ es simetrico, con una escala por cada 128 canales de entrada, damping de 0,01 y sin reordenacion de activaciones.

La revision actual se cuantizo a partir de la revision `d968d41` del modelo base (2026-12-15), que corrige la invencion de frases ante silencios, ruido de sala y toses. Para compensar la perdida de precision en esa revision se mantuvo un 20 % de grupos de capas a 8 bits en lugar del 10 % anterior, lo que anade 19 MB al archivo. Los datos de entrenamiento y la composicion del dataset no se detallan en esta ficha; se remite a la model card del modelo sin cuantizar.

## Capacidades

- Reconocimiento automatico del habla en mandarin de Taiwan, mandarin estandar y code-switching mandarin-ingles.
- Transcripcion de audio en ingles con degradacion menor que el modelo base.
- Integracion nativa con vLLM: la cuantizacion se detecta desde `config.json` y se ejecuta en el kernel de 4 bits sin flag adicional.
- Robustez ante silencios y ruido: 0 frases inventadas en 153 silencios reales de Common Voice, 0 en 300 ruidos modulados sinteticos y 3 de 100 toses.
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones en empresas taiwanesas: el modelo mantiene un CER medio de 24,68 en cuatro sesiones de reunion, con manejo de cambios de codigo mandarin-ingles frecuentes en entornos tecnicos.
- Subtitulado de contenido audiovisual en mandarin de Taiwan: con 4,67 % de tasa de error en Common Voice 19 zh-TW, es adecuado para generacion de subtitulos con revision humana ligera.
- Actas de sesiones parlamentarias: el conjunto Legislative Yuan IVOD da 7,00 % de error con sustituciones y eliminaciones, util para indexacion y busqueda de intervenciones.
- Transcripcion de clases universitarias: 6,00 % de error en las clases de NTUML2021, viable para apuntes automaticos y sistemas de busqueda sobre grabaciones.
- Despliegue en GPUs de consumo: probado en RTX 3060 Ti con vLLM, permite montar un servicio de ASR local en hardware economico cuando la memoria es el limite.
- Procesamiento de audio en ingles: 17,35 % de error en la media de tres conjuntos, util para aplicaciones bilingues donde el ingles es secundario.
- Evaluacion y prototipado de pipelines ASR: al ser una version cuantizada con metricas publicadas frente a fp8 y al modelo base, sirve para comparar el impacto de la cuantizacion en un caso real.

## Benchmarks y rendimiento

Tasas de error en porcentaje; la precision de cada modelo aparece en la cabecera de columna.

| Conjunto de prueba | Enunciados | TEA-ASR-1.1-mini (fp8) | Qwen3-ASR-0.6B (fp8) | Qwen3-ASR-0.6B-zh-TW (fp8) | Este modelo (4-bit) | Build 4-bit anterior (2026-12-13) |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 5,51 | 5,78 | 4,46 | 4,67 | 4,76 |
| NTUML2021 lectures | 2.000 | 8,72 | 9,66 | 5,78 | 6,00 | 6,04 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 947 | 8,97 | 7,01 | 6,82 | 7,00 | 6,95 |
| ASCEND test (code-switching) | 439 | 11,38 | 11,79 | 9,57 | 9,62 | 9,29 |
| GigaSpeechBench mandarin, 12 dominios | 5.222 | 6,09 | 4,89 | 4,94 | 5,10 | 5,20 |
| Reuniones, 4 sesiones, CER medio | no disponible | 31,46 | 24,68 | 24,36 | 24,68 | 24,52 |
| Frases en ingles, media de 3 conjuntos | 2.513 | 22,06 | 18,48 | 16,96 | 17,35 | 17,79 |

Frente a Qwen3-ASR-0.6B base, la media de mandarin de Taiwan, code-switching y reuniones es 1,70 puntos inferior (IC 95 %: 1,48 a 1,94); el ajuste fino sin cuantizar es 1,93 puntos inferior. En ingles es 1,13 puntos inferior (IC 95 %: 0,39 a 1,92). Comparado enunciado a enunciado con el ajuste fino sin cuantizar, la media de mandarin de Taiwan, code-switching y reuniones es 0,23 puntos peor (IC 95 %: +0,15 a +0,31) y el ingles 0,39 peor (IC 95 %: -0,07 a +0,94). En GigaSpeechBench (mandarin continental) es 0,21 puntos peor que el modelo base (IC 95 %: +0,11 a +0,31).

Velocidad: una compilacion mixta de 0,6B con un 10 % de grupos a 8 bits midio una mediana de 0,077 s por enunciado en una RTX 3060 Ti con vLLM (100 enunciados ASCEND de 3 a 10 s, una peticion a la vez), frente a 0,083-0,085 s en fp8. Esta compilacion, con un 20 % a 8 bits, no se volvio a cronometrar.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 1,3 GB (frente a 1,9 GB del modelo sin cuantizar); el repo completo son 2,5 GB. La VRAM total de inferencia no se especifica.
- GPU recomendadas: probado unicamente en una RTX 3060 Ti (Ampere) con vLLM. No hay datos para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, confirmado en RTX 3060 Ti.
- Opciones de despliegue: vLLM (`vllm serve Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4`, sin flag de cuantizacion). Existe una version GGUF para transcribe.cpp en otro repositorio.
- Latencia: mediana de 0,077 s por enunciado en una compilacion previa con 10 % a 8 bits; esta compilacion no se volvio a cronometrar. El throughput con muchas peticiones concurrentes no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media Taiwan mandarin, code-switching, reuniones frente al base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-W4 (este) | 0,6B, 4-bit GPTQ | no disponible | -1,70 puntos frente al base | CC BY-SA 4.0 | Hugging Face, safetensors |
| Qwen3-ASR-0.6B-zh-TW (sin cuantizar) | 0,6B | no disponible | -1,93 puntos frente al base | CC BY-SA 4.0 | Hugging Face, safetensors |
| Qwen3-ASR-0.6B (base) | 0,6B | no disponible | referencia | no disponible | Hugging Face |
| TEA-ASR-1.1-mini (fp8) | no disponible | no disponible | no comparable directamente (referencia en tablas) | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 4 bits pierde aproximadamente una cuarta parte de la mejora en ingles del ajuste fino y cuesta 0,2 puntos en mandarin continental (GigaSpeechBench) frente al modelo base.
- Un enunciado de todos los conjuntos de prueba entro en un bucle de repeticion: un clip en ingles de AMI (1 de 913) donde el modelo repitio "yeah" hasta el limite de longitud. El ajuste fino sin cuantizar y la build anterior no presentaron este fallo.
- La build actual se eligio entre cuatro variantes de cuantizacion puntuadas en los mismos conjuntos, por lo que diferencias de unos 0,1 punto entre variantes son en parte suerte de seleccion.
- El throughput con muchas peticiones concurrentes no se ha medido.
- Solo se ha probado en una GPU Ampere (RTX 3060 Ti); no hay datos de otras arquitecturas.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir derivados bajo la misma licencia; conviene revisar las obligaciones antes de integrarlo en produccion.
- Los sesgos, riesgos de alucinacion y limitaciones del ajuste fino original se detallan en la model card del modelo sin cuantizar, no en esta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-W4
- Modelo base sin cuantizar: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version GGUF para transcribe.cpp: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Todas las versiones del modelo: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW#which-version-to-use--選哪個版本
