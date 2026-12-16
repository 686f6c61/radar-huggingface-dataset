# ggufvault/Sico-GUI-9B-i1-GGUF

## Resumen

Sico-GUI-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Sico-GUI-9B, un modelo multimodal de tipo vision-language orientado a agentes de interfaz grafica (GUI agents) sobre Android. Lo publica el usuario ggufvault, que aplica cuantizacion con llama.cpp usando el metodo iMatrix (perfiles IQ4_NL e IQ4_XS) sobre el modelo base de Microsoft, a su vez derivado de la linea Qwen/Qwen3.5-9B.

El modelo resuelve el problema de automatizar la interaccion con interfaces moviles: interpreta capturas de pantalla y texto para decidir acciones sobre la GUI (pulsaciones, navegacion, entrada de texto), con soporte de tool calling y formato ChatML compatible con plantillas Jinja2. Su relevancia practica radica en que las cuantizaciones IQ4 permiten ejecutar un modelo de 9B parametros con capacidad de agente visual en hardware de consumo mediante llama.cpp, Ollama o LM Studio.

El repositorio ocupa 12,8 GB y contiene unicamente los ficheros cuantizados; los cuantizados K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); K-quants estandar en repo separado |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con capacidad de vision y video, segun la plantilla de chat embebida que maneja tokens de vision (`vision_start`, `image_pad`, `video_pad`, `vision_end`). La cuantizacion se realizo con llama.cpp mediante el metodo iMatrix, con proteccion de tensores de salida y embeddings en Q8_0 y perfil de proteccion por tensores (`sota_protect`, corpus de referencia `bartowski_v6`).

El corpus de calibracion es el "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`: una mezcla estratificada multidominio que cubre chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y codigo. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal con imagenes y video (vision-language).
- Agente de GUI para Android: interpretacion de pantallas y ejecucion de acciones de interfaz.
- Soporte de tool calling / function calling mediante bloques `tool_call` en formato ChatML.
- Razonamiento multi-paso propio de agentes (computer-use, mobile-agent).
- Plantilla de chat ChatML "Thinking-Ready" (7.756 caracteres, compatible con `--jinja`), con etiquetas think.
- Capacidades multilingues limitadas al ingles (tag `en`).
- Compatibilidad con endpoints y runtimes de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recibir capturas de pantalla y emitir acciones (pulsar, escribir, navegar) para recorrer flujos de UI en pipelines de QA, aprovechando su entrenamiento especifico en AndroidWorld.
- Agentes de computer-use en escritorio movil: integrado en un bucle de control que captura pantalla, invoca el modelo y ejecuta la accion sugerida, con tool calling para comandos auxiliares.
- Asistencia a usuarios con discapacidad motriz: interpretacion del estado de la pantalla y generacion de instrucciones o acciones guiadas en dispositivos Android.
- Ejecucion local en portatil o estacion de trabajo: las cuantizaciones IQ4 permiten desplegar un agente visual de 9B con llama.cpp u Ollama sin depender de la nube.
- Razonamiento con imagenes en entornos sin GPU de datacenter: el modelo puede analizar capturas, diagramas o documentos visuales en tareas de extraccion de informacion.
- Prototipado de agentes con function calling: la plantilla ChatML con soporte de herramientas permite integrarlo en frameworks de agentes para orquestar llamadas a APIs desde texto o imagen.
- Investigacion en agentes GUI: punto de partida reproducible (licencia MIT) para experimentar con politicas de accion sobre interfaces moviles.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del modelo base (cifras previas a la cuantizacion, copiadas de microsoft/Sico-GUI-9B) sobre AndroidWorld, tasa de exito por ronda de entrenamiento:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ4_NL e IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa 12,8 GB, por lo que una cuantizacion IQ4 de 9,41B deberia situarse en torno a 5-6 GB de pesos mas overhead de contexto y vision.
- GPU recomendadas: no disponibles en la informacion; por tamano, seria apta para GPU consumer de 8-12 GB y para A100/H100 en despliegues mayores.
- Cabe en GPU consumer: previsiblemente si en tarjetas de 8 GB o mas con IQ4, aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AndroidWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B (i1-GGUF, este repo) | 9,41B | no disponible | 61,5 (base) | MIT | GGUF IQ4 |
| Sico-GUI-4B | no disponible | no disponible | 54,3 | MIT | modelo base |
| Sico-GUI-2B | no disponible | no disponible | 41,1 | MIT | modelo base |
| Sico-GUI-0.8B | no disponible | no disponible | 29,0 | MIT | modelo base |

La comparativa se limita a la propia familia Sico-GUI, ya que la informacion proporcionada no incluye otros modelos de agentes GUI comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo solo declara soporte de ingles, lo que limita su uso en interfaces o prompts en castellano.
- Riesgo de alucinacion: inherente a modelos de lenguaje; en agentes GUI puede traducirse en acciones erroneas sobre la interfaz, por lo que conviene validar acciones en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el unico idioma declarado es ingles.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: las cuantizaciones IQ4 introducen perdida de precision frente al modelo base y no hay benchmarks publicados del impacto de la cuantizacion; el repositorio tiene 0 descargas y 0 likes, por lo que su validacion comunitaria es nula; los cuantizados K estandar estan en otro repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Sico-GUI-9B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizados K estandar: https://huggingface.co/ggufvault/Sico-GUI-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
