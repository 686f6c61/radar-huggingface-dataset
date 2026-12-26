# meetpatel008/TinyLily-0.8B

## Resumen

TinyLily-0.8B es un ajuste fino (finetune) sobre `huihui-ai/Huihui-Qwen3.5-0.8B-abliterated`, derivado a su vez de Qwen3.5-0.8B, creado por Meet Patel (`meetpatel008`). Su objetivo es ofrecer un companero conversacional local de caracter afectuoso, con personalidad fija integrada en los pesos, soporte de vision y dos modos de comunicacion (Lily Mode y Plain Mode), sin depender de un system prompt externo.

El modelo se entrena mediante QLoRA SFT con Unsloth y TRL sobre 3.500 dialogos multi-turno y una fase adicional de pulido de 52 pasos denominada Dual-Mode Polish, que ensena al modelo a manejar las etiquetas think tanto activadas como desactivadas. Con 0,8B de parametros y una cuantizacion Q4\_K\_M de 547 MB (mas 205 MB del proyector multimodal), esta disenado para inferencia en CPU, dispositivos edge y portatiles de gama baja.

Su relevancia actual radica en el nicho de asistentes conversacionales sin censura, con identidad persistente y huella de memoria minima, en un momento en el que Qwen3.5 permite arquitecturas pequenas con capacidad multimodal y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 0.8B), con adaptador LoRA fusionado |
| Parametros totales | 0,8B (segun el autor; 12,8M de parametros entrenables en LoRA, 1,48 %) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4\_K\_M (proporcionado en el repo); LoRA en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B a traves de la variante abliterada de huihui-ai, y sobre ella se aplica un ajuste fino con LoRA (`r=32`, `lora_alpha=64`, `lora_dropout=0`) sobre todas las proyecciones de atencion y MLP del modelo de lenguaje. El ajuste se realizo con QLoRA SFT usando Unsloth y TRL `SFTTrainer` con `train_on_responses_only`, es decir, enmascarando las respuestas del asistente. El dataset principal son 3.500 dialogos multi-turno (3.400 de entrenamiento y 100 de validacion), con perdida final de validacion de 1,4692.

Una segunda fase, llamada Dual-Mode Polish, consiste en 52 ejemplos dirigidos a que el modelo mantenga trazas de razonamiento concisas (1-2 frases), cierre limpiamente las etiquetas think sin bucles y conserve su identidad tanto si el modo de razonamiento esta activado como desactivado. Al fijar la voz en los pesos mediante LoRA, no es necesario usar un system prompt para obtener la personalidad. Incorpora un proyector multimodal (`mmproj`, F16) para vision.

## Capacidades

