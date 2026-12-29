# BeebroxAI/NemoChonk-Flash-422B-A24B-Preview-FITQ2-R9700

## Resumen
NemoChonk-Flash-422B-A24B-Preview-FITQ2-R9700 es una version cuantizada del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de arquitectura de mezcla de expertos (MoE) de 422.000 millones de parametros totales y 24.000 millones activos por token. La cuantizacion la publica BeebroxAI, mientras que el modelo original lo desarrolla Mistral AI.

Concretamente, el repositorio contiene el modelo principal sin expertos y los expertos de 24 capas en formato FITQ2 (la version publicada por Mia's AI Lab) mas los expertos de 12 capas (42, 51, 60, 63, 65, 67, 70, 72, 74, 77, 79 y 86) reconvertidos a FITQ2 de 3 bits por BeebroxAI, y los expertos del drafter en EXL3 de unos 2 bits. Se publica el 29 de diciembre de 2026 y su relevancia radica en que permite ejecutar un modelo MoE de 422.000 millones de parametros en un equipo concreto de tres GPU de consumo/profesional (dos AMD Radeon AI PRO R9700 y un Ryzen AI Max+ 395 con 128 GB de memoria unificada), un escenario que de otro modo quedaria fuera de sus posibilidades.

El modelo soporta inferencia con decodificacion especulativa mediante un drafter y una ventana de contexto declarada de 786.432 tokens. Todavia no acumula descargas ni likes en el repositorio y el autor advierte que solo se ha probado con su propio motor y en una sola maquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 422.000 millones |
| Parametros activos | 24.000 millones |
| Longitud de contexto | 786.432 tokens |
| Tipos de cuantizacion | FITQ2 (3,5 bpw en modelo principal y 24 capas de expertos), FITQ2 a 3 bits en 12 capas de expertos, EXL3 ~2 bits en expertos del drafter |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos del ecosistema Mistral 5) |
| Formato de pesos | safetensors (FITQ2 para el modelo principal y la mayoria de expertos; EXL3 en `drafter-experts-exl3.safetensors`) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 422.000 millones de parametros totales y 24.000 millones activos. Los datos de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no se detallan en la informacion proporcionada.

La innovacion de esta version es la mezcla de formatos de cuantizacion orientada a caber en tres GPUs con una asignacion de expertos casi completa en memoria: 18.432 expertos repartidos en 13.067 en Strix Halo, 3.843 en la segunda R97O0 y 1.522 en la primera. Los expertos de 12 capas se reconvirtieron a FITQ2 de 3 bits desde los pesos oficiales de Mistral. El drafter (modelo pequeno que predice tokens siguientes) usa expertos EXL3 de unos 2 bits; el modelo principal verifica cada prediccion del drafter. Ademas, `fitq verify` pasa en el directorio y `fitq_stats.json` proviene sin cambios de la version de Mia's AI Lab.

## Capacidades
- Generacion de texto autoregresiva con una ventana de contexto de 786.432 tokens.
- Decodificacion especulativa mediante drafter y verificacion en el modelo principal.
- Inferencia sobre hardware AMD ROCm (etiqueta `rocm`).
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Vision: la parte de vision existe en el repositorio pero el motor es solo texto y no la utiliza.
- Thinking mode y modos especiales: no disponible en la informacion proporcionada.

## Casos de uso
- Lectura de documentos largos: el modelo maneja 786.432 tokens de contexto y alcanza 1.045 tokens/s leyendo un documento de unos 17.770 tokens en las dos R9700 y Strix Halo, lo que permite analisis de contratos, informes o expedientes en una sola pasada.
- Procesamiento de prompts masivos de relleno: con unos 32.790 tokens de relleno mide 1.167 tokens/s, adecuado para tareas de atencion sobre contexto extenso y llenado de huecos.
- Chat de baja concurrencia: 67,3 tokens/s en un chat y 93,5 tokens/s con dos chats simultaneos, util para asistentes tecnicos en estaciones de trabajo individuales.
- Servicio de generacion en local para datos sensibles: la licencia permite uso local con atribucion, y al ejecutarse en hardware propio se evita enviar documentos a terceros.
- Experimentacion e investigacion con modelos MoE grandes en cuantizacion agresiva: la combinacion FITQ2 3,5 bpw, FITQ2 3 bits y EXL3 2 bits sirve para medir precision frente a memoria en un entorno reproducible.
- Evaluacion de formatos de cuantizacion: el autoreproporciona metricas KL, coincidencia de token mas probable y error por experto comparando FITQ2 con EXL3 a 3,0 bpw, util para ingenieria de despliegue.
- Inferencia especulativa con drafter: la arquitectura con drafter EXL3 y verificacion en el modelo principal encaja en cargas donde la latencia por token es critica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta version. El autor indica expresamente que no ha ejecutado HumanEval ni similares y que las cifras de Mia's AI Lab corresponden a su propia version y no aplican aqui.

Metricas propias publicadas frente a los pesos originales de Mistral en 32 textos y 26.048 posiciones:

| Metrica | Este modelo | Mismo motor con 12 capas en EXL3 3,0 bpw |
|---|---:|---:|
| KL media | 0,0283 | 0,0281 |
| Mismo token mas probable | 96,38% | 96,30% |

Error medio de salida de las 12 capas reconvertidas, experto a experto (5.936 de 6.144 expertos con suficiente frecuencia):

