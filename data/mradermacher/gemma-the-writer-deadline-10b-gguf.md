# mradermacher/Gemma-The-Writer-DEADLINE-10B-GGUF

## Resumen

Gemma-The-Writer-DEADLINE-10B-GGUF es la distribucion en formato GGUF del modelo DavidAU/Gemma-The-Writer-DEADLINE-10B, un merge de 10.034.486.784 parametros construido con mergekit sobre la arquitectura Gemma 2. El trabajo de cuantizacion lo realiza mradermacher, un autor habitual en el ecosistema de cuantizaciones GGUF para llama.cpp. El modelo esta orientado a generacion de texto creativo y conversacional en ingles, segun la etiqueta `conversational` y el identificador "The Writer".

Su relevancia practica esta en que permite ejecutar un modelo de 10B de la familia Gemma 2 en hardware de consumo gracias a las cuantizaciones desde Q2_K (4,2 GB) hasta f16 (20,2 GB). Al tratarse de un merge de modelos y no de un entrenamiento desde cero, hereda la arquitectura y el tokenizador de Gemma 2, lo que garantiza compatibilidad con el amplio soporte de herramientas existente para esa familia.

El repositorio tiene 90,5 GB por la acumulacion de variantes de cuantizacion, registra 126 descargas y 0 "likes", y su licencia no esta declarada de forma explicita en los metadatos del Hub. La fecha de creacion es el 27 de octubre de 2024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 2 (merge con mergekit sobre checkpoint Gemma 2) |
| Parametros totales | 10.034.486.784 (aproximadamente 10,03B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bits) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | no disponible (no declarada en los metadatos del Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se publica en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit sobre la arquitectura Gemma 2, tal como indica la etiqueta `gemma2` y la etiqueta `mergekit`. El workflow de produccion es de tipo "model arithmetic": se combinan las ponderaciones de dos o mas checkpoints de la familia Gemma 2 para fusionar capacidades, sin reentrenamiento adicional ni datos nuevos. El resultado se exporta a formato transformers primero y se cuantiza posteriormente a GGUF.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisionado. Tampoco se documentan innovaciones tecnicas especificas en la model card: los atributos tecnicos que hereda son los propios de Gemma 2 de Google, como atencion con desplazamiento de QK normalizado (QK-norm) y alternancia entre atencion global y deslizante, aunque la model card no los detalla explicitamente y no se incluyen datos confirmados al respecto en la fuente.

## Capacidades

- Generacion de texto en ingles con enfoque creativo y editorial (el nombre "The Writer" y la tarea `conversational` lo orientan a redaccion y dialogo).
- Conversacion de uno y varios turnos en idioma ingles.
- Generacion de texto prolongado: encaja en tareas de redaccion de articulos, relatos y borradores.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de codigo, matematicas o vision en la informacion disponible.
- No se documenta un modo de razonamiento explicito (etiquetas think) ni modos de audio.
- Soporte multilingue limitado al ingles segun la etiqueta `en` del Hub.

## Casos de uso

- Redaccion de borradores editoriales en ingles: el modelo, al ser un merge orientado a escritura creativa, se puede usar con plantillas de prompt de estilo y voz para generar articulos, entradas de blog o correos formales. Es adecuado por su tamano de 10B y su disponibilidad en GGUF para entornos de produccion modestos.
- Generacion de regeneraciones y reformulaciones en un editor: integrado como endpoint HTTP sobre llama.cpp, permite ofrecer "reescribir parrafo" o "alternativa" en un editor, con latencia y coste controlados gracias a cuantizaciones Q4_K_M (6,3 GB).
- Chat con personajes o asistentes de escritura: su naturaleza conversacional y su origen "The Writer" permiten usarlo como asistente de storytelling, con prompts de sistema que definan tono y personaje, desplegado en Ollama o llama.cpp.
- Generacion de catalogos de producto y descripciones: tareas de copywriting repetitivas en ingles, ejecutadas en batch mediante scripts que llaman a la API local del servidor GGUF.
- Resumenes y reescritura de correos o documentos: el modelo puede condensar texto en ingles cuando se le indica longitud y tono; util en pipelines de automatizacion documental.
- Prototipado de aplicaciones de chat offline: al caber en GPU de consumo con Q4_K_M o Q5_K_M, es adecuado para demos o MVPs en portatiles con RTX 3060/4060 o superiores sin depender de la nube.
- Traduccion asistida ingles-espanol de manera puntual: aunque no es su objetivo, puede servir para borradores, pero no hay garantia de calidad porque solo declara ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con las cuantizaciones del repo: Q2_K 4,2 GB, Q3_K_S 4,8 GB, Q3_K_M 5,2 GB, Q3_K_L 5,6 GB, IQ4_XS 5,7 GB, Q4_K_S 6,0 GB, Q4_K_M 6,3 GB, Q5_K_S 7,1 GB, Q5_K_M 7,3 GB, Q6_K 8,3 GB, Q8_0 10,8 GB y f16 20,2 GB. A esos valores hay que sumar el overhead de contexto KV cache.
- Cabe en GPU de consumo con cuantizaciones Q4_K_M y Q5_K_M (6-7 GB): RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en RTX 3060 8 GB conviene IQ4_XS o Q4_K_S.
- Recomendables GPUs de gama alta para f16 (20,2 GB): A100 40 GB, H100, RTX 4090 (24 GB) y profesionales como A6000 o L40S.
- En CPU es viable con llama.cpp con RAM suficiente (8-16 GB para Q4/Q5, 24 GB para f16); el throughput sera de unos pocos tokens por segundo en CPUs modernas, sin datos oficiales en la model card.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), servers basados en llama.cpp como llama-cpp-python y, de forma compatible con el modelo base, vLLM y TGI si se usa la version transformers/safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-The-Writer-DEADLINE-10B-GGUF | 10,03B | no disponible | Si (Q2_K a f16) | no disponible | Merge orientado a escritura, solo ingles |
| DavidAU/Gemma-The-Writer-DEADLINE-10B | 10,03B | no disponible | no (transformers) | no disponible | Modelo base del que derivan estas cuantizaciones |
| Gemma 2 oficial de Google (9B) | 9,24B | 8K en informacion publica de Google | Si, ampliamente cuantizado | Gemma Terms of Use | Modelo original con soporte de contexto mas amplio |
| Mistral 7B Instruct (cuantizado) | 7,24B | 32K en la version v0.2 | Si | Apache 2.0 | Alternativa con licencia permisiva y mejor documentacion |

