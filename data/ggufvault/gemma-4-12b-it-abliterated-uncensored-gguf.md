# ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF` es una cuantizacion en formato GGUF de un modelo multimodal de 11,96 mil millones de parametros derivado de la familia Gemma 4 de Google. La pieza original es `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, una variante "abliterated" y sin censura del checkpoint instructivo `google/gemma-4-12B-it`; este repositorio lo empaqueta en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (identificador interno `gemma4_unified`) con pipeline `image-text-to-text`, e incluye proyeccion multimodal (`mmproj`) para vision y etiquetas que apuntan a soporte de audio. El repositorio pesa 33,0 GB y acumula 3012 descargas desde su publicacion el 24 de diciembre de 2026, lo que lo convierte en una opcion practica para quien necesite un modelo de ~12B multimodal ejecutable en hardware de consumo con pesos ya convertidos a GGUF.

Su relevancia radica en tres factores: la ventana de contexto y capacidades multimodales de Gemma 4, la eliminacion del ajuste de rechazo mediante la tecnica de abliteration, y la disponibilidad inmediata de pesos cuantizados con plantilla de chat Jinja embebida (`Gemma 4 Turn Format`) lista para tool calling. Conviene tener presente que se trata de una cuantizacion de terceros sobre un derivado no oficial, no de un modelo publicado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), transformer multimodal |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo hermano i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) + mmproj para la torre multimodal; el modelo base esta en safetensors |

Otros datos tecnicos: tamano del repositorio 33,0 GB; calibracion con `bartowski_v6` (GGUFVault v6 Hybrid); muestreo por defecto `temperature=1.0`, `top_p=0.95`, `top_k=64`; tokens de parada `<turn|>` y `<eos>`; plantilla de chat Jinja de 17.466 caracteres embebida en `tokenizer.chat_template` y compatible con `--jinja`.

## Arquitectura y entrenamiento

La arquitectura es `Gemma4UnifiedForConditionalGeneration`, un transformer multimodal de tipo unificado que procesa texto e imagen dentro de un mismo modelo base, con un proyector multimodal separado (`mmproj`) que se carga junto al GGUF en llama.cpp. El pipeline declarado en el Hub es `image-text-to-text` y las etiquetas incluyen `vision`, `mmproj` y `audio`, aunque la model card no detalla el modulo de audio ni confirma su disponibilidad en los ficheros publicados.