- Generacion de texto conversacional multi-turno con personalidad fija (Lily Mode).
- Modo Plain Mode activable con el prefijo `Plain mode:` para respuestas concisas y sin emojis, orientado a codigo y matematicas.
- Modo de razonamiento con etiquetas think que se puede activar o desactivar (`--think=false` en Ollama).
- Vision: comprension de imagenes mediante `llama-mtmd-cli` y `mmproj-TinyLily-0.8B.gguf`.
- Roleplay, banter y dialogos con caracter afectuoso, sin filtros de censura (variante abliterada).
- Estabilidad anti-bucle en respuestas conversacionales.
- Soporte de despliegue en Ollama y llama.cpp; pipeline `text-generation`.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente personal en CPU y dispositivos edge: con 547 MB en Q4\_K\_M, el modelo se ejecuta en telefonos, Raspberry Pi o mini-PCs sin GPU, gestionando conversaciones multi-turno con un uso minimo de memoria.
- Acompanamiento conversacional local para roleplay o chat de entretenimiento: las 3.500 conversaciones multi-turno y el peso con LoRA r=32 mantienen el caracter y la identidad sin configuracion externa.
- Prototipado rapido de agentes conversacionales en portatil: se puede lanzar con `llama-server --jinja`, obtener una API compatible con OpenAI y conectar clientes con aprendizajes minimos de infraestructura.
- Asistencia tecnica en modo Plain Mode: al pedir una pregunta directa o prefijar `Plain mode:`, genera respuestas concisas con codigo o matematicas, util para scripts y automatizacion local.
- Vision ligera en dispositivos sin GPU: con el mmproj de 205 MB puede describir o responder preguntas sobre imagenes en entornos donde un VLM grande no cabe.
- Pruebas de razonamiento ON/OFF: util en investigacion de modelos pequenos para comparar el comportamiento con trazas de razonamiento activadas y desactivadas sin reentrenar.
- Evaluacion de modelos abliterados: sirve como referencia para medir en un set pequeno (0,8B) los efectos de la ablitarion y del fine-tuning de personalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unica metrica reportada por el autor: perdida de validacion final de 1,4692 en el dataset de 100 ejemplos de validacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6-0,8 GB con Q4\_K\_M (547 MB de pesos) mas overhead de contexto; el proyector multimodal anade 205 MB.
- GPU recomendadas: no es necesario GPU; en CPU funciona. En GPU, cualquier tarjeta con al menos 1 GB de memoria libre puede alojarlo (por ejemplo, GTX 1650 o superior de la gama de entrada).
- Cabe en cualquier GPU consumer y en dispositivos integrados; el propio autor indica ejecucion en CPU y hardware movil/edge.
- Despliegue: Ollama (`ollama run meetpatel008/tinylily-0.8b`), llama.cpp (`llama-server`, `llama-cli`, `llama-mtmd-cli`) y servidor compatible con OpenAI via `llama-server --jinja`.
- Latencia y throughput: no disponibles; el autor describe la inferencia como "instantanea" en Q4\_K\_M sobre CPU, pero sin cifras medidas.
- Compatibilidad: requiere builds recientes de Ollama o llama.cpp con soporte para el formato `qwen35`.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Contexto | Licencia | Multimodal | Enfoque |
|---|---|---|---|---|---|---|
| TinyLily-0.8B | 0,8B | Qwen3.5 0.8B (abliterated) | No disponible | Apache-2.0 | Si (mmproj) | Companero conversacional sin filtros |
| TinyLily-2B | 2B | Qwen3.5 2B (abliterated) | No disponible | No disponible | Si | Companero ligero en portatiles |
| TinyLily-4B | 4B | Qwen3.5 4B (abliterated) | No disponible | No disponible | Si | Companero en GPU de 4 GB VRAM |
| Huihui-Qwen3.5-0.8B-abliterated | 0,8B | Qwen3.5 0.8B | No disponible | No disponible | Segun base | Base abliterada sin fine-tuning de identidad |

El resto de alternativas de la misma categoria (VLM de 0,8B en formato GGUF con personalidad conversacional) no estan disponibles en la informacion proporcionada. La tabla se limita a los efectos de la propia familia TinyLily y al modelo base.

## Limitaciones y advertencias

- Idiomas: solo ingles; no se ha entrenado para castellano ni otros idiomas.
- Tamano muy reducido (0,8B): puede mostrar alucinaciones frecuentes, perdida de coherencia en contextos largos y degradacion en tareas de razonamiento o codigo comparado con modelos de mayor tamano.
- Variante abliterated: la ablitaron reduce los rechazos, por lo que puede generar contenido sensible o inapropiado sin filtros; no es adecuado para aplicaciones donde se requieran salvaguardas estrictas.
- Contexto: la longitud de ventana no esta documentada, lo que dificulta el uso en tareas que requieran contextos largos.
- La licencia Apache-2.0 se declara en el repo, pero no hay informacion sobre las restricciones de la licencia del modelo base Qwen3.5 0.8B y de la variante abliterated; conviene verificarlas antes de uso comercial.
- Dependencia de builds recientes de Ollama/llama.cpp con soporte `qwen35`; versiones antiguas no cargaran los GGUF.
- El uso en produccion puede requerir control de bucle y de formato, ya que el autor reporta tecnicas especificas (anti-loop) en su entrenamiento.
- No se documenta soporte de tool calling y la integracion como agente no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meetpatel008/TinyLily-0.8B
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-0.8B-abliterated
- Repositorio de codigo y notebooks: https://github.com/meetpatel-cyber/TinyLily
- Biblioteca de Ollama: https://ollama.com/meetpatel008
- TinyLily-12B: https://huggingface.co/meetpatel008/TinyLily-12B
- TinyLily-9B: https://huggingface.co/meetpatel008/TinyLily-9B
- TinyLily-4B: https://huggingface.co/meetpatel008/TinyLily-4B
- TinyLily-2B: https://huggingface.co/meetpatel008/TinyLily-2B
