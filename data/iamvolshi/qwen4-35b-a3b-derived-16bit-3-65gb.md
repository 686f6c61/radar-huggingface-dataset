# iamVOLSHi/qwen4-35b-a3b-derived-16bit-3.65gb

## Resumen

Qwen4-35B-A3B derived es un paquete derivado del modelo Qwen/Qwen4-35B-A3B publicado por el usuario iamVOLSHi. No se trata de una cuantizacion: el autor afirma que los pesos se almacenan como una "derivacion compacta" de 3,65 GB que, al renderizarse en la maquina del usuario, reproduce exactamente los valores de 16 bits del modelo original de 113,6 GB. La reduccion declarada es del 96,79 % en almacenamiento, a costa de un tiempo de renderizacion adicional en inferencia.

El propio autor etiqueta la release como "dirty": la derivacion se aplico a posteriori sobre un modelo preentrenado ya terminado, sin reentrenamiento en forma derivada, y reconoce que la calidad de salida esta degradada. Por tanto, el paquete demuestra la viabilidad de la reduccion de tamano, no la calidad del modelo resultante. Es relevante ahora como prueba de concepto tecnica, no como artefacto listo para produccion.

El modelo base declarado es Qwen4-35B-A3B, presumiblemente un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos (la nomenclatura A3B), aunque no se dispone de especificaciones oficiales del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de Qwen/Qwen4-35B-A3B (presumiblemente transformer MoE; no confirmado en la informacion disponible) |
| Parametros totales | 35B (segun nomenclatura del modelo base; no confirmado) |
| Parametros activos | ~3B (segun nomenclatura A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el paquete no es cuantizacion; permite convertir a GGUF Q8_0, Q4_K_M y F32 mediante las herramientas incluidas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bundle propietario `.tdv` (3.650.754.560 bytes) con sello SHA-256; conversion a GGUF mediante `dirty35b-tools.zip` |

## Arquitectura y entrenamiento

El paquete no incluye un modelo entrenado desde cero, sino una representacion derivada del modelo Qwen/Qwen4-35B-A3B. El autor no documenta la naturaleza de la derivacion (compresion algebraica, factorizacion, codificacion de pesos u otra tecnica), solo indica que el renderizado reproduce exactamente los valores de 16 bits originales y que el bundle lleva un sello SHA-256 (9668aad192afec08e6a19888d610d3309c8415a57669a9a797ae265f6aacb2f1) para verificar integridad.

No hay informacion sobre datos de entrenamiento, tokens vistos, composicion del dataset ni procesos de RLHF o DPO. El autor senala explicitamente que la derivacion se aplico despues del entrenamiento y que el siguiente paso, aun no realizado, seria entrenar directamente en forma derivada sobre hardware real para lograr calidad igual o superior con este tamano. Se mencionan dos patentes provisionales presentadas en 2026.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, con calidad degradada segun el propio autor.
- Capacidades de codigo y matematicas presumiblemente presentes por herencia del base, aunque no verificadas ni documentadas.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.
- Conversion a GGUF para su carga en LM Studio y otros runners compatibles con GGUF.

## Casos de uso

- Investigacion sobre compresion de pesos: util para estudiar tecnicas de derivacion sin perdida de precision frente a cuantizacion, comparando tamano, tiempo de render y fidelidad numerica.
- Verificacion de integridad de artefactos: el sello SHA-256 permite auditar que el bundle descargado coincide con el publicado, util en pipelines de cadena de suministro de modelos.
- Pruebas de infraestructura de conversion: el flujo `.tdv` a GGUF (Q8_0, Q4_K_M, F32) sirve para validar herramientas de conversion y requisitos de disco (64 GB, 46 GB y 232 GB respectivamente).
- Experimentos academicos de reproducibilidad: permite comprobar si el renderizado reproduce exactamente los pesos de 16 bits del original, un caso de estudio para metodos de almacenamiento alternativos.
- Evaluacion de coste computacional frente a almacenamiento: util para decidir en entornos con disco limitado y CPU/GPU de sobra si el intercambio almacenamiento por computo es viable.
- Docencia y divulgacion: ejemplo practico de la diferencia entre cuantizacion con perdida y derivacion sin perdida declarada.

No se recomienda su uso en produccion, atencion al cliente, generacion de codigo en CI/CD ni tareas sensibles a calidad, dado que el autor reconoce degradacion de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas de calidad, latencia ni throughput del modelo derivado, y advierte que la calidad esta degradada respecto al base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base renderizado y del formato final (Q8_0, Q4_K_M o F32).
- Espacio en disco para conversion: 64 GB libres para Q8_0, 46 GB para Q4_K_M, 232 GB para F32. El conversor comprueba el espacio antes de empezar.
- GPU recomendadas: no disponible; por el tamano del modelo base (35B totales, ~3B activos) se requeriria al menos una GPU de 24 GB para cuantizaciones bajas, pero no esta confirmado.
- Cabe en GPU de consumo: no confirmado; probablemente solo en cuantizaciones agresivas y con el modelo base renderizado.
- Opciones de despliegue: conversion a GGUF y carga en LM Studio segun las instrucciones del autor; otros runners GGUF (llama.cpp, Ollama) no se mencionan.
- Latencia y throughput: no disponible; el renderizado anade coste de computo no cuantificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano de pesos | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B derived (este) | 35B totales, ~3B activos (segun nomenclatura) | no disponible | apache-2.0 | 3,65 GB (bundle derivado) | Calidad degradada reconocida por el autor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos (segun nomenclatura) | no disponible | apache-2.0 | 113,6 GB (16 bits) | Modelo original de referencia |
| Cuantizacion 1-bit del mismo base | 35B | no disponible | apache-2.0 | ~4-5 GB estimado | Con perdida; el autor la descarta como comparacion valida |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Calidad degradada: el autor califica la release como "dirty" y admite que la salida es peor que la del modelo base.
- No es cuantizacion: no debe tratarse como un GGUF cuantizado estandar ni asumirse equivalencia con Q8_0 o Q4_K_M del modelo original.
- Coste de computo oculto: el renderizado anade tiempo de inferencia no cuantificado en la model card.
- Requisitos de disco elevados para conversion: hasta 232 GB para F32.
- Sin benchmarks ni evaluaciones: no hay datos de MMLU, HumanEval, GSM8K ni similares.
- Idiomas, contexto y capacidades del base no documentados en esta ficha.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Patentes provisionales del autor sobre la tecnica; posible incertidumbre sobre libertades de uso comercial de la derivacion, aunque la licencia del paquete es apache-2.0.
- Riesgo de alucinacion y sesgos: no evaluados; se heredan del modelo base y se agravan por la degradacion declarada.
- No apto para produccion segun la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/iamVOLSHi/qwen4-35b-a3b-derived-16bit-3.65gb
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://volshi.com/reduction/
