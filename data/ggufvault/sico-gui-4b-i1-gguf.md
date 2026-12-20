# ggufvault/Sico-GUI-4B-i1-GGUF

## Resumen

Sico-GUI-4B es un modelo vision-lenguaje de 4,54 mil millones de parametros desarrollado por Microsoft, disenado especificamente como agente de interfaz grafica (GUI agent) para automatizar tareas en entornos de escritorio y moviles, con enfasis en Android. Esta construido sobre la arquitectura Qwen3_5ForConditionalGeneration, heredando el linaje de Qwen3.5-4B, y combina comprension de imagenes con generacion de texto para interpretar capturas de pantalla y decidir acciones sobre la interfaz.

El modelo que documenta esta ficha es una cuantizacion GGUF realizada por ggufvault bajo el perfil i1-GGUF con cuantizacion no lineal IQ4_XS y proteccion de tensores de salida/embedding en Q8_0. El objetivo es facilitar el despliegue local en herramientas como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, reduciendo el peso del modelo a aproximadamente 2,7 GB para que pueda ejecutarse en hardware de consumo.

Su relevancia actual radica en que los agentes GUI requieren modelos capaces de razonar sobre imagenes de pantalla y emitir acciones estructuradas, y Sico-GUI-4B reporta una tasa de exito del 54,3% en AndroidWorld, frente al 37,4% de su base Qwen3.5-4B, lo que supone una mejora de 17 puntos porcentuales en una tarea especialmente dificil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.205.751.296 (4,54B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

Sico-GUI-4B se basa en la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-lenguaje que procesa imagenes y texto de forma conjunta. El modelo base es microsoft/Sico-GUI-4B, derivado de Qwen/Qwen3.5-4B, y ha sido especializado como agente GUI mediante un proceso de entrenamiento iterativo por rondas, segun se desprende de la figura de tasa de exito por ronda de entrenamiento incluida en la model card. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion i1-GGUF de ggufvault emplea cuantizacion no lineal IQ* con proteccion de tensores de salida y embedding en Q8_0. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, cubriendo chat multi-turno, function/tool calling, razonamiento matematico y codigo. El perfil de cuantizacion es kaggle_27b_q8 con corpus de referencia bartowski_v6. La plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada del modelo base, con 7.756 caracteres y compatible con --jinja.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (vision-lenguaje).
- Agente GUI: interpretacion de capturas de pantalla y emision de acciones sobre interfaces de escritorio y moviles, con enfasis en Android.
- Soporte de tool calling / function calling mediante el formato de plantilla ChatML con bloque de herramientas y etiquetas tool_call.
- Soporte de agentes y razonamiento multi-paso, orientado a tareas de computer-use.
- Capacidades multilingues limitadas al ingles.
- Modo thinking-ready en la plantilla de chat (etiquetas think).
- Procesamiento de imagenes y video en la plantilla Jinja2 (etiquetas vision_start, image_pad, video_pad).
- Compatible con endpoints y despliegue conversacional.

## Casos de uso

- Automatizacion de tareas en Android: el modelo puede recibir capturas de pantalla de un dispositivo Android y decidir la siguiente accion (toque, deslizamiento, entrada de texto), siendo adecuado por su entrenamiento especifico en AndroidWorld y su tasa de exito del 54,3%.
- Agentes de computer-use en escritorio: integrado en un bucle de control que captura la pantalla, consulta al modelo y ejecuta la accion devuelta, aprovechando su capacidad de razonamiento visual y tool calling.
- Testing automatizado de interfaces: el modelo puede actuar como agente de pruebas que navega por flujos de aplicacion y verifica estados visuales, reduciendo la necesidad de scripts fragiles.
- Asistentes de accesibilidad: interpretacion de la pantalla para guiar a usuarios con dificultades visuales mediante descripciones y sugerencias de accion en lenguaje natural.
- RPA (automatizacion robotica de procesos) local: al ser un GGUF de 2,7 GB desplegable en Ollama o llama.cpp, permite ejecutar agentes GUI en equipos sin GPU dedicada, manteniendo los datos en local.
- Prototipado de agentes multimodales: su licencia MIT y su formato GGUF facilitan la experimentacion en investigacion sobre agentes GUI y vision-lenguaje sin restricciones de uso comercial.
- Integracion en pipelines de CI/CD para validacion visual: el modelo puede analizar capturas de pantalla generadas por pruebas y emitir juicios estructurados mediante function calling.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles provienen del modelo base microsoft/Sico-GUI-4B y corresponden a la tasa de exito en AndroidWorld:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible. Tampoco hay datos de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para el archivo IQ4_XS, mas overhead de contexto y vision; se estima un uso total de 3,5-4,5 GB en funcion de la longitud de contexto y el numero de imagenes procesadas.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el perfil IQ4_XS; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles. En GPUs de mayor VRAM se pueden usar cuantizaciones superiores (Q8_0, Q6_K) del repo ggufvault/Sico-GUI-4B-GGUF.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp, aunque la latencia aumentara notablemente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base admite transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AndroidWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B (IQ4_XS) | 4,54B | no disponible | 54,3 (base) | MIT | GGUF en HF |
| Sico-GUI-2B | no disponible | no disponible | 41,1 | no disponible | HF (microsoft) |
| Sico-GUI-9B | no disponible | no disponible | 61,5 | no disponible | HF (microsoft) |
| Qwen3.5-4B (base) | no disponible | no disponible | 37,4 | no disponible | HF (Qwen) |

La comparativa se limita a la familia Sico-GUI y su base Qwen3.5, ya que no se dispone de datos de otros agentes GUI comparables en la informacion proporcionada. Sico-GUI-4B ofrece un equilibrio entre rendimiento (54,3%) y tamano (4,54B), mientras que Sico-GUI-9B alcanza 61,5% a costa de un mayor requisito de recursos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir acciones o descripciones incorrectas sobre la interfaz; en agentes GUI esto puede traducirse en clics erroneos, por lo que se recomienda validacion y limites de seguridad en produccion.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles; no se especifica la longitud de contexto, lo que limita el diseno de conversaciones largas o pantallas con mucho contenido textual.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: la cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base; no hay benchmarks de la version cuantizada que confirmen la retencion del rendimiento en AndroidWorld. El modelo esta orientado a agentes GUI y su rendimiento en tareas generales de texto o codigo no esta documentado. La fecha de creacion del repositorio (2026-12-20) y el hecho de tener 0 descargas y 0 likes indican que es una publicacion reciente y sin validacion comunitaria.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Repositorio de cuantizaciones estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
