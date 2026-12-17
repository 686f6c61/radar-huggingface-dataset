# andrewleech/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt

## Resumen

Qwen4-35B-A3B-UD-Q6_K_XL-Basalt es una conversion de formato del modelo Qwen4-35B-A3B de Qwen, en concreto de la cuantizacion Q6_K_XL publicada por Unsloth, empaquetada como un unico fichero Basalt v2 por el usuario andrewleech. El paquete integra el modelo principal, el proyector de vision, el tokenizador y un drafter de prediccion multi-token (MTP) en un solo archivo de 53,7 GB, eliminando la necesidad de un fichero `mmproj` separado.

El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, orientado a tareas de imagen-texto a texto y con capacidad de vision. La conversion no implica entrenamiento adicional: los expertos enrutados usan Q6_K para gate, up y down, mientras que el drafter MTP independiente emplea expertos Q2_0.

Su relevancia radica en que permite desplegar un modelo MoE multimodal de 35B en hardware de gama alta con VRAM limitada mediante residencia parcial de expertos, y en que el formato Basalt v2 con MTP habilita decodificacion especulativa integrada. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y prediccion multi-token (MTP) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | No disponible (el autor verifico recuperacion en un prompt de 61.656 tokens, pero no el contexto maximo anunciado) |
| Tipos de cuantizacion | Q6_K_XL (expertos enrutados Q6_K en gate/up/down; drafter MTP con expertos Q2_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (fichero unico `.basalt`; no es GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Esta variante anade un modulo de vision (proyector) y un drafter de prediccion multi-token (MTP) para decodificacion especulativa. El paquete Basalt v2 incluye el proyector, el tokenizador y el drafter dentro del mismo fichero, sin `mmproj` externo.

No se ha realizado entrenamiento adicional en esta conversion: se trata de un cambio de formato a partir de los dos shards GGUF UD-Q6_K_XL de Unsloth (con `--compat-bf16` para proyecciones pequenas), reemplazando el drafter intermedio por las secciones MTP y el vocabulario de borrador de un paquete Qwen4 NVFP4 Basalt, reconstruyendo HC8, copiando el proyector de vision y regenerando el vocabulario de vision desde el tokenizador Q6. Los expertos del modelo principal no provienen del paquete NVFP4. El autor verifico que los hashes SHA-256 de las 17 secciones de payload coinciden con la reconstruccion desde entradas publicas.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento de imagen-texto a texto (pipeline `image-text-to-text`), con reconocimiento de colores y palabras impresas verificado por el autor.
- Prediccion multi-token (MTP) integrada para decodificacion especulativa mediante el drafter incluido en el paquete.
- Capacidad de vision con proyector integrado en el fichero Basalt, sin necesidad de `mmproj` separado.
- Soporte de contexto largo: el autor verifico recuperacion en un prompt de 61.656 tokens.
- Compatibilidad con despliegue mediante residencia parcial de expertos (offload a RAM host).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Despliegue multimodal en hardware con VRAM limitada: el motor Lapilli puede mantener parte de los expertos en GPU y el resto en RAM host (el autor mantuvo 9.300 de 10.240 expertos enrutados en dos Tesla V100 de 16 GB), lo que permite servir un MoE de 35B con vision en configuraciones que no cabrian el modelo completo en VRAM.
- Procesamiento de documentos con imagenes y texto: el pipeline `image-text-to-text` con proyector integrado permite extraer texto impreso y describir contenido visual en flujos de digitalizacion, aprovechando la ventana de contexto verificada de mas de 61.000 tokens para documentos extensos.
- Inferencia con decodificacion especulativa: el drafter MTP incluido en el paquete Basalt permite acelerar la generacion sin gestionar un modelo borrador separado, util en servicios de generacion de texto de baja latencia.
- Recuperacion de informacion en contextos largos: la capacidad verificada de retrieval en prompts de 61.656 tokens lo hace adecuado para sistemas RAG con muchos fragmentos recuperados o analisis de conversaciones extensas.
- Servicio de chat multimodal en entornos con licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de uso, con entrada de imagen y texto.
- Evaluacion y experimentacion con formatos Basalt: el repositorio incluye scripts de conversion y merge reproducibles, util para investigadores que quieran reconstruir el paquete o adaptar el flujo a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha medido la calidad frente a BF16.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 53,7 GB, por lo que no cabe en una GPU consumer de 24 GB ni en dos V100 de 16 GB combinadas (32 GB). El autor lo ejecuto en dos Tesla V100 SXM2 de 16 GB con NVLink usando residencia parcial de expertos (9.300 de 10.240 expertos enrutados en GPU, el resto en RAM host).
- GPU recomendadas: el autor solo verifico dos Tesla V100 SXM2 de 16 GB con NVLink. No hay datos de pruebas en A100, H100 ni RTX 4090.
- GPU consumer: no cabe en RTX 4090 (24 GB) sin offload sustancial de expertos a RAM host; no se han publicado pruebas en ese escenario.
- Opciones de despliegue: Lapilli (build con soporte de expertos agrupados Q6_K, PR #23), con split vision (PR #21), elastic KV (PR #22) y residencia parcial de expertos. El autor no probo una release estandar. No es compatible con llama.cpp ni Ollama al no ser GGUF.
- Latencia y throughput: no disponibles. El autor uso INT8 KV, chunk de prefill de 4096 tokens y cinco slots, pero no publico cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q6_K_XL-Basalt | 35B totales / 3B activos | No disponible (verificado 61.656 tokens) | Basalt v2 | Apache 2.0 | Conversion con vision y MTP integrados |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo base original |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | GGUF | No disponible | Cuantizacion Q6_K_XL de origen, sin empaquetado Basalt |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | Basalt | No disponible | Paquete Basalt publico usado como donante de MTP y proyector |

## Limitaciones y advertencias

- Es una conversion de formato sin entrenamiento adicional; la calidad depende integramente del modelo base Qwen4-35B-A3B y de la cuantizacion Q6_K_XL de Unsloth.
- No se ha medido la calidad frente a BF16, por lo que la degradacion por cuantizacion no esta cuantificada.
- El autor no ha probado el contexto maximo anunciado por el modelo base; solo verifico recuperacion en 61.656 tokens.
- No se ha probado una release estandar de Lapilli: solo un build local con split vision, elastic KV y residencia parcial de expertos.
- El fichero no es GGUF, por lo que no es compatible con llama.cpp, Ollama ni otras herramientas basadas en GGUF.
- Requiere un build de Lapilli con soporte de expertos agrupados Q6_K (PR #23); versiones sin ese soporte no podran cargarlo.
- El paquete excede la VRAM combinada de dos V100 de 16 GB, obligando a offload de expertos a RAM host, lo que afecta al rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion por parte de la comunidad.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Las herramientas de Lapilli incluidas en `scripts/` mantienen licencia MIT, distinta de la Apache 2.0 de los pesos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andrewleech/Qwen4-35B-A3B-UD-Q6_K_XL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad/UD-Q6_K_XL
- Paquete Basalt donante: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt/tree/48ac27498ea36dbcc56db55fe96eba6b4b05626a
- Motor Lapilli: https://github.com/chris83-dev/lapilli-v100
- PR de soporte de expertos agrupados Q6_K: https://github.com/chris83-dev/lapilli-v100/pull/23
- PR de split vision: https://github.com/chris83-dev/lapilli-v100/pull/21
- PR de elastic KV: https://github.com/chris83-dev/lapilli-v100/pull/22
- Herramientas de conversion Lapilli: https://github.com/chris83-dev/lapilli-v100/tree/5e0c7193e532e91b8c14bc2c4c9f5c0dad2b345b/tools/convert
