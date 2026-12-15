# 137N/trinity

## Resumen

Trinity es un modelo de lenguaje de 508 millones de parametros desarrollado por 137N, presentado como un modelo ZLM orientado al turco ("Turkish-first"). Se trata de un transformer decoder-only entrenado desde cero sobre 11.000 millones de tokens y posteriormente ajustado con SFT para conversacion e instrucciones en turco. El repositorio incluye tanto el modelo de chat ajustado (SFT v2) como el checkpoint base preentrenado para continuar entrenamiento.

Su relevancia radica en ser un modelo pequeno (0,5B) con foco exclusivo en turco, una lengua con menos recursos que el ingles en el ecosistema open source, y con una ventana de contexto extendida a 16.384 tokens mediante YaRN sobre una base de 4.096. Ademas, el proyecto publica codigo propio, un tokenizador byte-level BPE de 49.152 entradas y un decodificador CUDA nativo que reporta unos 202 tok/s en una RTX 3050 Ti Laptop. La licencia MIT facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (ZLM) con GQA y SwiGLU |
| Parametros totales | 508.638.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (YaRN sobre base de 4.096) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 y FP32) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), `.bin` empaquetado para decodificador CUDA nativo, `.pt` (FP32 con estados de optimizador) |

## Arquitectura y entrenamiento

Trinity es un transformer decoder-only de 38 capas y anchura 1.024. La atencion usa 16 cabezas de query y 4 cabezas KV (GQA), y el bloque MLP emplea SwiGLU con dimension intermedia 3.072. El vocabulario tiene 49.152 entradas y el tokenizador es un byte-level BPE entrenado sobre 30 GB de los 60 GB de texto de preentrenamiento. El preentrenamiento consumio 11.000 millones de tokens; el ajuste posterior es SFT sobre dialogos de chat e instrucciones en turco (version SFT v2 para el modelo de chat).

La extension de contexto se logra con YaRN aplicado sobre una ventana base de 4.096 tokens, y el modelo de chat opera en la fase YaRN de 16.384 tokens (se activa con `model.rope.set_phase(True)`). El proyecto incluye un decodificador CUDA nativo en BF16 (`inference/cuda/decode.cuh`) que, segun la model card, alcanza aproximadamente 202 tok/s en una RTX 3050 Ti Laptop. No se detalla en la informacion disponible si hubo RLHF o DPO tras el SFT.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco, con formato de prompt propio basado en etiquetas de turno (`<|bos|>`, `<|turn_start|>`, `<|turn_end|>`, roles `<|system|>`, `<|user|>`, `<|assistant|>`).
- Ajuste por instrucciones (SFT) para dialogos de chat.
- Ventana de contexto de 16.384 tokens, adecuada para conversaciones largas o documentos extensos.
- Soporte de decodificacion nativa en CUDA en BF16 con throughput reportado de ~202 tok/s en GPU consumer de gama media-baja.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio, modo thinking ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al turco segun la metadata del repositorio.

## Casos de uso

- Chat en turco de bajo coste: el modelo cabe en GPUs consumer y ofrece ~202 tok/s en una RTX 3050 Ti Laptop, lo que permite desplegar asistentes conversacionales en turco en hardware modesto.
- Atencion al cliente en turco: con 16.384 tokens de contexto puede gestionar conversaciones multi-turno con historial largo y documentos de referencia, usando el formato de prompt documentado.
- Generacion de contenido en turco: redaccion de textos, resumenes y respuestas a instrucciones en turco aprovechando el ajuste SFT.
- Investigacion en modelos pequenos para lenguas de recursos medios: el checkpoint base con estados de optimizador (Muon y AdamW) permite continuar el preentrenamiento y estudiar el efecto de YaRN y del tokenizador BPE turco.
- Prototipado y educacion: al ser un modelo de 0,5B con codigo propio y decodificador CUDA incluido, sirve para experimentar con arquitecturas transformer, GQA y extensiones de contexto en un entorno de recursos limitados.
- Despliegue en edge o entornos sin GPU de datacenter: el tamano de 508M parametros en BF16 (unos 1 GB de pesos) permite ejecucion en portatiles y equipos de gama media.
- Fine-tuning adicional en dominios turcos especificos: al publicarse el checkpoint base con optimizadores, se puede adaptar a dominios como legal, sanitario o e-commerce en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 508M parametros ocupan aproximadamente 1 GB de pesos; con overhead de activaciones y KV cache para 16.384 tokens se estima un rango de 2-4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor reporta ~202 tok/s en una RTX 3050 Ti Laptop con el decodificador CUDA nativo.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050 Ti, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: el proyecto proporciona codigo PyTorch propio (`scripts/model.py`) y un decodificador CUDA nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ~202 tok/s en RTX 3050 Ti Laptop segun la model card; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trinity (137N) | 508M | 16.384 | Turco | MIT | Hugging Face (repo 137N/trinity) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (0,5B centrados en turco) con datos verificables para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse sobre 60 GB de texto web en turco es previsible que herede sesgos de ese corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de 0,5B con SFT, el riesgo de alucinacion en tareas factuales es relevante y debe mitigarse con verificacion externa.
- Limitaciones de contexto e idioma: el modelo esta orientado exclusivamente al turco; el rendimiento en otros idiomas no esta documentado y probablemente sea limitado. La ventana de 16.384 tokens depende de activar la fase YaRN correctamente (`model.rope.set_phase(True)`), y no hay datos sobre degradacion de calidad en contextos largos.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo requiere codigo propio del repositorio GitHub (no es compatible de serie con stacks estandar como vLLM o llama.cpp), el tokenizador necesita `encode_special_tokens = True` tras la carga, y el formato de prompt es especifico del proyecto. No hay benchmarks publicados que respalden calidad en tareas concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/137N/trinity
- Repositorio GitHub (codigo, tokenizador y decodificador CUDA): https://github.com/NeoAcar/ZLM
