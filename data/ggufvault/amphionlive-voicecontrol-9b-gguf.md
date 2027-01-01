# ggufvault/AmphionLive-VoiceControl-9B-GGUF

## Resumen

AmphionLive-VoiceControl-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo AmphionLive/AmphionLive-VoiceControl-9B, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 8,953.803.264 parametros (8,95B) orientado a control por voz y tool calling, construido sobre la arquitectura Qwen3_5ForCausalLM (etiqueta qwen3_5_text) y con una ventana de contexto maxima de 262.144 tokens. Su linaje aguas arriba es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.

El interes practico del repositorio radica en que ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Esto permite desplegar localmente un modelo de casi 9.000 millones de parametros con capacidad de function calling y contexto largo sin depender de infraestructura en la nube, algo relevante para aplicaciones de voz, agentes y automatizacion.

La model card documenta la composicion del corpus de calibracion y reproduce cifras de benchmarks publicadas para el modelo base no cuantizado (procedentes de MiMo-V2.6-Distill-Qwen-9B), que sirven como referencia orientativa del rendimiento esperado. La licencia es Apache 2.0 tanto en el modelo base como en la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M y similares en el repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 3.915 caracteres, compatible con `--jinja` |
| Token de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Ajustes de muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repositorio | 31,4 GB |
| Modelo base | AmphionLive/AmphionLive-VoiceControl-9B (linaje: XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de transformers de tipo causal definida por Qwen3_5ForCausalLM, con 8,95B de parametros y una ventana de contexto de hasta 262.144 tokens. El flujo upstream parte de la familia MoE de Xiaomi tracing (MoE) indicada como condicionante de su arquitectura Qwen3.5-9B; posteriormente se ha sometido a un proceso de destilacion con SFT hacia MiMo-V2.6-Distill-Qwen-9B y, finalmente, a una adaptacion especifica a control por voz y tool calling por parte de AmphionLive. La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset de la fase de SFT.

La cuantizacion se ha realizado con llama.cpp mediante K-Quant estaticos y un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, herramientas, codigo y chain-of-thought). La mezcla de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar el comportamiento en conversacion multi-turno, function calling, razonamiento matematico y generacion de codigo al cuantizar. La plantilla Jinja2 embebida en el GGUF contempla bloques de herramientas (`<tools>` y `<tool_call>`) y marcadores multimodales de vision y audio (`<|vision_start|>`, `<|vision_end|>`, `<|mimo_audio_start|>`, `<|mimo_audio_end|>`), aunque no se detalla si el modelo cuantizado soporta realmente esas modalidades.

## Capacidades

- Generacion de texto conversacional multturno con contexto largo (hasta 262.000 tokens).
- Tool calling y function calling mediante plantilla ChatML con seccion `<tools>` y salida `<tool_call>`.
- Flujos de agente y razonamiento multi-paso, dada la orientacion de la familia MiMo a tareas de agente y control.
- Modo de razonamiento ("thinking") facilitado por el formato ChatML Thinking-Ready.
- Generacion y asistencia de codigo, respaldada por su linaje Qwen3.5 y por el benchmark SWE documentado.
- Capacidad de control por voz segun la denominacion del modelo (VoiceControl), aunque los detalles concretos de la interfaz de voz no estan documentados en la informacion disponible.
- Soporte de entrada multimodal (imagen, audio, video) en la plantilla de chat; no se confirma en la model card que el modelo cuantizado mantenga pesos de vision o audio.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes de voz para atencion al cliente: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.000 tokens, manteniendo un historial extenso de la interaccion y activando tool calls para consultar sistemas internos sin perder el hilo.
- Orquestacion de herramientas en asistentes personales: la plantilla ChatML para function calling permite construir agentes que invoquen API de calendario, correo o busqueda web, y el modo thinking ayuda en tareas que requieren planificacion previa.
- Automatizacion de desarrollo con agentes de codigo: con los resultados SWE Verified y SWE Pro documentados en el modelo base, puede usarse dentro de pipelines de CI/CD como asesor de cambios o generador de parches, siempre validando la salida.
- Asistentes de matematicas y razonamiento guiado paso a paso: el entrenamiento con gsm8k en la mezcla de calibracion y el modo thinking lo hacen adecuado para tutorizacion con trazabilidad del razonamiento.
- Bots de automatizacion de terminal y tareas administrativas: los benchmarks Terminal Bench y AutomationBench del modelo base sugieren una capacidad razonable para interpretar comandos y automatizar tareas repetitivas ejecutandolas via tool calls controlados.
- Despliegue en entornos sin nube: al ser GGUF con cuantizaciones Q8_0 a Q4_K_M, se puede servir localmente con Ollama o llama.cpp en estaciones de trabajo, lo que resulta util para equipos con requisitos de privacidad o en entornos air-gapped.
- Analisis de documentos extensos: la ventana de 262.000 tokens permite cargar repositorios de codigo, contratos o informes completos y hacer preguntas sobre ellos sin fragmentacion previa.

