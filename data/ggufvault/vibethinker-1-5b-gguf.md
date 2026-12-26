# ggufvault/VibeThinker-1.5B-GGUF

## Resumen

VibeThinker-1.5B-GGUF es la distribucion cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-1.5B, generada por ggufvault mediante llama.cpp. El modelo base es un transformer Qwen2ForCausalLM de 1,78 mil millones de parametros, orientado a razonamiento matematico, generacion de codigo y conversacion, con una ventana de contexto de 131.072 tokens y licencia MIT. Su ascendencia declarada es Qwen/Qwen2.5-Math-1.5B.

Esta distribucion ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite ejecutar el modelo en local con Ollama, llama.cpp, LM Studio, Jan u Open WebUI sin necesidad de GPU de centro de datos. La relevancia practica esta en que permite desplegar un modelo de razonamiento pequeno en hardware de consumo, con plantilla de chat ChatML compatible con function calling y sin dependencias de servicios en la nube.

Los cuantizados se han calibrado con un corpus hibrido de ggufvault (bartowski_v6) que mezcla conversacion multiturno, tool calling, razonamiento matematico de cadena de pensamiento y fragmentos de codigo, buscando preservar capacidades en los cuatro dominios para los que el modelo esta disenado. El repositorio ocupa 6,2 GB y acumula 1.581 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas, K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repositorio i1-GGUF separado |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

Datos adicionales: plantilla de chat ChatML heredada de WeiboAI/VibeThinker-1.5B (2.441 caracteres, compatible con `--jinja`), tokens de parada `[|im_end|]` y `[|im_start|]`, libreria declarada transformers, tamano del repositorio 6,2 GB, pipeline text-generation. Cuantizado por ggufvault; modelo base WeiboAI/VibeThinker-1.5B; linaje upstream Qwen/Qwen2.5-Math-1.5B.

## Arquitectura y entrenamiento

La arquitectura es Qwen2ForCausalLM, un transformer decoder-only denso de 1.777.088.000 parametros, sin mezcla de expertos. El modelo base VibeThinker-1.5B se presenta en la model card como derivado de Qwen/Qwen2.5-Math-1.5B, por lo que hereda la familia Qwen2 de 1.5B con Qwen2-...地盯着 ("Qwen2" token / embedding), incluyendo la ventana de contexto de 131.072 tokens y la plantilla ChatML. La model card no detalla el numero de capas, dimensiones de atencion ni tokens de preentrenamiento, por lo que esos datos queden como no disponibles.

El trabajo especifico de esta publicacion es la cuantizacion, no el entrenamiento. La conversion se realiza con llama.cpp en modo K-Quant estatico (Q8_0, Q6_K, Q5_K_M, Q4_K_M). La calibracion emplea el corpus `bartowski_v6` de ggufvault, una mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La model card no documenta si el modelo base fue entrenado con RLHF, DPO u otras tecnicas de alineacion, ni cifras de volumen de datos de entrenamiento.

La plantilla Jinja embebida en `tokenizer.chat_template` implementa ChatML con soporte de herramienta: cuando se pasa una lista de herramientas, el sistema inyecta un bloque `[tools]` con las firmas JSON y las llamadas se serializan como objetos dentro de etiquetas `[tool_call]`; en ausencia de herramientas, el system prompt por defecto pide razonamiento paso a paso y respuesta final en `\boxed{}`.

## Capacidades

- Generacion de texto conversational en ingles con plantilla ChatML lista para llama.cpp con `--jinja`.
- Razonamiento matematico: el modelo base proviene de Qwen2.5-Math-1.5B y la calibracion incluye gsm8k; el prompt por defecto solicita justificacion paso a paso y respuesta en `\boxed{}`.
- Generacion de codigo: la calibracion incluye instrucciones de codigo Python (python_code_instructions_18k_alpaca) y el autor etiqueta el modelo con `code`.
- Tool calling y function calling: plantilla ChatML con bloques `[tools]` y `[tool_call]` con nombre y argumentos JSON.
- Razonamiento de cadena de pensamiento (CoT), reforzado por el prompt por defecto y por la mezcla de calibracion.
- Capacidad multilingue reducida: el unico idioma declarado es ingles.
- Ventana de 131.072 tokens para contexto largo.
- Capacidades de razonamiento tecnico/cientifico evidencial (tag `gpqa` en el modelo base), aunque no se aportan cifras concretas en esta ficha.

No se documentan capacidades de vision, audio ni modo thinking explicito con etiquetas think.

## Casos de uso

