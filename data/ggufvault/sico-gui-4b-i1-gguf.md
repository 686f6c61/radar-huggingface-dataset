# ggufvault/Sico-GUI-4B-i1-GGUF

## Resumen

Sico-GUI-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo microsoft/Sico-GUI-4B, un modelo multimodal de vision-lenguaje especializado en agentes de interfaz grafica (GUI agents) para entornos de escritorio y moviles como Android. Lo publica el usuario ggufvault dentro de su coleccion de cuantizaciones i1-GGUF basadas en iMatrix, pensadas para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base deriva de la familia Qwen3.5 (arquitectura Qwen3_5ForConditionalGeneration) con 4.205.751.296 parametros de pesos completos segun los metadatos del Hub (el autor indica 4.54B en la model card). Su proposito es resolver tareas de computer-use: interpretar capturas de pantalla y decidir acciones sobre la interfaz, lo que lo convierte en una alternativa ligera y ejecutable en hardware de consumo para automatizacion de tareas en dispositivos.

La relevancia actual del repositorio radica en que ofrece una version compacta (IQ4_XS con proteccion de tensores de salida/embedding en Q8_0) de un modelo orientado a agentes GUI, con plantilla de chat ChatML compatible con tool calling y etiquetas think, publicada bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.205.751.296 (metadatos del Hub); 4.54B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil kaggle_27b_q8 con proteccion Q8_0 en tensores de salida/embedding); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en otro repositorio |
| Idiomas soportados | en (ingles) |
| Licencia | mit |
| Formato de pesos | GGUF (repo de 2.7 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-lenguaje que acepta entradas de imagen y texto y genera texto. La plantilla de chat Jinja2 embebida en el GGUF contempla marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma el soporte de contenido multimodal en la conversacion. El modelo base microsoft/Sico-GUI-4B fue entrenado sobre Qwen3.5-4B con un proceso iterativo de entrenamiento por rondas orientado a tareas AndroidWorld, segun la grafica de tasa de exito por ronda incluida en la model card.

Esta version GGUF no ha sido reentrenada: es una cuantizacion post-entrenamiento realizada con llama.cpp. La calibracion emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid, que mezcla chat, tool calling, codigo y cadena de pensamiento), compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantizacion IQ4_XS usa iMatrix y protege los tensores de salida y embedding en Q8_0 para reducir la perdida de calidad. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready) y etiquetas think.
- Comprension de imagenes y video como entrada (vision-lenguaje), con marcadores de vision y video en la plantilla de chat.
- Agentes de interfaz grafica (GUI agents): interpretacion de capturas de pantalla y decision de acciones sobre la interfaz.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos en JSON.
- Razonamiento multi-paso orientado a tareas de computer-use y mobile-agent.
- Capacidades de codigo y matematicas derivadas del modelo base Qwen3.5 y del corpus de calibracion (no verificadas especificamente en esta cuantizacion).
- Multilingue: solo ingles declarado en los metadatos.

## Casos de uso

- Automatizacion de tareas en Android: el modelo puede analizar capturas de pantalla de un dispositivo y emitir acciones (toques, texto, navegacion) en un bucle de agente, gracias a su entrenamiento especifico en AndroidWorld.
- Agente de escritorio para computer-use: integrado en un pipeline que captura la pantalla y ejecuta llamadas a herramientas mediante tool calling, el modelo decide el siguiente paso en tareas de oficina repetitivas.
- Asistente de accesibilidad en movil: interpretacion de la interfaz para guiar a usuarios con dificultades visuales, describiendo elementos y sugiriendo acciones sobre la pantalla.
- Testing automatizado de aplicaciones GUI: el modelo puede explorar pantallas y generar secuencias de interaccion para pruebas de regresion en entornos controlados.
- Despliegue local en estaciones de trabajo sin GPU dedicada: al estar cuantizado en IQ4_XS (repo de 2.7 GB), puede ejecutarse con llama.cpp u Ollama en equipos de consumo, lo que facilita prototipos de agentes sin enviar capturas de pantalla a la nube.
- Integracion en asistentes con function calling: la plantilla ChatML con bloque de herramientas permite conectar el modelo a APIs externas en flujos conversacionales multi-turno.
- Investigacion en agentes GUI: como version ligera del modelo base, sirve para experimentar con politicas de accion y evaluar el impacto de la cuantizacion en tareas de computer-use.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo base microsoft/Sico-GUI-4B antes de la cuantizacion, medidos como tasa de exito en AndroidWorld:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12.4 | 29.0 | +16.7 |
| Sico-GUI-2B | 12.1 | 41.1 | +29.0 |
| Sico-GUI-4B | 37.4 | 54.3 | +17.0 |
| Sico-GUI-9B | 45.4 | 61.5 | +16.1 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.7 a 3.5 GB con cuantizacion IQ4_XS (el repo pesa 2.7 GB), mas el overhead de contexto y de procesamiento de imagenes.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; para mayor throughput, RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650 4GB, RTX 3050, RTX 4060), y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la model card indica compatibilidad con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AndroidWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B-i1-GGUF (este) | 4.2B (4.54B segun card) | no disponible | 54.3 en el modelo base | MIT | GGUF en Hugging Face |
| microsoft/Sico-GUI-4B | 4.2B (4.54B segun card) | no disponible | 54.3 | MIT | Pesos completos en Hugging Face |
| Sico-GUI-2B | no disponible | no disponible | 41.1 | MIT | Hugging Face (modelo base) |
| Sico-GUI-9B | no disponible | no disponible | 61.5 | MIT | Hugging Face (modelo base) |

La comparativa se limita a la propia familia Sico-GUI, ya que no se dispone de datos de otros modelos de agentes GUI en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo base; el impacto concreto en tareas GUI no esta medido en la informacion disponible.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones, especialmente en interfaces no vistas durante el entrenamiento.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o historiales extensos de acciones.
- El modelo esta orientado a agentes GUI y computer-use; su uso como asistente general de texto puede ser inferior al de modelos no especializados del mismo tamano.
- Aunque la licencia es MIT, el modelo base deriva de Qwen3.5-4B; conviene revisar las condiciones de la familia Qwen3.5 antes de un uso comercial a gran escala.
- El repositorio tiene 0 likes y 862 descargas en el momento de la consulta; es una cuantizacion de terceros, no oficial de Microsoft, por lo que la reproducibilidad de la calibracion depende del autor.
- No se han publicado benchmarks de la version cuantizada, por lo que las cifras de rendimiento deben tomarse como referencia del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Linea upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- K-quants estaticos del mismo modelo: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion Bartowski: `calibration_datav5.txt` (referenciado en la model card)
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
