# mradermacher/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-GGUF

## Resumen
`Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-GGUF` es la cuantizacion en formato GGUF realizada por mradermacher del modelo original de fengpeisheng1, un merge obtenido con la tecnica SLERP (spherical linear interpolation) de mergekit a partir de modelos de la familia Qwen3.5/Qwen3.8. El resultado es un modelo de aproximadamente 8,95 mil millones de parametros pensado para escritura creativa, novelas, roleplay y conversacion en chino e ingles, sin los filtros de contenido habituales ("uncensored"). Esta pensado para desarrolladores y escritores que necesitan desplegar localmente un modelo de prose generativa de calidad comercial sin restricciones de seguridad.

La relevancia de esta ficha radica en que agrupa todas las cuantizaciones disponibles (de Q2_K a f16) en un unico repositorio, permitiendo elegir el compromiso entre calidad y consumo de memoria segun el hardware. El repositorio ocupa 83,5 GB y ofrece descargas de 4,0 GB a 18,0 GB, lo que facilita ejecutarlo desde un portatil con GPU consumer hasta un servidor con multiples GPUs. La licencia Apache 2.0 permite uso comercial y modificacion sin redistribucion obligatoria de la misma licencia, siempre que se mantenga el aviso de copyright.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5/Qwen3.8, merge por SLERP); no disponible informacion mas detallada del original |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers en el original; libreria listada: transformers, pero los ficheros son GGUF) |

## Arquitectura y entrenamiento
El modelo es el resultado de un merge SLERP (interpolacion lineal esferica) mediante mergekit de varios checkpoints de la familia Qwen3.5/Qwen3.8, con orientacion explicita a escritura creativa y conversacion sin censura. No se especifican en la model card el numero exacto de sub-modelos del merge, la arquitectura interna (numero de capas, hidden size, cabezas, variante de atencion), ni si el original incluyo RLHF, DPO o destilacion especifica. La etiqueta "Distill" en el nombre sugiere una etapa de destilacion, pero no hay detalles publicados en la informacion disponible.

El autor de la cuantizacion, mradermacher, ha generado versiones estaticas (quants sin imatrix, etiquetados como quantize_version 2 y output_tensor_quantised 1) mediante la libreria llama.cpp. La model card advierte que los quants con imatrix/weighted estan en un repositorio separado (`mradermacher/...-i1-GGUF`) y recomienda esa variante frente a los quants estaticos de igual tamano, ya que normalmente conservan mejor la perplejidad. No se documenta el dataset de entrenamiento ni la composicion del corpus.

