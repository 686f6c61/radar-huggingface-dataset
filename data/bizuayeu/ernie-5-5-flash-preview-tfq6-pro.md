# Bizuayeu/ERNIE-5.5-Flash-Preview-TFQ6-Pro

## Resumen

ERNIE-5.5-Flash-Preview-TFQ6-Pro es una cuantizacion de los expertos enrutados (routed experts) del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por el usuario Bizuayeu. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 42 capas, cada una con 512 expertos enrutados de matrices gate, up y down de 2048 x 2048. La cuantizacion se ha realizado con la herramienta TFQ en su formato TFP6 (TFQ v6), fijando todos los expertos a 4,0 bits por peso (bpw), lo que reduce el tamano de los expertos enrutados de 133,9 GiB (MXFP4 oficial) a 126,5 GiB.

El repositorio no contiene el modelo completo, sino unicamente los 42 shards `moe_L01.tffp6` a `moe_L42.tffp6` correspondientes a los expertos enrutados. El resto de los pesos (20,6 GiB) debe obtenerse del repositorio oficial `baidu/ERNIE-5.5-Flash-Preview` en la revision `ace1100dcde7bf4eb06add6ae11ce4f43a11ddfe`. La relevancia de esta publicacion radica en que mejora simultaneamente el tamano y la fidelidad frente a los expertos MXFP4 originales: 5,5% menos de tamano, KL a la referencia BF16 reducida a menos de la mitad (0,022 frente a 0,050) y una tasa de acuerdo Top-1 del 96,3% frente al 94,6% del release oficial.