- Tutor de matematicas en local: el modelo aplica razonamiento paso a paso y presenta la respuesta en `\boxed{}`, lo que permite integrarlo en un script de correccion automatica o en una interfaz de estudio sin enviar consultas a la nube. Adecuado por la ascendencia Qwen2.5-Math y por la mezcla de calibracion con gsm8k.
- Generacion de codigo en entornos aislados: al ser GGUF con licencia MIT, puede desplegarse en un portatil o en un contenedor sin GPU de centro de datos, para autocompletar o explicar fragmentos de Python en herramientas internas.
- Agente conversacional con llamada a funciones: la plantilla ChatML embebida serializa herramientas y llamadas en JSON, por lo que el modelo puede conectarse a APIs internas (consulta de bases de datos, busqueda documental) en flujos de un solo salto.
- Asistente de soporte tecnico sobre documentacion larga: con 131.072 tokens de contexto, el modelo puede recibir manuales o logs extensos en un unico prompt y responder preguntas acotadas sobre ellos, siempre que la documentacion este en ingles.
- Evaluacion rapida de modelos en pipelines de experimentacion: al estar disponible en Q4_K_M (menor huella) y Q8_0 (mayor fidelidad), permite comparar el comportamiento del mismo modelo en distintos niveles de cuantizacion y medir el impacto en tareas de math y code.
- Prototipos de razonamiento estructurado on-device: en aplicaciones de escritorio con LM Studio u Open WebUI se puede usar como motor de respuestas explicadas paso a paso, sin coste de inferencia externo ni dependencia de red.
- Generacion de scripts y transformacion de datos reproducibles: el modelo puede integrarse en un flujo local que tome un esquema JSON y genere o corrija codigo Python, apropiado porque el formato GGUF es compatible con llama.cpp y con bindings programaticos.

## Benchmarks y rendimiento

La model card referencia dos imagenes con cifras de benchmarks del modelo base (pre-cuantizacion), pero no extrae los numeros en texto, por lo que no se dispone de cifras verificables en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible en forma de tabla o datos numericos.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos y margen de contexto KV): Q4_K_M aproximadamente 1,1-1,4 GB para contexto moderado; Q5_K_M aproximadamente 1,3-1,6 GB; Q6_K aproximadamente 1,5-1,9 GB; Q8_0 aproximadamente 2,0-2,5 GB. Para contextos cercanos a 128K el KV cache anade varios GB adicionales a estos valores.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo es ejecutable en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de centro de datos (A100, H100) si se necesita concurrencia o contextos muy largos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en Q4_K_M para contextos moderados; en CPU con al menos 4-8 GB de RAM usando llama.cpp.
- Opciones de despliegue declaradas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones.
- Aviso: el repositorio completo pesa 6,2 GB al contener todos los niveles de cuantizacion; conviene descargar unicamente el archivo del nivel deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| VibeThinker-1.5B-GGUF (este) | 1,78B | 131.072 | Qwen2ForCausalLM | MIT | Sin cifras en texto en la informacion disponible |
| WeiboAI/VibeThinker-1.5B | 1,78B | No disponible en esta ficha (heredado de Qwen2) | Qwen2ForCausalLM | MIT | Imagenes de benchmark en la model card, no extraidas |
| Qwen/Qwen2.5-Math-1.5B | 1,5B | No disponible | Transformer Qwen2 | No disponible en esta ficha | No disponible en esta ficha |
| ggufvault/VibeThinker-1.5B-i1-GGUF | 1,78B | 131.072 | Qwen2ForCausalLM | MIT | Variante iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

Nota: los datos de los modelos de comparacion no proceden de la informacion suministrada salvo lo indicado; cualquier cifra no listada queda como no disponible.

## Limitaciones y advertencias

- Idioma: el unico idioma declarado es el ingles; no hay soporte documentado de castellano ni de otros idiomas, con el riesgo asociado de respuestas degradadas fuera de ese idioma.
- Tamano reducido: con 1,78B parametros, la tasa de alucinacion en conocimiento factual y razonamientos largos es mayor que en modelos de decenas de miles de millones; conviene validar respuestas en produccion.
- La model card no documenta sesgos, evaluaciones de seguridad ni mitigaciones de alineacion del modelo base; deben asumirse los sesgos propios de los datos de entrenamiento no publicados.
- Cuantizacion: los niveles Q4_K_M y menores introducen perdida cuantificable de calidad en tareas de matematicas y codigo frente al modelo base en BF16/FP16; no se publica una comparativa numerica del impacto.
- Calibracion: el corpus de calibracion es una mezcla generica de chat, herramientas, codigo y CoT, no especifica del dominio del modelo base; el impacto en tareas de GPQA no esta medido.
- Ventana de 131.072 tokens: el uso de contextos muy largos incrementa fuertemente el consumo de KV cache y puede degradar la precision en el extremo final de la ventana.
- Licencia MIT: permisiva para uso comercial, pero el autor de este repositorio es un cuantizador tercero (ggufvault); conviene verificar la licencia y las condiciones del modelo base WeiboAI/VibeThinker-1.5B antes de despliegues comerciales.
- Tool calling: la plantilla ChatML con `[tool_call]` no garantiza el cumplimiento del esquema JSON en todos los casos; en produccion es necesario validar y reintentar la salida.
- El repositorio no incluye datos de throughput, latencia ni soporte de atencion especulativa; cualquier planificacion de capacidad debe medirse en el entorno objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Variante iMatrix/iQuants: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
