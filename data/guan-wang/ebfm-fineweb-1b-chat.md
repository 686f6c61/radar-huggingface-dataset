# guan-wang/EBFM-Fineweb-1B-CHAT

## Resumen
EBFM-Fineweb-1B-CHAT (denominado internamente EBFM-Fineweb-974M-CHAT, variante d26) es un modelo de lenguaje basado en energia (energy-based language model, EBFM) de la familia OpenEBFM, desarrollado por el autor guan-wang en el marco del proyecto OpenEBFM. Se trata de un modelo preentrenado sobre el corpus FineWeb y posteriormente ajustado con supervisión (SFT) para conversacion, exportado en formato compatible con Hugging Face Transformers.

El modelo cuenta con 973.749.504 parametros (etiquetado como escala 974M) y una arquitectura propia de tipo EBFM con 26 bloques transformer, dimension de embedding de 1664, 13 cabezas de atencion y una longitud de contexto de 2048 tokens. Emplea un vocabulario de 32768 tokens y se distribuye bajo licencia MIT, lo que facilita su uso comercial y experimental.

Su relevancia radica en que propone una alternativa a los modelos autoregresivos convencionales mediante el paradigma de modelos dirigidos por energia (energy-steered models), descrito en el informe tecnico OpenESM. La exportacion compatible con Transformers, junto con su tamano cercano a los 1000 millones de parametros, lo situa en el rango de modelos desplegables en GPU de consumo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | EBFM (energy-based language model) personalizada, variante d26, 26 bloques transformer, codigo remoto `modeling_ebfm.py` |
| Parametros totales | 973.749.504 (etiquetado como 974M) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) con configuracion y tokenizador propios |
| Dimension de embedding | 1664 |
| Cabezas de atencion | 13 |
| Vocabulario | 32768 tokens |
| Tokenizador | tiktoken (archivo `tokenizer.pkl` y `tokenizer_config.json`) |
| Requiere codigo remoto | Si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo se basa en una implementacion propia de la familia OpenEBFM, un enfoque de modelos de lenguaje basados en energia en lugar de la generacion autoregresiva estandar. La configuracion exportada especifica 26 bloques transformer, dimension de embedding 1664 y 13 cabezas de atencion, con una ventana de 2048 tokens y un vocabulario de 32768 tokens gestionado por un tokenizador tiktoken.

El entrenamiento consta de dos fases documentadas: preentrenamiento sobre el dataset FineWeb y un ajuste posterior con superfinicion supervisada (SFT) para convertir el modelo en un modelo de chat. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El componente de metrica EBFM se apoya en una tabla de bytes de tokens (`token_bytes.pt`). La innovacion principal es el uso de un paradigma energy-steered descrito en el articulo OpenESM (arXiv:2610.33005), con soporte para tareas de `fill-mask` segun la etiqueta de pipeline del repositorio.

