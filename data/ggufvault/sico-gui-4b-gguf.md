# ggufvault/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/Sico-GUI-4B, un modelo de vision-lenguaje especializado en agentes de interfaz grafica (GUI agents) para Android y computer-use. Lo publica el repositorio ggufvault, que convierte el modelo base a cuantizaciones estaticas K-Quant mediante llama.cpp para permitir su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de Qwen/Qwen3.5-4B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con 4,54 mil millones de parametros. Su proposito es interpretar capturas de pantalla y decidir acciones sobre interfaces moviles, una tarea que el modelo base resuelve con una tasa de exito de 54,3 en AndroidWorld, frente a 37,4 de Qwen3.5-4B sin ajuste.

La relevancia de esta ficha radica en que ofrece una via de despliegue local y con licencia MIT de un agente GUI de 4B, algo poco comun en la categoria de modelos de computer-use, donde predominan modelos propietarios o de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 4,54B (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero mmproj para la torre de vision) |
| Modelo base | microsoft/Sico-GUI-4B |
| Linaje | Qwen/Qwen3.5-4B |
| Plantilla de chat | ChatML (Qwen, preparada para thinking), 7.756 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 10,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con 4,54B de parametros, adaptado por Microsoft para tareas de agente GUI. La arquitectura Qwen3_5ForConditionalGeneration incorpora una torre de vision que procesa imagenes y videos mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), integrados en la plantilla de chat ChatML. La plantilla admite contenido multimodal en mensajes de usuario y asistente, pero rechaza imagenes o videos en mensajes de sistema.

El ajuste del modelo base se realizo mediante rondas iterativas de entrenamiento sobre AndroidWorld, segun la grafica de tasa de exito por ronda incluida en la model card. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion de esta ficha la realiza ggufvault con llama.cpp mediante conversion estatica K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibracion es bartowski_v6, un mix hibrido de chat, tool calling, codigo y chain-of-thought compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Las cuantizaciones ponderadas con iMatrix (IQ4_NL, IQ4_XS, IQ3_M) se distribuyen en un repositorio separado.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y video (pipeline image-text-to-text).
- Interpretacion de capturas de pantalla de interfaces moviles Android y toma de decisiones de accion (GUI agent).
- Soporte de tool calling y function calling mediante el bloque `<tool_call>` con argumentos en JSON.
- Soporte de agentes y razonamiento multi-paso, orientado a bucles de interaccion con el entorno (observar pantalla, decidir accion, ejecutar).
- Plantilla preparada para modo thinking (etiquetas think), heredada del linaje Qwen.
- Capacidades multilingues limitadas al ingles.
- Compatible con endpoints y con el ecosistema llama.cpp, Ollama y LM Studio.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede actuar como agente que observa capturas de pantalla y propone acciones (toques, deslizamientos, entradas de texto) para recorrer flujos de la app, reduciendo el mantenimiento de scripts de UI testing.
- Asistentes de accesibilidad en dispositivo: al ejecutarse en local con cuantizacion Q4_K_M, permite guiar a usuarios con discapacidad visual sobre los elementos visibles en pantalla sin enviar capturas a la nube.
- Agentes de computer-use en entornos aislados: integrado en un bucle de control con llama.cpp u Ollama, puede operar interfaces simuladas o emuladores para tareas repetitivas de rellenado de formularios.
- Prototipado rapido de agentes GUI en portatil: gracias a los ficheros Q4_K_M y Q5_K_M, un desarrollador puede evaluar el comportamiento del agente en una GPU de consumo antes de pasar a un modelo mayor (Sico-GUI-9B).
- Investigacion en agentes multimodales: el modelo sirve como linea base reproducible con licencia MIT para comparar estrategias de prompting, tool calling y bucles de razonamiento en AndroidWorld.
- Generacion de datos sinteticos de interaccion: el modelo puede etiquetar capturas de pantalla con la accion esperada, alimentando datasets de entrenamiento para agentes propios.
- Despliegue en estaciones de trabajo con LM Studio o Jan: la plantilla ChatML embebida y el fichero mmproj permiten cargar el modelo sin configuracion adicional para demos internas.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del modelo base microsoft/Sico-GUI-4B y miden la tasa de exito en AndroidWorld por ronda de entrenamiento:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks especificos para las versiones GGUF cuantizadas (Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible, por lo que se desconoce la degradacion exacta frente al modelo base en precision completa.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5-4 GB en Q4_K_M, 4-4,5 GB en Q5_K_M y 5-5,5 GB en Q6_K, sumando el fichero mmproj de la torre de vision (estimacion basada en 4,54B de parametros; no confirmada por el autor).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A100 o H100 para servir en produccion con vLLM o TGI.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M o Q5_K_M; en 6 GB con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el pipeline image-text-to-text permite tambien transformers con soporte GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-4B (GGUF) | 4,54B | no disponible | 54,3 (base) | MIT | Hugging Face, GGUF |
| Sico-GUI-2B | no disponible | no disponible | 41,1 | no disponible | Hugging Face |
| Sico-GUI-9B | no disponible | no disponible | 61,5 | no disponible | Hugging Face |
| Qwen3.5-4B | 4B (aprox.) | no disponible | 37,4 | no disponible | Hugging Face |

La comparativa se limita a la propia familia Sico-GUI y a su modelo base Qwen3.5-4B, ya que no se han encontrado en la informacion disponible otros agentes GUI abiertos de tamano comparable con resultados publicados en AndroidWorld.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena sobre interfaces Android, por lo que su comportamiento fuera de ese dominio (escritorio, iOS) es incierto.
- Riesgo de alucinacion: como agente GUI, puede proponer acciones sobre elementos inexistentes o mal identificados en la captura; se recomienda validar las acciones antes de ejecutarlas en dispositivos reales.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el modelo base microsoft/Sico-GUI-4B tambien es MIT.
- Caveats de produccion: las cuantizaciones K-Quant introducen perdida de precision no medida en benchmarks; la torre de vision requiere cargar el fichero mmproj junto con el GGUF; el repositorio ocupa 10,1 GB por incluir varias cuantizaciones, no por un unico fichero.
- La plantilla de chat rechaza imagenes y videos en mensajes de sistema, lo que condiciona el diseno de prompts con contexto visual inicial.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre posibles sesgos demograficos o de accesibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Linaje Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de resultados AndroidWorld: https://huggingface.co/microsoft/Sico-GUI-4B/resolve/main/assets/tsr_loop1_7.png
