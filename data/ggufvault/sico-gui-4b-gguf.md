# ggufvault/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/Sico-GUI-4B, un vision-language model de 4,54 mil millones de parametros especializado en agentes GUI para dispositivos moviles (Android) y computer-use. Lo publica el repositorio ggufvault, que convierte el modelo base a cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp para su despliegue local en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo hereda la arquitectura Qwen3_5ForConditionalGeneration de la familia Qwen3.5-4B y anade capacidades de vision con proyector multimodal (mmproj), lo que permite procesar capturas de pantalla junto con instrucciones en lenguaje natural para planificar y ejecutar acciones sobre interfaces. Segun los datos del modelo base, Sico-GUI-4B alcanza un 54,3 % de tasa de exito en AndroidWorld frente al 37,4 % de Qwen3.5-4B sin ajuste, una mejora de 17 puntos porcentuales.

Su relevancia actual radica en que ofrece un agente GUI multimodal de tamano contenido, cuantizable a 4 bits para ejecucion en hardware de consumo, con licencia MIT y soporte de tool calling mediante plantilla ChatML compatible con modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 4.205.751.296 segun metadatos del Hub; 4,54B segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que combina un backbone de lenguaje Qwen3.5-4B con un codificador de vision y un proyector mmproj que inyecta tokens visuales en la secuencia de entrada. La plantilla de chat es ChatML con soporte de modo thinking y de tool calling estructurado mediante etiquetas de herramienta, con tokens de parada `<|im_end|>` y `<|im_start|>`.

El ajuste del modelo base microsoft/Sico-GUI-4B se orienta a tareas de agente GUI, con entrenamiento iterativo por rondas (la model card muestra una curva de tasa de exito en AndroidWorld por ronda de entrenamiento). Los detalles concretos de dataset, numero de tokens y si se empleo RLHF o DPO no estan disponibles en la informacion proporcionada. La cuantizacion de ggufvault emplea calibracion con el corpus bartowski_v6 Hybrid (chat multi-turno, tool calling, chain-of-thought matematico y codigo), compuesto por calibration_datav5.txt de Bartowski, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes (pipeline image-text-to-text).
- Comprension de capturas de pantalla y planificacion de acciones para agentes GUI en Android y computer-use.
- Soporte de tool calling y function calling con formato de herramientas JSON en la plantilla ChatML.
- Soporte de agentes y razonamiento multi-paso orientado a ejecucion de tareas en interfaces.
- Modo thinking (etiquetas think) integrado en la plantilla de chat.
- Capacidades multilingues limitadas al ingles.
- Procesamiento de imagenes y video a traves de tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`).

## Casos de uso

- Automatizacion de pruebas en Android: el modelo puede analizar capturas de pantalla de la app bajo prueba y generar las acciones de toque o deslizamiento necesarias para recorrer flujos, integrándose en pipelines de QA movil como agente de exploracion.
- Asistentes de computer-use en escritorio: dado un objetivo en lenguaje natural, el modelo interpreta la pantalla y propone secuencias de acciones, util para automatizacion de tareas repetitivas en entornos controlados.
- Agentes de accesibilidad para moviles: traducir instrucciones habladas o escritas en pasos concretos sobre la interfaz, aprovechando la ventana multimodal para leer el estado actual de la pantalla.
- RPA ligera en local: desplegado con Ollama o llama.cpp en un equipo de consumo, permite ejecutar automatizaciones GUI sin enviar capturas de pantalla a servicios en la nube, relevante por privacidad.
- Generacion de scripts de automatizacion GUI: el modelo puede producir codigo de automatizacion (por ejemplo, con herramientas de control de Android) a partir de una descripcion visual del flujo, gracias a su calibracion con codigo y tool calling.
- Investigacion en agentes multimodales: modelo de referencia de 4B para experimentos de planificacion visual y evaluacion en benchmarks tipo AndroidWorld con recursos limitados.
- Prototipado de copilotos de interfaz: integrado en Open WebUI o LM Studio para asistir a desarrolladores en la navegacion y depuracion de interfaces moviles.

## Benchmarks y rendimiento

Datos del modelo base microsoft/Sico-GUI-4B (antes de cuantizacion), tasa de exito en AndroidWorld:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB para Q4_K_M, 4,5-5 GB para Q5_K_M y 5,5-6 GB para Q6_K, incluyendo el proyector mmproj y overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para mayor throughput; A100/H100 para despliegue en servidor.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para Q4_K_M; 8 GB recomiendables para Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el pipeline image-text-to-text tambien permite uso via transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (SR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B (GGUF) | 4,54B | no disponible | 54,3 (base) | MIT | Hugging Face (ggufvault) |
| Qwen3.5-4B (base) | ~4B | no disponible | 37,4 | no disponible | Hugging Face (Qwen) |
| Sico-GUI-2B | ~2B | no disponible | 41,1 | no disponible | Hugging Face (microsoft) |
| Sico-GUI-9B | ~9B | no disponible | 61,5 | no disponible | Hugging Face (microsoft) |

## Limitaciones y advertencias

- Idiomas: solo ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla, especialmente con interfaces densas o texto pequeno.
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar la precision en tareas de agente GUI respecto al modelo en precision completa; no hay evaluacion publicada de esa degradacion.
- La licencia MIT permite uso comercial, pero el modelo hereda las limitaciones del modelo base microsoft/Sico-GUI-4B, cuyos terminos conviene revisar.
- La ejecucion de acciones GUI tiene riesgos de seguridad: requiere sandboxing y supervision humana en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificarla antes de disenar flujos multi-pantalla.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta; es un repositorio reciente sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones iQuant: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