## Capacidades
- Generacion de texto en ingles y chino con una ventana de contexto no especificada (heredada del modelo Qwen3.5/3.8 de origen; no confirmada).
- Escritura creativa y literaria: novelas, relatos, dialogos y roleplay sin filtros de contenido (etiquetas nsfw y not-for-all-audiences).
- Conversacion multi-turno orientada a personajes y narrativa larga.
- Generacion de prosa fuera de las restricciones de seguridad habituales de modelos instruct estandar.
- Razonamiento y matematicas: no documentado explicitamente en la model card.
- Generacion de codigo: no documentado.
- Tool calling / function calling: no documentado.
- Soporte multimodal: el repo incluye ficheros mmproj (Q8_0 y f16), lo que indica que el modelo base puede procesar imagenes si se usa con llama.cpp; la capacidad concreta no se describe en la model card.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso
- Generacion de novelas y ficcion larga en chino e ingles: el modelo esta afinado para "novel" y "creative-writing"; se usaria en pipelines de escritura asistida donde el autor introduce premisas y el modelo produce capitulos completos, con la ventaja de no rechazar contenido sensible o adulto.
- Roleplay y narrativa interactiva: se puede integrar en motores de chat tipo SillyTavern o KoboldAI usando llama.cpp, manteniendo personajes coherentes entre turnos y sin bloqueos por contenido.
- Traduccion literaria zh<->en: el soporte bilingue permite usarlo como traductor de prosa o dialogos manteniendo el tono del original; util para editoriales o creadores de contenido que trabajan ambos idiomas.
- Generacion de guiones y dialogos para videojuegos: con un Q4_K_M (5,8 GB) se puede ejecutar en una RTX 4060 Ti 8 GB para generar narrativa ramificada en tiempo real durante pruebas de diseno.
- Asistencia a escritores profesionales para superar bloqueos: usando prompts con instrucciones de estilo y personajes, el modelo completa escenas; la naturaleza "uncensored" permite abordar generos como terror extremo o romance explicito sin rechazos.
- Investigacion sobre seguridad y alineamiento: al ser un modelo "uncensored" derivado de Qwen, sirve como caso de estudio de como el merge SLERP puede eliminar comportamientos de rechazo; util para laboratorios que comparan tasas de refusal.
- Generacion de contenido en lote para redes o marketing creativo en chino: el bajo requisito de memoria (4-6 GB en Q3/Q4) permite ejecutar instancias locales en servidores modestos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye MMLU, HumanEval, GSM8K ni ningun otro metrica; solo muestra graficas externas de perplejidad de tipos de cuantizacion (ikawrakow) sin relacion directa con este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia (GGUF, llama.cpp): Q2_K ~4,0 GB; Q3_K_S/M/L ~4,4-5,1 GB; IQ4_XS ~5,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S/M ~6,4-6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. Hay que anadir overhead de contexto y KV cache (dependiente de la longitud de contexto real, no publicada).
- GPUs recomendadas: RTX 4060 Ti 8 GB o RTX 4070 12 GB para Q4_K_M/Q5_K; RTX 4090 24 GB o A6000 48 GB para Q8_0 y f16; A100/H100 solo si se necesita f16 con contexto largo o servido concurrente.
- Cabe en GPU consumer: si. Q2_K cabe en una GTX 1060 6 GB o RTX 3050 8 GB; Q4_K_M en RTX 3060 12 GB, RTX 4060 8 GB y superiores; Q6_K/BF16 requieren 8-20 GB.
- Opciones de despliegue: llama.cpp, Ollama (creando Modelfile a partir del GGUF), LM Studio, KoboldCpp, text-generation-webui, y servidores GGUF compatibles (llama-server). vLLM y TGI no son compatibles nativamente con GGUF sin conversion a safetensors.
- Latencia y throughput: no disponibles en la model card. Como referencia cualitativa, un Q4_K_M en RTX 4090 suele producir decenas de tokens por segundo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ (este) | ~8,95 B | no disponible | Escritura creativa uncensored zh/en | Apache 2.0 | HF GGUF (mradermacher) |
| Mistral Nemo 12B Instruct | 12,2 B | 128 K (segun Mistral) | Instruct generalista | Apache 2.0 | HF safetensors/GGUF |
| Llama 3.1 8B Instruct | 8,0 B | 128 K | Instruct generalista | Llama 3.1 community license | HF safetensors/GGUF |
| Qwen2.5-7B-Instruct | 7,6 B | 32 K (oficial 2.5) | Instruct generalista zh/en | Apache 2.0 | HF safetensors/GGUF |

Nota de comparativa: los datos de contexto de modelos competidores provienen de documentacion publica habitual; esta ficha no verifica los valores de contexto de este merge porque no estan publicados en la model card. El modelo aqui descrito se distingue por su especializacion en escritura creativa y su caracter "uncensored", frente a los instruct generalistas de la tabla.

## Limitaciones y advertencias
- Es un merge experimental realizado con mergekit; no hay evaluacion publicada de calidad, coherencia ni seguridad. Riesgo de alucinaciones y de deriva estilistica no cuantificado.
- "Uncensored" implica que puede generar contenido sexual explicito, violento, autolesivo o ilegal segun la jurisdiccion; responsabilidad del usuario filtrar y cumplir la normativa aplicable.
- Etiquetado como nsfw y not-for-all-audiences; no debe exponerse directamente a usuarios sin moderacion.
- Soporte documentado solo de zh y en; el rendimiento en castellano no esta garantizado y probablemente sea degradado por la deriva del merge.
- Longitud de contexto no publicada: no se debe asumir una ventana concreta; conviene medir empiricalmente.
- Los quants estaticos (este repo) suelen perder mas calidad que los imatrix de `...-i1-GGUF`; para produccion se recomienda valorar esa variante.
- La model card no confirma que el original fuese entrenado con RLHF/DPO; no hay informacion sobre alineamiento.
- Licencia Apache 2.0 permite uso comercial, pero el contenido "uncensored" puede chocar con politicas de proveedores (Azure, AWS Bedrock, etc.).
- La cuantizacion GGUF usa llama.cpp; no todas las funcionalidades del transformer original (tool calling, vision) estan garantizadas en el runtime.
- Fecha de creacion y actualizacion: 2026-12-30; descargas y likes en 0 en el momento de redactar la ficha, lo que indica escaso rodaje comunitario y ausencia de validacion independiente.

## Enlaces
- Hugging Face (quantizacion GGUF): https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-GGUF
- Modelo base original: https://huggingface.co/fengpeisheng1/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ
- Variante imatrix (recomendada por el cuantizador): https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen3.8-9B-Distill-SLERP-F451-Pro-Writer-Uncensored-HighIQ-GGUF
- FAQ y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- README de referencia TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa que apoya al cuantizador: https://www.nethype.de/
