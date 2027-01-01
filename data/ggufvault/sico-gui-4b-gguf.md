# ggufvault/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/Sico-GUI-4B, un modelo de vision-lenguaje especializado en agentes de interfaz grafica (GUI agents) para control de dispositivos moviles, en particular Android. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp con metodos estaticos K-Quant (Q6_K, Q5_K_M y Q4_K_M), pensados para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de Qwen/Qwen3.5-4B y emplea la arquitectura Qwen3_5ForConditionalGeneration, con 4,54 mil millones de parametros segun la model card (4.205.751.296 en los metadatos del Hub) y una ventana de contexto que no se detalla en la informacion disponible. Su relevancia actual radica en que permite desplegar localmente un agente capaz de interpretar capturas de pantalla y decidir acciones sobre la interfaz de un telefono, tarea historicamente reservada a modelos mucho mayores o a servicios en la nube.

La cuantizacion esta calibrada con un corpus hibrido (bartowski_v6: chat multirromo, tool calling, codigo y razonamiento) y el repositorio incluye el chat template ChatML de Qwen, listo para el parametro --jinja de llama.cpp. La licencia MIT del modelo base facilita su uso comercial y su integracion en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision tipo mmproj) |
| Parametros totales | 4,54 B (metadatos del Hub: 4.205.751.296) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Static K-Quants: Q6_K, Q5_K_M, Q4_K_M (variantes iMatrix iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base microsoft/Sico-GUI-4B) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, la clase de modelo multimodal de la familia Qwen3.5, que combina un backbone de lenguaje con un codificador de vision (los ficheros GGUF de este tipo de modelos requieren, ademas del fichero principal, un fichero mmproj para la torre de vision). El modelo dispone de plantilla ChatML de Qwen con soporte de bloques de vision (imagen y video) y de tool calling mediante el bloque tool_call. La model card del cuantizador indica que la plantilla esta marcada como "Thinking-Ready", es decir, compatible con modo de razonamiento extendido en el modelo base.

En cuanto al entrenamiento, la informacion disponible solo procede de la model card de ggufvault, que reproduce datos del modelo base microsoft/Sico-GUI-4B: la grafica de tasa de exito en AndroidWorld por ronda de entrenamiento indica un proceso iterativo de mejora (loop de reinforcement/entrenamiento por rondas) especifico para tareas de agente movil. No se detalla el numero de tokens de preentrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La cuantizacion emplea un corpus de calibracion propio de ggufvault (bartowski_v6: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), orientado a preservar calidad en chat, tool calling, matematicas y codigo.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (pipeline image-text-to-text). La plantilla tambien contempla entradas de video.
- Agente de interfaz grafica: interpretacion de capturas de pantalla y generacion de acciones para controlar aplicaciones Android (tags: gui-agent, mobile-agent, android, computer-use).
- Razonamiento multi-paso orientado a agentes: soporte de bucles de observacion-accion tipicos de computer-use.
- Tool calling / function calling: plantilla con bloque `# Tools` y `<tool_call>` para invocacion estructurada de funciones.
- Compatibilidad con modo "thinking" heredado de la familia Qwen (etiquetas think), segun la marca "Thinking-Ready" de la plantilla.
- Idiomas: solo ingles.
- Compatible con endpoints: la etiqueta endpoints_compatible indica que puede servirse en infraestructura de Inference Endpoints.

## Casos de uso

- Automatizacion de pruebas de apps Android: el modelo observa capturas de pantalla y propone toques, scrolls y entradas de texto para recorrer flujos de una aplicacion; con 4B parametros cuantizados es viable ejecutarlo en la estacion de trabajo del tester o en un servidor de CI modesto.
- Agente movil en local para asistencia personal: desplegado con Ollama o llama.cpp en un portatil o mini-PC, el modelo guia al usuario en tareas repetitivas del telefono (configuracion, gestion de ajustes) sin enviar capturas a la nube, lo que ayuda a cumplir requisitos de privacidad.
- Investigacion en computer-use agents: gracias a la licencia MIT y al formato GGUF, es una base asequible para experimentar con bucles de agente, evaluar nuevas heuristicas de recompensa o repetir el benchmark AndroidWorld con recursos limitados.
- Orquestacion con tool calling en pipelines de automatizacion: la plantilla ChatML con bloque de herramientas permite que un orquestador externo exponer acciones (adb, comandos de shell, API internas) y el modelo decida cual invocar a partir de la pantalla actual.
- Pruebas de UX y deteccion de fricciones: el modelo puede describir elementos de una pantalla y senalar pasos confusos en un flujo; util para auditorias heuristicas semiautomaticas de interfaces.
- Despliegue en entornos sin GPU dedicada con Q4_K_M: la cuantizacion de 4 bits permite ejecutar el modelo en CPU o en GPUs consumer, habilitando demos y prototipos de agentes GUI en equipos personales.
- Filtracion o clasificacion de capturas con contexto: aunque su foco es el control de UI, al ser un VLM imagen-texto puede usarse para tareas auxiliares de preguntas y respuestas sobre capturas de pantalla (identificar botones, leer textos, diagnosticar estados de error).

