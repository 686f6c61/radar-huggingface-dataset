# lavendercomputing/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF es una cuantizacion GGUF de baja precision del modelo base nokeepai/Inkling-2-Mini-Unbound, publicada por lavendercomputing dentro de su linea experimental de compresion GSQ-RCO. El repositorio contiene pesos cuantizados en formato GGUF (library `gguf`, repo de 8,9 GB) orientados a inferencia local con llama.cpp y derivados. La ficha se centra en esta variante cuantizada, no en el modelo completo sin cuantizar.

La relevancia tecnica reside en el metodo de compresion: GSQ (Gumbel-Softmax Sampling para cuantizacion escalar de baja precision) y RCO (compresion con restricciones exactas de presupuesto via variedades de Riemann), ambos con papers asociados (arXiv 2604.18556 y 2605.00649). La model card indica que la version v3.1 experimental, los checksums y la evaluacion se publican en el repositorio original GSQ-RCO, no en este. El modelo esta orientado a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0.

El dato de parametros del repositorio aparece marcado como no verificado, por lo que no se infiere tamano de pesos ni VRAM a partir del tamano del repo. Gran parte de las especificaciones del modelo base (arquitectura, contexto, datos de entrenamiento) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base nokeepai/Inkling-2-Mini-Unbound; arquitectura no detallada en la informacion) |
| Parametros totales | no disponible (recuento de parametros sin verificar, no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; variante GSQ40-RCO (cuantizacion escalar de baja precision via Gumbel-Softmax); se menciona una version Q2_0 con NVFP4 nativo en el repo original |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, atencion lineal, MoE o hibrido) ni sobre el volumen o composicion de los datos de entrenamiento, el uso de RLHF/DPO u otras tecnicas de ajuste. Tampoco se indican innovaciones de inferencia como decodificacion especulativa.

La innovacion documentada corresponde al proceso de compresion de esta variante cuantizada: GSQ emplea muestreo Gumbel-Softmax para aproximar cuantizacion escalar de alta precision en regimenes de baja precision, y RCO aborda la compresion con restricciones exactas de presupuesto mediante variedades de Riemann. La model card remite al repositorio original GSQ-RCO para checksums y evaluacion de la version v3.1 experimental.

## Capacidades

- Generacion de texto en ingles (pipeline: text-generation).
- Inferencia local via formato GGUF, compatible con llama.cpp y herramientas derivadas.
- No se documentan en la informacion proporcionada capacidades de razonamiento extendido, pensamiento en cadena explicito, tool calling, function calling, agentes, vision, audio ni multilingueismo mas alla del ingles.
- No se mencionan etiquetas think ni modos de pensamiento.

## Casos de uso

- Inferencia local en estaciones de trabajo: cargar el GGUF en llama.cpp para generar texto en ingles sin conexion a la nube, aprovechando la cuantizacion de baja precision para reducir huella de memoria.
- Prototipado de aplicaciones de texto en entornos con GPU consumer: usar este GGUF para pruebas de generacion de texto y evaluar la calidad de la cuantizacion GSQ40-RCO frente al modelo base sin cuantizar.
- Investigacion en compresion de LLM: emplear esta variante como material reproducible junto con los papers GSQ y RCO para estudiar el impacto de la cuantizacion escalar de baja precision con presupuestos exactos.
- Despliegue en bordes o entornos restringidos de memoria: la categoria GGUF de baja precision facilita ejecutar generacion de texto en hardware con VRAM limitada, siempre que el modelo base sea del tamano adecuado (no confirmado en la informacion).
- Integracion en pipelines de generacion de texto en servidores CPU: mediante llama.cpp se pueden construir servicios de texto por lotes sin GPU, sujeto a validar el rendimiento real.
- Evaluacion comparativa de cuantizaciones: comparar la salida de este GGUF con la version Q2_0 + NVFP4 publicada en el repo original para seleccionar la variante adecuada en funcion de calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los checksums y la evaluacion se publican en el repositorio original Inkling Unbound GSQ-RCO, no en este, por lo que no se dispone de cifras verificables aqui.

## Requisitos de hardware

- VRAM estimada: no disponible (el recuento de parametros no esta verificado y no se infiere del tamano de 8,9 GB del repo).
- GPU recomendadas: no disponible en la informacion proporcionada; por el formato GGUF de baja precision seria apto para GPU consumer, pero no se puede confirmar sin datos de parametros.
- Compatibilidad con GPU consumer: no confirmada; dependeria del tamano del modelo base y de la cuantizacion concreta seleccionada.
- Opciones de despliegue: llama.cpp y ecosistemas compatibles con GGUF (el repo usa la libreria `gguf`). vLLM, TGI y Ollama no se mencionan explicitamente.
- Latencia y throughput: no disponibles.
- Nota: la model card menciona una variante Q2_0 + NVFP4 nativo (archivo `...v3.1-GSQ40-RCO-u300-Q2Fix-NVFP4-2.75.gguf`) publicada en el repo original, orientada a aprovechar cuantizacion FP4 en hardware compatible, pero no se detallan requisitos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF (este) | no disponible | no disponible | sin benchmarks en la informacion | Apache 2.0 | HF GGUF, 275 descargas |
| nokeepai/Inkling-2-Mini-Unbound (base) | no disponible | no disponible | no disponible | no disponible en esta informacion | HF (modelo base) |
| Inkling-2-Mini-Unbound-GSQ-RCO-GGUF (original v3.1) | no disponible | no disponible | evaluacion publicada alli segun la card | no disponible en esta informacion | HF repo original |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los LLM; no se aportan evaluaciones que lo cuantifiquen para esta variante.
- Idioma: solo se declara ingles; no hay soporte multilingue confirmado.
- Contexto: no disponible; no se puede planificar el uso en conversaciones largas sin confirmarlo.
- Cuantizacion de baja precision: GSQ40-RCO/Q2_0/NVFP4 implican perdida de calidad potencial frente al modelo base; no hay evaluacion cuantitativa en este repo.
- Datos sin verificar: el recuento de parametros del repo esta sin verificar; no deben extraerse conclusiones de memoria o VRAM a partir del tamano del repo.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base `nokeepai/Inkling-2-Mini-Unbound` y del repo original antes de produccion.
- Version experimental: la v3.1 se describe como experimental; reproducibilidad y soporte pueden ser limitados.
- Modelo con 275 descargas y 0 likes; comunidad y validacion externa muy reducidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repo original GSQ-RCO: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF
- Descarga Q2_0 + NVFP4: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/blob/main/Inkling-2-Mini-Unbound-v3.1-GSQ40-RCO-u300-Q2Fix-NVFP4-2.75.gguf
- Version v2 UGGF: https://huggingface.co/lavendercomputing/Inkling-2-Mini-Unbound-GSQ-RCO-GGUF/tree/v2-u575
- Paper GSQ: https://huggingface.co/papers/2604.18556
- Paper RCO: https://huggingface.co/papers/2605.00649