La ficha describe una cuantizacion experimental orientada a despliegues con el motor TensorFold 1.4.1 sobre dos NVIDIA GB10, con soporte del modo A8 (rotacion Hadamard de la entrada de cada experto y cuantizacion a int8). La licencia declarada es Apache 2.0 y los idiomas soportados segun las etiquetas son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 42 capas, 512 expertos enrutados por capa, matrices gate/up/down de 2048 x 2048 |
| Parametros totales | no disponible (solo se publican los expertos enrutados: 64.512 matrices de experto) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion usada en las pruebas de velocidad; no se especifica el maximo del modelo base) |
| Tipos de cuantizacion | TFP6 (TFQ v6) a 4,0 bpw en expertos enrutados; modo A8 con rotacion Hadamard e int8 en la entrada; resto de pesos en el formato oficial del release (MXFP4 en expertos) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tffp6` (shards TFQ v6, uno por capa MoE); resto de pesos en el formato del release oficial |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es un transformer MoE con 42 capas y 512 expertos enrutados por capa. Cada experto contiene matrices gate, up y down de 2048 x 2048. Esta publicacion no entrena ningun modelo nuevo: cuantiza los expertos enrutados del release oficial con TFQ v6 sin usar datos de calibracion. Cada tensor incluye un checksum XXH64 de sus palabras de peso y el repositorio incluye un archivo `SHA256SUMS` para verificacion.

La innovacion tecnica principal es el modo A8 de TFP6: el motor rota la entrada de cada experto con una transformada de Hadamard y la cuantiza a int8 antes de la multiplicacion. Segun las mediciones del autor, frente a los mismos pesos sin el flag A8, el modo A8 acelera el prefill un 31% y ralentiza el decode un 4,2%. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino (idiomas declarados en las etiquetas).
- Razonamiento y matemematicas: capacidades propias del modelo base ERNIE-5.5-Flash-Preview, no detalladas en esta ficha.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: el servidor de pruebas se ejecuto con "thinking off"; la existencia de un modo thinking activable no se detalla.
- Decodificacion especulativa: el release oficial incluye un draft model DSpark que puede activarse con `--drafter ernie55` en TensorFold.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de ERNIE-5.5-Flash-Preview en hardware con memoria limitada: sustituir los expertos MXFP4 por los shards TFP6 reduce el peso de los expertos enrutados de 133,9 GiB a 126,5 GiB, lo que permite servir el modelo en configuraciones de dos GB10 con tensor parallelism.
- Inferencia de baja latencia en produccion: el modo A8 acelera el prefill un 31% frente a los mismos pesos sin el flag, adecuado para cargas con prompts largos (por ejemplo, 8.000 tokens) donde el tiempo hasta el primer token es critico.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de fidelidad (KL exacta sobre 201.216 tokens de vocabulario, delta NLL y acuerdo Top-1) que permiten comparar TFQ v6 frente a MXFP4 y BF16 en condiciones controladas.
- Servicio multilingue ingles-chino: el modelo base soporta ambos idiomas, por lo que es adecuado para atencion al cliente o generacion de contenido en esos mercados.
- Investigacion sobre cuantizacion sin calibracion: el metodo no usa datos de calibracion, lo que simplifica la reproducibilidad y el analisis de sensibilidad de los expertos enrutados.
- Integracion en pipelines de inferencia con TensorFold: los shards se cargan automaticamente si se colocan en la misma carpeta que el release oficial, lo que facilita pruebas A/B entre MXFP4, TFP6 con A8 y TFP6 sin flag.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo con expertos BF16 (solo difieren los expertos enrutados):

| Expertos enrutados | bpw | Tamano | Weight SNR | KL [95%] | Delta NLL [95%] | Top-1 |
|---|---|---|---|---|---|---|
| Release oficial (MXFP4) | 4,25 | 133,9 GiB | 18,59 dB | 0,0496 [0,0381; 0,0617] | +0,022 [+0,012; +0,033] | 94,6% |
| Este repo (A8) | 4,000 | 126,5 GiB | 23,36 dB | 0,0222 [0,0176; 0,0275] | +0,012 [+0,006; +0,018] | 96,3% |
| Mismos pesos, flag A8 desactivado | 4,000 | 126,5 GiB | 23,36 dB | 0,0221 [0,0175; 0,0274] | +0,011 [+0,004; +0,017] | 96,2% |

Velocidad medida en dos NVIDIA GB10 con tensor parallelism 2, TensorFold 1.4.1 compilado desde fuente (nvcc 13.0, sm_121), contexto 16.384, cuatro streams, thinking off y sin draft model:

| Expertos enrutados | Prefill, prompt de 8.000 tokens | Decode, 128 tokens |
|---|---|---|
| Release oficial (MXFP4) | 408,9-409,5 tok/s | 12,90-12,94 tok/s |
| Este repo (A8) | 417,0-417,3 tok/s | 13,60-13,72 tok/s |
| Mismos pesos, flag A8 desactivado | 318,8-318,9 tok/s | 14,23-14,28 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los expertos enrutados ocupan 126,5 GiB (42 shards de 3,01 GiB cada uno); el resto de pesos del release oficial suma 20,6 GiB, para un total aproximado de 147,1 GiB.
- GPU recomendadas: dos NVIDIA GB10 con tensor parallelism (configuracion validada por el autor); no se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en una sola; el autor indica que el modelo necesita dos GB10, una por rank.
- Opciones de despliegue: TensorFold 1.4.1 (unico motor mencionado, con soporte de los shards `.tffp6` y del modo A8); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 417,0-417,3 tok/s y decode de 13,60-13,72 tok/s con A8 en dos GB10; sin el flag A8, 318,8-318,9 tok/s de prefill y 14,23-14,28 tok/s de decode.
- Nota de reproducibilidad: las pruebas se hicieron sobre una compilacion del tag v1.4.1 desde fuente; el archivo de release 1.4.1 no se ha probado con estos shards.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano expertos | bpw | KL vs BF16 | Licencia |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (oficial, MXFP4) | Cuantizacion oficial | 133,9 GiB | 4,25 | 0,0496 | Apache 2.0 |
| Este repo (TFQ v6, A8) | Cuantizacion TFQ v6 | 126,5 GiB | 4,000 | 0,0222 | Apache 2.0 |
| Mismos pesos sin flag A8 | Cuantizacion TFQ v6 | 126,5 GiB | 4,000 | 0,0221 | Apache 2.0 |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo los expertos enrutados; es imprescindible descargar el resto de pesos de `baidu/ERNIE-5.5-Flash-Preview` en la revision `ace1100dcde7bf4eb06add6ae11ce4f43a11ddfe`.
- La cuantizacion se ha realizado sin datos de calibracion; el autor no reporta evaluaciones de calidad generativa mas alla de las metricas de fidelidad (KL, NLL, Top-1).
- El modo A8 se ha emulado en float64 durante la evaluacion de fidelidad, no ejecutado en el kernel real del motor.
- Las mediciones de velocidad se hicieron con una compilacion desde fuente del tag v1.4.1; el archivo de release no se ha validado con estos shards.
- La longitud de contexto de 16.384 tokens corresponde a la configuracion de las pruebas, no necesariamente al maximo del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- Riesgo de alucinacion, sesgos conocidos y comportamiento en produccion del modelo base no estan documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del motor TensorFold.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bizuayeu/ERNIE-5.5-Flash-Preview-TFQ6-Pro
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Herramienta TFQ: https://github.com/ashhart/TFQ
- Pull request de TensorFold: https://github.com/ashhart/TensorFold/pull/6789
- Changelog de TensorFold 1.4.1: https://github.com/ashhart/TensorFold/blob/v1.4.1/CHANGELOG.md
- Receta GLM de dos GB10: https://github.com/ashhart/TensorFold/blob/v1.4.1/docs/recipes/glm-5.3-flash-cuda.md
- Documentacion de seguridad de TensorFold: https://github.com/ashhart/TensorFold/blob/v1.4.1/SECURITY.md#ranks-on-more-than-one-host
