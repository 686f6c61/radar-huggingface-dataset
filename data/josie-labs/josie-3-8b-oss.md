# josie-labs/JOSIE-3-8B-OSS

## Resumen

JOSIE-3-8B-OSS es un ajuste fino (fine-tune) de tipo instruct sobre Ministral 3 8B Instruct de Mistral AI, publicado por josie-labs (Gökdeniz Gülmez). El modelo incorpora la persona y la "constitución" JOSIE (Just One Super Intelligent Entity), un conjunto de directrices de estilo y comportamiento que definen una voz directa y franca. Es uno de los dos modelos de la familia JOSIE-3 construidos sobre Ministral 3 en lugar de Qwen3.5, junto con la variante de 3B.

Técnicamente es un checkpoint multimodal completo de 8.918.026.240 parámetros (8,92B) en bf16, con el codificador visual Pixtral y el proyector de Ministral 3 intactos. Se entrenó mediante LoRA y SFT sobre 40.104 conversaciones de la Fase 1 de JOSIE, sin trazas de razonamiento ni datos agénticos, y el entrenamiento se realizó de extremo a extremo en Apple Silicon con MLX. El resultado es un modelo instruct puro, sin modo de pensamiento ni profundidades de razonamiento.

Su relevancia radica en dos factores: por un lado, demuestra un flujo de fine-tuning multimodal completo ejecutado íntegramente en hardware de consumo Apple; por otro, documenta de forma explícita una pérdida de capacidad (el tool calling) tras el ajuste, lo que lo convierte en un caso de estudio útil sobre los efectos secundarios del SFT. La licencia Apache 2.0 y el contexto de 262K tokens lo hacen atractivo para experimentación, aunque su adopción real es aún muy limitada (10 descargas en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral 3 / Ministral 3) con codificador visual Pixtral y proyector; fine-tune LoRA fusionado |
| Parametros totales | 8.918.026.240 (8,92B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (262K, mediante YaRN) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bf16; compatible con cuantizacion estandar de transformers/MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); cargable con transformers y MLX (mlx-vlm / mlx_lm) |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3 8B Instruct (diciembre de 2025), un transformer denso multimodal que combina un decodificador de lenguaje con el codificador visual Pixtral y su proyector. El fine-tune se realizó con LoRA sobre las 40.104 conversaciones de la Fase 1 del dataset JOSIE, tras lo cual los adaptadores se fusionaron de vuelta en el checkpoint completo en bf16. No se aplicó gabliteration sobre el modelo base, por lo que se conserva el comportamiento de rechazo original de Ministral. El entrenamiento se ejecutó de principio a fin en Apple Silicon usando MLX.

La innovación principal no está en la arquitectura, que es la de Ministral 3 sin cambios en el codificador visual ni en el proyector, sino en el proceso: un pipeline completo de SFT multimodal sobre hardware de consumo. La constitución JOSIE condensada se inserta como system prompt por defecto en la plantilla de chat cuando el usuario no proporciona uno propio. El modelo no incluye modo de pensamiento, profundidades de razonamiento ni trazas de razonamiento en los datos de entrenamiento, lo que produce respuestas directas de longitud corta o media.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con una voz directa y franca definida por la persona JOSIE.
- Comprensión de imágenes (image-text-to-text): el codificador visual Pixtral y el proyector funcionan igual que en el modelo base.
- Respuestas instruct directas, sin bloque de pensamiento ni ajuste de profundidad de razonamiento.
- Contexto largo de hasta 262K tokens mediante YaRN, útil para documentos extensos o conversaciones prolongadas.
- Capacidades multilingües limitadas al inglés según la model card.
- Sin soporte de tool calling ni function calling: el fine-tune perdió esta capacidad del base (0 llamadas en 5 de 5 peticiones de prueba).
- Sin capacidades agénticas ni razonamiento multi-paso entrenado.
- No es un modelo "uncensored": mantiene el comportamiento de rechazo de Ministral 3.

## Casos de uso

