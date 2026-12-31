# ggufvault/gemma-4-E4B-it-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-GGUF` es una distribucion de pesos cuantizados en formato GGUF del modelo multimodal `google/gemma-4-E4B-it`, preparada por el usuario ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base pertenece a la familia Gemma 4 de Google y esta etiquetado en el Hub como `image-text-to-text` (pipeline multimodal), con arquitectura `Gemma4ForConditionalGeneration` y aproximadamente 8.000 millones de parametros segun la model card (7.518.069.290 parametros en los metadatos del Hub).

Su relevancia practica reside en que ofrece una via sencilla para desplegar un modelo multimodal de ~8B en hardware de consumo: el repositorio incluye cuantizaciones estaticas K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) y un proyector multimodal (`mmproj`), lo que permite procesar imagen y texto en entornos sin GPU de datacenter. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar la licencia del modelo base original.

El repositorio ocupa 27,8 GB en total (suma de todas las variantes publicadas) y registra 3.449 descargas y 2 likes en el momento de la consulta. Se trata de una ficha de cuantizacion, no de un modelo entrenado desde cero: todo el conocimiento y las capacidades provienen de `google/gemma-4-E4B-it`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal, segun model card) |
| Parametros totales | ~8,00B segun model card; 7.518.069.290 en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes IQ4_NL, IQ4_XS, IQ3_M en repo separado `i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para la parte de vision) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | `google/gemma-4-E4B-it` |
| Lineage upstream | `google/gemma-4-E4B` |
| Libreria declarada | transformers |
| Metodo de cuantizacion | GGUF estatico con llama.cpp + mmproj |
| Corpus de calibracion | `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Composicion del dataset de calibracion | `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` |
| Parametros de calibracion | `--chunks 40`, `--chunk 512` (~20.480 tokens) |
| Plantilla de chat | Gemma 4 Turn Format (18.566 caracteres, compatible con `--jinja`) |
| Tokens de parada / EOS | `<turn|>`, `<eos>` |
| Defaults de generacion | temperature=1.0, top_p=0.95, top_k=64 |
| Tamano del repo | 27,8 GB |
| Descargas / likes | 3.449 / 2 |

## Arquitectura y entrenamiento

La model card indica que el modelo base usa la arquitectura `Gemma4ForConditionalGeneration`, lo que corresponde a un transformer multimodal de la familia Gemma 4 con capacidad de procesar entradas de imagen y texto. El repositorio no describe en detalle la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion, tipo de proyector visual), por lo que esos datos deben consultarse en la ficha del modelo base `google/gemma-4-E4B-it`.

No se proporcionan datos sobre el entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o cualquier otra tecnica de alineacion. Lo unico documentado en esta ficha es el proceso de cuantizacion: se generaron cuantizaciones estaticas K-quant con llama.cpp usando un corpus de calibracion hibrido de ~20.480 tokens que mezcla conversacion multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y codigo Python. Este corpus de calibracion busca preservar el comportamiento en dominios diversos tras la cuantizacion.

La plantilla de chat es la "Gemma 4 Turn Format" copiada del modelo base, con soporte para tool calling y para contenido de razonamiento (etiquetas think), segun los comentarios incluidos en la plantilla Jinja2. El repositorio separa la parte de vision en un archivo `mmproj`, que es el componente que permite a llama.cpp procesar imagenes junto con el modelo de lenguaje.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, con plantilla de chat propia (Gemma 4 Turn Format) y tokens de parada `<turn|>` y `<eos>`.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias al proyector multimodal `mmproj` incluido en el repositorio.
- Tool calling / function calling: la plantilla Jinja2 incluye macros para formatear parametros de funciones (descripciones, tipos, enums, arrays, objetos anidados y campos requeridos).
- Razonamiento con cadena de pensamiento: la plantilla menciona ordenacion de contenido de "thinking" y el corpus de calibracion incluye CoT.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python (`python_code_instructions_18k_alpaca`).
- Razonamiento matematico: el corpus de calibracion incluye `openai/gsm8k`.
- Capacidades multilingues: no disponible (el Hub no lista idiomas y la model card no los detalla).
- Cualquier otra capacidad especial (audio, etc.): no disponible.

## Casos de uso

