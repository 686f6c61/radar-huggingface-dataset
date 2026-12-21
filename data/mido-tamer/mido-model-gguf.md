# mido-tamer/mido-model-gguf

## Resumen

MIDO es un asistente conversacional en arabe egipcio especializado en ciberseguridad educativa, publicado por el usuario mido-tamer en Hugging Face como un fichero GGUF cuantizado en Q4_K_M. El modelo parte de Qwen2.5-3B-Instruct, al que se aplico un ajuste fino con LoRA, posterior fusion de pesos y cuantizacion final. Su proposito declarado es explicar conceptos de seguridad, defensa, codigo seguro y pensamiento de CTF, sin generar codigo de explotacion.

El repositorio contiene unicamente el fichero cuantizado `mido-Q4_K_M.gguf` (1.929.911.008 bytes), con la plantilla de chat ChatML embebida en `tokenizer.chat_template`, de modo que llama.cpp y llama-cpp-python la detectan automaticamente. El modelo puede ejecutarse en CPU con llama.cpp o en navegador mediante wllama. Con 3.085.938.688 parametros en los metadatos del Hub y un tamano de repo de 3,9 GB, la ficha se publica sin pesos originales, sin adaptadores LoRA y sin datos de entrenamiento.

La relevancia es limitada pero concreta: se trata de un ejemplo de ajuste fino de bajo coste sobre un modelo de 3B para un dominio estrecho y un idioma poco cubierto (arabe egipcio), distribuido en formato listo para inferencia local. No obstante, la ausencia de licencia explicita, de benchmarks y de documentacion sobre el dataset limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (3,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de la base Qwen2.5-3B-Instruct; no se documenta en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Arabe egipcio (dialecto principal); arabe estandar moderno (MSA) comprendido |
| Licencia | no disponible |
| Formato de pesos | GGUF (`mido-Q4_K_M.gguf`, 1.929.911.008 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decoder-only de aproximadamente 3.086 millones de parametros. Segun la model card, el proceso de adaptacion consistio en un ajuste fino con LoRA sobre ese modelo base, seguido de la fusion de los adaptadores en los pesos y de una cuantizacion posterior al formato GGUF Q4_K_M. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales.

La unica innovacion tecnica destacable es de empaquetado: la plantilla de chat ChatML (`<|im_start|>role ... <|im_end|>`) se incluye como `tokenizer.chat_template` dentro del propio GGUF, lo que permite que llama.cpp y llama-cpp-python la carguen sin configuracion manual. La model card advierte explicitamente de que, sin plantilla ChatML, el modelo produce repeticiones de `[/INST]`, por lo que no debe alimentarse con prompts al estilo Mistral. No se publican pesos originales, adaptadores LoRA ni claves.

## Capacidades

- Generacion de texto conversacional en arabe egipcio, con comprension de arabe estandar moderno.
- Explicacion de conceptos de ciberseguridad: fundamentos, defensa, codigo seguro y razonamiento de tipo CTF.
- Redireccion de consultas fuera de dominio con la respuesta fija «أنا متخصص في الأمن السيبراني بس».
- Mejora del rendimiento cuando se incluye un pasaje de referencia breve en el prompt (segun la model card).
- Ejecucion en CPU mediante llama.cpp y en navegador mediante wllama.
- Soporte de plantilla ChatML embebida en el GGUF.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de vision o audio.
- No se documenta soporte multilingue fuera del arabe.

## Casos de uso

- Formacion en ciberseguridad en arabe egipcio: el modelo responde preguntas conceptuales sobre cifrado, hashing, defensa en red y codigo seguro, con respuestas en dialecto local, lo que lo hace adecuado para materiales de concienciacion dirigidos a hablantes de arabe egipcio.
- Apoyo a retos CTF educativos: ayuda a razonar sobre el enfoque de un reto (identificar la categoria, plantear hipotesis) sin generar codigo de explotacion, segun la restriccion declarada del modelo.
- Asistente de documentacion de seguridad: con un pasaje de referencia breve en el prompt, puede resumir o reformular politicas y guias internas de seguridad en arabe egipcio.
- Despliegue local en entornos sin GPU: al ejecutarse con llama.cpp en CPU y ocupar 1,93 GB el fichero Q4_K_M, es viable en portatiles y equipos de gama baja para demos o uso personal.
- Demo web sin backend: la integracion con wllama permite ejecutar el modelo en el navegador, util para talleres y formacion sin infraestructura.
- Prototipo de chatbot de nicho: sirve como base para experimentar con ajuste fino de bajo coste sobre un modelo de 3B y evaluar la calidad de un asistente especializado antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 1,93 GB; con overhead de contexto y runtime, el consumo de memoria se situa aproximadamente entre 2,5 y 3,5 GB, dependiendo de la longitud de contexto configurada (estimacion, no publicada por el autor).
- GPU recomendadas: no disponible; el autor no publica requisitos de GPU.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (CLI y servidor), llama-cpp-python, wllama (navegador). No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIDO (Q4_K_M GGUF) | 3,09 mil millones | no disponible | sin benchmarks publicados | no disponible | Hugging Face (GGUF) |
| Qwen2.5-3B-Instruct | 3,09 mil millones | 32.768 tokens (segun documentacion de Qwen) | benchmarks publicados por Qwen | Apache 2.0 (segun Qwen) | Hugging Face, GGUF, vLLM, etc. |
| Llama 3.2 3B Instruct | 3,21 mil millones | 128.000 tokens (segun Meta) | benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face, GGUF, vLLM, etc. |

La comparativa se limita a los modelos base de la misma categoria de tamano, ya que no se dispone de datos de rendimiento de MIDO. Frente a ellos, MIDO aporta especializacion en arabe egipcio y ciberseguridad educativa, pero carece de licencia declarada, de contexto documentado y de evaluaciones publicas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no se ha evaluado; al ser un ajuste fino sobre un modelo de 3B, el riesgo de afirmaciones incorrectas en conceptos tecnicos es relevante y debe verificarse.
- Limitaciones de contexto e idioma: el contexto maximo no se documenta; el modelo esta orientado a arabe egipcio y no se garantiza un buen rendimiento en otros idiomas.
- Restricciones de licencia: la licencia no esta declarada en la model card ni en los metadatos del Hub, por lo que no se puede asumir uso comercial sin consultar al autor y a la licencia de Qwen2.5-3B-Instruct.
- Dependencia de la plantilla ChatML: sin la plantilla embebida o con prompts al estilo Mistral, el modelo genera repeticiones de `[/INST]`; hay que usar builds recientes de llama.cpp o pasar `--chat-template chatml`.
- Alcance restringido: las consultas fuera de dominio se redirigen con una respuesta fija, lo que limita su uso como asistente general.
- Reproducibilidad: no se publican datos de entrenamiento ni adaptadores LoRA, por lo que el ajuste fino no es reproducible ni auditable.
- Adopcion muy baja: 331 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mido-tamer/mido-model-gguf
- Demo Space (wllama): https://huggingface.co/spaces/mido-tamer/mido-chat
- Los resultados de busqueda web sobre "MIDO" corresponden a la marca de relojes suizos MIDO y a la feria MIDO Eyewear Show, sin relacion con este modelo.
