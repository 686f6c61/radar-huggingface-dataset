# ducha2/meddroid-v9-hcx-gguf

## Resumen

meddroid-v9-hcx-gguf es un modelo de lenguaje y vision (vision-language model) publicado por el usuario ducha2 en Hugging Face, derivado de Gemma 3 y ajustado (finetune) y convertido a formato GGUF mediante Unsloth. Los ficheros del repositorio conservan el nombre `medgemma-4b-it`, lo que indica que parte de la base MedGemma 4B instruction-tuned, un modelo orientado al ambito medico. Con 3.880.263.168 parametros (~3,88 mil millones) y un tamano de repositorio de 3,3 GB, esta pensado para ejecucion local con llama.cpp y llama-cpp, no para despliegue en servidores de gran escala.

Su relevancia practica es que combina razonamiento multimodal (texto e imagen) con un formato GGUF listo para consumir en hardware de consumo, incluyendo un fichero de proyeccion multimodal separado (`medgemma-4b-it.F16-mmproj.gguf`) que habilita la entrada de imagenes. El autor documenta que el comportamiento del token BOS se ajusto para compatibilidad con GGUF, un detalle relevante al integrarlo en pipelines existentes. La ficha se publica sin licencia declarada, sin idiomas declarados y con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto de东海 experimental sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Gemma 3 / MedGemma 4B instruction-tuned; detalles internos no disponibles |
| Parametros totales | 3.880.263.168 (~3,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y F16 (proyeccion multimodal); otras variantes no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF separado |

## Arquitectura y entrenamiento

La ficha del modelo indica un proceso de finetune y conversion a GGUF realizado con Unsloth, que el autor reporta como 2x mas rapido. Los nombres de los ficheros (`medgemma-4b-it.Q4_K_M.gguf` y `medgemma-4b-it.F16-mmproj.gguf`) apuntan a una base MedGemma 4B instruction-tuned con componente de vision, aunque no se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO.

Como innovacion tecnica documentada, el autor senala que el comportamiento del token BOS se ajusto para compatibilidad con GGUF, lo que afecta al modo en que el modelo se invoca en llama.cpp. El repositorio incluye ademas un `Modelfile` para crear una version unificada en Ollama, dado que Ollama no soporta ficheros mmproj separados para modelos de vision.

## Capacidades

- Generacion de texto conversacional en formato instruction-tuned.
- Procesamiento multimodal de imagen y texto (vision-language), mediante el fichero `F16-mmproj.gguf`.
- Ejecucion local en llama.cpp con soporte de plantilla Jinja (`--jinja`), para texto con `llama-cli` y para multimodal con `llama-mtmd-cli`.
- Compatibilidad con endpoints de la API de Hugging Face (tag `endpoints_compatible`).
- Especializacion potencial en dominio medico derivada de la base MedGemma, aunque no se documentan evaluaciones que lo respalden.
- Soporte de tool calling, agentes, modo thinking, audio y otras capacidades: no disponibles.

## Casos de uso

- Asistencia clinica en local: el modelo puede ejecutarse en un portatil con GPU de consumo para consultas en texto y analisis de imagenes medicas simples, sin enviar datos de pacientes a la nube, gracias a la naturaleza GGUF y al proyector multimodal incluido.
- Prototipado de aplicaciones de vision sanitaria: con `llama-mtmd-cli` y el fichero mmproj se pueden hacer pruebas de descripcion de imagenes (por ejemplo, radiografias o fotografias de lesiones) antes de invertir en infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el fichero Q4_K_M permite medir el equilibrio calidad/velocidad para integrarlo despues en una aplicacion con requisitos de VRAM ajustados.
- Integracion en pipelines llama-cpp: la compatibilidad con la plantilla Jinja permite incrustar el modelo en aplicaciones existentes que ya usan llama.cpp, sin adaptadores adicionales.
- Generacion de informes medicos borrador: en un flujo interno, el modelo puede redactar resumenes de notas e imagenes para revision posterior por profesionales, siempre con supervision humana.
- Despliegue en Ollama para equipos internos: siguiendo las instrucciones del `Modelfile` del autor se puede crear una instancia unificada de bf16 y compartirla en un entorno de desarrollo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye mediciones de MMLU, HumanEval, GSM8K ni evaluaciones especificas del dominio medico, y no hay descargas ni likes que permitan inferir validacion de terceros.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M de un modelo de ~4 B suele ocupar del orden de 2,5-3 GB en memoria, mas la proyeccion multimodal F16 (unos cientos de MB adicionales); no se documentan cifras exactas por parte del autor.
- GPU recomendadas: para inferencia comoda, tarjetas con 8 GB o mas de VRAM; funcionaria tambien en GPUs con 6 GB usando la cuantizacion Q4_K_M.
- Compatibilidad con GPU de consumo: si, en tarjetas tipo RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070 y superiores; en CPU es viable aunque lento.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-mtmd-cli`), Ollama (creando un modelo unificado segun el Modelfile), y la API de Hugging Face por el tag `endpoints_compatible`. vLLM y TGI no estan documentados como soportados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ducha2/meddroid-v9-hcx-gguf | 3,88 B | No disponible | Si (texto + imagen) | No disponible | GGUF en HF; 0 descargas al consultar |
| MedGemma 4B IT (base) | ~4 B | No disponible en esta ficha | Si | No disponible en esta ficha | Modelo original del que deriva |
| Gemma 3 4B IT | ~4 B | No disponible en esta ficha | Si (variante multimodal) | No disponible en esta ficha | Ampliamente distribuido en HF |

La comparativa con alternativas concretas no puede cerrarse con datos de esta ficha; los campos marcados como no disponibles deberian verificarse en las fichas oficiales de Gemma 3 y MedGemma antes de decidir entre este finetune comunitario y el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo entrenado en corpus medicos, caben sesgos en la cobertura de poblaciones y condiciones.
- Riesgo de alucinacion: elevado en un modelo de ~4 B, especialmente en un dominio de alta criticidad como la medicina; cualquier salida debe ser revisada por un profesional.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no aparecen en la ficha; debe comprobarse antes de usarlo en produccion, especialmente si se espera espanol o idiomas distintos del ingles.
- Licencia: no declarada en el repositorio; el uso comercial queda sujeto a la licencia del modelo base, que debe verificarse en la ficha de MedGemma/Gemma 3.
- Caveat de integracion: el ajuste del token BOS para GGUF y la incompatibilidad de Ollama con ficheros mmproj separados pueden cambiar el comportamiento respecto al modelo original; conviene validar la salida frente a la version base.
- Estado del artefacto: creado y actualizado el 24 de diciembre de 2026, sin descargas ni likes; no hay evidencia de validacion por parte de la comunidad ni de terceros.
- Longitud de contexto no disponible: impide planificar despliegues con conversaciones largas o documentos extensos.
- Etiquetas think: la informacion disponible no menciona modo de razonamiento extendido, por lo que no debe asumirse soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ducha2/meddroid-v9-hcx-gguf
- Unsloth (herramienta de finetune y conversion usada por el autor): https://github.com/unslothai/unsloth
