# Kryzern/Ember-4-35B-A3B

## Resumen

Ember-4-35B-A3B es una cuantizacion EXL3 del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario Kryzern bajo licencia Apache 2.0. Su objetivo es hacer viable la inferencia de un modelo MoE (mixture of experts) de gran tamano en una unica GPU de consumo con 16 GB de VRAM, manteniendo la mayor parte de la calidad del modelo original. Para ello emplea una asignacion empirica de precisiones por proyeccion (entre 2,5, 3,0 y 4,0 bits por peso) sobre 30.720 proyecciones, evitando en todo momento el umbral de 2,0 bpw que degrada la calidad de forma acusada.

El repositorio declara 8.287.559.296 parametros en los tensores safetensors, aunque el nombre comercial hace referencia al modelo base de 35B con 3B activos. Esta discrepancia es habitual en checkpoints cuantizados y conviene tenerla en cuenta al planificar el despliegue. El checkpoint ocupa 33,0 GB en disco e incorpora una cabeza especulativa MTP de 6 bits y una tabla n-gram PLE residente en CPU, que son las que permiten alcanzar velocidades de decodificacion superiores a 300 tok/s en una RTX 5070 Ti.

Su relevancia actual radica en que demuestra que un MoE multimodal con contexto de 128K puede ejecutarse en hardware de gama media-alta con un motor especifico (Ember Engine v2.0.0 o superior), a costa de una dependencia fuerte del ecosistema del autor y de no ser compatible con vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `Qwen/Qwen4-35B-A3B`), cuantizacion EXL3 con mezcla half-bit por proyeccion |
| Parametros totales | 8.287.559.296 (segun safetensors); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el modelo base se denomina A3B, ~3B activos, pero no se confirma en la model card) |
| Longitud de contexto | 128K tokens (soportado por el motor Ember) |
| Tipos de cuantizacion | EXL3 con mezcla de 2,5 / 3,0 / 4,0 bpw en proyecciones de expertos, 6,0 bpw en atencion densa y expertos compartidos, 5,0 bpw en `lm_head`, INT8 en hyper-connections; cabeza MTP a 6 bits; tabla PLE n-gram a 6 bits en CPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen4-35B-A3B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) y capacidades multimodales (pipeline `image-text-to-text`). La innovacion principal del checkpoint es la estrategia de asignacion de bits: en lugar de aplicar una precision uniforme, se resuelve un problema tipo knapsack sobre 30.720 proyecciones (`layer × expert × {gate, up, down}`) usando sensibilidad empirica, de modo que cada proyeccion recibe 2,5, 3,0 o 4,0 bpw segun su impacto en la perplejidad. Ninguna proyeccion de experto enrutado cae a 2,0 bpw, lo que segun el autor elimina el "acantilado de precision" tipico de las cuantizaciones agresivas.

El checkpoint incorpora ademas dos componentes auxiliares: una cabeza especulativa MTP de 6 bits (`mtp6.safetensors`, procedente de Qwen `1207`) que acelera la decodificacion, y una tabla n-gram PLE de 6 bits (14,60 GiB) que reside en CPU y se precarga en RAM. No se documentan en la informacion disponible los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la model card menciona etiquetas think y parametros de muestreo `temp=1.0 / top_p=0.95 / top_k=20`).
- Generacion y edicion de codigo, con dominio `code_edit` evaluado explicitamente en los benchmarks de calidad.
- Razonamiento matematico (dominio `math` evaluado con KL especifico).
- Vision nativa: el pipeline es `image-text-to-text` y el motor implementa vision lazy con 0 VRAM adicional.
- Tool calling y function calling nativos (dominio `tools` evaluado).
- Razonamiento multi-paso y agentes, heredado del modelo base.
- Decodificacion especulativa con MTP (hasta 2,67 tokens aceptados por paso en contexto de 16K).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el checkpoint mantiene un KL de 0,0126 en el dominio `code`, el mas bajo de la tabla, por lo que es adecuado para autocompletado y edicion de codigo en un equipo con GPU de 16 GB, sin enviar codigo a la nube.
- Razonamiento matematico asistido: con KL de 0,0420 en `math` (un 17,5% mejor que la receta ProCreations 3.05bpw), sirve para resolver problemas paso a paso en entornos educativos o de investigacion.
- Agentes con tool calling: el soporte nativo de function calling y el contexto de 128K permiten construir agentes que consulten APIs, ejecuten comandos y mantengan estado a lo largo de conversaciones largas.
- Analisis de documentos e imagenes: la vision nativa con 0 VRAM adicional permite procesar capturas, diagramas y PDFs escaneados junto con texto en una sola GPU de consumo.
- Procesamiento de contexto largo en local: con 128K de contexto y decodificacion de 210 tok/s a 96K, es viable resumir o consultar repositorios y expedientes extensos en una estacion de trabajo.
- Servidor OpenAI-compatible para prototipado: el motor expone `http://127.0.0.1:19124/v1`, lo que permite integrar el modelo en aplicaciones existentes que ya usan la API de OpenAI sin cambios de codigo.
- Evaluacion de cuantizaciones: util como referencia para investigadores que quieran reproducir o comparar estrategias de asignacion de bits en modelos MoE multimodales.

## Benchmarks y rendimiento

Calidad (24.675 tokens held-out, 6 dominios, referencia teacher a 6,05 bpw con PPL 1,9840):