## Capacidades
- Generacion de texto y conversacion tras el ajuste SFT de chat.
- Relleno de mascaras (fill-mask) segun la etiqueta `pipeline_tag` declarada.
- Modelado de lenguaje basado en energia: puntuacion de secuencias mediante una funcion de energia en lugar de probabilidad autoregresiva convencional.
- Integracion con la API de Hugging Face Transformers mediante `AutoModelForMaskedLM` y codigo remoto (`trust_remote_code=True`).
- Capacidades multiturno basicas derivadas del ajuste de chat, limitadas a la ventana de 2048 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Experimentacion en investigacion sobre modelos de lenguaje basados en energia: el modelo sirve como referencia reproducible de la familia OpenEBFM (escala 974M) para comparar el paradigma EBFM frente a modelos autoregresivos de tamano similar.
- Generacion de texto de proposito general: con 2048 tokens de contexto y ajuste de chat, es adecuado para respuestas conversacionales cortas en prototipos.
- Relleno de mascaras y tareas de completado de huecos: la etiqueta `fill-mask` sugiere uso en tareas de prediccion de tokens ocultos, util en evaluacion linguistica o reparacion de texto.
- Ajuste fino (fine-tuning) sobre datos propios: al estar en safetensors y con licencia MIT, puede ser entrenado con codigo Transformers y reutilizado en dominios especificos.
- Analisis y puntuacion de secuencias mediante la funcion de energia: util en investigacion sobre re-ranking o evaluacion de hipotesis dentro del marco EBFM.
- Despliegue en entornos de GPU de consumo con fines de prototipado y docencia: el tamano (~974M) permite inferencia en tarjetas con 16-24 GB de VRAM en precision mixta o cuantizacion (esta ultima no documentada).
- Integracion en pipelines de NLP con la libreria Transformers: permite usar el modelo en entornos ya basados en `pipeline` y APIs de `transformers` mediante la carga con codigo remoto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4-5 GB en fp16/bf16 (973,7 M de parametros x 2 bytes) mas overhead de tokens y activaciones; en fp32 se aproxima a 4 GB solo para pesos y ~8-10 GB con activaciones tipicas, aunque no hay mediciones publicadas.
- GPU recomendadas: GPU consumer de 16 GB o superior (RTX 4090, RTX 4080) para fp16/bf16; A10G, A100 o H100 para entornos de servidor sin problemas de memoria.
- Cabe en GPU consumer: si, en GPU de 16-24 GB (por ejemplo RTX 4090, RTX 4080, Tesla T4 de 16 GB con precision reducida) siempre que la precision lo permita.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por la arquitectura personalizada). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es custom y no se distribuyen pesos GGUF.
- Latencia y throughput: no disponibles (no hay datos publicados).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-Fineweb-1B-CHAT | 973,7 M (label 974M) | 2048 | EBFM (energy-based, custom) | MIT | Hugging Face, safetensors |
| Llama 3.2 1B Instruct | 1,24 B | 128K (base) | Transformer denso | Llama 3.2 | Hugging Face |
| Qwen2.5 0.5B/1.5B Instruct | 0,5-1,5 B | 32K | Transformer denso | Apache-2.0 en variantes | Hugging Face |
| Gemma 2 2B IT | 2,6 B | 8K | Transformer denso | Gemma | Hugging Face |

Nota: la comparativa solo puede apoyarse en los datos publicos de los modelos citados; no se dispone de datos de rendimiento comparativo del EBFM frente a estos modelos en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre FineWeb, cabe esperar los sesgos tipicos de datos web en ingles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el paradigma EBFM y el tamano de 974M implican un riesgo significativo de generaciones incorrectas, especialmente en tareas factuales.
- Limitacion de contexto: ventana de 2048 tokens, insuficiente para dialogos largos o documentos extensos.
- Idiomas: no se especifican idiomas soportados; probablemente dominado por ingles al proceder de FineWeb.
- Restricciones de licencia: MIT, permite uso comercial con la obligacion de conservar el aviso de copyright y la licencia; aun asi, conviene revisar el codigo remoto de terceros por motivos de seguridad.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo Python del repositorio; debe auditarse antes de usarse en produccion.
- No se documenta cuantizacion ni soporte en servidores de inferencia estandar (vLLM, TGI), lo que limita su uso a entornos Transformers.
- El nombre del repositorio (1B) y el nombre del modelo en la card (974M) difieren; hay que fijarse en los parametros reales.
- El modelo esta etiquetado como `fill-mask` y My `energy-based`; su compatibilidad con flujos de chat estandar de Transformers no esta garantizada.
- No existen benchmarks ni datos de rendimiento publicados que avalen su uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/guan-wang/EBFM-Fineweb-1B-CHAT
- Articulo tecnico OpenESM (arXiv:2610.33005): https://huggingface.co/papers/2610.33005
- Repositorio OpenEBFM: https://github.com/datamllab/openebfm
