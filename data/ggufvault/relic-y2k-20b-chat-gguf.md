# ggufvault/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat-GGUF es la version cuantizada en formato GGUF del modelo GeneralReasoning/Relic-Y2K-20B-Chat, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 20.356.438.400 parametros (20,36B) orientado a conversacion, con una arquitectura propietaria denominada Y2kSwaForCausalLM (etiquetada como qwen3) y una ventana de contexto maxima de 131.072 tokens. El modelo esta especializado, segun sus etiquetas, en tareas de tipo "point-in-time", historicas, Y2K y forecasting, ademas de chat conversacional.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base se distribuye bajo licencia Apache 2.0 y solo declara soporte para ingles. Su relevancia actual radica en que permite ejecutar un modelo de 20B con contexto de 128K en hardware de consumo mediante cuantizacion, algo que no es posible con los pesos originales.

La ficha describe exclusivamente la variante GGUF; los datos de entrenamiento, arquitectura interna y benchmarks del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (etiquetada como qwen3) |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en safetensors/transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es Y2kSwaForCausalLM, etiquetada con el identificador qwen3, lo que sugiere una variante de transformer causal con atencion de ventana deslizante (SWA, por sus siglas en ingles) inspirada en la familia Qwen3. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, tipo de atencion (full, sliding window o hibrida) ni si emplea mecanismos de mezcla de expertos. El modelo base incluye codigo personalizado (tag custom_code), por lo que su carga requiere confiar en implementaciones propias del autor.

Respecto al entrenamiento, la model card del repositorio GGUF no documenta el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se detalla es la plantilla de chat empleada, denominada "chat-y2k" (Lightcone-2000), que se usa tanto en midtraining como en RL, e incluye un formato especifico para razonamiento (bloques con etiquetas think) y para llamadas a herramientas en XML, inspirado en Qwen3-Coder. La calibracion de las cuantizaciones usa el corpus "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML (Qwen / Thinking-Ready).
- Razonamiento explicito mediante bloques de etiquetas think, que el modelo abre por si mismo tras el prompt de generacion.
- Soporte de tool calling y function calling mediante un formato XML propio (etiquetas tool_call, function y parameter), con definiciones de herramientas normalizadas.
- Soporte de conversaciones multi-turno con contexto de hasta 131.072 tokens.
- Capacidad de razonamiento matematico (el corpus de calibracion incluye GSM8K, aunque no se publican resultados).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Orientacion a tareas de tipo forecasting y analisis "point-in-time" o historico segun las etiquetas del repositorio.
- Capacidades multilingues limitadas al ingles declarado.
- No se declaran capacidades de vision, audio ni modo de agente autonomo mas alla del tool calling.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener dialogos multi-turno con 128K tokens de contexto, lo que permite cargar documentos largos o historiales extensos sin truncar, ejecutandose en Ollama o LM Studio en equipos de sobremesa.
- Agente con herramientas en flujos internos: gracias al formato XML de tool calling y a la plantilla jinja embebida en el GGUF, puede integrarse en pipelines que requieran invocar funciones (consultas a bases de datos, APIs) desde un entorno controlado sin depender de servicios en la nube.
- Analisis de series historicas y forecasting: las etiquetas "point-in-time", "historical" y "y2k" sugieren un ajuste para razonar sobre datos historicos; se usaria para resumir informes retrospectivos o generar hipotesis sobre tendencias pasadas, siempre con validacion humana.
- Generacion asistida de codigo en entornos locales: el modelo se ha calibrado con instrucciones de Python y soporta tool calling, por lo que puede emplearse en asistentes de IDE o scripts de automatizacion que no puedan enviar codigo a la nube.
- Prototipado de chatbots con contexto largo: para aplicaciones de soporte tecnico o analisis de contratos en ingles, la ventana de 128K permite incluir manuales completos en el prompt del sistema.
- Educacion y tutoria matematica: con el formato de razonamiento (etiquetas think) y el entrenamiento con GSM8K en la mezcla de calibracion, puede mostrar pasos intermedios en problemas aritmeticos, util en entornos de estudio sin conexion.
- Evaluacion de modelos en investigacion: al ser una cuantizacion GGUF de un modelo con arquitectura propietaria, sirve para estudiar el impacto de la cuantizacion K-Quant en modelos de 20B con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la composicion del corpus de calibracion (Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (20,36B parametros, solo pesos, sin contar KV cache):
  - Q8_0: aproximadamente 21-22 GB.
  - Q6_K: aproximadamente 16-17 GB.
  - Q5_K_M: aproximadamente 14-15 GB.
  - Q4_K_M: aproximadamente 12-13 GB.
- La KV cache para 128K tokens anade varios GB adicionales segun la cuantizacion de cache (f16, q8_0, q4_0); con contexto completo se recomienda GPU de 24 GB o superior incluso en Q4_K_M.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para contexto completo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer de 24 GB en cuantizaciones Q4_K_M y Q5_K_M con contexto reducido; en 16 GB solo con Q4_K_M y contexto corto o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien declara compatibilidad con endpoints (tag endpoints_compatible). No se menciona soporte de vLLM ni TGI para el formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-GGUF | 20,36B | 128K | apache-2.0 | GGUF | Arquitectura propietaria Y2kSwaForCausalLM; solo ingles; tool calling XML |
| Qwen3-14B (referencia de familia) | 14B | hasta 128K segun variante | Apache 2.0 (segun variante) | safetensors, GGUF | Familia en la que se inspira la plantilla; multilingue |
| Qwen3-32B (referencia de familia) | 32B | hasta 128K segun variante | Apache 2.0 (segun variante) | safetensors, GGUF | Mayor tamano, mismo ecosistema de plantilla ChatML |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Menor tamano, licencia con restricciones de uso |

Nota: los datos de los modelos de comparacion corresponden a conocimiento general de la familia y no a informacion verificada en esta busqueda; la comparativa de rendimiento no puede establecerse porque no hay benchmarks publicados para Relic-Y2K-20B-Chat.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- No se publican benchmarks ni evaluaciones de seguridad, por lo que el riesgo de alucinacion y de sesgos es desconocido y debe tratarse como alto hasta validacion propia.
- La arquitectura Y2kSwaForCausalLM es propietaria y requiere codigo personalizado (tag custom_code); la portabilidad a otros runtimes distintos de llama.cpp no esta asegurada.
- La plantilla de chat "chat-y2k" incluye logica especifica de razonamiento (etiquetas think) y de tool calling en XML; usar plantillas genericas puede degradar el comportamiento. Se recomienda servir con un parser de razonamiento que no fuerce el bloque de pensamiento.
- El repositorio GGUF tiene 0 likes y 1.036 descargas en el momento de la consulta; es una cuantizacion de terceros, no oficial del autor del modelo base, y no se documenta verificacion de calidad de las cuantizaciones.
- Aunque la licencia es Apache 2.0, el modelo base incluye codigo personalizado; conviene revisar las condiciones del repositorio base antes de uso comercial.
- La ventana de 128K es nominal; el rendimiento efectivo en contextos muy largos no esta medido.
- El tamano del repo (58,0 GB) incluye todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo excesivo de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Repositorio de cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
