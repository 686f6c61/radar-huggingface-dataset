# FoolDev/Thanatos-27B-HERETIC

## Resumen

Thanatos-27B-HERETIC es un modelo de lenguaje denso de 27.320 millones de parámetros publicado por el usuario FoolDev en Hugging Face. Se trata de un reempaquetado en formato GGUF del modelo `heretic-org/Qwen3.8-27B-heretic-ara`, una versión "abliterada" (es decir, con el comportamiento de rechazo atenuado en la capa base) del Qwen 3.8 27B de Alibaba. El repositorio no entrena ningún modelo: convierte y cuantiza un modelo existente, concretamente la cuantización Q4_K_M de mradermacher, y le estampa la plantilla de chat propia del autor.

El modelo se presenta como una variante "uncensored" orientada a conversación, razonamiento y uso agéntico, con soporte multimodal imagen-texto y una ventana de contexto declarada de 262.144 tokens nativos, extensible hasta 1.010.000 tokens según la model card. Incluye además un bloque de predicción multi-token (MTP) que permite decodificación especulativa en Ollama y llama.cpp, con una mejora declarada de velocidad de generación de entre 1,1 y 1,5 veces en el host de pruebas del autor.

Es relevante por tres motivos: ofrece un modelo de 27B con contexto muy largo en un paquete de aproximadamente 17 GB que cabe en GPUs de consumo, añade capacidades de visión y tool calling, y elimina las restricciones de rechazo típicas de los modelos alineados. La licencia Apache 2.0 facilita su uso comercial, aunque la procedencia de los datos de entrenamiento no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen 3.8 27B), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; 1.010.000 extensibles (segun model card) |
| Tipos de cuantizacion | Q4_K_M incluida en el repo; otras quants via `make build` |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko, de, ar, tr, pl, sv, nl, he, id, uk, fa, pt, ms, fi, el |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 301,3 GB con multiples artefactos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el Qwen 3.8 27B denso de Alibaba, un transformer decoder-only convencional sin mezcla de expertos. Sobre esa base, heretic-org aplicó el método ARA de abliteración, que identifica y atenúa las direcciones de activación asociadas al comportamiento de rechazo, reduciendo la tendencia del modelo a negarse a responder. Thanatos añade a esa base el bloque de predicción multi-token (MTP), que actúa como cabecera de borrador para decodificación especulativa: el modelo propone varios tokens candidatos que luego se verifican, acelerando la generación.

