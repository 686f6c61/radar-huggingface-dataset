# aaljase/Qwen4-35B-A3B-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Q4_K_M-GGUF es una reconstruccion en un unico archivo GGUF del modelo Qwen4-35B-A3B, publicada por el usuario aaljase. El modelo base es desarrollado por el equipo Qwen y emplea una arquitectura hibrida denominada `qwen4exp`, que combina Gated DeltaNet con atencion dispersa Qwen y un bloque MoE de 35.000 millones de parametros totales, de los que 3.000 millones se activan por token. El peso adicional de 20.000 millones de parametros de embeddings n-gram y una ventana de contexto nativa de 1.048.576 tokens lo convierten en una opcion orientada a tareas de contexto muy largo y entrada multimodal.

La relevancia de esta publicacion concreta es practica: los archivos GGUF originales de `unsloth/Qwen4-35B-A3B-GGUF` estan divididos en shards, lo que provoca problemas de carga en `llama-server`. El autor fusiono los shards con `llama-gguf-split` en un unico `.gguf` cuantizado en Q4_K_M (Unsloth Dynamic v3.5), de modo que pueda servirse directamente en llama.cpp u Ollama.

El archivo contiene unicamente los pesos del modelo de lenguaje. Para habilitar entrada de imagen o video hay que aportar el proyector de vision (`--mmproj`) disponible en el repositorio cuantizado de Unsloth. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (hibrida: Gated DeltaNet + Qwen Sparse Attention, con MoE) |
| Parametros totales | 35B (mas 20B de embeddings n-gram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | UD-Q4_K_M (Unsloth Dynamic v3.5) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen4exp`, una combinacion hibrida de Gated DeltaNet —un mecanismo de atencion lineal del tipo estado-espacio con compuertas— y Qwen Sparse Attention, sobre un bloque de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token. El modelo suma ademas 20.000 millones de parametros correspondientes a embeddings n-gram, lo que explica la brecha entre los parametros activados por token y el coste de almacenamiento del checkpoint.

La model card del repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni el proceso de destilado. Tampoco se documenta el procedimiento de cuantizacion mas alla de indicar que procede de los shards de Unsloth y se ha reempaquetado con `llama-gguf-split`. El archivo resultante es solo de pesos de lenguaje; la componente de vision reside en el proyector multimodal externo.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo de razonamiento (`xhigh`, `high` por defecto, `low`, `off`), mediante etiquetas think y el parametro `reasoning_effort`.
- Procesamiento de texto e imagen/video en su configuracion multimodal completa, siempre que se cargue el proyector `--mmproj` en llama-server. El GGUF individual no incluye la torre de vision.
- Contexto de hasta 1.048.576 tokens, util para documentos y conversaciones extensas.
- Soporte de agentes y razonamiento multi-paso mediante modos de razonamiento configurables.
- Dos perfiles de muestreo documentados: thinking (temperatura 1.0, top_p 0.95, top_k 20) y non-thinking (temperatura 0.7, top_p 0.80, top_k 20, presence_penalty 1.5).
- Compatibilidad directa con llama.cpp (`llama-server`) y con Ollama mediante `ollama run hf.co/...`.

## Casos de uso

- Despliegue en local con llama.cpp o Ollama: el motivo principal de esta publicacion es ofrecer un unico archivo GGUF Q4_K_M que carga sin problemas en `llama-server` y que evita la gestion manual de shards en equipos con memoria limitada.
- Analisis de documentos muy extensos: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes legales o bases de codigo sin troceado adicional, aunque en la practica el coste de KV cache sera elevado.
- Atencion al cliente con memoria prolongada: conversaciones multi-turno que requieren recordar miles de mensajes previos y que pueden combinarse con el modo de razonamiento bajo para reducir latencia.
- Procesamiento multimodal de imagenes y capturas: al cargar el `--mmproj` de Unsloth, el modelo puede resolver preguntas sobre capturas, diagramas o fotogramas de video, util para extraccion de datos de formularios y revision de interfaces.
- Asistentes de codigo y agentes locales: el modo de razonamiento configurable y el bajo numero de parametros activos (3B) permiten ejecutar agentes de varios pasos en una sola GPU consumer con cuantizacion Q4_K_M.
- Clasificacion y resumen de corpus grandes: con 1M de contexto se pueden resumir o etiquetar lotes documentales sin dividirlos, reduciendo la logica de orquestacion en pipelines de ingesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 20-22 GB solo de pesos; el KV cache de 1M de contexto exige decenas de GB adicionales, por lo que se recomienda reducir la ventana o usar cache cuantizada.
- La suma de 35B totales y 20B de embeddings n-gram condiciona el espacio en disco (decenas de GB) y la memoria de carga, aunque solo 3B parametros se activen por token, lo que reduce el coste de computo.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para contexto largo completo; RTX 4090 con 24 GB puede ejecutar el modelo con ventanas cortas y cuantizacion adicional.
- Cabe en GPU consumer solo si se limita la ventana de contexto; con 1M de tokens no es viable en 24 GB.
- Opciones de despliegue documentadas: llama.cpp (`llama-server`) y Ollama. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4_K_M-GGUF (este repo) | 35B / 3B (+20B n-gram) | 1.048.576 | Apache 2.0 | GGUF unico | no disponible |
| Qwen4-35B-A3B (base oficial) | 35B / 3B | 1.048.576 | Apache 2.0 | safetensors nativo | no disponible |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | 1.048.576 | Apache 2.0 | GGUF shardeado + mmproj | no disponible |

No se han identificado modelos comparables de terceros con especificaciones detalladas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card, pero el modelo hereda los sesgos del base Qwen4-35B-A3B, no recogidos en esta ficha.
- Riesgo de alucinacion: no se ha publicado evaluacion; en modo thinking se recomienda `temperature=1.0` con `top_p=0.95` y validar salidas factuales.
- Limitaciones de contexto: aunque la ventana es de 1M tokens, el coste de memoria y computo crece de forma significativa; conviene limitar el uso real a unas decenas de miles de tokens salvo hardware especializado.
- Idiomas: la lista de idiomas soportados no esta disponible en la model card del repositorio.
- Multimodalidad: el archivo GGUF solo contiene pesos de lenguaje; sin `--mmproj` no hay capacidad de vision, y el enlace al proyector en el README apunta a la pagina raiz de Hugging Face en lugar a la ruta exacta.
- Repositorio no oficial: la publicacion es de un usuario individual (aaljase) y el comando de arranque del README usa el identificador `alj6316/...`, distinto del ID del repositorio; conviene verificar antes de integrar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad de cumplir con las condiciones de Qwen recae en quien despliega el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/aaljase/Qwen4-35B-A3B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Blog del modelo base: https://qwen.ai/blog?id=qwen4-35b-a3b
