# Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT

## Resumen

Qwen4-35B-A3B-W4A16-EfficientQAT es una versión cuantizada del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen (Alibaba). La cuantización la firma el usuario independiente Minachist y aplica una precisión mixta de 4,61 bits por peso en promedio, combinando técnica EfficientQAT (Block-AP seguida de entrenamiento de escalas end-to-end) sobre conversaciones generadas por el propio modelo. El resultado es un checkpoint que cabe en una única GPU de 24 GB y que, con los parches de vLLM incluidos en el repositorio, gestiona peticiones de hasta 1.048.576 tokens de contexto.

El modelo base es un transformer con arquitectura Mixture-of-Experts: 45.806.845.503 parámetros totales en safetensors, con un router que selecciona 8 de 256 expertos por token. Es multimodal (texto e imagen) y está pensado para despliegue en producción con vLLM. La relevancia actual radica en que demuestra que un MoE de ~46B con visión y contexto de un millón de tokens puede servirse en hardware de consumo profesional (RTX 3090/4090) manteniendo una fidelidad numérica razonable frente al BF16 original.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 62,5 GB y la descarga recomendada es de 58 GiB. Se publicó el 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto |
| Parametros totales | 45.806.845.503 (~45,8B) |
| Parametros activos | 8 de 256 expertos por token (no se especifica el total de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens (texto y hasta imágenes 2048x2048); 229.376 tokens con imágenes a resolución completa |
| Tipos de cuantizacion | W4A16 (4,61 bits por peso en promedio), formato compressed-tensors / int4 |
| Idiomas soportados | No disponible en la información proporcionada; la evaluación incluye dominio japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos y enrutamiento top-8. La cuantización se realizó con EfficientQAT en dos fases: primero Block-AP (aproximación por bloques) y después entrenamiento end-to-end de las escalas de cuantización. El calibrado se hizo sobre conversaciones escritas por el propio modelo, con thinking activado, distribuidas en cuatro dominios (japonés, general, matemáticas y código), con 246 o 247 conversaciones por dominio, ninguna usada en entrenamiento.

Una innovación destacable del despliegue es el uso de MTP (multi-token prediction) para decodificación especulativa: la velocidad de decodificación sube de 156 a 223 tokens/s con una tasa de aceptación del token borrador del 70%. El repositorio incluye parches específicos para vLLM (`vllm-patch/`) necesarios para ejecutar el modelo. La mayor parte de la caché KV se almacena en RAM del host (hasta 1.071.975 tokens de caché en GPU + host con la configuración por defecto).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y esfuerzo de razonamiento configurable.
- Comprensión de imágenes (image-text-to-text), con soporte de imágenes hasta 2048x2048 por defecto y resolución completa en modo dedicado.
- Razonamiento matemático y de dominio científico (evaluado en GPQA Diamond).
- Generación de código (dominio incluido en la evaluación de calibración).
- Capacidades multilingües, con evaluación específica en japonés.
- Contexto largo de hasta 1M de tokens con prefix caching para conversaciones multi-turno.
- Decodificación especulativa mediante MTP para acelerar la inferencia.
- No se especifica en la información disponible soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 1M de tokens en una sola petición, lo que permite resumir o extraer información de libros completos, expedientes o bases de código sin fragmentar el contexto.
- Asistencia científica y técnica: con un 94,2% de acierto en física en GPQA Diamond, es adecuado para responder preguntas de nivel experto en dominios STEM dentro de pipelines de investigación.
- Procesamiento de imágenes en producción: al aceptar imágenes hasta 2048x2048, sirve para tareas de descripción, extracción de texto (OCR) o clasificación visual integradas en flujos documentales.
- Despliegue en hardware de consumo: cabe en una RTX 3090 o 4090 de 24 GB, lo que permite montar un servicio de inferencia local sin GPUs de centro de datos.
- Conversaciones multi-turno de larga duración: con prefix caching activado, cada turno solo preprocesa los tokens nuevos, lo que abarata el coste de atención al cliente o asistentes persistentes.
- Generación de código en pipelines: el dominio de código forma parte de la evaluación y el modelo puede integrarse en herramientas de desarrollo con contexto de repositorio amplio.
- Investigación sobre cuantización: sirve como referencia reproducible para estudiar el impacto de EfficientQAT frente a RTN en modelos MoE multimodales.

## Benchmarks y rendimiento

Evaluación de fidelidad frente al BF16 original (divergencia KL en nats, 987 conversaciones de test, thinking activado):

| Modelo | Global | Japonés | General | Código | Matemáticas |
|---|---|---|---|---|---|
| Este modelo | 0,0421 | 0,0960 | 0,0456 | 0,0147 | 0,0120 |
| Solo Block-AP | 0,0456 | 0,1037 | 0,0504 | 0,0159 | 0,0125 |
| RTN mismos bits | 0,0647 | 0,1397 | 0,0699 | 0,0277 | 0,0214 |

EfficientQAT reduce la KL un 35% frente a RTN con el mismo ancho de bits (IC 95%: 34-36%).

GPQA Diamond (198 preguntas, thinking activado, media de 4 ejecuciones con semillas distintas):

| Modelo | Precisión |
|---|---|
| Este modelo (media de 4 ejecuciones) | 87,1 (86,4 / 87,4 / 86,9 / 87,9) |
| Qwen4-35B-A3B BF16 (puntuación de Qwen) | 86,9 |

Por materia: física 94,2; química 84,4; biología 68,4. El error estándar es de ~2,1 puntos, por lo que las diferencias están dentro de la variación aleatoria.

Rendimiento medido en una RTX 3090 con 125 GiB de RAM:

| Métrica | Con MTP | Sin MTP |
|---|---|---|
| Decodificación, 1 petición | 223 tok/s | 156 tok/s |
| Decodificación tras prompt de 32k / 1M | 229 / 165 tok/s | 156 / 129 tok/s |
| Prefill 0-32k | 7.900 tok/s | - |
| Prefill 0-128k | 6.600 tok/s | - |
| Prefill 0-512k | 4.700 tok/s | - |
| Prefill 0-1M | 3.800 tok/s | - |

## Requisitos de hardware

- VRAM para pesos: 18,7 GiB con imágenes hasta 2048x2048; 18,6 GiB en modo solo texto.
- VRAM total con caché KV en GPU: la caché KV se reparte entre GPU y host (1.071.975 tokens de capacidad con configuración por defecto).
- RAM del host: 49 GiB con configuración por defecto (tabla n-gram y caché KV en memoria del sistema); 31 GiB con imágenes a resolución completa; 47 GiB en modo solo texto.
- GPU recomendadas: RTX 3090 (medido), RTX 4090 y cualquier GPU con 24 GB o más. Para mayor throughput, A100/H100.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB.
- Opciones de despliegue: vLLM con los parches incluidos en `vllm-patch/` (obligatorio). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 223 tok/s (MTP) y prefill de 3.800 tok/s a 1M de tokens en RTX 3090.
- Descarga: 58 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Despliegue en 24 GB |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B W4A16) | 45,8B totales (MoE top-8/256) | 1.048.576 | Apache 2.0 | W4A16, 4,61 bits/peso | Sí, vLLM con parches |
| Qwen4-35B-A3B (BF16) | 45,8B totales | 1.048.576 | Apache 2.0 | BF16 | No (requiere ~90 GB) |
| Versiones RTN del mismo modelo | 45,8B totales | 1.048.576 | Apache 2.0 | W4A16 sin entrenamiento | Sí, pero con mayor KL (0,0647) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad del router: el 8.º y 9.º experto empatan en el 32% de los tokens incluso con logits en BF16, y ejecutar el router en BF16 en lugar de FP32 cambia la elección de experto en ~20% de tokens por capa. Cualquier diferencia numérica mínima puede alterar la salida.
- Dos implementaciones BF16 correctas (transformers y el código de entrenamiento) difieren en una KL de 0,020 (0,052 en japonés), por lo que la métrica KL mide principalmente esta sensibilidad y no debe compararse con valores de otros modelos.
- La calidad debe juzgarse con resultados de tareas reales, no solo con KL.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de veracidad.
- En GPQA Diamond, 2 de 792 respuestas agotaron el límite de 262.144 tokens sin responder y se contaron como incorrectas; las respuestas largas (>128.000 tokens) tuvieron solo un 27% de acierto.
- Requiere parches específicos de vLLM; no funciona con el vLLM estándar sin ellos.
- Consumo elevado de RAM del host (hasta 49 GiB) además de la VRAM.
- El rendimiento con MTP depende de la tasa de aceptación del token borrador (70% en las pruebas), que varía con el texto.
- No se dispone de información sobre sesgos específicos ni sobre idiomas soportados más allá del japonés evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Minachist/Qwen4-35B-A3B-W4A16-EfficientQAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Instrucciones de compilación y arranque de vLLM: `vllm-patch/README.md` dentro del repositorio