## Limitaciones y advertencias

- Licencia no declarada en el Hub: antes de usar en produccion o de forma comercial hay que revisar la licencia del modelo base DavidAU/Gemma-The-Writer-DEADLINE-10B y la de Gemma 2 de Google, cuyas condiciones podrian aplicar al ser un derivado.
- Solo se declara ingles; puede degradar su calidad fuera de ese idioma y no se recomienda para castellano en produccion.
- Al ser un merge de modelos no se publican medidas de calidad ni datos de evaluacion: el riesgo de degradacion frente al modelo original de Gemma 2 no esta caracterizado.
- Riesgo de alucinacion estandar en modelos de 10B sin capas de alineamiento documentadas; no hay datos de fases de RLHF.
- No se documentan capacidades de tool calling ni de agentes, por lo que no conviene usarlo en pipelines de herramientas sin evaluar.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; la propia model card recomienda Q4_K_S o Q4_K_M como compromiso rapido.
- El repo ocupa 90,5 GB, por lo que conviene descargar solo el archivo GGUF necesario y no el repositorio completo.
- Advertencia de procedencia: la model card resume los archivos GGUF y recomienda referirse a los README de TheBloke para el manejo de archivos multiparte; no incluye informacion sobre contexto ni datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-The-Writer-DEADLINE-10B-GGUF
- Modelo base (transformers): https://huggingface.co/DavidAU/Gemma-The-Writer-DEADLINE-10B
- Variante de cuantizaciones con imatrix: https://huggingface.co/mradermacher/Gemma-The-Writer-DEADLINE-10B-i1-GGUF
- Pagina de resumen y descarga de cuantizaciones: https://hf.tst.eu/model#Gemma-The-Writer-DEADLINE-10B-GGUF
- Solicitudes de cuantizacion / FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de manejo de archivos GGUF multiparte: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Proveedor de infraestructura: https://www.nethype.de
