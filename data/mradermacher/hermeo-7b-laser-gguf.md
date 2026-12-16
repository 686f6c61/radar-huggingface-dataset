# mradermacher/hermeo-7b-laser-GGUF

## Resumen

`mradermacher/hermeo-7b-laser-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `cstr/hermeo-7b-laser`, un modelo de lenguaje de 7.241.748.480 parametros (~7,24 B) construido sobre arquitectura Mistral con la tecnica LaserRMT. Lo publica el usuario mradermacher, conocido por generar versiones cuantizadas de modelos open source para su uso con llama.cpp y herramientas derivadas. El modelo original esta etiquetado con los tags `laserRMT` y `mistral`, lo que indica que emplea la tecnica de atencion Laser (Linear Attention Sequence Parallelism / atencion con decaimiento tipo laser) sobre un backbone Mistral.

El modelo resuelve el problema de disponer de un checkpoint de 7 B en ingles ejecutable en hardware de consumo mediante cuantizacion de 2 a 8 bits, con licencia Apache 2.0 que permite uso comercial sin restricciones. La relevancia actual reside en que ofrece una alternativa ligera y permisiva para despliegue local, con 2295 descargas registradas y un repositorio de 63,9 GB que agrupa todas las variantes de cuantizacion.

No se dispone de informacion detallada sobre el entrenamiento, la longitud de contexto nativa ni los datos del modelo base en la informacion proporcionada; los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral con LaserRMT (segun tags del modelo) |
| Parametros totales | 7.241.748.480 (~7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base `cstr/hermeo-7b-laser` emplea un backbone Mistral de 7,24 B de parametros combinado con la tecnica LaserRMT, segun los tags declarados en la model card. Mistral es una arquitectura transformer decoder-only con atencion de ventana deslizante (sliding window attention) y activacion SwiGLU; LaserRMT anade mecanismos de atencion con decaimiento temporal orientados a modelado de secuencias largas. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o SFT.

La contribucion de esta ficha concreta no es el entrenamiento sino la cuantizacion: mradermacher ha generado 12 variantes GGUF estaticas mediante conversion desde Hugging Face (`convert_type: hf`) con `quantize_version: 2` y `output_tensor_quantised: 1`. No hay cuantizaciones ponderadas/imatrix disponibles por el momento segun la propia model card. El rango de tamanos va de 2,8 GB (Q2_K) a 14,6 GB (f16), lo que permite ajustar el equilibrio calidad/memoria al hardware disponible.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Modelado de secuencias largas gracias al mecanismo LaserRMT del modelo base (longitud exacta no disponible).
- Razonamiento y generacion de codigo: capacidades esperables de un modelo Mistral 7B, aunque no se documentan benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (4,5 GB) o Q4_K_S (4,2 GB) el modelo cabe en GPUs de consumo de 6-8 GB de VRAM y se ejecuta con llama.cpp u Ollama, ideal para prototipos sin conexion a la nube.
- Generacion de texto en ingles para aplicaciones de bajo coste: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin obligaciones de atribucion mas alla de la licencia, usando Q5_K_M o Q6_K para mayor calidad.
- Procesamiento de documentos largos en ingles: el mecanismo LaserRMT del modelo base esta disenado para secuencias extensas, por lo que resulta adecuado para resumen y extraccion sobre textos largos, siempre que se valide la longitud de contexto efectiva.
- Asistente de codigo en IDE local: el modelo puede servir como backend de autocompletado o chat de programacion en entornos con GPU limitada, usando Q4_K_M con llama.cpp.
- Servidor de inferencia en CPU: las variantes Q3_K_S (3,3 GB) y Q2_K (2,8 GB) permiten ejecutar el modelo en servidores sin GPU, con calidad reducida pero suficiente para tareas de clasificacion o generacion corta.
- Base para fine-tuning ligero: al estar disponible el modelo original en formato transformers, se puede partir de el para ajuste fino en tareas especificas en ingles y luego re-cuantizar a GGUF para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 y 4 GB con Q2_K/Q3_K_S; 4-5 GB con Q4_K_S/Q4_K_M; 6-8 GB con Q6_K/Q8_0; ~15 GB con f16 (mas overhead de contexto KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 solo si se requiere throughput masivo o f16.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas usando Q4_K_M; en GPUs de 8 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI no aplica directamente a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hermeo-7b-laser-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones de un Mistral 7B con LaserRMT, solo ingles |
| Mistral-7B-Instruct-v0.3 (GGUF) | 7,24 B | 32 K (segun Mistral) | Apache 2.0 | GGUF | Referencia de la misma familia, ampliamente soportado |
| Llama-3.1-8B-Instruct (GGUF) | 8,03 B | 128 K (segun Meta) | Llama 3.1 Community | GGUF | Mayor contexto y multilingue, licencia mas restrictiva |
| Qwen2.5-7B-Instruct (GGUF) | 7,6 B | 128 K (segun Qwen) | Apache 2.0 | GGUF | Multilingue y con mejor soporte de tool calling documentado |

La comparativa se basa en datos publicos de los modelos de referencia; el rendimiento concreto de `hermeo-7b-laser` frente a ellos no puede establecerse sin benchmarks disponibles.

## Limitaciones y advertencias

- Solo soporta ingles; no se debe usar para generacion en castellano u otros idiomas sin validacion previa.
- No hay benchmarks publicados que permitan estimar su calidad frente a Mistral 7B estandar u otros modelos de 7 B.
- Riesgo de alucinacion inherente a los modelos de 7 B; requiere validacion en aplicaciones de produccion.
- La cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable segun las notas de la propia model card.
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que limita la calidad maxima alcanzable en tamanos bajos.
- La longitud de contexto efectiva no esta documentada; el mecanismo LaserRMT podria no estar soportado completamente por todas las versiones de llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `cstr/hermeo-7b-laser` debe verificarse por si impone condiciones adicionales.
- El repositorio ocupa 63,9 GB en total; descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hermeo-7b-laser-GGUF
- Modelo base: https://huggingface.co/cstr/hermeo-7b-laser
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#hermeo-7b-laser-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
