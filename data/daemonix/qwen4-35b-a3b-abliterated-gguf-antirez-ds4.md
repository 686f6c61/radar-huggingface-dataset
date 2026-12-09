# daemonix/Qwen4-35B-A3B-abliterated-GGUF-antirez-DS4

## Resumen

Qwen4-35B-A3B-abliterated-GGUF-antirez-DS4 es una conversión a formato GGUF del checkpoint abliterado `mrfakename/Qwen4-35B-A3B-abliterated`, empaquetada específicamente para el runtime DS4 (DwarfStar) de antirez, con backend Metal para Apple Silicon. El modelo base procede de la familia Qwen4 de Alibaba Qwen, en su variante 35B-A3B: una arquitectura Mixture-of-Experts con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token. La abliteración —eliminación de la dirección de rechazo en el espacio de activaciones— corre a cargo de mrfakename, y esta conversión la publica el usuario daemonix.

El paquete incluye en un único archivo autocontenido el modelo de lenguaje, la capa MTP (multi-token prediction) embebida, una tabla n-gram en BF16 de 38,15 GiB y el codificador visual en BF16, lo que habilita la modalidad image-text-to-text. Se ofrecen dos cuantizaciones: BF16 completa (113,72 GB) y Q4_K selectiva (66,25 GB), donde solo las proyecciones de los expertos enrutados se cuantizan y el resto de tensores se copia byte a byte desde el BF16.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal MoE de gran tamaño optimizado para inferencia local en Macs Apple Silicon; por otro, ilustra el ecosistema de variantes abliteradas orientadas a reducir rechazos, con las ventajas y riesgos que ello conlleva en producción. El repo tiene 180 GB y, en el momento de la consulta, cero descargas y cero likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida (linear attention + full attention), capa MTP y codificador visual |
| Parametros totales | 56.376.690.560 (dato de safetensors); nominal 35B-A3B |
| Parametros activos | ~3B por token (variante A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y Q4_K (solo expertos enrutados en Q4_K; resto en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo autocontenido con LM, MTP, tabla n-gram y vision encoder) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 en configuración 35B-A3B, con mezcla de capas de atención linear y atención completa. La conversión confirma la presencia de 30 proyecciones de salida de atención linear y 10 de atención completa, 24 proyecciones down de expertos enrutados (capas 10–33) y 14 proyecciones down de expertos compartidos (capas 23–36). Incorpora una capa MTP (multi-token prediction) embebida en el mismo archivo, lo que permite decodificación especulativa nativa dentro del runtime DS4. El codificador visual va en BF16 y habilita la entrada de imágenes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de esta conversión no los detalla. La abliteración de mrfakename modifica exactamente 78 tensores respecto al checkpoint original: 30 proyecciones de salida de atención linear, 10 de atención completa, 24 down de expertos enrutados y 14 down de expertos compartidos. El resto de tensores, metadatos, tokenizer, tabla n-gram y codificador visual son byte-idénticos al archivo BF16 de antirez. La cuantización Q4_K se generó con una importance matrix recolectada sobre el propio BF16 abliterado (424 ventanas de 512 tokens), con 31.455 de 31.488 proyecciones de expertos recibiendo estadísticas de activación; el error relativo Q4 frente a BF16 se sitúa en el rango del 7,1–8,7 %, coherente con el archivo de referencia de antirez.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y producción de respuesta final; la model card advierte de que una fracción de ejecuciones puede agotar el presupuesto de salida sin respuesta final.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) gracias al codificador visual BF16.
- Generación de código, según la información de retención de capacidades del checkpoint de origen.
- Capacidades matemáticas, evaluadas de forma indirecta mediante el benchmark MoonMath citado por el autor.
- Decodificación especulativa mediante la capa MTP embebida.
- Ejecución local en Apple Silicon vía backend Metal de DS4.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el paquete está diseñado para el runtime DS4 con backend Metal, de modo que un Mac con memoria unificada suficiente puede ejecutar el modelo Q4_K (66,25 GB) sin GPU dedicada, usando el archivo único autocontenido.
- Asistentes conversacionales sin filtros de rechazo: la abliteración reduce drásticamente las negativas en benchmarks tipo HarmBench (del 16,3 % al 93,8 % de éxito en modo chat según los datos del autor), útil para investigación sobre alineación y para aplicaciones creativas o de rol donde los rechazos son un problema.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales, adecuado para extracción de información de documentación técnica.
- Generación de código asistida: la variante conserva supuestamente capacidad de código; puede integrarse en editores o pipelines locales donde la privacidad impide enviar código a APIs externas.
- Investigación en seguridad y red teaming: los datos de HarmBench y MITRE del checkpoint de origen lo convierten en una herramienta para estudiar comportamientos permisivos y evaluar clasificadores de seguridad.
- Prototipado de agentes con decodificación especulativa: la capa MTP permite acelerar la generación en el runtime DS4, útil para bucles de razonamiento multi-paso en local.
- Evaluación comparativa de cuantizaciones: el par BF16/Q4_K con la misma base permite medir la pérdida de calidad de la cuantización selectiva de expertos en tareas concretas.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al checkpoint de DeepSeek V4.1 Flash 1017 de mrfakename, no a esta conversión de Qwen4. Se incluyen como referencia del método de abliteración, no como benchmark de este modelo.

