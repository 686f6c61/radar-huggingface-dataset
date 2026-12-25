# ggufvault/gemma-4-E2B-it-i1-GGUF

## Resumen

Gemma 4 E2B IT i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal google/gemma-4-E2B-it, publicada por ggufvault el 14 de diciembre de 2026. Se trata de una cuantizacion con metodo iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) generada con llama.cpp que incluye tambien el proyector multimodal mmproj, lo que permite ejecutar vision y texto en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

El modelo original pertenece a la familia Gemma 4 de Google y esta capacitado para tareas image-text-to-text (etiqueta any-to-any en el Hub), con una plantilla de chat propia denominada Gemma 4 Turn Format que soporta bucles de tool calling y contenido de razonamiento. La cuantizacion esta pensada para investigadores y desarrolladores que quieren evaluar un modelo de vision-lenguaje de 5,12 B parametros en hardware de consumo sin infraestructura en la nube, manteniendo la licencia Apache 2.0 del modelo base.

El repo ocupa 11,8 GB y acumula 4.421 descargas en sus primeros diez dias, lo que indica un interes rapido por variantes GGUF de Gemma 4. La model card incluye la plantilla Jinja2 embebida en el tokenizer del GGUF, lista para `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 5,12 B segun la model card; el Hub reporta 4.647.450.147 parametros de pesos completos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano ggufvault/gemma-4-E2B-it-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la parte de vision |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, la clase multimodal de la familia Gemma 4, con una torre de vision y un decodificador de lenguaje. El pipeline del Hub es image-text-to-text y los tags incluyen also any-to-any. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si hubo etapas de RLHF o DPO; esos datos corresponderian a google/gemma-4-E2B-it y no se incluyen en esta informacion.

Lo relevante de esta publicacion es el proceso de cuantizacion. El autor ha aplicado un esquema iMatrix (i1-GGUF) que protege tensores sensibles mediante el perfil `sota_protect` y usa como corpus de calibracion `bartowski_v6`, descrito como mezcla híbrida de chat, tool calling, codigo y chain-of-thought. El dataset combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion indicados son `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion. El chat template embebido ocupa 18.566 caracteres, es compatible con `--jinja` y declara stop tokens `<turn|>` y `<eos>`.

## Capacidades

- Generacion de texto conversacional multirronda con la plantilla Gemma 4 Turn Format.
- Comprension de imagen y texto combinados (pipeline image-text-to-text) gracias al proyector mmproj.
- Tool calling / function calling nativo: la plantilla Jinja2 formatea parametros, tipos, enums, arrays y propiedades requeridas de las herramientas.
- Bucles de agentes con correccion explicita de tool-calling y cierres de turno, segun los comentarios de la plantilla.
- Contenido de razonamiento ordenado dentro del flujo de turnos del modelo (la plantilla menciona thinking content-ordering).
- Generacion de codigo y matematicas reforzada por el esquema de calibracion (OpenHermes, GSM8K, Python Code Instructions).
- Multilenguaje: no disponible en la model card.
- Capacidad any-to-any declarada como tag; el alcance concreto de otras modalidades mas alla de imagen y texto no esta detallado.

## Casos de uso

- Atencion al cliente multimodal en local: el modelo puede recibir capturas de pantalla o fotos de un producto junto con texto del usuario; los tres perfiles cuantizados permiten desplegarlo en un portatil con GPU de consumo sin depender de APIs externas.
- Asistentes de escritorio con vision: integrado en LM Studio, Jan u Open WebUI, se usa para responder preguntas sobre imagenes, documentos escaneados o graficos mientras opera con tool calling sobre el sistema de ficheros u otras herramientas locales.
- Automatizacion de agentes con function calling: la plantilla formatea esquemas de herramientas con enums y arrays, lo que permite registrar funciones y encadenar llamadas en flujos multi-paso.
- Analisis de capturas de errores en desarrollo: el modelo combina vision y generacion de codigo; se le pasa una captura de una excepcion y devuelve un parche sugerido, apropiado para un asistente integrado en el IDE.
- Tareas de matematicas y razonamiento en entorno cerrado: el corpus de calibracion incluye GSM8K y chain-of-thought, y el formato iMatrix protege los tensores relevantes para no degradar estas tareas tanto como una cuantizacion uniforme.
- Prototipado de pipelines image-text-to-text: investigadores que quieran comparar cuantizaciones (IQ3_M frente a IQ4_XS frente a IQ4_NL) sobre el mismo modelo base pueden cargar los GGUF en llama.cpp y medir calidad y latencia antes de pasar a la version en safetensors.
- Demos offline en Raspberry-Pi o mini-PC con Ollama: al existir un perfil IQ3_M, el modelo puede probarse en equipos con menos de 8 GB de VRAM para validar casos de uso antes de invertir en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `eval-results` y describe el perfil de cuantizacion como `sota_protect`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni metricas de vision para comparar con el modelo base ni con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para el peso del modelo (5,12 B parametros cuantizados): aproximadamente 2,5-3 GB para IQ3_M, 3-4 GB para IQ4_XS y 3,5-4,5 GB para IQ4_NL, sin contar overhead de contexto ni del proyector mmproj.
- Proyector multimodal: el repo incluye ficheros mmproj que anaden unos cientos de MB adicionales de VRAM; la cifra exacta no esta publicada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10 o superiores para uso comodo con contexto largo; para el perfil IQ3_M puede bastar una GPU de 6-8 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para IQ4_NL/IQ4_XS y en tarjetas de 6 GB con IQ3_M (estimacion basada en el tamano de los pesos).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la model card.
- Tamano del repo: 11,8 GB, suma de todas las cuantizaciones y ficheros mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E2B-it-i1-GGUF | 5,12 B | no disponible | vision + texto, tool calling, iMatrix | Apache 2.0 | GGUF en el Hub |
| ggufvault/gemma-4-E2B-it-GGUF | 5,12 B | no disponible | vision + texto, cuantizacion K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | GGUF en el Hub |
| google/gemma-4-E2B-it | 5,12 B | no disponible | modelo base original en safetensors | Apache 2.0 | Hub, transformers |

La comparativa con modelos de otras familias (por ejemplo Qwen, Llama o internos de Google) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la model card; deben asumirse los sesgos del modelo base google/gemma-4-E2B-it.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano, especialmente en tareas de vision fina o razonamiento matematico con cuantizaciones bajas.
- Las cuantizaciones IQ3_M e IQ4_XS, aunque protegidas por iMatrix, degradan mas que el modelo en safetensors; para produccion con requisitos de calidad deberia preferirse IQ4_NL o los K-quants del repo hermano.
- La longitud de contexto no esta documentada en la model card; planificar el despliegue sin asumir ventanas superiores a las tipicas de Gemma 4.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base google/gemma-4-E2B-it en su repositorio.
- Es una cuantizacion realizada por un tercero (ggufvault); para uso en produccion conviene validar la calidad de la calibracion frente al original.
- El chat template embebido es largo (18.566 caracteres) y depende de `--jinja`; algunos frontends antiguos pueden no gestionarlo correctamente.
- La diferencia entre el recuento de parametros de la model card (5,12 B) y el metadato del Hub (4.647.450.147) debe tenerse en cuenta al calcular requisitos de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gemma-4-E2B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E2B
- Repo hermano con K-quants: https://huggingface.co/ggufvault/gemma-4-E2B-it-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