| Modelo | VRAM Ember | KL global ↓ | Top-1 ↑ | PPL ↓ | KL `code` | KL `math` | KL `reasoning` | KL `tools` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ember-4-35B-A3B | 13,00 GiB | 0,02332 | 96,24% | 1,9894 | 0,0126 | 0,0420 | 0,0189 | 0,0294 |
| ProCreations 3.05bpw + NG8 | 13,91 GiB | 0,02345 | 96,28% | 1,9852 | 0,0112 | 0,0509 | 0,0192 | 0,0264 |
| turboderp 3.17bpw_h4_ng8 | 13,28 GiB | 0,03133 | 95,32% | 1,9910 | 0,0162 | 0,0595 | 0,0263 | 0,0384 |
| Uniforme (2,5, 2,5, 3,0) + spine 6b | 11,92 GiB | 0,04003 | 94,96% | 2,0077 | 0,0216 | 0,0757 | 0,0294 | 0,0490 |
| turboderp 2.65bpw_h4_ng8 | 11,24 GiB | 0,04659 | 94,37% | 2,0154 | 0,0265 | 0,0843 | 0,0351 | 0,0592 |
| Mia-AiLab 16GB (40×(2,2,4) en `mul1`+) | 11,79 GiB | 0,05578 | 93,64% | 2,0226 | 0,0340 | 0,0921 | 0,0419 | 0,0710 |

Velocidad (RTX 5070 Ti 16 GB, Windows, contexto 128K, Ember Engine v2.0.0):

| Contexto | Prefill | Decode (MTP) | Aceptados medios |
|---|---:|---:|---:|
| Corto (~1K) | — | 321,7 tok/s | 2,60 |
| 16K | 1.867 tok/s | 281,4 tok/s | 2,67 |
| 48K | 1.898 tok/s | 269,1 tok/s | 2,59 |
| 96K | 1.884 tok/s | 209,6 tok/s | 2,27 |
| Sin MTP | — | 117,7 tok/s | 1,00 |

## Requisitos de hardware

- VRAM: 12,997 GiB cargados en GPU segun el autor, con 0,5-0,8 GiB libres en una RTX 5070 Ti de 16 GB y sin spill WDDM.
- RAM de sistema: 32 GB o mas recomendados (14,60 GiB para la tabla n-gram PLE precargada, ~1,7 GiB para embeddings fijados y archivo KV de 128K).
- GPU recomendadas: RTX 50 series (`sm_120a`, driver CUDA 13) es la unica configuracion probada y ajustada; cualquier NVIDIA con 16 GB o mas deberia poder cargarla, pero no se documentan pruebas en otras arquitecturas.
- Cabe en GPU de consumo: si, en RTX 5070 Ti de 16 GB y presumiblemente en RTX 4080/4090 de 16-24 GB, aunque sin validacion publicada.
- Opciones de despliegue: exclusivamente Ember Engine v2.0.0 o superior (`qwen4_worker.exe` + `ember_qwen4_serve.py` + `ember_qwen4.bat`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 con mezcla half-bit requiere el motor del autor.
- Latencia y throughput: 269-322 tok/s en decodificacion hasta 48K de contexto, 210+ tok/s a 96K, ~1.880 tok/s en prefill por lotes, 117,7 tok/s sin MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | KL global | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ember-4-35B-A3B | 8,29B (safetensors) / base 35B-A3B | 128K | 13,00 GiB | 0,02332 | Apache 2.0 | HF, motor propio |
| ProCreations 3.05bpw + NG8 | mismo base | 128K | 13,91 GiB | 0,02345 | Apache 2.0 (heredada) | HF |
| turboderp 3.17bpw_h4_ng8 | mismo base | 128K | 13,28 GiB | 0,03133 | Apache 2.0 (heredada) | HF |
| Mia-AiLab 16GB (40×(2,2,4)) | mismo base | 128K | 11,79 GiB | 0,05578 | Apache 2.0 (heredada) | HF |

Ember-4 destaca por obtener el menor KL global de la comparativa con menos VRAM que ProCreations y turboderp, aunque ProCreations obtiene mejor KL en `code` y `tools`. La contrapartida es la dependencia exclusiva de Ember Engine, mientras que las alternativas de turboderp suelen ser compatibles con ecosistemas de cuantizacion mas extendidos.

## Limitaciones y advertencias

- Dependencia total de Ember Engine v2.0.0+: no funciona en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en infraestructura existente.
- Solo validado en RTX 50 series con Windows y driver CUDA 13; el rendimiento en otras GPU o en Linux no esta documentado.
- El checkpoint declara 8,29B de parametros en safetensors frente al nombre comercial 35B-A3B, lo que puede inducir a error al dimensionar recursos.
- La tabla PLE n-gram de 14,60 GiB debe residir en RAM; con menos de 32 GB el sistema puede recurrir a swap y degradar gravemente el rendimiento.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la model card.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia Apache 2.0 heredada, permisiva para uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de los benchmarks declarados.
- El modelo base `Qwen/Qwen4-35B-A3B` y el motor Ember Engine son dependencias externas que pueden cambiar o desaparecer.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor: https://github.com/Kryzern/ember-engine
- Releases del motor: https://github.com/Kryzern/ember-engine/releases/latest
- Mirror del motor en HF: https://huggingface.co/Kryzern/ember-engine