- Asistente conversacional con personalidad definida: la constitución JOSIE como system prompt por defecto permite desplegar un asistente con tono directo y consistente sin ingeniería de prompts adicional, adecuado para prototipos de chatbots de marca.
- Análisis de documentos largos en inglés: con 262K tokens de contexto puede procesar informes, contratos o transcripciones completas en una sola pasada, resumiendo o extrayendo información sin fragmentación.
- Descripción y pregunta-respuesta sobre imágenes: al conservar el codificador Pixtral, sirve para tareas de captioning, accesibilidad (descripción de imágenes para lectores de pantalla) o extracción de información de capturas y fotografías.
- Evaluación comparativa de fine-tunes: útil en investigación para medir cómo el SFT sobre datos conversacionales afecta a capacidades del base, como la pérdida documentada de tool calling.
- Experimentación en Apple Silicon: al cargarse con mlx-vlm y mlx_lm, es un banco de pruebas práctico para desarrolladores que trabajan en Mac con memoria unificada y quieren validar pipelines multimodales sin GPU dedicada.
- Servidor compatible con OpenAI para desarrollo local: `mlx_vlm.server` expone una API OpenAI-compatible en el puerto 8080, lo que permite integrarlo en aplicaciones existentes durante desarrollo y pruebas.
- Generación de texto corto y directo: para tareas de redacción de respuestas breves, correos o explicaciones técnicas donde no se requiere razonamiento extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB de memoria.
- En cuantización de 8 bits: alrededor de 9 GB; en 4 bits: alrededor de 4,5-5 GB (estimaciones según el tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs con 16 GB para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 justo al límite, y con holgura en cuantizaciones de 8 y 4 bits.
- Apple Silicon: soportado de forma nativa mediante mlx-vlm y mlx_lm; requiere memoria unificada suficiente (aproximadamente 18-20 GB en bf16), por lo que Macs con 32 GB o más son el objetivo razonable.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), mlx-vlm, mlx_lm (solo texto) y servidor OpenAI-compatible de mlx-vlm. No se mencionan vLLM, TGI, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Razonamiento | Licencia | Notas |
|---|---|---|---|---|---|---|
| JOSIE-3-8B-OSS | 8,92B | 262K | No (perdido tras el fine-tune) | No (instruct) | Apache 2.0 | Fine-tune multimodal sobre Ministral 3 8B |
| JOSIE-3-3B-OSS | 3,85B | No disponible | Sí (5 de 5 en las mismas pruebas) | No (instruct) | Apache 2.0 | Misma familia, mismo dataset, conserva tool calling |
| Ministral-3-8B-Instruct-2512 | ~8B | 262K (heredado) | Sí | No (instruct) | No disponible en la información | Modelo base de Mistral AI; comportamiento de rechazo conservado |
| JOSIE-3-9B-OSS | 9,65B | No disponible | No disponible | Sí (5 profundidades) | Apache 2.0 | Basado en Qwen3.5-9B-gabliterated, con modo de razonamiento |

## Limitaciones y advertencias

- Ausencia total de tool calling: el fine-tune eliminó la capacidad de function calling del base; no debe usarse como agente ni en pipelines que dependan de llamadas a herramientas. En una de las pruebas el modelo inventó un dato en lugar de invocar la herramienta.
- Solo inglés: la model card declara únicamente el idioma inglés, lo que limita su uso en castellano u otros idiomas sin degradación esperada.
- Riesgo de alucinación: documentado explícitamente en el contexto de tool calling; como todo modelo generativo, puede producir afirmaciones no verificadas, especialmente en tareas de razonamiento factual.
- No es un modelo sin censura: conserva el comportamiento de rechazo de Ministral 3, por lo que puede negarse a ciertas peticiones.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de Ministral 3 y entrenarse sobre un dataset conversacional propietario, los sesgos del base y del dataset de SFT se heredan sin evaluación pública.
- Adopción muy baja: 10 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; no hay evidencia de rendimiento en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Ministral 3 de Mistral AI, cuyos términos no se detallan en la información proporcionada.
- Entrenado solo con datos de Fase 1 (40.104 conversaciones), sin datos agénticos ni trazas de razonamiento: no esperar capacidades de planificación multi-paso.
- Pesos en bf16 de 17,9 GB: el despliegue en bf16 exige hardware con memoria suficiente; las cuantizaciones no están documentadas oficialmente por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josie-labs/JOSIE-3-8B-OSS
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Variante 3B de la familia: https://huggingface.co/josie-labs/JOSIE-3-3B-OSS
- Web de la familia JOSIE: https://goekdeniz-guelmez.github.io/JOSIE-Model-Family/
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
