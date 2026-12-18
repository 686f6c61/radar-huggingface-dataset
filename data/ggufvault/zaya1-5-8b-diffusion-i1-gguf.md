# ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-i1-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario ggufvault. No es un modelo nuevo: es una conversion a GGUF con cuantizacion ponderada por matriz de importancia (imatrix) pensada para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base pertenece a la familia ZAYA1.5 de Zyphra, con arquitectura ZayaForCausalLM y una etiqueta de "diffusion" y "speculative-decoding" en sus metadatos.

El repositorio ofrece tres variantes de cuantizacion (IQ4_NL, IQ4_XS e IQ2_M) con plantilla de chat ChatML de estilo Qwen, lista para tool calling y modo de razonamiento híbrido. La ventana de contexto declarada es de 131.072 tokens, lo que lo hace util para conversaciones largas y tareas de agente. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es practica: permite desplegar un modelo de ~8-9 mil millones de parametros en hardware de consumo con cuantizaciones de 2 a 4 bits, manteniendo contexto de 128K y soporte de function calling. El repo acumula 2.623 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; etiquetas de "diffusion" y "mixture-of-experts" en metadatos, sin detalle arquitectonico en la model card) |
| Parametros totales | 8.840.069.624 (~8,84B segun metadatos del Hub; la model card indica 9,51B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ2_M (imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano ggufvault/ZAYA1.5-8B-Diffusion-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix.dat incluido en el repo |

Otros datos relevantes: plantilla de chat ChatML (Qwen / thinking-ready), tokens de parada `<|im_end|>` y `<|im_start|>`, calibracion con corpus bartowski_v6 (40 chunks, ~20.480 tokens), tamano del repo 14,0 GB, pipeline text-generation.

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base. Los metadatos indican la clase ZayaForCausalLM y etiquetan el modelo con "diffusion", "speculative-decoding" y "mixture-of-experts", lo que sugiere un diseno hibrido o con componentes de decodificacion especulativa, pero no se proporciona informacion verificable sobre el numero de capas, dimensiones, atencion o mecanismo exacto. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: se aplico cuantizacion ponderada por matriz de importancia (imatrix) con bloqueo de tensores criticos ("sota_protect"), calibrada sobre un corpus hibrido llamado bartowski_v6 que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es preservar calidad en chat multi-turno, tool calling, razonamiento matematico y codigo. Se usaron 40 chunks de 512 tokens (~20.480 tokens de calibracion). El archivo imatrix.dat se incluye en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON y seccion `# Tools` en el prompt de sistema.
- Modo de razonamiento hibrido: la plantilla Jinja expone los parametros `enable_thinking` (valor por defecto "hybrid") y `preserve_thinking` (por defecto True), lo que indica soporte de etiquetas think.
- Razonamiento multi-paso y uso en agentes, segun las etiquetas del repositorio.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidad de codigo y matematicas inferida de la composicion del corpus de calibracion (gsm8k y Python code instructions), aunque no hay benchmarks que lo confirmen.
- Compatibilidad con endpoints (tag "endpoints_compatible") y con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historial extenso y politicas de negocio en el prompt de sistema sin truncar. La plantilla ChatML y los tokens de parada bien definidos facilitan la integracion en backends conversacionales.
- Agentes con tool calling en local: el soporte nativo de bloques `<tool_call>` con JSON permite conectar el modelo a funciones externas (consultas a bases de datos, APIs internas, calculadoras) en despliegues con Ollama o llama.cpp, sin depender de servicios en la nube.
- Asistente de codigo en estaciones de trabajo: con cuantizaciones IQ4_XS o IQ4_NL cabe en GPU de consumo y puede integrarse en editores o terminales para autocompletado, explicacion de fragmentos y generacion de scripts, aprovechando el corpus de calibracion orientado a Python.
- Procesamiento de documentos largos: la ventana de 128K permite resumir, extraer entidades o responder preguntas sobre contratos, informes o documentacion tecnica en una sola pasada, siempre que el contenido este en ingles.
- Razonamiento matematico asistido: el modo thinking hibrido y la calibracion con gsm8k lo hacen util para resolver problemas paso a paso en entornos educativos o de analisis, mostrando el razonamiento antes de la respuesta final.
- Despliegue en entornos sin conectividad: al ser GGUF ejecutable con llama.cpp, puede correr en portatiles o servidores aislados (air-gapped) donde no se permite enviar datos a APIs externas, cumpliendo requisitos de privacidad.
- Prototipado rapido con LM Studio u Open WebUI: la plantilla Jinja embebida y la compatibilidad con `--jinja` permiten cargar el modelo y probar flujos de chat y herramientas sin escribir codigo de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el proceso de calibracion (corpus bartowski_v6, 40 chunks de 512 tokens) y no incluye metricas como MMLU, HumanEval o GSM8K para el modelo cuantizado ni para el base.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - IQ2_M: en torno a 3-4 GB de pesos; con contexto largo el consumo de KV cache crece de forma significativa.
  - IQ4_XS: en torno a 5-6 GB de pesos.
  - IQ4_NL: en torno a 5,5-6,5 GB de pesos.
  - Las variantes Q4_K_M a Q8_0 del repo hermano requieren entre ~6 GB y ~10 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues con contexto completo de 128K y concurrencia; RTX 4090 (24 GB) para uso individual con contexto largo; RTX 3090/4080 (16-24 GB) para contexto medio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con IQ4_XS o IQ2_M y contexto moderado; en 12-16 GB con IQ4_NL y contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia estilo OpenAI. No se menciona soporte explicito de vLLM o TGI para este GGUF.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-i1-GGUF (este) | ~8,84B (metadatos) / 9,51B (card) | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ2_M) | Cuantizacion imatrix, tool calling, thinking hibrido |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | ~8,84B | 131.072 | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar; requiere transformers |
| ggufvault/ZAYA1.5-8B-Diffusion-GGUF | ~8,84B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo con cuantizaciones K estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de tamano similar (por ejemplo, Llama 3.1 8B o Qwen2.5 7B), ya que no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- No hay benchmarks publicados, por lo que la calidad real tras la cuantizacion IQ2_M (especialmente agresiva) es incierta y debe validarse en el caso de uso concreto.
- La cuantizacion a 2 bits puede degradar el razonamiento y el tool calling; se recomienda IQ4_XS o IQ4_NL para tareas sensibles.
- La model card no detalla la arquitectura ni el entrenamiento del modelo base, lo que dificulta evaluar sesgos o comportamientos esperados.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan mitigaciones especificas.
- El contexto de 131.072 tokens consume mucha memoria KV cache; en GPU de consumo habra que reducir la ventana efectiva.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Zyphra/ZAYA1.5-8B-Diffusion antes de desplegar en produccion.
- El repositorio es una cuantizacion de terceros (ggufvault), no una publicacion oficial de Zyphra; la responsabilidad de validacion recae en quien lo despliega.
- La discrepancia entre el numero de parametros de los metadatos (8,84B) y la model card (9,51B) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Repo hermano con cuantizaciones K estandar: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Archivo de calibracion imatrix: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