| Cuantizacion | Error medio | Comentario |
|---|---:|---|
| FITQ2 3 bits | 1,57% | Medido en texto no usado en calibracion |
| EXL3 3,0 bpw | 2,14% | Referencia del mismo autor |

Velocidad en dos R9700 y un Ryzen AI Max+ 395 con 786.432 tokens de contexto y drafting activo:

| Escenario | EXL3 3,0 bpw | Este modelo |
|---|---:|---:|
| Un chat | 62,6 tok/s | 67,3 tok/s |
| Dos chats | 82,1 tok/s | 93,5 tok/s |
| Documento de ~17.770 tokens | 913 tok/s | 1.045 tok/s |
| Relleno de ~32.790 tokens | 1.141 tok/s | 1.167 tok/s |

Medias de 16 chats de 192 tokens y, en las filas de prompt, de tres ejecuciones con GPU caliente. El propio autor advierte que las diferencias de pocos porcentajes no son fiables.

## Requisitos de hardware
- VRAM/sistema: el repositorio pesa 80,4 GB en total; el despliegue de referencia usa un directorio de 178 GB (166 GiB) repartido en dos AMD Radeon AI PRO R9700 mas un Strix Halo (Ryzen AI Max+ 395) con 128 GB de memoria unificada.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 y un Ryzen AI Max+ 395 con 128 GB; no se recomiendan ni se han probado otras GPU.
- GPU de consumo: no cabe en tarjetas de consumo individuales del tipo RTX 4090; la colocacion de expertos llena las tres GPU casi por completo y no cabe en otras GPU ni con menos memoria.
- Opciones de despliegue: unicamente el motor propio NemoChonk FITQ2 (`github.com/BeebroxAI/nemochonk-engine-fitq2`); el autor no ha probado otro software FITQ2 ni EXL3 con este directorio. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 67,3 tokens/s en un chat, 93,5 tokens/s en dos chats, 1.045 tokens/s leyendo ~17.770 tokens y 1.167 tokens/s con ~32.790 tokens de relleno, con drafting activado.
- Reparto de expertos: 18.432 expertos, de los cuales 13.067 en Strix Halo, 3.843 en la segunda R9700 y 1.522 en la primera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (BeebroxAI) | 422B totales / 24B activos | 786.432 tokens | FITQ2 3,5 bpw + FITQ2 3 bits + EXL3 2 bits | mistral-5-ecosystem-open-weight-license | Solo probado con el motor FITQ2 en dos R9700 y Strix Halo |
| NemoChonk-Flash-422B-A24B-Preview (Mistral AI) | 422B totales / 24B activos | 786.432 tokens | Pesos originales | mistral-5-ecosystem-open-weight-license | Referencia de calidad; KL media 0 frente a si mismo |
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw (Mia's AI Lab) | 422B totales / 24B activos | 786.432 tokens | FITQ2 3,5 bpw | Licencia del modelo base | Base de esta version; cifras de benchmark propias no aplicables aqui |
| NemoChonk-Flash-422B-A24B-EXL3-TensorFold (jayleaton) | 422B totales / 24B activos | no disponible | EXL3 | no disponible | Fuente de los expertos EXL3 del drafter |

No se dispone de datos de rendimiento en benchmarks estandar para ninguna de las versiones cuantizadas en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y metricas de error KL publicadas por el autor.

## Limitaciones y advertencias
- No es un modelo FITQ2 puro: los expertos del drafter estan en EXL3 (~2 bits); el modelo principal verifica cada prediccion del drafter.
- Solo se ha probado con el motor propio NemoChonk FITQ2 y en una unica maquina; el autor no ha probado otro software FITQ2 ni EXL3 con este directorio.
- El reparto de expertos llena las tres GPU casi por completo y no cabe en otras GPU ni con menos memoria.
- Vision: la parte de vision esta en el repositorio pero no se cuantiza y el motor es solo texto, asi que no se usa.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado evaluaciones al respecto.
- Idiomas soportados: no disponible.
- Licencia: las empresas que ofrezcan el modelo como servicio, o que facturen mas de 1.000 millones de dolares en 12 meses, necesitan una licencia separada de Mistral; se requiere la nota de atribucion "2026 - Mistral".
- Los creadores del formato y del modelo base no han hecho ni respaldado esta version.
- No hay resultados de benchmarks estandar (HumanEval, MMLU, GSM8K) para esta version; las cifras de Mia's AI Lab no aplican.
- `fitq_stats.json` proviene sin cambios de la version de Mia's AI Lab y describe sus 12 capas, no las reconvertidas por BeebroxAI.
- Mediciones de velocidad con diferencias de pocos porcentajes no fiables segun el propio autor (sesiones distintas con versiones ligeramente mas antiguas del motor para EXL3).

## Enlaces
- Hugging Face: https://huggingface.co/BeebroxAI/NemoChonk-Flash-422B-A24B-Preview-FITQ2-R9700
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizacion FITQ2 3.5 bpw de Mia's AI Lab: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-FITQ2-3.5bpw
- Motor NemoChonk FITQ2: https://github.com/BeebroxAI/nemochonk-engine-fitq2
- Formato FITQ y conversor: https://github.com/Morrowmake/fitq
- Expertos EXL3 del drafter: https://huggingface.co/jayleaton/NemoChonk-Flash-422B-A24B-EXL3-TensorFold
- Formato EXL3 (exllamav3): https://github.com/turboderp-org/exllamav3
