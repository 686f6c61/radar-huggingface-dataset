# eniga/ernie-5.5-flash-iqr-u4

## Resumen

ERNIE-5.5-Flash IQR u4 es una conversion cuantizada del modelo base baidu/ERNIE-5.5-Flash-Preview-BF16, publicada por el usuario eniga. Se trata de un contenedor Radiance (formato propietario de un servidor de inferencia para GPU AMD) en el que cada experto enrutado del modelo MoE se almacena como codigo trellis IQR de 4 bits, calibrado con GPTQ frente a hessianos registrados sobre el propio modelo. El archivo resultante ocupa 159,4 GB (148,4 GiB) y no carga en transformers, vLLM ni llama.cpp.

El modelo hereda la arquitectura MoE de ERNIE-5.5-Flash: 43 capas, 512 expertos enrutados con 10 activos por token, tamano oculto de 4096, seis capas de atencion DSA y un drafter DSpark de 7 tokens. La ventana de contexto declarada es de 1.048.576 tokens (YaRN x16 sobre 65.536 posiciones entrenadas), aunque el autor indica que lo sirve a 200.000 mientras el modelo base siga siendo preview.

Su relevancia radica en que es la conversion con menor divergencia KL medida frente a una referencia casi-BF16 (KL 0,0354, acuerdo top-1 del 95,40 %) entre las conversiones comparadas de ERNIE-5.5-Flash, a costa de ser tambien la de mayor tamano. Esta pensado exclusivamente para despliegue en GPU AMD mediante Radiance 2.9.0 con el pull request #1094.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DSA y drafter DSpark |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos enrutados activos de 512 por token (numero de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (YaRN x16 sobre 65.536 posiciones entrenadas); servido a 200.000 en fase preview |
| Tipos de cuantizacion | Expertos enrutados: IQR trellis 4 bits (u4); trunk: IQ8R int8 con grupo 256; MLA kv_b y rope en bf16; mixers hyper-connection en f32; cabeza Markov de DSpark en bf16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance (.rad), archivo ernie55-iqr-u4-dspark.rad |

## Arquitectura y entrenamiento

El modelo base es un MoE de 43 capas con 512 expertos enrutados, de los cuales 10 se activan por token, tamano oculto 4096 y seis capas de atencion DSA. Incorpora un drafter DSpark de 7 tokens para decodificacion especulativa. La conversion aplica una rotacion Walsh-Hadamard de 128 puntos antes de codificar cada experto con codigos trellis IQR de 4 bits, y calibra con GPTQ usando hessianos por experto o por capa registrados sobre el propio modelo. El trunk se cuantiza a IQ8R (int8, fwht128, grupo 256) tambien con GPTQ.

No se calibran con GPTQ el lm_head, el compresor HCA, el router ni 31 pesos del trunk del drafter DSpark (capas 43-45), que se cuantizan con RTN IQ8R. Se mantienen en precision alta las proyecciones kv_b y rope de MLA (bf16), los mixers hyper-connection (f32) y la cabeza Markov del DSpark (bf16). El autor no proporciona datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo thinking (los benchmarks de rendimiento se midieron con thinking activado).
- Generacion de codigo: 147 de 164 tareas superadas en HumanEval+ con thinking desactivado y temperatura 0.
- Function calling y modo JSON, evaluados en el corpus de calibracion (conjuntos Hermes de function-calling y JSON-mode).
- Razonamiento matematico, evaluado sobre GSM8K en el corpus de calidad.
- Decodificacion especulativa mediante el drafter DSpark de 7 tokens.
- Ventana de contexto larga de hasta 1.048.576 tokens (servido a 200.000 en preview).
- No se declaran capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles y chino: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1.048.576 tokens, aunque en produccion se recomienda operar en el limite de 200.000 que el autor sirve en preview.
- Generacion de codigo en produccion: con 147/164 en HumanEval+ y soporte de function calling, puede integrarse en pipelines de asistencia a programadores o generacion de parches, siempre que el entorno de ejecucion sea GPU AMD con Radiance.
- Agentes con llamadas a herramientas: el soporte de function calling y modo JSON permite construir agentes que invoquen APIs estructuradas; el autor reporta KL 0,191 en el conjunto de function calling de un solo turno, superior al de chat y GSM8K, por lo que conviene validar el comportamiento en esquemas JSON complejos.
- Razonamiento matematico asistido: los resultados en GSM8K (KL 0,022, acuerdo top-1 del 97,8 % frente a la referencia) indican que la cuantizacion preserva bien el razonamiento aritmetico de pocos pasos.
- Procesamiento de documentos largos en chino e ingles: la ventana extendida con YaRN permite resumir o extraer informacion de documentos de cientos de miles de tokens, con la advertencia de que el modelo base es preview.
- Despliegue en infraestructura AMD: es un caso de uso en si mismo, ya que el contenedor Radiance esta disenado para servidores de inferencia sobre GPU AMD Radeon, permitiendo aprovechar hardware no NVIDIA con un modelo MoE de gran tamano.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica metricas KL detalladas frente a otras conversiones (u21, IQ3R-S, u3, MXFP4), lo que lo hace util como referencia para investigacion en cuantizacion trellis.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente a una referencia de 8 bits (GPTQ int8, grupo 128) del modelo BF16, sobre 87.406 posiciones retenidas (chat, GSM8K, WikiText y JSON mode):

