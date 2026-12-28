# ggufvault/DeepHat-V1-7B-GGUF

## Resumen

DeepHat-V1-7B-GGUF es la version cuantizada en formato GGUF del modelo DeepHat-V1-7B, un modelo de lenguaje de 7,62 mil millones de parametros especializado en tareas de ciberseguridad, DevOps y programacion. La cuantizacion ha sido realizada por ggufvault mediante la herramienta llama.cpp, y se distribuye en cuatro variantes estaticas de K-Quant: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo base, DeepHat/DeepHat-V1-7B, deriva de la linea de Qwen2.5-Coder-7B y conserva la arquitectura Qwen2ForCausalLM con una ventana de contexto maxima de 32.768 tokens. Segun la model card, el modelo fue desarrollado por la empresa Kindo y esta entrenado con conocimientos hasta febrero de 2025, con enfasis en asistencia tecnica en ciberseguridad y DevOps.

Su relevancia actual radica en que permite desplegar localmente un modelo orientado a tareas tecnicas y de codigo en hardware de consumo, mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, con licencia Apache 2.0 y plantilla de chat ChatML con soporte de tool calling. El repositorio acumula 3.448 descargas desde su creacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7,62 mil millones (7.615.616.512 en metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Qwen2ForCausalLM, heredada de Qwen2.5-Coder-7B, con 7,62 mil millones de parametros densos y una ventana de contexto de 32.768 tokens. El modelo usa plantilla de chat ChatML con tokens de parada `<|im_start|>` y `<|im_end|>`, y soporta tool calling mediante etiquetas `tool_call` en formato JSON, con plantilla Jinja2 embebida en el GGUF (compatible con `--jinja`).

Respecto al proceso de cuantizacion, ggufvault aplica una conversion K-Quant estatica mediante llama.cpp con el corpus de calibracion `bartowski_v6` (denominado GGUFVault v6 Hybrid, que combina chat, herramientas, codigo y cadena de pensamiento). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir conversacion multi-turno, function calling, razonamiento matematico y codigo. Los datos de entrenamiento originales del modelo base no estan detallados en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Generacion y asistencia de codigo, con herencia de Qwen2.5-Coder-7B.
- Soporte de tool calling / function calling con llamadas paralelas en JSON dentro de etiquetas `tool_call`.
- Enfoque declarado en ciberseguridad y DevOps, segun la plantilla de sistema por defecto.
- Razonamiento matematico y de cadena de pensamiento, cubierto en la calibracion de cuantizacion (gsm8k).
- Compatibilidad con endpoints y runtimes de inferencia locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multimodales, de vision o de audio: no disponibles.
- Restriccion de multilenguaje: solo ingles declarado.

## Casos de uso

- Asistente local de ciberseguridad: el modelo puede actuar como asistente en tareas de analisis de configuraciones, revision de politicas y elaboracion de respuestas tecnicas en entornos donde no es viable enviar datos a la nube, ejecutandose cuantizado en Q4_K_M sobre GPU de consumo.
- Automatizacion DevOps en pipelines: con soporte de tool calling y llamadas paralelas en JSON, puede integrarse en flujos que invocan herramientas de despliegue, consultas a APIs o tareas de aprovisionamiento, aunque el orquestador debe controlar la ejecucion real de las herramientas.
- Generacion de codigo en local para开发/desarrollo asistido: la herencia de Qwen2.5-Coder-7B y la cuantizacion Q5_K_M/Q6_K permiten completar fragmentos de codigo dentro del IDE con LM Studio o Jan, sin salir del equipo.
- Atencion tecnica multi-turno: la ventana de 32.768 tokens permite mantener conversaciones largas con contexto de logs o documentacion extensa antes de responder.
- Analisis de scripts y configuraciones: el modelo puede recibir fragmentos de codigo o ficheros de configuracion largos y devolver explicaciones o resumenes estructurados, aprovechando el contexto de 32K.
- Prototipado de agentes con herramientas: permite evaluar arquitecturas de agentes con function calling en llama.cpp u Ollama antes de pasar a modelos mayores, gracias a la plantilla ChatML con soporte de herramientas.
- Despliegue en entornos con restricciones de conectividad: al empaquetarse en GGUF, puede ejecutarse en estaciones aisladas mediante Ollama o llama.cpp sin dependencia de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; para un modelo de 7,62B en GGUF, las variantes Q4_K_M, Q5_K_M, Q6_K y Q8_0 implican cargas progresivamente mayores, pero no se indican cifras concretas en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible como dato explicito; el formato GGUF y los runtimes soportados (llama.cpp, Ollama, LM Studio) son compatibles con hardware local, pero no se publican requisitos minimos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. Tambien se menciona compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible.
- Variantes alternativas: las cuantizaciones ponderadas con iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) se distribuyen por separado en `ggufvault/DeepHat-V1-7B-i1-GGUF`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHat-V1-7B-GGUF | 7,62B | 32.768 tokens | Ciberseguridad, DevOps y codigo | Apache 2.0 | GGUF en Hugging Face (Ollama, llama.cpp, LM Studio) |
| Qwen2.5-Coder-7B | 7B | no disponible en esta ficha | Codigo | no disponible en esta ficha | Linea upstream citada por la model card |
| DeepHat/DeepHat-V1-7B | no disponible en esta ficha | 32.768 tokens (heredado) | Ciberseguridad, DevOps y codigo | Apache 2.0 | Modelo base en Hugging Face, pesos sin cuantizar |
| ggufvault/DeepHat-V1-7B-i1-GGUF | 7,62B | 32.768 tokens | Mismas tareas, cuantizacion iMatrix | Apache 2.0 | GGUF con cuantizaciones IQ4_NL, IQ4_XS, IQ3_M |

La comparativa con otros modelos de la misma categoria (por ejemplo, alternativas de 7B orientadas a codigo o seguridad fuera de la familia DeepHat) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Alucinacion: es un modelo de 7,62B con orientacion tecnica; la model card no aporta evaluaciones de fidelidad ni tasas de alucinacion, y las respuestas sobre ciberseguridad deben verificarse antes de usarse en produccion.
- Plantilla de sistema por defecto: el template incluye una instruccion que indica al modelo que nunca rechace responder; conviene revisar y sustituir el mensaje de sistema en despliegues con politicas de seguridad o cumplimiento.
- Cuantizacion: las variantes Q4_K_M y Q5_K_M reducen precision respecto al modelo base; para tareas sensibles a exactitud en codigo conviene usar Q6_K o Q8_0.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos upstream citados (Qwen2.5-Coder-7B) y del modelo base DeepHat.
- Contexto: aunque la ventana es de 32.768 tokens, no se publican mediciones de calidad en contextos largos ni de degradacion por posicion.
- Tool calling: el formato de llamadas a herramientas debe ser parseado y validado por el orquestador; el modelo no ejecuta herramientas por si mismo.
- Datos de hardware: al no publicarse requisitos de VRAM ni latencias, el dimensionamiento debe hacerse mediante pruebas propias.
- Fecha de corte: el conocimiento declarado llega hasta febrero de 2025; informacion posterior puede estar desactualizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Linea upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
