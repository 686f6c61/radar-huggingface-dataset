# 1c99/medgemma-2-p150

## Resumen

medgemma-2-p150 es un paquete de despliegue para hardware Tenstorrent p150 que sirve los pesos de google/medgemma-2-26B-A4B-it, el modelo médico multimodal de Google derivado de gemma-4-26B-A4B-it mediante post-entrenamiento. El modelo base combina un codificador de visión tipo transformer de 27 capas con un decodificador MoE de 30 capas, con 25,8 mil millones de parámetros totales y aproximadamente 3,8 mil millones activos por token. El paquete no modifica los pesos: se centra en la compilación y el servicio para la arquitectura Tenstorrent p150.

Su relevancia radica en que permite ejecutar un modelo médico multimodal sobre hardware acelerador específico (p150) con perfiles de servicio ajustables entre velocidad y precisión numérica. Acepta una petición con un prompt de texto, un system prompt opcional y como máximo una imagen (por ejemplo, una radiografía de tórax), y devuelve una respuesta de texto greedy mediante `POST /predict` o un subconjunto no streaming de `POST /v1/chat/completions`.

La licencia es la de Health AI Developer Foundations de Google, con acceso sujeto a aceptación de términos, y el proyecto está destinado a investigación, prototipado y evaluación offline frente a una referencia fp32 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: codificador ViT de 27 capas (hidden 1152, posiciones rotatorias 2D) y decodificador MoE de 30 capas (hidden 2816, MLP denso GeGLU + 128 expertos con top-8; 25 capas de ventana deslizante de 1024 tokens y 5 capas globales) |
| Parametros totales | 25,8 mil millones (25.8B) |
| Parametros activos | Aproximadamente 3,8 mil millones (3.8B) por token |
| Longitud de contexto | No disponible (ventana deslizante de 1024 tokens en 25 capas; 5 capas globales) |
| Tipos de cuantizacion | bfloat4_b (expertos, perfil `fast`), bfloat8_b (atención y MLP denso, perfiles `fast` y `accurate`), bf16 (router, LM head, embedding); HiFi4 con acumulación fp32 en el perfil `accurate` |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (license other) |
| Formato de pesos | Pesos gated de google/medgemma-2-26B-A4B-it descargados a caché HF en tiempo de servicio; caché de tensores propia de Tenstorrent en `~/.cache/tt-model/medgemma-2-p150/tensors` (18 GB perfil `fast`, 29 GB perfil `accurate`) |

## Arquitectura y entrenamiento

El modelo base, google/medgemma-2-26B-A4B-it, es un post-entrenamiento médico sobre gemma-4-26B-A4B-it. Cuenta con un codificador de visión de 27 capas tipo transformer con hidden size 1152 y posiciones rotatorias 2D; las características de los parches se agrupan (pool) en un máximo de 1120 tokens suaves por imagen y se proyectan en un decodificador MoE de 30 capas con hidden size 2816. Cada capa del decodificador ejecuta un MLP denso GeGLU y 128 expertos con enrutamiento top-8 en paralelo; 25 capas usan ventana deslizante de 1024 tokens y 5 capas son globales. El vocabulario es de 262k tokens. El informe técnico de Gemma 4 es arXiv:2607.02770.

Este paquete no reentrena ni modifica los pesos; el mismo modelo se puede ejecutar con los pesos públicos de Gemma-4 26B-A4B usando `MEDGEMMA2_SOURCE=gemma4` bajo sus propias condiciones. La cuantización aplicada en el servicio varía según el perfil: el perfil `fast` colocada los 128 expertos de cada capa (22,8B de los 25,8B parámetros) en bfloat4_b y la atención y el MLP denso en bfloat8_b; el perfil `accurate` (por defecto) usa bfloat8_b en todos los pesos de matmul y ejecuta el prefill MoE, la atención densa, los matmuls del MLP compartido, los RMSNorms de un token, el LM head y la atención de decodificación en HiFi4 con acumulación fp32. No se detallan en la información disponible los datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en el dominio médico y respuesta a preguntas visuales (image-text-to-text) con una imagen por petición.
- Procesamiento de preguntas sobre imágenes médicas, como radiografías de tórax, con respuesta en texto codicioso (greedy).
- Prompt de sistema opcional junto con el prompt de usuario.
- Comprensión de hasta 1120 tokens suaves por imagen tras el agrupamiento de parches del codificador de visión.
- Modo de respuesta estricta: por ejemplo, respuestas de una sola palabra o frase corta cuando se indica en el prompt.
- Protocolo HTTP propio del modelo en el puerto 20000: `POST /predict`, `GET /health`, `GET /info`, `GET /v1/models`.
- Subconjunto no streaming de la API de chat de OpenAI en `POST /v1/chat/completions`.
- No se indica soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en la información disponible.
- No se indica soporte multilingüe específico en la información disponible.

## Casos de uso

