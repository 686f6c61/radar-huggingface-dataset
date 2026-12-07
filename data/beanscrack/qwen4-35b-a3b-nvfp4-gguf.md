# beanscrack/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una cuantizacion comunitaria en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario beanscrack para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 56.376.752.381 parametros totales y aproximadamente 35.000 millones de parametros activos por token (denominacion A3B), que combina atencion lineal con atencion QSA y un mecanismo de hyper-connections. Esta version concreta emplea cuantizacion NVFP4 (formato de 4 bits de NVIDIA) en los expertos enrutados y FP8 E4M3 en las proyecciones de atencion, manteniendo el embedding de tokens, la salida, los expertos compartidos y el router en BF16.

La relevancia de esta ficha radica en que no se trata de una cuantizacion convencional generada con `llama-quantize`, sino de una conversion directa de un checkpoint calibrado con NVIDIA Model Optimizer, lo que preserva escalas de peso por tensor calibradas. Esto permite una degradacion de calidad muy contenida (incremento de perplejidad de solo +0,7% en Wikitext-2 y +1,5% en codigo) frente al modelo en BF16, con un tamano de archivo de 44,7 GB. Ademas, incluye soporte de decodificacion especulativa mediante una cabeza MTP (multi-token prediction) opcional afinada para codigo.