## Benchmarks y rendimiento

La model card de ggufvault reproduce los resultados del modelo base microsoft/Sico-GUI-4B en AndroidWorld (tasa de exito), comparando el modelo afinado con su base Qwen3.5:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

Estos datos corresponden al modelo en precision original (safetensors); la informacion disponible no incluye una evaluacion del rendimiento de cada cuantizacion GGUF. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: para 4,5B parametros, Q6_K ocupa aproximadamente 3,7 GB de pesos; Q5_K_M aproximadamente 3,2 GB; Q4_K_M aproximadamente 2,7 GB. Hay que anadir la memoria del contexto (KV cache) y, si se usan imagenes, el fichero mmproj de la torre de vision (no se detalla su tamano en la informacion disponible). Estimacion practica: entre 4 y 6 GB de VRAM en Q4_K_M con contexto moderado.
- GPU recomendadas: ninguna especificada por el autor. Por tamano, cabria razonablemente en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o superiores; modelos de 8 GB pueden bastar con Q4_K_M y contexto corto.
- Cabe en GPU consumer: si, previsiblemente en GPUs de 8 GB o mas con cuantizaciones Q4_K_M/Q5_K_M; en CPU con Q4_K_M es ejecutable aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (indicados en la model card); teoricamente tambien vLLM o TGI si soportan la arquitectura y el mmproj, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AndroidWorld) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B-GGUF (este) | 4,54 B | no disponible | 54,3 (modelo base en precision original) | MIT | GGUF en HF, Ollama/llama.cpp |
| Sico-GUI-2B (base, safetensors) | ~2 B | no disponible | 41,1 | MIT (segun modelo base) | HF, requiere pipeline de transformers |
| Sico-GUI-9B (base, safetensors) | ~9 B | no disponible | 61,5 | MIT (segun modelo base) | HF, requiere mas VRAM (~18-20 GB en bf16) |
| Qwen3.5-4B (base sin afinado GUI) | ~4 B | no disponible | 37,4 | no disponible en la informacion | HF |

No se dispone en la informacion proporcionada de otros agentes GUI comparables (p. ej. modelos de computer-use de terceros) con datos que permitan una comparacion rigurosa. La principal ventaja de esta ficha frente a Sico-GUI-4B original es el formato GGUF cuantizado, que reduce requisitos de memoria y facilita el despliegue local; la contrapartida es la perdida de precision inherente a la cuantizacion, no medida en los datos disponibles.

## Limitaciones y advertencias

- Idioma: solo ingles; el rendimiento en instrucciones o interfaces en castellano no esta garantizado y no se ha evaluado.
- Riesgo de alucinacion: como VLM pequeno (4B) actuando sobre interfaces, puede malinterpretar elementos de pantalla o inventar coordenadas y acciones inexistentes; en produccion conviene validar cada accion con chequeos deterministas.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base Qwen3.5 y de los datos de interfaz movil utilizados; el sesgo hacia interfaces Android puede degradar el comportamiento en escritorio o iOS.
- Rendimiento degradado por cuantizacion: los benchmarks de AndroidWorld son del modelo en precision original; no hay datos de como afectan Q6_K, Q5_K_M o Q4_K_M a la tasa de exito, que podria caer en tareas sensibles a la percepcion visual.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar la licencia del modelo base microsoft/Sico-GUI-4B y de Qwen3.5-4B para confirmar obligaciones adicionales; la informacion disponible solo indica MIT para este repositorio.
- Dependencia de la torre de vision: el uso multimodal requiere descargar y configurar el fichero mmproj; sin el, el modelo solo procesa texto y pierde su proposito principal.
- Contexto y latencia no documentados: no se puede planificar el tamano de contexto ni el throughput sin medirlos en el entorno objetivo.
- Modo thinking: la plantilla esta marcada como "Thinking-Ready", pero no se especifica si el modo de razonamiento esta activado por defecto ni su impacto en latencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Linea ascendente: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagenes de evaluacion (AndroidWorld): https://huggingface.co/microsoft/Sico-GUI-4B/resolve/main/assets/tsr_loop1_7.png