- Evaluación offline de modelos médicos multimodales: servir MedGemma 2 en p150 y comparar sus salidas con una referencia fp32 en CPU de los mismos pesos, útil para validar la fidelidad numérica del port.
- Prototipado de asistentes de radiología: enviar una radiografía de tórax y una pregunta clínica concreta (por ejemplo, "¿hay evidencia de aneurisma aórtico?") a `/predict` y recibir una respuesta corta y determinista.
- Investigación en VQA médica: usar el repositorio con la muestra VQA-RAD incluida para reproducir análisis de preguntas y respuestas sobre imágenes médicas en un entorno controlado.
- Ingeniería de portabilidad a aceleradores: trabajar sobre la compilación de kernels y el ajuste de perfiles `fast` y `accurate` en Tenstorrent p150, comparando latencia y precisión entre ambos.
- Integración en pipelines de servidor propio: consumir el endpoint `/v1/chat/completions` (subconjunto no streaming) desde clientes que ya hablan la API de OpenAI, aunque sin streaming.
- Desarrollo sin acceso a los pesos gated de MedGemma 2: usar los pesos públicos de Gemma-4 26B-A4B con `MEDGEMMA2_SOURCE=gemma4` para desarrollar el mismo flujo de inferencia con la misma arquitectura bajo sus propias condiciones.
- Validación de hardware y capacidad de disco: dimensionar despliegues comprobando los requisitos de ~52 GB de pesos y de 18 GB (perfil `fast`) o 29 GB (perfil `accurate`) de caché de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150 (malla P150). No es un despliegue orientado a GPU NVIDIA/AMD.
- Almacenamiento: aproximadamente 52 GB libres para los pesos, descargados en tiempo de servicio desde Hugging Face; además espacio en el host para la caché de pesos de Tenstorrent.
- Caché de tensores: aproximadamente 18 GB para el perfil `fast` y 29 GB para el perfil `accurate`, escritos en `~/.cache/tt-model/medgemma-2-p150/tensors` en el primer arranque de cada perfil.
- Compilación inicial de kernels en el primer arranque, que tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Software: Docker, Tenstorrent CLI (`tt`, instalable con `uv tool install tenstorrent`) o `tt-model serve`, y una sesión de Hugging Face (`hf auth login`) con los términos de google/medgemma-2-26B-A4B-it aceptados. La variable `HF_TOKEN` debe exportarse en la shell que inicia el servidor.
- Puertos: el servidor escucha en el puerto 20000 o en el siguiente libre.
- Opciones de despliegue: `tt serve 1c99/medgemma-2-p150` o `tt-model serve 1c99/medgemma-2-p150`; perfiles seleccionables con `--profile` (`fast` o `accurate`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-p150 (este paquete) | 25,8B totales / ~3,8B activos | No disponible | Sin benchmarks publicados | Health AI Developer Foundations | Paquete de servicio para Tenstorrent p150 |
| google/medgemma-2-26B-A4B-it | 25,8B totales / ~3,8B activos | No disponible | Sin benchmarks en la información disponible | Health AI Developer Foundations | Gated en Hugging Face |
| google/gemma-4-26B-A4B-it | Misma arquitectura Gemma-4 26B-A4B | No disponible | Sin benchmarks en la información disponible | Condiciones propias de Gemma 4 | Pesos públicos según la información disponible |

## Limitaciones y advertencias

- Los pesos de MedGemma 2 son gated: el servidor requiere un inicio de sesión de Hugging Face que haya aceptado los términos de google/medgemma-2-26B-A4B-it.
- Licencia Health AI Developer Foundations: consultar el enlace de términos antes de cualquier uso comercial o productivo.
- El paquete expone el servidor HTTP propio del modelo, no una API de chat compatible con OpenAI completa: no hay streaming en `/v1/chat/completions`, y las formas de petición y respuesta son las del modelo.
- Solo admite una imagen por petición, con un máximo de 1120 tokens suaves tras el agrupamiento de parches.
- La decodificación es greedy en `/predict`, lo que reduce la diversidad de respuestas.
- Es un modelo de dominio médico y de investigación: no se ha documentado uso clínico; las salidas pueden contener errores y requieren validación humana.
- No hay información sobre sesgos, idiomas soportados, rendimiento en benchmarks ni riesgos de alucinación documentados en esta información.
- El primer arranque compila kernels y tarda varios minutos; además, se necesitan ~52 GB de pesos y hasta 29 GB de caché de tensores según el perfil.
- El perfil `fast` cuantización los expertos a bfloat4_b, con la consiguiente pérdida de precisión respecto al perfil `accurate`.
- Uso del modelo como sustituto con pesos públicos de Gemma-4 26B-A4B: está sujeto a las condiciones propias de Gemma 4 y no es el modelo médico post-entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/medgemma-2-p150
- Modelo base gated: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Modelo Gemma-4 26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestra VQA-RAD incluida: https://huggingface.co/1c99/medgemma-2-p150/resolve/main/code/tt_medgemma2/samples/vqa_rad_test_0000.png