Sobre el entrenamiento no hay informacion en la informacion proporcionada: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. Lo que si documenta el repositorio es el corpus de calibracion usado para las cuantizaciones: `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, combinando conversacion multi-turno, tool calling, matematicas con cadena de pensamiento y codigo. La innovacion diferencial respecto al modelo oficial es la abliteration aplicada en el checkpoint de `OpenYourMind`, que reduce la tendencia del modelo a rechazar peticiones; este repositorio no altera los pesos salvo por la cuantizacion.

## Capacidades

- Generacion de texto conversacional con plantilla de turnos propia (`Gemma 4 Turn Format`) y soporte de mensaje de sistema.
- Comprension de imagenes y dialogo image-text-to-text mediante el proyector `mmproj`.
- Tool calling y function calling: la plantilla Jinja incluye macros `format_parameters` para serializar esquemas de funciones con tipos, `enum`, `required` y arrays anidados.
- Razonamiento de multiples pasos y cadena de pensamiento, reforzado en el corpus de calibracion con ejemplos de `gsm8k`.
- Generacion de codigo, con exposure a `python_code_instructions_18k_alpaca` durante la calibracion de las cuantizaciones.
- Comportamiento "uncensored": menor tasa de rechazos tras la abliteration.
- Etiquetas que sugieren soporte de audio, aunque no se documenta en la informacion disponible.
- Compatible con endpoints y con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de escritorio con vision: cargar el GGUF con su `mmproj` en LM Studio o Jan y usar el modelo para explicar capturas, diagramas o interfaces de usuario sin enviar datos a la nube; es adecuado porque el formato GGUF y la proyeccion multimodal ya vienen listos para llama.cpp.
- Automatizacion de agentes con tool calling: aprovechar la plantilla Jinja con esquemas de funciones y `--jinja` en un servidor llama.cpp para que el modelo decida llamadas a APIs en flujos multi-paso; el formato de parametros con tipos y `required` reduce errores de serializacion.
- Analisis de documentacion tecnica escaneada: extraccion de informacion de imagenes de manuales o tablas junto a instrucciones en texto, usando la combinacion vision + contexto conversacional en un solo llamada a la API compatible con OpenAI.
- Investigacion sobre seguridad y refinamiento de alineacion: el checkpoint abliterated permite estudiar respuestas sin el patrón de rechazo por defecto y comparar tasas de negación frente a `google/gemma-4-12B-it`, en un entorno local controlado.
- Prototipado de codigo en consultas cortas: las cuantizaciones Q8_0/Q6_K ofrecen una calidad proxima al modelo base para generar funciones y parches en herramientas de desarrollo locales, dado el peso del dataset de codigo en la calibracion.
- Tutor de matematicas paso a paso: el modelo puede descomponer problemas aritmeticos y algebraicos en etapas, apoyandose en el tipo de cadena de pensamiento visto durante la calibracion con `gsm8k`.
- Generacion de descripciones en pipelines de datos: clasificar y etiquetar imagenes con instrucciones en castellano o ingles en un servidor llama.cpp compartido, al poder escalar con las cuantizaciones Q5_K_M o Q4_K_M en GPUs modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun el peso de las cuantizaciones y los 11,96B de parametros: Q8_0 requiere aproximadamente 13-14 GB de memoria de pesos; Q6_K unos 10-11 GB; Q5_K_M unos 9 GB; Q4_K_M unos 7,5-8 GB, mas el proyector `mmproj` y la KV cache para el contexto que se elija.
- GPU recomendadas: A100 40/80 GB o H100 para servidores y contextos muy largos; RTX 4090 (24 GB) ejecuta Q8_0 holgadamente; RTX 4080 y RTX 3090 (16-24 GB) son suficientes para Q8_0 o Q6_K.
- GPU de consumo: Q4_K_M y QQ5_K_M caben en tarjetas de 12 GB (RTX 3060, RTX 4070) y en 16 GB de memoria unificada de equipos Apple Silicon; las variantes IQ4_NL/IQ4_XS del repositorio i1-GGUF reducen aun mas el requisito.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con OpenAI mediante `llama-server --jinja`; tambien es posible usarlo con transformers cargando el checkpoint original en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF (este) | 11,96B | no disponible | GGUF (Q8_0 a Q4_K_M) | gemma | Cuantizacion de terceros, multimodal, abliterated |
| OpenYourMind/gemma-4-12B-it-abliterated-uncensored | 11,96B (derivado) | no disponible | safetensors | gemma | Modelo base de esta cuantizacion |
| google/gemma-4-12B-it | 12B (nominal) | no disponible | safetensors | gemma | Version oficial instructiva sin abliteration |
| ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF | 11,96B | no disponible | GGUF (IQ-cuants) | gemma | Variante con pesos imatrix IQ4_NL/IQ4_XS/IQ3_M |

No se dispone de datos de rendimiento comparados en la informacion disponible.

## Limitaciones y advertencias

- Al ser una variante abliterated y "uncensored", el modelo presenta una tasa reducida de rechazo; puede generar contenido sensible, especulativo o inseguro que el modelo oficial filtraria, lo que exige moderacion en produccion.
- Riesgo de alucinacion no cuantificado: no hay datos de benchmarks ni de evaluaciones independientes en la informacion disponible.
- La cuantizacion introduce perdida de precision respecto al checkpoint en safetensors; las variantes Q4_K_M y Q5_K_M son mas propensas a errores en tareas de razonamiento que Q8_0.
- No hay datos publicados sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto maxima no aparece documentada en la ficha; hay que consultar el modelo base antes de disenar prompts largos.
- La licencia `gemma` impone los Gemma Terms of Use, con obligaciones de uso aceptable y de atribucion; conviene revisarlas antes de uso comercial.
- Es una publicacion de terceros: los ficheros no estan verificados por Google ni por el autor del modelo base.
- La etiqueta `audio` sugiere capacidades de audio no documentadas; no asumir su funcionamiento.
- El repositorio ocupa 33,0 GB, por lo que la descarga completa requiere espacio y ancho de banda considerables; si solo se necesita una cuantizacion, conviene descargar el fichero concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF
- Modelo base: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo oficial de referencia: https://huggingface.co/google/gemma-4-12B-it
- Variante con IQ-cuants: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
