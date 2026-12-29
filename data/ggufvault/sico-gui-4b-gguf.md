# ggufvault/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/Sico-GUI-4B, un modelo de vision-lenguaje de 4.205.751.296 parametros (4,54 B segun la model card) especializado en agentes de interfaz grafica (GUI agents), control de moviles Android y computer-use. Lo publica el usuario ggufvault el 20 de diciembre de 2026 y la licencia es MIT, lo que permite uso comercial sin restricciones de peso. La arquitectura declarada es Qwen3_5ForConditionalGeneration y el linaje aguas arriba es Qwen/Qwen3.5-4B.

El problema que resuelve es desplegar localmente un agente capaz de interpretar capturas de pantalla y emitir acciones sobre una interfaz, con cuantizacion estatica K-Quant (Q6_K, Q5_K_M y Q4_K_M) generada mediante llama.cpp. Su relevancia actual radica en que, segun los datos copiados de la model card del modelo base, Sico-GUI-4B alcanza un 54,3 % de exito en AndroidWorld frente al 37,4 % de Qwen3.5-4B base (+17,0 puntos), lo que lo situa como una alternativa pequena y ejecutable en hardware consumer para automatizacion de tareas moviles.

La ficha recoge la informacion disponible en el repositorio de Hugging Face y en la model card; los datos que no constan se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-lenguaje, transformer multimodal con proyector mmproj) |
| Parametros totales | 4.205.751.296 segun metadatos del Hub; 4,54 B segun la model card |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (edicion estatica K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repositorio ggufvault/Sico-GUI-4B-i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien fichero mmproj para la torre de vision) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un modelo multimodal de tipo vision-lenguaje: una torre de vision procesa imagenes o capturas de pantalla, un proyector (mmproj) traduce las representaciones visuales y el modelo de lenguaje generativo produce texto y llamadas a herramientas. La plantilla de chat es ChatML de Qwen, con deteccion de las etiquetas think ("Thinking-Ready"), y acepta contenido multimodal con marcadores de imagen y video. La model card indica que la cuantizacion usa una conversion estatica K-Quant via llama.cpp con corpus de calibracion bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, combinando chat multi-turno, tool calling, razonamiento matematico y codigo.

Sobre el entrenamiento del modelo base no se detalla en la informacion disponible el numero de tokens, la composicion completa del dataset ni el uso de RLHF o DPO. La model card incluye una grafica de tasa de exito en AndroidWorld por ronda de entrenamiento y una tabla comparativa entre Qwen3.5 base y Sico-GUI para los tamanos 0.8B, 2B, 4B y 9B, lo que sugiere un proceso de ajuste iterativo (varias rondas) pero sin detallar el metodo concreto.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto (pipeline image-text-to-text).
- Interpretacion de capturas de pantalla y contenido visual con marcadores de imagen y video en la plantilla de chat (vision_start, image_pad, video_pad).
- Agente de GUI y computer-use: la model card lo etiqueta como gui-agent, mobile-agent, android y computer-use.
- Soporte de tool calling y function calling mediante el formato tools en el system prompt y bloques tool_call con nombre y argumentos JSON.
- Agente multrirriel y multi-step reasoning, segun los tags y el procesamiento de contenido multimodal iterativo.
- Modo de razonamiento compatible con "etiquetas think" (plantilla ChatML "Thinking-Ready").
- Capacidades multilingues limitadas al ingles segun el campo language del repositorio.
- Ejecucion local via llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles.

## Casos de uso