Es fundamental entender que este repositorio no entrena nada. El autor lo declara explícitamente: "no training is performed here". Lo que se distribuye es la cuantización Q4_K_M de mradermacher del modelo heretic-ara, con la plantilla de chat del repositorio estampada y, desde la versión 0.13.0, el bloque MTP conservado. Los tensores son byte a byte idénticos al fichero original de mradermacher. La lista de datasets del frontmatter (Creative_Writing_ShareGPT_Enhanced, rStar-Coder, dataclaw-peteromallet, Opus-4.7-Reasoning, UltraData-Math, Crow-Heretic-TeichAI-Unified) y el campo "Teacher: Claude Fable 5" proceden de revisiones anteriores de la model card y no están reclamados por la base actual; además, el dataset Opus-4.7-Reasoning devuelve 401 en el Hub, por lo que debe tratarse como atribución no verificada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens nativos).
- Razonamiento y modo "thinking" (etiquetas think) heredado de la familia Qwen 3.8.
- Generación de código, con soporte de tool calling y function calling mediante la plantilla de chat incluida.
- Capacidades multimodales imagen-texto: acepta imágenes además de texto, con proyector de visión incluido en el paquete (probado en Ollama 0.32.15, 0.33.3, 0.40.6 y 0.40.17).
- Uso agéntico y razonamiento multi-paso, con plantilla de tool calling lista para usar.
- Multilingüe: 22 idiomas declarados, con especial cobertura de inglés, chino, ruso, español, francés, italiano, japonés, coreano, alemán, árabe y portugués, entre otros.
- Comportamiento "uncensored": rechazo atenuado en la capa base, orientado a contenido creativo y sin filtros por defecto.
- Decodificación especulativa mediante MTP, con aceleración de 1,1 a 1,5 veces en generación de 300 tokens en el host de pruebas del autor.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens nativos, manteniendo el hilo de una sesión extensa sin truncar el historial y con soporte de tool calling para consultar sistemas internos.
- Generación de código en producción: la plantilla de tool calling y el soporte de function calling permiten integrarlo en pipelines de CI/CD para autocompletar, revisar parches o generar tests, con la ventaja de que el GGUF Q4_K_M cabe en una GPU de consumo.
- Asistentes agénticos multi-paso: con razonamiento encadenado y tool calling, puede orquestar tareas que requieran varias llamadas a herramientas (búsqueda, cálculo, acceso a ficheros) dentro de una misma ventana de contexto.
- Análisis de documentos e imágenes: la capacidad imagen-texto permite extraer información de capturas, diagramas o documentos escaneados y razonar sobre ellos en una conversación.
- Escritura creativa sin restricciones: el comportamiento abliterado lo hace adecuado para ficción, guiones o narrativa que los modelos alineados rechazarían, con contexto suficiente para mantener arcos narrativos largos.
- Despliegue local en estación de trabajo: con unos 17 GB en Q4_K_M, se puede ejecutar en una RTX 4090 o en un Mac con memoria unificada mediante Ollama o llama.cpp, sin depender de APIs externas, lo que resulta útil para prototipado y entornos con requisitos de privacidad.
- Investigación sobre alineación y seguridad: sirve como caso de estudio de modelos abliterados para medir cómo cambia la tasa de rechazo y la calidad en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una métrica de velocidad: entre 1,1 y 1,5 veces más rápido en generación de 300 tokens con el bloque MTP activo, medida en el host de pruebas de CPU del autor y con Ollama 0.32.15 o superior. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para la cuantización Q4_K_M incluida; cuantizaciones menores (Q3, Q2) reducirían el requisito, y cuantizaciones mayores (Q5, Q6, Q8) lo elevarían hasta unos 30 GB para Q8.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4_K_M en GPU única; A100 40/80 GB o H100 para contexto completo y cuantizaciones altas; múltiples GPUs para la ventana de 262.144 tokens sin truncar.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo con Q4_K_M y contexto reducido) y en equipos Apple Silicon con memoria unificada de 24 GB o más.
- Opciones de despliegue: Ollama (versión 0.32.15 o superior; 0.30.8 no carga el GGUF con cabeza MTP), llama.cpp, y cualquier runtime compatible con GGUF. El autor no documenta soporte de vLLM ni TGI para este paquete.
- Latencia y throughput: no disponibles de forma absoluta; solo la mejora relativa de 1,1 a 1,5 veces con MTP en el host de pruebas de CPU del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Thanatos-27B-HERETIC | 27,3B denso | 262.144 nativos | Apache 2.0 | GGUF | Abliterado, multimodal, MTP |
| Qwen 3.8 27B (base) | 27B denso | 262.144 nativos | Apache 2.0 | safetensors | Modelo original alineado, sin abliterar |
| heretic-org/Qwen3.8-27B-heretic-ara | 27B denso | 262.144 nativos | no disponible | safetensors | Base abliterada sin cuantizar del paquete |
| FoolDev/Janus-35B-HERETIC | 35B MoE (A3B) | no disponible | Apache 2.0 | GGUF | Modelo hermano del mismo autor, base Qwen 3.6 35B-A3B |

La comparación con modelos de otros fabricantes del mismo tamaño (por ejemplo, Llama 3.1 8B o Mistral Large) no está documentada en la información disponible, y no se han publicado métricas que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- La procedencia de los datos de entrenamiento no está verificada: la lista de datasets y el "teacher" proceden de revisiones antiguas de la model card, la base actual no los reclama y uno de los datasets devuelve 401 en el Hub.
- El modelo está abliterado, lo que reduce el rechazo ante contenido sensible; esto implica mayor riesgo de generar contenido inapropiado, sesgado o dañino sin filtros, y exige moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la ausencia de benchmarks publicados que permitan calibrar su fiabilidad.
- La ventana de 1.010.000 tokens es una extensión declarada, no verificada de forma independiente; el rendimiento en contextos muy largos puede degradarse.
- Compatibilidad de Ollama limitada: versiones anteriores a 0.32.15 no cargan el GGUF con cabeza MTP, y `ollama create` antes de 0.30 rechaza el parámetro `draft_num_predict` del Modelfile.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar el riesgo reputacional y legal derivado del comportamiento sin filtros y de la procedencia incierta de los datos.
- El repositorio ocupa 301,3 GB por acumulación de artefactos; conviene descargar solo el fichero Q4_K_M necesario y no clonar el repo completo.
- No hay soporte documentado para vLLM o TGI, lo que limita el despliegue en infraestructura de servidores de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Modelo base: https://huggingface.co/heretic-org/Qwen3.8-27B-heretic-ara
- Modelo original Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-27B-heretic-ara-GGUF
- Modelo hermano Janus-35B-HERETIC: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
