# inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, publicado por inclusionAI. Se trata de un modelo de vision y lenguaje (pipeline image-text-to-text) de 4.326 millones de parametros construido sobre Qwen3.5-4B, una arquitectura hibrida que combina Gated DeltaNet (GDN) con atencion clasica. El modelo fusiona 16 especialistas (10 generales y 6 verticales: OCR, GUI, medicina, robotica encarnada, comercio electronico y multilingue) mediante la tecnica de merging sin entrenamiento CADS-Flow descrita en el articulo arXiv:2612.38977.

La relevancia de esta release reside en la preservacion de la precision durante la cuantizacion: las 24 puertas de decaimiento y actualizacion de Gated DeltaNet se mantienen en BF16 sin cuantizar, los embeddings y la cabeza de salida se fijan en Q8_0 y el codificador de vision se distribuye en FP16 sin perdida (mmproj-F16.gguf). Ademas, la cuantizacion Q4_K_M se calibro con importance matrix sobre 100 fragmentos de 512 tokens multilingues, de codigo y cientificos, con una degradacion medida de perplexidad de solo el 2,03 % frente a BF16 en un conjunto de validacion estrictamente disjunto.

La distribucion incluye unicamente dos niveles de precision (Q8_0 y Q4_K_M) y funcionamiento directo con llama.cpp, Ollama y LM Studio, lo que permite ejecutar un VLM de 4B con vision en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido GDN (Gated DeltaNet) + atencion, con codificador de vision multimodal |
| Parametros totales | 4.326.350.848 (4,326 M) |
| Parametros activos | No aplica (no es MoE; fusion de 16 especialistas via model merging) |
| Longitud de contexto | 16384 tokens en la configuracion de servidor de ejemplo (`-c 16384`); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (4,30 GiB), Q4_K_M con imatrix (2,77 GiB); vision en F16 (641,3 MiB); puertas `ssm_beta_alpha` en BF16 sin cuantizar |
| Idiomas soportados | Ingles (en), chino (zh), multilingue (incluye especialista AfriqueQwen3.5-4B-50Langs) |
| Licencia | other (hereda licencias de los checkpoints fusionados) |
| Formato de pesos | GGUF (safetensors BF16 en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer hibrido que alterna capas de Gated DeltaNet (una variante de atencion lineal recurrente con estado) y capas de atencion estandar, lo que reduce coste de inferencia en secuencias largas manteniendo capacidad de recuperacion. Sobre este backbone, Uni-Merge fusiona 16 checkpoints especializados mediante CADS-Flow (Self-Calibrated Spectral Flow for Training-Free Model Merging, arXiv:2612.38977), un metodo de merging espectral sin entrenamiento adicional. Los especialistas verticales cubren OCR (incluyendo llamaindex/OCRia-1), interfaz grafica (GUI), dominio medico, robotica encarnada, comercio electronico y multilingue (incluyendo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, que cubre 50 idiomas).

La distribucion GGUF se genero con llama.cpp y un enfoque especifico de proteccion de precisión para la parte recurrente del modelo: las 24 matrices `blk.*.ssm_beta_alpha.weight` (puertas de decaimiento y actualizacion de Gated DeltaNet) permanecen en BF16, mientras que `token_embd` y `output` se cuantizan a Q8_0 para limitar la deriva del estado recurrente. El calibrado de la matriz de importancia (`imatrix`) se realizo sobre 100 fragmentos de 512 tokens, con `--process-output`, procedentes de texto multilingue, codigo y ciencia.

## Capacidades

- Generacion de texto conversacional multilingue (ingles, chino y otros idiomas).
- Razonamiento y comprension de imagenes: descripcion detallada, lectura de texto en imagen (OCR), interpretacion de graficos y capturas de interfaz grafica.
- Dominios verticales reforzados por fusion: OCR, GUI, medicina, robotica encarnada, comercio electronico y multilingue.
- Soporte multimodal image-text-to-text a traves de llama.cpp (`llama-mtmd-cli` y `llama-server` con `--mmproj-url`).
- Integracion compatible con API de OpenAI mediante `llama-server` (tag `endpoints_compatible`).
- Capacidad conversacional (tag `conversational`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos y facturas: el modelo combina OCR nativo (especialista OCRia) con generacion de texto para extraer campos estructurados de imagenes escaneadas sin pipelines separados de OCR mas LLM. El codificador de vision en FP16 preserva la precision en texto pequeno.
- Automatizacion de pruebas de interfaz grafica: el especialista GUI permite describir y razonar sobre capturas de pantalla para generar selectores o pasos de interaccion en agentes de automatizacion de aplicaciones.
- Asistente medico de segunda linea: el especialista de dominio medico fusionado puede respaldar resumen de informes e imagenes medicas en entornos controlados, con el aviso de que la licencia heredada debe revisarse antes de uso en produccion sanitaria.
- Atencion al cliente multilingue: la fusion con AfriqueQwen3.5-4B-50Langs-Instruct-v1 aporta cobertura de 50 idiomas, util en un servicio de soporte en ingle, chino y lenguas africanas con una sola instancia de 4B.
- Analisis de catalogo en comercio electronico: generacion de descripciones de producto, atributos y etiquetas a partir de imagenes, aprovechando el especialista de e-commerce y la ventana de 16384 tokens para procesar lotes de fichas.
- Robotica y sistemas encarnados: el especialista de embodied domain permite razonamiento sobre escenas y objetos en entornos embebidos con GPUs modestas, donde un VLM 4B en Q4_K_M (2,77 GiB) deja margen de VRAM para el resto del stack.
- Asistente local de codigo y ciencia: con soporte de llama.cpp y Ollama, se puede desplegar en estaciones de desarrollo para tareas de consulta sobre documentacion cientifica y fragmentos de codigo en ingles y chino.

## Benchmarks y rendimiento

La model card del GGUF solo publica medidas de perplexidad en un split de validacion estrictamente disjunto del texto de calibrado del imatrix (`llama-perplexity`, `-c 512`, 14 fragmentos):

| Cuantizacion | Perplejidad | Delta PPL vs BF16 | Ratio relativo |
|---|---:|---:|---:|
| BF16 (referencia) | 13,8148 +/- 0,6436 | +0,0000 | +0,00 % |
| Q8_0 | 13,8029 +/- 0,6429 | -0,0119 | -0,09 % |
| Q4_K_M | 14,0959 +/- 0,6592 | +0,2811 | +2,03 % |

No se han publicado en esta model card resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, DocVQA, etc.). El autor remite al modelo base BF16 (inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1) para la suite completa de benchmarks y el listado de especialistas fusionados.

## Requisitos de hardware

- VRAM para inferencia: Q4_K_M necesita aproximadamente 2,77 GiB de pesos mas 641,3 MiB de mmproj-F16 (unos 3,4 GiB) mas cache KV; con contexto de 16384 tokens conviene reservar 4-6 GiB en total.
- Q8_0: 4,30 GiB de pesos mas 641,3 MiB de mmproj-F16 (unos 4,9 GiB) mas cache KV; se recomienda disponer de 8 GiB de VRAM.
- GPU recomendadas: H100, A100 o L40S para servidores; en consumo encaja en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti (12 GB) e incluso tarjetas de 8 GB para Q4_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj-url` y `llama-mtmd-cli`), Ollama (`ollama run hf.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF:Q4_K_M`), LM Studio.
- Configuracion de ejemplo de la model card: `-c 16384 -ngl 99 -fa on` para offload completo a GPU y atencion flash activada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF | 4,326 M | 16384 (configuracion de ejemplo) | other (herencia de 16 checkpoints) | GGUF (Q8_0, Q4_K_M) | VLM hibrido GDN + atencion, 16 especialistas fusionados |
| Qwen/Qwen3.5-4B (base) | 4 B (aprox.) | no disponible | Apache-2.0 | safetensors | Backbone original; sin especialistas verticales |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (BF16) | 4,326 M | no disponible | other | safetensors BF16 | Referencia sin cuantizar; incluye suite de benchmarks completa |
| AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4 B (aprox.) | no disponible | CC-BY-4.0 | safetensors | Especialista multilingue integrado en el merge |

No se dispone de comparativas oficiales de rendimiento frente a Qwen3.5-4B original ni frente a otros VLM de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other` heredada de multiples checkpoints: incluye Modified AI Pubs OpenRAIL-M (OCRia-1) y CC-BY-4.0 (AfriqueQwen3.5-4B-50Langs-Instruct-v1) ademas de Apache-2.0 en el resto. El uso comercial debe revisarse termino a termino en la model card del modelo base.
- La cuantizacion Q4_K_M introduce una degradacion medible de perplejidad del 2,03 % frente a BF16 (13,8148 -> 14,0959); para tareas sensibles de OCR fino o exactitud de tokens conviene usar Q8_0.
- El modelo es una fusion sin entrenamiento (training-free merging); el rendimiento por dominio puede ser inferior al de cada especialista original en tareas fuera de la distribucion de calibracion.
- Riesgo de alucinacion: la percepcion visual y el texto generado no estan verificados en la distribucion; el uso en dominios medicos o de comercio electronico requiere validacion humana.
- La longitud maxima de contexto oficial del modelo base no es un dato publicado en esta model card; 16384 tokens es solo la configuracion de ejemplo.
- El modelfile GGUF no incluye las etiquetas de razonamiento think configuradas por defecto; el comportamiento del modo razonamiento con este formato no esta documentado.
- No se publican benchmarks de vision, herramientas o agentes para la version GGUF; solo perplexidad de texto.
- La carga del codificador de vision requiere proporcionar `mmproj-F16.gguf` explicitamente en llama.cpp, Ollama y LM Studio; omitirlo desactiva la capacidad multimodal.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-GGUF)
- [Modelo base BF16 en Hugging Face](https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1)
- [Pagina del proyecto Uni-Merge](https://www.inclusion-ai.org/Uni-merge/)
- [Repositorio GitHub Uni-merge](https://github.com/inclusionAI/Uni-merge)
- [Articulo arXiv:2612.38977 (CalibFlow: Self-Calibrated Spectral Flow for Training-Free Model Merging)](https://arxiv.org/abs/2612.38977)
- [Coleccion Uni-Mege en Hugging Face](https://huggingface.co/collections/inclusionAI/uni-merge)
- [OCRia-1](https://huggingface.co/llamaindex/OCRia-1)
- [AfriqueQwen3.5-4B-50Langs-Instruct-v1](https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1)
- [Contacto: yanhong.sjtu@gmail.com](mailto:yanhong.sjtu@gmail.com)