El modelo esta pensado para despliegues en hardware Blackwell (SM120) con llama.cpp, y su licencia Apache 2.0 facilita el uso comercial. La model card advierte que es una cuantizacion no oficial, no avalada por Qwen ni por NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion lineal, atencion QSA y hyper-connections |
| Parametros totales | 56.376.752.381 |
| Parametros activos | Aproximadamente 35.000 millones (denominacion A3B) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de uso (depende de la configuracion de llama.cpp) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 (atencion lineal, QSA, embedding PLE), BF16 (embedding de tokens, salida, expertos compartidos, router, hyper-connections, indexador QSA) |
| Idiomas soportados | No disponible en la informacion proporcionada; se mencionan prompts multilingues (zh, ja, ru, es, fr, ko, ar) en las pruebas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (44,7 GB el modelo principal; 3,76 GB la cabeza MTP opcional en BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 56.376 millones de parametros totales y unos 35.000 millones activos por token. Incorpora capas de atencion lineal combinadas con atencion QSA, ademas de hyper-connections, y un embedding n-gram por capas (PLE, per-layer token embedding) que en esta cuantizacion se almacena en FP8 E4M3. La arquitectura exacta, el numero de tokens de entrenamiento y la composicion del dataset del modelo base no se detallan en la informacion proporcionada; se remite a la model card upstream de Qwen para esos datos.

La cuantizacion se realizo calibrando un checkpoint con NVIDIA Model Optimizer usando 512 muestras de 2048 tokens, mayoritariamente codigo y trazas de agentes de ingenieria de software. Posteriormente se convirtio a GGUF con `convert_hf_to_gguf.py`, requiriendo un parche de aproximadamente 8 lineas en `conversion/qwen4exp.py` para aceptar la tabla PLE fusionada que exporta ModelOpt. Incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa, con una variante afinada para codigo que eleva la tasa de aceptacion de borradores del 52,2% al 73,0% en prompts de codigo y del 40,4% al 51,8% en prompts multilingues.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo, con rendimiento destacado en Python y C++ segun las metricas de perplejidad.
- Razonamiento matematico: 97,0% en GSM8K-200 con thinking desactivado.
- Soporte multilingue: se han probado prompts en chino, japones, ruso, espanol, frances, coreano y arabe.
- Decodificacion especulativa mediante cabeza MTP integrada y variante opcional afinada para codigo.
- Modo thinking (razonamiento extendido) segun la model card upstream; en las pruebas de esta ficha se uso con thinking desactivado.
- Capacidad de agente de codigo y trazas de ingenieria de software, reflejada en el dataset de calibracion.
- No incluye proyector de vision (mmproj): es un modelo exclusivamente de texto.

## Casos de uso

- Generacion de codigo en produccion: el modelo rinde con una perplejidad de 3,19 en codigo Python y C++, y la cabeza MTP afinada para codigo acelera la decodificacion un 20% (de 162 a 194 tok/s), lo que lo hace adecuado para asistentes de codigo de baja latencia en hardware Blackwell.
- Agentes de ingenieria de software: el calibrado con trazas de agentes de codigo y el soporte de contextos de hasta 32.768 tokens permiten gestionar tareas multi-paso con historial largo de herramientas y archivos.
- Razonamiento matematico asistido: con un 97,0% en GSM8K-200, es util para tutoria o resolucion de problemas aritmeticos en entornos con requisitos de precision alta.
- Atencion al cliente multilingue: las pruebas con prompts en siete idiomas y la ventana de contexto amplia permiten conversaciones multi-turno en varios idiomas, aunque la calidad por idioma no esta cuantificada en la informacion disponible.
- Despliegue en estaciones de trabajo Blackwell: al caber en una RTX PRO 6000 Blackwell (con el embedding PLE en RAM del sistema), es viable para prototipado e inferencia local en equipos de desarrollo.
- Servicio de inferencia con llama-server: la configuracion documentada (`llama-server` con `--jinja`, `-fa on`, `-ngl 99`) permite exponer el modelo como API compatible con endpoints para integraciones internas.
- Evaluacion comparativa de cuantizaciones: al publicar metricas de perplejidad, KLD y GSM8K frente a BF16, sirve como referencia para decidir el nivel de cuantizacion adecuado en pipelines de investigacion.

## Benchmarks y rendimiento

| Metrica | BF16 | NVFP4 (esta cuantizacion) |
|---|---|---|
| Perplejidad Wikitext-2 (80 chunks) | 7,2988 ± 0,137 | 7,3496 ± 0,137 (+0,7%) |
| Perplejidad codigo Python + C++ (60 chunks) | 3,1448 ± 0,057 | 3,1911 ± 0,058 (+1,5%) |
| KLD medio en codigo vs BF16 | — | 0,0940 |
| KLD mediano en codigo | — | 0,0102 |
| Mismo token top-1 que BF16 en codigo | — | 91,2% |
| GSM8K-200 (thinking off, greedy) | 98,0% (196/200) | 97,0% (194/200) |

Rendimiento de decodificacion especulativa (RTX PRO 6000 Blackwell Max-Q, 300 W, llama.cpp master a105b19, 512 tokens de salida, 3 tokens de borrador):

| Prompts | Cabeza de borrador | Tokens aceptados | Decodificacion (tok/s) |
|---|---|---|---|
| 12 prompts de codigo | original | 52,2% | 162 |
| 12 prompts de codigo | afinada para codigo | 73,0% | 194 (+20%) |
| 12 prompts multilingues | original | 40,4% | 137 |
| 12 prompts multilingues | afinada para codigo | 51,8% | 161 (+17%) |

## Requisitos de hardware

- VRAM estimada: el modelo principal ocupa 44,7 GB en disco; con `-ngl 99` el BF16 equivalente de 113 GB usaba unos 66 GB de VRAM, por lo que se espera una huella de VRAM inferior para NVFP4 pero no cuantificada en la informacion disponible.
- RAM del sistema: la tabla de embedding PLE en FP8 ocupa aproximadamente 20 GB y llama.cpp la mantiene en memoria host incluso con `-ngl 99`, por lo que hay que prever al menos esa cantidad de RAM.
- GPU probada: RTX PRO 6000 Blackwell (SM120) con CUDA; solo se ha validado en Blackwell.
- Cabe en GPU de consumo: no confirmado; el tamano del modelo y la RAM requerida sugieren GPUs de gama alta o profesional, pero no hay datos para GPUs de consumo como RTX 4090.
- Opciones de despliegue: llama.cpp (llama-server) con soporte Qwen4 (`qwen4exp`) y NVFP4; se requiere una version master reciente (probado en `59b7165` para el modelo y `a105b19` para MTP). No se documenta compatibilidad con vLLM, Ollama o TGI para este archivo GGUF concreto.
- Latencia y throughput: 162-194 tok/s en decodificacion con un solo request en RTX PRO 6000 Blackwell Max-Q, segun la cabeza de borrador empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (este) | 56,4B totales / ~35B activos | hasta 32.768 tokens (configurable) | NVFP4 + FP8 + BF16 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base, BF16) | 56,4B totales / ~35B activos | no disponible | BF16 | Apache 2.0 | safetensors en Hugging Face |
| beanscrack/Qwen4-35B-A3B-NVFP4 (safetensors) | 56,4B totales / ~35B activos | no disponible | NVFP4 calibrado | Apache 2.0 | safetensors en Hugging Face |
| beanscrack/Qwen4-35B-A3B-NVFP4-CodeMTP | 56,4B totales / ~35B activos | no disponible | NVFP4 con cabeza MTP para codigo | Apache 2.0 | safetensors en Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada para establecer una comparativa de rendimiento cruzada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria no oficial: no esta producida ni avalada por Qwen ni por NVIDIA; para capacidades, uso previsto y limitaciones debe consultarse la model card upstream.
- Solo se ha probado en hardware Blackwell (SM120) con una build concreta de llama.cpp; otros backends y GPUs no estan validados.
- Requiere una version de llama.cpp con soporte Qwen4 (`qwen4exp`) y NVFP4, ademas de un parche en el conversor para la tabla PLE fusionada.
- Consume aproximadamente 20 GB de RAM del sistema solo para el embedding PLE en FP8, ademas de la VRAM.
- No incluye proyector de vision: es exclusivamente texto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La calidad multilingue no esta cuantificada; las pruebas solo miden aceptacion de borradores, no calidad de salida.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion derivada conviene verificar los terminos del modelo base upstream.

## Enlaces

- Repositorio GGUF: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint safetensors NVFP4 calibrado: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4
- Variante con cabeza MTP para codigo: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-CodeMTP
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
