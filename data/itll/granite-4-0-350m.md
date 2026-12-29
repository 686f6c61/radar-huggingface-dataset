# ITLL/granite-4.0-350m

## Resumen

Granite-4.0-350M es un modelo de lenguaje de tipo instruct de 352 millones de parámetros desarrollado por el Granite Team de IBM, publicado el 28 de octubre de 2025. Se trata de un ajuste fino del modelo base `ibm-granite/granite-4.0-350m-base` mediante una combinación de supervisión de instrucciones (SFT), aprendizaje por refuerzo y fusión de modelos, orientado a despliegues en dispositivo y a casos de investigación con recursos limitados.

La ficha que se documenta aquí corresponde al repositorio `ITLL/granite-4.0-350m`, que es una réplica o redistribución en Hugging Face del modelo original de IBM, no un modelo distinto: comparte arquitectura, pesos (352.379.904 parámetros según los metadatos del Hub) y licencia Apache 2.0. El interés de este modelo radica en que ofrece capacidades de instrucción, tool calling y generación de código en un tamaño inferior a 0,4 millardos de parámetros, lo que permite ejecutarlo en GPU de consumo, CPU y entornos de borde.

La arquitectura declarada en los metadatos es `granitemoehybrid`, una arquitectura híbrida de la familia Granite 4.0; no obstante, la información disponible no detalla cuántos parámetros resultan activos por token ni la longitud de contexto soportada, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `granitemoehybrid` (arquitectura híbrida de la familia Granite 4.0; no se detalla la composición interna) |
| Parametros totales | 352.379.904 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino (según la model card del modelo original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Granite 4.0 Nano de IBM y se etiqueta en el Hub con la arquitectura `granitemoehybrid`. La model card no desglosa la proporción de capas densas, capas de atención ni componentes de estado recurrente, ni indica el número de parámetros activos por token; por tanto, la descripción arquitectónica disponible se limita a esa etiqueta y al recuento total de 352.379.904 parámetros.

En cuanto al entrenamiento, la model card indica que el modelo instruct se obtiene a partir de `ibm-granite/granite-4.0-350m-base` combinando conjuntos de datos de instrucciones de código abierto con licencias permisivas y datasets sintéticos de elaboración interna, y que se emplean técnicas de ajuste supervisado (SFT), aprendizaje por refuerzo y fusión de modelos. No se publican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni los hiperparámetros del proceso de RL.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia basada en etiquetas de rol (`start_of_role` / `end_of_role` / `end_of_text`).
- Resumen de documentos (summarization) y clasificación de texto.
- Extracción de información y respuesta a preguntas (question answering).
- Generación aumentada por recuperación (RAG) dentro de pipelines de búsqueda documental.
- Tareas de código, incluida la finalización de código en modo Fill-In-the-Middle (FIM).
- Tool calling / function calling con esquema compatible con la definición de funciones de OpenAI.
- Diálogo multilingüe en los 12 idiomas listados (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Ajuste fino adicional en dominios especializados, dado su tamaño reducido.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Clasificación y enrutado de tickets de soporte: el modelo puede etiquetar y categorizar mensajes entrantes de forma local, con latencia baja y sin salida de datos a la nube, gracias a su tamaño inferior a 400 millones de parámetros.
- Extracción de campos estructurados de documentos: para facturas, formularios o correos, se usaría con pocas instrucciones por documento, aprovechando sus capacidades de text extraction y su soporte multilingüe (incluido español).
- Asistentes en dispositivo para aplicaciones móviles o de escritorio: al caber en memoria de una GPU de consumo o en CPU, permite generar respuestas conversacionales offline en los 12 idiomas soportados.
- RAG sobre bases documentales pequeñas: integrado detrás de un recuperador, el modelo responde preguntas sobre manuales internos o documentación técnica, con la ventaja de que puede desplegarse en un único servidor sin aceleradores de gama alta.
- Autocompletado de código en IDE (FIM): su soporte explícito de Fill-In-the-Middle permite ofrecer sugerencias de código en tiempo real con un modelo local.
- Agentes sencillos con llamadas a herramientas: mediante el esquema de function calling compatible con OpenAI, puede orquestar consultas a APIs (por ejemplo, clima, consulta de estado de pedidos) en flujos de uno o varios pasos.
- Ajuste fino experimental y académico: como base instruct de 350 millones de parámetros, es adecuado para investigar SFT, DPO o RL con presupuesto de cómputo bajo, o para adaptarlo a lenguas y dominios adicionales.
- Generación de resúmenes en pipelines de monitorización: por ejemplo, condensar alertas o registros antes de enviarlos a un modelo mayor, reduciendo el coste de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, y los metadatos del repositorio no aportan métricas de rendimiento.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB solo para pesos, más las cachés de clave y valor (el orden de magnitud global es inferior a 2 GB para contextos moderados).
- Cuantización a 8 bits: del orden de 0,35 GB de pesos; a 4 bits: del orden de 0,18 GB de pesos (estimaciones derivadas del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A10, A100 o H100; es un modelo claramente orientado a consumer GPU, e incluso viable en CPU.
- Cabe en GPU de consumo: sí, de forma holgada, en cualquier GPU de gama media o superior con 2 GB o más de VRAM.
- Opciones de despliegue: la librería declarada es `transformers` (con `accelerate` y `device_map`); el Hub marca `endpoints_compatible`. No se detallan en la información disponible soportes específicos de vLLM, llama.cpp, Ollama o TGI, y principalmente depende de que existan conversiones a GGUF o de la compatibilidad de la arquitectura `granitemoehybrid` en esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.0-350M (repositorio ITLL) | 352,4 M | no disponible | Apache 2.0 | no disponible | Hugging Face (`ITLL/granite-4.0-350m`) |
| Granite-4.0-350M (original IBM) | 352,4 M | no disponible | Apache 2.0 | no disponible | Hugging Face (`ibm-granite/granite-4.0-350M`) |
| Alternativas de tamaño similar (por ejemplo, family de 0,3–0,5 B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa que puede establecerse con la información proporcionada es frente al modelo original de IBM: el repositorio `ITLL/granite-4.0-350m` declara el mismo modelo base, el mismo número de parámetros (352.379.904) y la misma licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta, frente al repositorio oficial de IBM. No hay datos de benchmarks que permitan compararlo con otras alternativas de su categoría.

## Limitaciones y advertencias

- Alucinación: es un modelo de 350 millones de parámetros; la generación de contenido factual tiene un riesgo alto incluso en búsquedas simples, como se deduce de sus capacidades de memorización limitadas, aunque no hay métricas publicadas que cuantifiquen la tasa de alucinación.
- Sesgos: la model card no documenta evaluaciones de sesgo ni de seguridad; los riesgos derivados de los conjuntos de instrucciones de origen y de los datasets sintéticos internos no están cuantificados.
- Contexto e idiomas: no se publica longitud máxima de contexto, lo que dificulta planificar cargas de RAG o diálogos largos sin medir experimentalmente; aunque se declaran 12 idiomas, no se ofrecen resultados por idioma, y la calidad en idiomas distintos del inglés puede ser sensiblemente inferior.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución sin restricciones adicionales, con las obligaciones habituales de atribución y de incluido del aviso de licencia.
- Este repositorio (`ITLL/granite-4.0-350m`) no es el oficial de IBM: no registra descargas ni likes y su model card contiene fragmentos incompletos (por ejemplo, comentarios de trabajo pendiente y una lista de herramientas truncada); para producción se recomienda verificar los pesos frente al repositorio oficial `ibm-granite/granite-4.0-350M`.
- Tool calling y RAG: la propia model card marca los ejemplos de tool calling y RAG con una nota de trabajo pendiente de verificación, por lo que conviene validar estos flujos antes de llevarlos a producción.
- Fecha y trazabilidad: el campo `arxiv:0000.00000` presente en las etiquetas apunta a un identificador de preprint no válido, lo que impide consultar el informe técnico de la familia Granite 4.0 desde los metadatos.

## Enlaces

- Repositorio en Hugging Face (la ficha analizada): https://huggingface.co/ITLL/granite-4.0-350m
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-350m-base
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.0-350M
- Colección Granite 4.0 Nano Language Models: https://huggingface.co/collections/ibm-granite/granite-40-nano-language-models-68e5775c80b60e43b72cfa16
- Repositorio de GitHub: https://github.com/ibm-granite/granite-4.0-nano-language-models
- Documentación de IBM Granite: https://www.ibm.com/granite/docs/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Esquema de definición de funciones de OpenAI: https://platform.openai.com/docs/guides/function-calling?api-mode=responses#defining-functions
