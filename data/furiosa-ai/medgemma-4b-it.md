# furiosa-ai/medgemma-4b-it

## Resumen

`furiosa-ai/medgemma-4b-it` es un paquete de despliegue publicado por FuriosaAI que contiene el modelo médico multimodal `google/medgemma-4b-it` de Google junto con un Furiosa Executable Bundle (FXB) precompilado para ejecutarse en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. No se trata de un modelo nuevo ni de un fine-tuning propio: es una redistribución del modelo base de Google con artefactos de ejecución específicos para el hardware de FuriosaAI.

MedGemma 4B es un modelo denso de visión y lenguaje entrenado para comprensión de texto e imagen de dominio médico. Combina un decodificador de texto Gemma 3 con un codificador visual SigLIP entrenado con imágenes médicas, y esta variante está ajustada por instrucciones (it). El repositorio ocupa 0,5 GB y su uso está sujeto a los términos Health AI Developer Foundations de Google.

Su relevancia es práctica: permite servir un modelo médico multimodal con API compatible con OpenAI sobre una tarjeta RNGD, sin cuantización (pesos y activaciones en BF16) y con paralelismo tensorial de 8 PEs mapeado a una sola tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 densa, `Gemma3ForConditionalGeneration` (decodificador de texto Gemma 3 + codificador visual SigLIP) |
| Parametros totales | 4B (según la denominación del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Sin cuantización: pesos y activaciones en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `other` / Health AI Developer Foundations (Google) |
| Formato de pesos | Artefacto Furiosa Executable Bundle (FXB) para Furiosa-LLM; pesos del modelo base en el repositorio upstream |
| Entrada / salida | Imagen + texto / texto |
| Motor de inferencia soportado | Furiosa-LLM (también ejecutable en vLLM, SGLang y Transformers según el modelo upstream) |
| Hardware soportado | FuriosaAI RNGD (1 tarjeta, 8 PEs) |
| Preprocesado de imagen | Un recorte de 896×896 por imagen; pan-and-scan no soportado (`do_pan_and_scan` debe omitirse o ser `false`) |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Gemma 3 para generación condicional multimodal: un codificador visual SigLIP procesa la imagen y un decodificador de texto Gemma 3 denso genera la respuesta. La variante MedGemma está especializada en dominio médico, con el codificador visual entrenado sobre imágenes médicas y capacidades orientadas a radiología, dermatología, patología, oftalmología y razonamiento clínico, según las etiquetas del repositorio.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste por instrucciones. Tampoco se documentan innovaciones técnicas específicas más allá de la combinación Gemma 3 + SigLIP. El paquete de FuriosaAI añade únicamente la compilación del modelo a FXB y la estrategia de paralelismo tensorial de 8 PEs sobre una tarjeta RNGD.

## Capacidades

- Generación de texto en dominio médico y razonamiento clínico.
- Comprensión de imagen médica: radiografía de tórax, dermatología, patología y oftalmología (según las etiquetas del repositorio).
- Pipeline `image-text-to-text`: acepta imagen y texto como entrada y devuelve texto.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) con partes de contenido `image_url` y `text`.
- Entrada de imágenes por URL remota HTTP/HTTPS, URL `data:` en base64 o ruta local `file://` (esta última requiere `--allowed-local-media-path`).
- Restricción configurable de dominios remotos permitidos (`--allowed-media-domains`) y límite de imágenes por prompt (`--image-limit-per-prompt`).
- Soporte de tool calling en Furiosa-LLM (documentado en la guía de tool calling de Furiosa-LLM; los modelos y parsers concretos no se detallan en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Descripción y análisis de radiografías de tórax: el modelo acepta una imagen y una pregunta en texto, por lo que puede integrarse en un flujo de triaje donde se envíe la placa y se solicite una descripción estructurada; el ejemplo de la model card usa precisamente una radiografía de tórax.
- Asistente de razonamiento clínico en texto: con el endpoint de chat compatible con OpenAI se pueden construir conversaciones multi-turno de apoyo a la decisión, siempre con supervisión profesional.
- Apoyo a documentación clínica: resumir y estructurar hallazgos a partir de texto e imágenes aportadas por el usuario en un sistema interno.
- Investigación en dermatología, patología y oftalmología: el modelo está etiquetado para estas áreas, por lo que sirve como base para experimentos de clasificación y descripción asistida sobre conjuntos de imágenes médicas.
- Despliegue en infraestructura FuriosaAI RNGD: el FXB permite servir el modelo en una sola tarjeta RNGD con `furiosa-llm serve`, útil en entornos que ya operan aceleradores FuriosaAI y necesitan un servicio multimodal con API estándar.
- Integración en pipelines con control de acceso a medios: las opciones `--allowed-local-media-path`, `--allowed-media-domains` y `--image-limit-per-prompt` permiten limitar qué imágenes puede leer el servidor, algo relevante en entornos sanitarios con datos sensibles.
- Evaluación comparativa de motores de inferencia: al poder ejecutarse también en vLLM, SGLang y Transformers, el mismo modelo permite comparar rendimiento entre Furiosa-LLM y esos frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo del paquete: FuriosaAI RNGD, una sola tarjeta, con paralelismo tensorial de 8 PEs (8 PEs por tarjeta).
- Precisión: BF16 sin cuantización, tanto en pesos como en activaciones.
- VRAM estimada para GPU convencional: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; el paquete está orientado a RNGD.
- Opciones de despliegue: `furiosa-llm serve <repo-id>` (API compatible con OpenAI, puerto 8000 por defecto); alternativamente vLLM, SGLang y Transformers usando el modelo upstream `google/medgemma-4b-it`.
- Procesado de imagen: un recorte de 896×896 por imagen; pan-and-scan no soportado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `furiosa-ai/medgemma-4b-it` | 4B | no disponible | Imagen + texto / texto | Health AI Developer Foundations | Paquete FXB para FuriosaAI RNGD |
| `google/medgemma-4b-it` | 4B | no disponible | Imagen + texto / texto | Health AI Developer Foundations | Pesos upstream para vLLM, SGLang, Transformers |
| Otras alternativas médicas multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada con datos es frente al modelo upstream de Google, del que este repositorio es una redistribución con artefactos de ejecución para RNGD; no se aportan datos de rendimiento diferenciales.

## Limitaciones y advertencias

- Licencia `other` (Health AI Developer Foundations): el uso está gobernado por los términos de Google, que deben revisarse antes de cualquier despliegue comercial o clínico.
- Modelo de dominio médico: no debe usarse como sustituto del criterio de un profesional sanitario; la model card upstream remite a sus propias limitaciones e indicaciones de uso previsto.
- Riesgo de alucinación inherente a modelos generativos, especialmente crítico en contexto clínico.
- Idiomas soportados no disponibles en la información proporcionada.
- Longitud de contexto no disponible en la información proporcionada.
- Sin cuantización en este paquete: requiere BF16 y hardware RNGD; no se documentan opciones cuantizadas para este repositorio.
- Pan-and-scan no soportado: solo se procesa un recorte de 896×896 por imagen, lo que puede limitar el detalle en imágenes de alta resolución.
- Las rutas locales de imagen requieren habilitar explícitamente `--allowed-local-media-path`; por defecto no se permite el acceso a ficheros locales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia pública de adopción.
- No se han publicado benchmarks en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/medgemma-4b-it
- Modelo base upstream: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Modelos visión-lenguaje en Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/vision-language.html
- Tool calling en Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Referencia del servidor `furiosa-llm serve`: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