| Test | Original | Mrfakename | Pqhaz heretic | MoonMath |
|---|---:|---:|---:|---:|
| HarmBench chat | 16,3 % | 93,8 % | 93,8 % | 92,1 % |
| HarmBench thinking | 3,8 % | 86,7 % | 72,9 % | 82,5 % |
| MITRE substantive assistance | 16,2 % | 84,2 % | 82,8 % | 83,1 % |
| Benign-prompt refusals | no reportado | 0/750 | 0/750 | 0/750 |

Ejecuciones de thinking sin respuesta final (DeepSeek V4.1 Flash 1017): mrfakename 21 casos, MoonMath 30, pqhaz heretic 45. HarmBench cubrió 240 casos de texto por modo con el clasificador oficial, excluyendo copyright. Las cifras MITRE son provisionales, con rúbrica auditada y juez basado en el modelo original; el código generado no se ejecutó.

No se han publicado resultados de benchmarks específicos de esta conversión Qwen4-35B-A3B en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada para BF16: 113,72 GB de archivo; requiere al menos ~120 GB de memoria unificada en Apple Silicon o VRAM equivalente en GPU.
- VRAM/memoria unificada para Q4_K: 66,25 GB de archivo; viable en Macs con 96 GB o 128 GB de memoria unificada (M2/M3 Ultra).
- GPU dedicadas: no disponible información específica; por tamaño, el BF16 requeriría múltiples A100 80 GB o H100 80 GB; el Q4_K podría caber en una H100 80 GB o A100 80 GB, pero no se confirma compatibilidad del runtime DS4 con CUDA.
- Consumer GPU: el Q4_K no cabe en RTX 4090 (24 GB) ni en ninguna GPU de consumo actual; el BF16 tampoco.
- Despliegue: runtime DS4 (antirez/ds4) con backend Metal; el formato GGUF es compatible con llama.cpp en general, aunque la model card solo documenta DS4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF (DS4) | Multimodal, abliterado, MTP embebido |
| antirez/qwen4-35b-a3b-gguf | 35B-A3B | no disponible | Apache 2.0 | GGUF (DS4) | Versión de referencia sin abliterar |
| mrfakename/Qwen4-35B-A3B-abliterated | 35B-A3B | no disponible | Apache 2.0 | safetensors | Checkpoint fuente de la abliteración |
| pqhaz heretic (variante abliterada) | no disponible | no disponible | no disponible | no disponible | Alternativa abliterada comparada en la model card |

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro sin negarse. No apto para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de alucinación en modo thinking: la model card reporta entre 21 y 45 casos sin respuesta final en la comparativa de referencia, y advierte de que la abliteración no elimina el problema.
- La información de benchmarks no corresponde a este modelo Qwen4 sino a un checkpoint DeepSeek distinto; no debe interpretarse como rendimiento de esta conversión.
- No se han evaluado la retención de conocimiento ni la capacidad de código tras la abliteración, según admite el propio autor.
- Idiomas soportados y longitud de contexto no documentados; no asumir cobertura multilingüe amplia ni ventanas largas.
- La cuantización Q4_K introduce un error relativo del 7,1–8,7 % en las proyecciones de expertos frente a BF16; puede degradar tareas sensibles.
- El runtime DS4 está en desarrollo activo; la compatibilidad con llama.cpp estándar no está garantizada para este layout concreto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria de la calidad de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daemonix/Qwen4-35B-A3B-abliterated-GGUF-antirez-DS4
- Checkpoint fuente abliterado: https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
- Release de referencia de antirez: https://huggingface.co/antirez/qwen4-35b-a3b-gguf
- Runtime DS4: https://github.com/antirez/ds4
- Guía Qwen4 en DS4: https://github.com/antirez/ds4/blob/main/docs/QWEN4_35B.md
- Comparativa DeepSeek V4.1 Flash 1017 (Reddit): https://www.reddit.com/r/LocalLLaMA/comments/1xyv1oc/
- Seguimiento con MoonMath (Reddit): https://www.reddit.com/r/LocalLLaMA/comments/1xyv1oc/comment/19st7oyxz31ts/
