# ggufvault/K2-Horizon-7B-GGUF

## Resumen
K2-Horizon-7B-GGUF es la version cuantizada en formato GGUF del modelo base IFM/K2-Horizon-7B, un modelo de lenguaje denso de aproximadamente 9.000 millones de parametros desarrollado por IFM. Esta publicacion corre a cargo de ggufvault, un repositorio especializado en conversiones a GGUF para su uso con llama.cpp, Ollama, LM Studio y otros runtimes locales. El modelo esta disenado para generacion de texto conversacional en ingles, con soporte para tool calling y una ventana de contexto maxima de 524.288 tokens.

La relevancia de esta ficha radica en que ofrece una via de despliegue local sencilla para un modelo de 9B con contexto extremadamente largo (512K tokens), algo poco habitual en modelos de este tamano. Las cuantizaciones disponibles (Q8_0, Q6_K, Q5_K_M, Q4_K_M) permiten ejecutar el modelo en GPUs de consumo con distintos compromisos de calidad y memoria. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

La arquitectura declarada es K2HorizonForCausalLM (tipo k2_horizon), con pesos en formato GGUF y un chat template Jinja2 embebido que soporta tool calling en formatos json, xml y xml_typed, asi como presentacion de herramientas en json, xml o markdown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (k2_horizon), densa |
| Parametros totales | 9.000 millones (8.999.178.240 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); pesos originales en IFM/K2-Horizon-7B |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura densa de tipo transformer causal (K2HorizonForCausalLM, identificador de arquitectura k2_horizon), con 9.000 millones de parametros totales. No se trata de un modelo MoE, por lo que todos los parametros estan activos en cada paso de inferencia. La ventana de contexto maxima alcanza los 524.288 tokens, lo que sugiere tecnicas de extension de contexto (posiblemente RoPE escalado u similar), aunque la model card no detalla el mecanismo concreto.

Los datos de entrenamiento declarados incluyen dos conjuntos: IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data. No se especifica el numero total de tokens, la composicion del dataset ni si hubo fases de RLHF, DPO o instruction tuning. El chat template embebido indica que el modelo fue ajustado para conversacion multi-turno con soporte de tool calling, con tokens de parada `<|ifm|endoftext|>`. La cuantizacion se realizo mediante llama.cpp con calibracion sobre un corpus hibrido (bartowski_v6) que combina chat, tool calling, codigo y chain-of-thought matematico, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion).

## Capacidades
- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento y chain-of-thought, incluyendo matematicas (el corpus de calibracion incluye gsm8k).
- Generacion de codigo, con presencia de instrucciones de codigo Python en la calibracion.
- Tool calling / function calling con multiples formatos: llamada en json, xml o xml_typed; presentacion de herramientas en json, xml o markdown.
- Soporte de agentes y razonamiento multi-paso mediante el chat template Jinja2 embebido.
- Ventana de contexto muy larga (524.288 tokens) para documentos extensos o historiales largos.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 524.288 tokens, manteniendo contexto de interacciones previas sin truncar.
- Generacion de codigo asistida en local: con cuantizacion Q4_K_M o Q5_K_M cabe en GPUs de consumo y permite autocompletado, explicacion y refactorizacion de codigo sin depender de APIs externas.
- Agentes con tool calling: el chat template soporta formatos json, xml y xml_typed, lo que facilita integrar el modelo en pipelines de agentes que invocan funciones externas (APIs, busquedas, calculadoras).
- Analisis de documentos largos: la ventana de 512K tokens permite procesar libros, informes o bases de codigo completas en una sola pasada para resumen, extraccion de entidades o preguntas y respuestas.
- Razonamiento matematico y resolucion de problemas: el entrenamiento con datos de gsm8k y chain-of-thought lo hace adecuado para tutoria o generacion de explicaciones paso a paso.
- Despliegue en entornos sin conexion: al estar en formato GGUF y ser compatible con Ollama, llama.cpp y LM Studio, puede ejecutarse en estaciones de trabajo aisladas o entornos con requisitos de privacidad estrictos.
- Prototipado rapido de aplicaciones conversacionales: la licencia Apache 2.0 y la disponibilidad de cuantizaciones ligeras permiten iterar en local antes de escalar a produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q8_0: en torno a 9,5-10 GB de pesos; con contexto largo se recomienda 16 GB o mas.
  - Q6_K: en torno a 7,5-8 GB de pesos; 12-16 GB recomendados.
  - Q5_K_M: en torno a 6,5-7 GB de pesos; 10-12 GB recomendados.
  - Q4_K_M: en torno a 5,5-6 GB de pesos; 8-10 GB recomendados.
- GPU recomendadas: A100 40/80 GB, H100 para contexto completo de 512K; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q5_K_M/Q6_K.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con Q4_K_M o Q5_K_M y contexto moderado; en GPUs de 8 GB solo con cuantizaciones mas agresivas no listadas aqui (iQuants en el repo separado).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el chat template requiere `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-7B-GGUF | 9,0B | 524.288 | Apache 2.0 | GGUF | Hugging Face (ggufvault) |
| IFM/K2-Horizon-7B (base) | 9,0B | 524.288 | Apache 2.0 | safetensors (presumible) | Hugging Face (IFM) |
| K2-Horizon-7B-i1-GGUF | 9,0B | 524.288 | Apache 2.0 | GGUF (iQuants) | Hugging Face (ggufvault) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria (por ejemplo, Llama 3.1 8B, Qwen2.5 7B o Mistral 7B) en la informacion proporcionada, por lo que no es posible establecer comparaciones numericas fiables.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos culturales y linguisticos propios de ese dominio.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado. La ventana de 512K tokens puede degradar la calidad en el extremo superior si no se aplican tecnicas de atencion adecuadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar los terminos del modelo base IFM/K2-Horizon-7B por si hubiera condiciones adicionales.
- Caveats para produccion: el chat template Jinja2 es complejo y requiere `--jinja` en llama.cpp; versiones antiguas de Ollama o LM Studio podrian no soportarlo correctamente. Las cuantizaciones K-Quants son estaticas y pueden perder precision en tareas sensibles respecto a los pesos originales. No hay datos publicados de throughput ni latencia, por lo que el dimensionamiento en produccion debe validarse empiricamente.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Variante iQuants: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