- Automatizacion de pruebas en dispositivos Android: el modelo recibe una captura de pantalla y emite la accion siguiente (toque, scroll, texto) dentro de un bucle de agente, aprovechando el 54,3 % de exito declarado en AndroidWorld.
- Asistente de escritorio con control de raton y teclado: como agente computer-use que lee la pantalla y genera llamadas a herramientas para ejecutar acciones, integrado en aplicaciones locales con Ollama o LM Studio.
- RPA alternativa para tareas repetitivas: sustituir scripts fragiles por descripciones en lenguaje natural que el modelo traduce a pasos de interaccion sobre la interfaz, con capacidad de corregir pasos fallidos en varios turnos.
- Auditoria de accesibilidad movil: analizar capturas de pantalla y describir elementos interactivos, detectando botones ambigueos o flujos no accesibles.
- Generacion de codigo de automatizacion: el modelo produce fragmentos Python o scripts de interaccion a partir de un objetivo descrito, apropiado para tareas sencillas de glue code y pruebas exploratorias.
- Extraccion estructurada de informacion de pantallas: parsear tablas, formularios o listas mostradas en imagen y devolver JSON, aprovechando la capacidad de vision y el formato de chat con tools.
- Prototipado de agentes en investigacion: validar politicas de actuacion o comparar estrategias en entornos simulados antes de escalar a ejecucion real, gracias a la licencia MIT y al despliegue local sin coste por token.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de la model card del modelo base, medidos en exito sobre AndroidWorld antes de la cuantizacion:

| Modelo | Qwen3.5 (Base) | Sico-GUI | Diferencia |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible, ni mediciones especificas de las cuantizaciones Q6_K, Q5_K_M y Q4_K_M sobre el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (4,5 B de parametros): aproximadamente 4-5 GB en Q4_K_M, 5-6 GB en Q5_K_M y 6-7 GB en Q6_K, mas el fichero mmproj de la torre de vision (no se indica su tamano exacto en la informacion disponible).
- El tamano total del repositorio es de 10,1 GB, coherente con incluir varias cuantizaciones y el mmproj.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPU consumer de 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter como A100 o H100 para mayor throughput.
- Cabe en consumer GPU: si, al menos en las cuantizaciones Q4_K_M y Q5_K_M con 8 GB o mas de VRAM; Q6_K requiere alrededor de 7 GB y un margen adicional para contexto y vision.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | AndroidWorld | Licencia | Discrepancias |
|---|---:|---:|---|---|
| Sico-GUI-4B-GGUF (esta version) | 4,54 B (4,21 B por metadatos) | 54,3 (modelo base) | MIT | Disponible en GGUF para llama.cpp/Ollama |
| Sico-GUI-2B | No disponible | 41,1 | No disponible | Mas ligero, menos rendimiento; GGUF disponible en el mismo repositorio |
| Sico-GUI-9B | No disponible | 61,5 | No disponible | Mayor rendimiento, mas VRAM y pesos; GGUF disponible |
| Qwen3.5-4B (base) | No disponible | 37,4 | No disponible | Referencia base del linaje |

La comparacion con modelos de GUI agente de otros fabricantes (por ejemplo, familias de computer-use de terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo de vision entrenado en ingles, puede degradar su rendimiento en texto o interfaces en otros idiomas.
- Riesgo de alucinacion: los agentes de GUI pueden ejecutar acciones erroneas sobre la pantalla; se recomienda validacion humana o confirmacion antes de acciones criticas.
- Limitaciones de idioma: solo ingles en los metadatos; no se declara soporte de castellano ni de otras lenguas.
- Longitud de contexto: no disponible; esto limita planificar sobre contextos largos de pantalla o historiales extensos hasta confirmar el valor real.
- Restricciones de licencia: MIT permite uso comercial y modificaciones sin restricciones de peso, pero conviene revisar la licencia del modelo base y de los datos de calibracion citados.
- Caveats de produccion: los benchmarks corresponden al modelo base sin cuantizar; la cuantizacion Q4_K_M y Q5_K_M puede degradar el rendimiento del agente; el archivo mmproj es obligatorio para la capacidad de vision y debe mantener la misma cuantizacion que el modelo principal.
- Compatibilidad: la plataforma de agentes debe usar la plantilla ChatML con block tools y tool_call para invocar herramientas; no se garantiza compatibilidad con plantillas alternativas.
- Uso responsable: el modelo esta orientado a agentes de interfaz; su uso en dispositivos ajenos o entornos productivos requiere controles de seguridad y limites de accion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Linaje aguas arriba: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de cuantizaciones comodin (IQ): https://huggingface.co/ggufvault/Sico-GUI-4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Recursos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