## Benchmarks y rendimiento

Cifras copiadas del modelo base no cuantizado (MiMo-V2.6-Distill-Qwen-9B) como referencia previa a la cuantizacion:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
| --- | --- | --- | ---: | ---: |
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

No se han publicado resultados de benchmarks específicos para los ficheros GGUF cuantizados de Q8_0 a Q4_K_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa segun cuantizacion): Q8_0 aproximadamente 10 GB; Q6_K aproximadamente 8 GB; Q5_K_M aproximadamente 7 GB; Q4_K_M aproximadamente 6 GB. El repositorio ocupa 31,4 GB en total por contener todas las variantes.
- GPU recomendadas: A100 80 GB o H100 para el contexto completo de 262.000 tokens y cargas concurrentes; L40S o RTX A6000 para despliegues profesionales con contexto medio; RTX 4090 24 GB para inferencia individual sin problemas con Q4_K_M o Q8_0 en contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q4_K_M o Q5_K_M y en tarjetas de 16 GB o mas para Q8_0. En 6-8 GB conviene limitar el contexto o usar cuantizaciones agresivas (los iQuants IQ4_NL o IQ4_XS del repositorio i1-GGUF).
- Opciones de despliegue: llama.cpp (servidor y CLI), Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. No se indica soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible; dependen de la GPU y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| AmphionLive-VoiceControl-9B-GGUF | 8,95B | 262.144 | Benchmarks heredados del base (SWE Verified 61,1; Toolathlon 35,2) | Apache 2.0 | GGUF en Hugging Face, 2.639 descargas |
| Qwen3.5-9B (referencia del linaje) | 9B (no disponible el detalle exacto) | no disponible | SWE Verified 60,0; Toolathlon 25,9 | no disponible en la informacion | Repositorio de Qwen |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (no disponible el detalle exacto) | no disponible | SWE Verified 61,1; AutomationBench 30,3 | no disponible en la informacion | Hugging Face |
| Llama 3.1 8B Instruct (alternativa orientativa de misma escala) | 8,03B | 128.000 | no disponible en la informacion | Llama 3.1 Community License | Muy extendida |

El punto diferencial de esta publicacion frente al modelo base es la disponibilidad directa de cuantizaciones GGUF para ejecucion local. Frente a alternativas de la misma escala como Llama 3.1 8B, la ventana de contexto de 262.000 tokens y el soporte de tool calling de la plantilla ChatML resultan superiores, aunque no hay benchmarks directos entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la model card; al derivar de datos de entrenamiento web y de instrucciones, es previsible un sesgo generico similar al de la familia Qwen, pero no se proporcionan medidas.
- Riesgo de alucinacion: no se documenta una evaluacion de tasas de alucinacion para este modelo; en tareas de tool calling conviene validar los argumentos de las llamadas antes de ejecutarlas.
- Contexto y idioma: la ventana es 262.144 tokens, pero no se indican idiomas soportados ni cobertura evaluada; para castellano, no hay garantia documentada en la informacion disponible.
- Cuantizacion: las K-Quant estaticas (Q4_K_M y menores) pueden degradar las capacidades de razonamiento y tool calling respecto al modelo base; se recomienda validar antes de produccion.
- Licencia: Apache 2.0 permite uso comercial y redistribucion, pero el modelo base tiene su propio aviso de licencia que conviene verificar en AmphionLive/AmphionLive-VoiceControl-9B.
- Multimodalidad: la plantilla incluye marcadores de vision y audio, pero no hay evidencia en la informacion disponible de que el modelo cuantizado maneje esas modalidades; asumir solo texto en el GGUF.
- Compatibilidad de plantilla: la plantilla Jinja2 embebida depende de que el runtime use `--jinja`; algunos clientes (Ollama, LM Studio) pueden aplicar su propia plantilla y romper el formato de tool calling.
- El repositorio no incluye metrics de descargas o likes relevantes (0 likes) ni informacion de mantenimiento futuro de la cuantizacion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Linaje upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repositorio de iQuants alternativos: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de imagen de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
