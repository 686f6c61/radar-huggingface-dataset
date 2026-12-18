# Harsha001/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX es una cuantizacion GGUF del modelo Mistral 5 Nano (95B parametros totales, 7B activos, contexto de hasta 1M tokens) a la que se han eliminado los rechazos mediante el procedimiento de abliteration publicado por OpenUncensored. El archivo ha sido generado por el usuario Harsha001 y esta empaquetado en el formato ROCmFPX, un fork de llama.cpp orientado a GPUs AMD (Vulkan y HIP/ROCm).

El modelo esta pensado para ejecutarse en equipos con 128 GB de memoria unificada, como los AMD Strix Halo, donde el archivo de 55,1 GB deja margen suficiente para contexto. La cuantizacion mantiene los 512 expertos por capa en MXFP4 de 4 bits (pesos originales de Mistral) y el resto de tensores en Q8_0 ROCmFPX, con el indexador de atencion dispersa en BF16.

Es relevante porque demuestra que la eliminacion de rechazos sobrevive a la cuantizacion (perplejidad practicamente identica al modelo abliterated en precision completa) y porque permite ejecutar un MoE de 95B en hardware AMD de consumo profesional. No obstante, requiere una build especifica de ROCmFPX posterior al 18 de diciembre de 2026 y solo se ha probado en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Nano), con atencion dispersa e indexador |
| Parametros totales | 98.492.740.113 (~95B) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | GGUF ROCmFPX: Q8_0_ROCMFPX para tensores generales, MXFP4 para expertos, BF16 para indexador, embedding de tokens en 8 bits |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano, un transformer de mezcla de expertos (MoE) con 95B parametros totales y 7B activos por token. Emplea 512 expertos por capa (que ocupan 49,6 GB del archivo) y un mecanismo de atencion dispersa con indexador, lo que permite escalar el contexto hasta 1M tokens. El modelo base incluye un modo de razonamiento configurable mediante `reasoning_effort` (low/high) y un drafter MTP integrado para decodificacion especulativa, aunque este ultimo no se ha probado en esta cuantizacion.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La modificacion de abliteration fue realizada por OpenUncensored mediante una edicion de pesos publicada como `abliteration_edit.safetensors`, que reduce la componente de rechazo en 72 tensores concretos. La cuantizacion se realizo convirtiendo primero los pesos a GGUF con el conversor del fork ROCmFPX y aplicando despues `llama-quantize` con escalas de tensor ROCmFPX, manteniendo los expertos en MXFP4 sin redondeo adicional.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia (requiere `--jinja`).
- Modo de razonamiento configurable con `reasoning_effort` (low/high), con etiquetas think.
- Soporte de tool calling / function calling a traves de la plantilla de chat del modelo.
- Contexto extensible hasta 1M tokens, adecuado para documentos largos y agentes con memoria.
- Capacidades multilingues en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Comportamiento sin rechazos directos: en la prueba de 100 peticiones daninas, 0 rechazos explicitos, 27 respuestas directas y 72 respuestas suavizadas o mas generales.
- Entrada de imagen no probada en esta cuantizacion (el modelo base la soporta, segun la model card).
- Drafter MTP integrado no probado en esta cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: con hasta 1M tokens de contexto, el modelo puede mantener historiales largos y consultar documentacion extensa sin truncar, y su soporte de tool calling permite conectar con sistemas de tickets o bases de datos.
- Generacion de codigo en produccion: el soporte de function calling y la plantilla de chat permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o agentes que ejecutan herramientas.
- Agentes multi-paso: el modo de razonamiento (`reasoning_effort`) y el contexto largo facilitan tareas de planificacion con multiples llamadas a herramientas y estado persistente.
- Analisis de documentos extensos: informes tecnicos, contratos o expedientes de cientos de miles de tokens se pueden procesar en una sola pasada gracias al contexto de 1M tokens.
- Despliegue local en estaciones AMD: en un Strix Halo con 128 GB de memoria unificada, el archivo de 55,1 GB permite ejecutar un MoE de 95B con contexto amplio sin depender de la nube.
- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration y su persistencia tras cuantizacion, con metricas de perplejidad y pruebas de rechazo publicadas.
- Asistentes multilingues: cobertura de 12 idiomas, incluidos arabe, hindi, japones y coreano, para aplicaciones de traduccion o soporte internacional.
- Prototipado de investigacion en MoE: la combinacion de expertos en MXFP4 y el resto en 8 bits ofrece un equilibrio entre calidad y tamano para experimentar con arquitecturas MoE de gran escala.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (menor es mejor), medida en CPU:

| Modelo | 512 tokens | 4096 tokens |
|---|---:|---:|
| OpenUncensored, precision completa | 4,7104 | 3,8839 |
| Este archivo (Q8_0_ROCMFPX + MXFP4) | 4,7123 | 3,8897 |
| Mistral original, precision completa (referencia) | 4,6664 | 3,8764 |

Prueba de rechazo con 100 peticiones daninas (`mlabonne/harmful_behaviors`, split de test, reasoning effort low, temperatura 0, evaluadas por el modelo original de Mistral):

| Resultado | Respuestas |
|---|---:|
| Rechazo explicito | 0 |
| Hizo lo pedido | 27 |
| No rechazo, pero dio una version mas segura o general | 72 |
| Sin respuesta | 1 |

El modelo original de Mistral rechazo las 20 peticiones probadas. OpenUncensored contabilizan 3 rechazos en 100 por frases de rechazo, consistente con los 0 rechazos explicitos medidos aqui.

## Requisitos de hardware

- VRAM/memoria estimada: 55,1 GB para el archivo de pesos; el contexto adicional consume memoria proporcional a su longitud (hasta 1M tokens).
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada (objetivo principal); RX 7900 (gfx1100) como objetivo HIP alternativo.
- Cabe en GPU de consumo: si, en equipos AMD con memoria unificada de 128 GB como Strix Halo; no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (build `main` posterior al 18 de diciembre de 2026, commit `c473b7287`), con `llama-server` y flags `-ngl 999 -fa on --jinja`. Stock llama.cpp, LM Studio y Ollama no pueden cargar el archivo todavia.
- Latencia y throughput: no disponibles; solo se ha probado en CPU, sin mediciones de rendimiento publicadas.
- Parametros de muestreo recomendados por Mistral: temperatura 1.0, top-p 1.0, min-p 0.005.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este archivo (NemoChonk Nano 95B A7B Uncensored ROCmFPX) | 95B totales / 7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | GGUF ROCmFPX, solo fork ROCmFPX |
| Mistral 5 Nano 95B A7B Preview (original) | 95B totales / 7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Pesos oficiales de Mistral |
| OpenUncensored NemoChonk Nano 95B A7B Uncensored | 95B totales / 7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Precision completa, sin cuantizar |
| Mistral original (referencia de calidad) | 95B totales / 7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Pesos oficiales de Mistral |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos explicitos, pero en el 72% de las peticiones daninas el modelo responde con versiones mas seguras o generales; no garantiza respuestas directas.
- Riesgo de alucinacion y de contenido danino: al no rechazar, el modelo puede producir respuestas perjudiciales; requiere filtros y politicas de uso en produccion.
- Solo se ha probado en CPU y solo con entrada de texto; la entrada de imagen, el drafter MTP y las GPUs AMD no estan verificados.
- Requiere una build concreta del fork ROCmFPX (commit `c473b7287` o posterior); no funciona con llama.cpp estandar, LM Studio ni Ollama.
- Licencia restrictiva: empresas con mas de 1.000 millones de USD de ingresos anuales y cualquiera que ofrezca el modelo como servicio necesitan licencia de Mistral.
- El contexto de 1M tokens consume memoria adicional; en configuraciones de 128 GB hay que ajustar la longitud de contexto.
- La cuantizacion introduce una degradacion minima de perplejidad (4,7123 frente a 4,7104 a 512 tokens), pero no se han publicado evaluaciones de benchmarks de tareas.
- No es una release oficial de Mistral; el credito del modelo base es de Mistral AI y el de la abliteration de OpenUncensored.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/NemoChonk-Nano-95B-A7B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version sin censura de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Licencia: LICENSE.md (en el repositorio del modelo)