| Modelo | Tamano | KL media | Acuerdo top-1 | Perplejidad (ref. 3,368) |
|---|---:|---:|---:|---:|
| u4 (este) | 148,4 GiB | 0,0354 | 95,40 % | 3,423 |
| u21 (Changlang1) | 121,4 GiB | 0,0857 | 92,93 % | 3,527 |
| IQ3R-S (eniga) | 120,1 GiB | 0,0881 | 92,83 % | 3,526 |
| MXFP4 de Baidu (contenedor IQ8R) | no disponible | 0,0902 | 92,46 % | 3,478 |
| u3 (eniga) | 114,7 GiB | 0,0960 | 92,34 % | 3,521 |

Desglose por fuente (KL media / top-1) para u4:

| Fuente | Posiciones | KL | Top-1 |
|---|---:|---:|---:|
| Chat | 30.006 | 0,020 | 95,0 % |
| GSM8K | 23.611 | 0,022 | 97,8 % |
| JSON mode | 10.575 | 0,046 | 95,6 % |
| WikiText | 23.214 | 0,064 | 93,4 % |
| Function calling, un turno | 78.712 | 0,191 | 89,9 % |

HumanEval+ (164 tareas, pass@1, thinking desactivado, temperatura 0): 147/164, con variacion esperada de ±2 por el orden de las sumas en coma flotante.

Rendimiento en banco (dos Radeon AI PRO R9700 de 32 GB, Radiance 2.9.0 con PR #1094, contexto 200.000, 8 secuencias, BetterBench 26.12.1.1): la tabla comparativa de rendimiento aparece truncada en la informacion disponible, por lo que no se pueden citar cifras de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 148,4 GiB, por lo que necesita al menos dos GPU de 32 GB (64 GB en total) mas el espacio de trabajo; el autor indica que requiere unos 104 GiB de RAM de host libre en una configuracion de dos tarjetas.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB) en configuracion de dos tarjetas, con limite de potencia de 210 W y PCIe 5.0 x8 sin peer-to-peer, segun el equipo de medida del autor.
- GPU de consumo: no cabe en GPU de consumo; el formato Radiance no esta soportado en CUDA ni en llama.cpp.
- Opciones de despliegue: exclusivamente Radiance 2.9.0 con el pull request #1094 o una version posterior que lo incluya. No carga en transformers, vLLM ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada (la tabla de rendimiento esta truncada).
- Software de referencia: BetterBench 26.12.1.1, temperatura 0,7, thinking activado, prefijo de cache frio.

## Comparativa con modelos similares

| Modelo | Tamano | KL vs referencia | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| u4 (este) | 148,4 GiB | 0,0354 | 95,40 % | apache-2.0 | Radiance (AMD) |
| u21 (Changlang1) | 121,4 GiB | 0,0857 | 92,93 % | no disponible | no disponible |
| IQ3R-S (eniga) | 120,1 GiB | 0,0881 | 92,83 % | no disponible | Radiance (AMD) |
| u3 (eniga) | 114,7 GiB | 0,0960 | 92,34 % | no disponible | Radiance (AMD) |
| MXFP4 de Baidu (contenedor IQ8R) | no disponible | 0,0902 | 92,46 % | no disponible | no disponible |

u4 ofrece la menor divergencia KL de la comparativa a cambio de 27 GiB mas que u21. El autor senala que las cifras de u21 en su propia model card (KL 0,067 frente a 0,079 de IQ3R-S sobre 24 documentos y 2.023 posiciones) muestran una diferencia del 15 %, mientras que en el corpus ampliado la diferencia se reduce al 3 %.

## Limitaciones y advertencias

- El archivo solo funciona en Radiance sobre GPU AMD; no es utilizable en transformers, vLLM, llama.cpp ni CUDA.
- Requiere Radiance 2.9.0 con el pull request #1094; la version 2.9.0 sin ese parche falla en la primera peticion ERNIE. No se ha probado en 2.8.0 ni anteriores.
- El conjunto de function calling de un solo turno presenta la peor fidelidad de cuantizacion (KL 0,191), concentrada en los esquemas JSON del prompt de sistema; conviene validar en produccion.
- El modelo base es una version preview, y el autor sirve el contexto a 200.000 tokens en lugar de los 1.048.576 declarados.
- Solo soporta ingles y chino; no se declaran otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la evaluacion se limita a metricas de divergencia frente a la referencia y HumanEval+.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0, que permite uso comercial, pero condicionado a la disponibilidad del servidor Radiance y del hardware AMD.
- El tamano de 148,4 GiB y el requisito de 104 GiB de RAM de host limitan el despliegue a equipos con al menos dos GPU de 32 GB y 128 GB de memoria de sistema.

## Enlaces

- Hugging Face: https://huggingface.co/eniga/ernie-5.5-flash-iqr-u4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request #1094 de Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1094
- Conversion u3: https://huggingface.co/eniga/ernie-5.5-flash-iqr-u3
- Conversion IQ3R-S: https://huggingface.co/eniga/ernie-5.5-flash-iq3r-s
- Conversion u21: https://huggingface.co/Changlang1/ernie55-u21
- Contenedor IQ8R con expertos MXFP4 de Baidu: https://huggingface.co/gostar77/ernie-5.5-flash-iq8r-dspark-radiance