- Asistente conversacional local con vision: desplegar el modelo con Ollama o LM Studio para responder preguntas sobre imagenes (capturas de pantalla, fotos de documentos, diagramas) en un portatil o estacion de trabajo con GPU de consumo, usando las cuantizaciones Q4_K_M o Q5_K_M para reducir el uso de VRAM.
- Automatizacion de atencion al cliente: integrar el modelo en un backend con llama.cpp o vLLM para gestionar conversaciones multi-turno; la plantilla Gemma 4 Turn Format y los tokens de parada bien definidos facilitan el control del bucle de dialogo.
- Agentes con tool calling: usar la plantilla Jinja2 con soporte de function calling para construir agentes que invoquen APIs externas (busqueda, calculo, bases de datos) a partir de descripciones de funciones con tipos y parametros requeridos.
- Asistencia de programacion en local: el modelo ha sido calibrado con codigo Python y puede usarse en editores con extensiones basadas en llama.cpp (por ejemplo, continuacion de codigo o explicacion de fragmentos) sin enviar codigo a servicios en la nube.
- Analisis de documentos con imagen: procesar facturas, tickets o formularios escaneados combinando el `mmproj` para la extraccion visual y el modelo de lenguaje para estructurar la salida en JSON.
- Prototipado de investigacion en multimodalidad: servir el modelo con llama.cpp u Open WebUI para experimentar con prompts de imagen y texto, comparar cuantizaciones (Q8_0 frente a Q4_K_M) y medir el impacto de la cuantizacion en tareas concretas.
- Educacion y tutoria: desplegar un tutor local que explique conceptos con apoyo de imagenes (graficos, pizarras) y razonamiento paso a paso, aprovechando el entrenamiento de calibracion con CoT y GSM8K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero la model card proporcionada no contiene tablas de resultados numericos (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, calculada a partir de ~8B parametros; no confirmada en la model card):
  - Q8_0: en torno a 8-9 GB de VRAM para los pesos, mas overhead de contexto y del proyector multimodal.
  - Q6_K: en torno a 6,5-7,5 GB.
  - Q5_K_M: en torno a 5,5-6,5 GB.
  - Q4_K_M: en torno a 4,5-5,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar que funcione en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080) en cuantizaciones Q4_K_M a Q6_K, y en GPUs de datacenter (A100, H100) sin problema, pero estos datos no estan confirmados en la ficha.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones Q4_K_M y Q5_K_M con 6-8 GB de VRAM, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card). La libreria declarada en el Hub es transformers, pero los archivos GGUF estan pensados para llama.cpp y derivados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia estructural, el propio repositorio menciona dos variantes relacionadas:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-E4B-it-GGUF` (este) | ~8B | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | apache-2.0 | Hugging Face |
| `ggufvault/gemma-4-E4B-it-i1-GGUF` | ~8B (mismo base) | no disponible | IQ4_NL, IQ4_XS, IQ3_M y otras iQuants | apache-2.0 (segun repo base) | Hugging Face |
| `google/gemma-4-E4B-it` (base) | ~8B | no disponible | pesos originales (no GGUF) | apache-2.0 | Hugging Face |

Para comparar con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral de tamano similar) seria necesario consultar sus fichas y benchmarks, que no forman parte de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una cuantizacion del modelo base, hereda los sesgos de `google/gemma-4-E4B-it`, que no se documentan en esta ficha.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como cualquier modelo de lenguaje de ~8B, es esperable que alucine en tareas de conocimiento factual o razonamiento complejo, especialmente en cuantizaciones agresivas (Q4_K_M).
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia declarada es Apache 2.0, permisiva para uso comercial. No obstante, conviene verificar la licencia del modelo base `google/gemma-4-E4B-it` en su ficha original, ya que las condiciones de la cuantizacion deben respetar las del modelo del que deriva.
- La cuantizacion introduce perdida de precision: Q4_K_M y Q5_K_M pueden degradar el rendimiento en tareas sensibles (matematicas, codigo, tool calling) frente a Q8_0 o a los pesos originales. No hay datos de evaluacion en esta ficha que cuantifiquen esa perdida.
- El repositorio ocupa 27,8 GB en total; descargar solo la variante necesaria (y el `mmproj` correspondiente si se usa vision) para no consumir disco innecesariamente.
- La parte multimodal requiere cargar el archivo `mmproj` ademas del GGUF del modelo de lenguaje; no todos los clientes (Ollama, LM Studio, llama.cpp) lo gestionan igual, por lo que conviene verificar la compatibilidad antes de desplegar.
- El modelo esta etiquetado como `any-to-any` y `multimodal`, pero la model card solo detalla imagen y texto; no hay evidencia de soporte de audio u otras modalidades.
- Fecha de creacion del repositorio: 2026-12-14; ultima actualizacion: 2026-12-29. Verificar que los archivos sigan disponibles y que la cuantizacion corresponda a la version actual del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Lineage upstream: https://huggingface.co/google/gemma-4-E4B
- Variante con iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
