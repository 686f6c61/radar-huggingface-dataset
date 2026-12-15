# mradermacher/OpenPangu-1B-Uncensored-GGUF

## Resumen

OpenPangu-1B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo SakitsunaAI/OpenPangu-1B-Uncensored, una variante "abliterated" o "decensored" del modelo OpenPangu de 1B de parametros. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face. El modelo base procede de la familia Pangu, desarrollada originalmente por Huawei, y ha sido modificado para eliminar los mecanismos de rechazo (refusal) tipicos de los modelos alineados.

Con 1.155.912.192 parametros totales, se trata de un modelo denso de ~1,16B orientado a generacion de texto conversacional en chino e ingles. Su relevancia radica en que ofrece una alternativa ligera y ejecutable en hardware de consumo (incluso en CPU) para casos de uso donde se requiere un modelo sin filtros de contenido, aunque con las advertencias eticas y legales que ello implica. La cuantizacion GGUF permite desplegarlo con llama.cpp, Ollama y otras herramientas compatibles.

No se dispone de informacion detallada sobre la longitud de contexto, la licencia ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "Dense" en el Hub) |
| Parametros totales | 1.155.912.192 (~1,16B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es una variante densa de la familia OpenPangu, con aproximadamente 1,16B de parametros. La model card del repositorio de cuantizacion no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion, etc.), por lo que estos datos no estan disponibles. La etiqueta "Dense" indica que no es un modelo de mezcla de expertos (MoE).

El modelo base SakitsunaAI/OpenPangu-1B-Uncensored ha sido sometido a un proceso de "abliteration" o "decensoring" (etiquetas "heretic", "uncensored", "decensored", "abliterated"), una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el ajuste de alineacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y respuesta a instrucciones generales (modelo de tipo instruct/chat, etiqueta "conversational").
- Capacidad de generar contenido sin los filtros de rechazo habituales (uncensored/abliterated), lo que permite abordar temas que otros modelos rechazarian.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta soporte multimodal (vision, audio) ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos.

## Casos de uso

- Generacion de texto creativo sin restricciones: el modelo puede producir narrativa, dialogos o contenido creativo sobre temas sensibles que modelos alineados rechazarian, gracias a su proceso de abliteration.
- Investigacion sobre seguridad y alineacion: util para estudiar el comportamiento de modelos sin filtros y comparar respuestas frente a versiones alineadas en experimentos controlados.
- Prototipado rapido en local: al ser un modelo de ~1,16B cuantizado a Q4 (menos de 1 GB), cabe en cualquier portatil y permite iterar en el desarrollo de aplicaciones conversacionales sin depender de la nube.
- Educacion e investigacion academica: permite experimentar con tecnicas de cuantizacion (comparar Q2_K frente a Q8_0, por ejemplo) y medir el impacto en la calidad de generacion en un modelo pequeno.
- Generacion de texto en chino e ingles en entornos con recursos limitados: adecuado para aplicaciones embebidas o dispositivos sin GPU donde se necesita un modelo conversacional bilingue.
- Analisis de sesgos y comportamiento de modelos decensored: util para evaluar hasta que punto la abliteration afecta a la coherencia, la factualidad y la seguridad del modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,6 GB (Q2_K) y 1,3 GB (Q8_0); la version f16 ocupa 2,4 GB. Con overhead de contexto, se recomienda al menos 1-2 GB adicionales.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100, etc.). El modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU (inferencia viable con llama.cpp).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base (transformers) puede ejecutarse con la libreria transformers de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de ~1,16B cuantizado a 4 bits, se espera una generacion rapida incluso en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenPangu-1B-Uncensored-GGUF (este) | ~1,16B | no disponible | no disponible | GGUF | Variante uncensored/abliterated, zh/en |
| SakitsunaAI/OpenPangu-1B-Uncensored | ~1,16B | no disponible | no disponible | transformers | Modelo base sin cuantizar |
| Modelos de ~1B alineados (p. ej. Qwen, Llama) | ~1B | variable | variable | variable | No disponibles como datos concretos en esta informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; los modelos comparables de ~1B de la familia Pangu o de otras familias no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration/decensoring elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado sin advertencia.
- Riesgo de alucinacion: al ser un modelo de ~1,16B, la factualidad es limitada y la probabilidad de inventar informacion es alta, especialmente en tareas de conocimiento.
- Limitaciones de idioma: solo chino e ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si se permite el uso comercial. Se recomienda verificar la licencia del modelo base antes de usarlo en produccion.
- La cuantizacion degrada la calidad: las variantes Q2_K y Q3_K pueden producir salidas incoherentes; se recomienda Q4_K_M o superior para uso general.
- No se documenta soporte de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El modelo no ha sido evaluado con benchmarks publicos en la informacion disponible, por lo que su rendimiento real frente a alternativas es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OpenPangu-1B-Uncensored-GGUF
- Modelo base: https://huggingface.co/SakitsunaAI/OpenPangu-1B-Uncensored
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/OpenPangu-1B-Uncensored-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#OpenPangu-1B-Uncensored-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
