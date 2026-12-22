# Merzar/Qwen3-VL-32B-Gemini-Heretic-Uncensored-Thinking

## Resumen

Qwen3-VL-32B-Gemini-Heretic-Uncensored-Thinking es un ajuste fino del modelo vision-lenguaje Qwen3-VL-32B-Thinking, publicado por el usuario Merzar sobre el checkpoint intermedio `coder3101/Qwen3-VL-32B-Thinking-heretic-v2`. El objetivo declarado es doble: eliminar los mecanismos de rechazo del modelo original (proceso conocido como abliteration o "heretic") y sustituir las trazas de razonamiento nativas de Qwen por trazas de estilo Gemini, más compactas, destiladas a partir del dataset `TeichAI/gemini-3-pro-preview-high-reasoning-250x`.

El modelo conserva la arquitectura multimodal de Qwen3-VL, con unos 33.360 millones de parámetros en formato bfloat16 y una ventana de contexto declarada de 256 000 tokens, ampliable según la documentación del modelo base. El entrenamiento se realizó con Unsloth sobre hardware local. La ficha del autor reporta una divergencia KL de 0,0048 frente al modelo original y una tasa de rechazos de 3/100 frente a 97/100 del Qwen3-VL-32B-Thinking sin modificar.

Su relevancia es acotada pero clara: se trata de una variante orientada a generación creativa sin filtros, rol y análisis de imagen sin restricciones de contenido, con licencia Apache 2.0. El repositorio tiene 50 descargas y 0 likes en el momento de la consulta, por lo que se trata de un modelo de nicho y de reciente publicación (21 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), con Interleaved-MRoPE, DeepStack y alineación texto-marca temporal |
| Parametros totales | 33.357.390.064 (~33,4 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 000 tokens (ampliable a 1M según la documentación de Qwen3-VL) |
| Tipos de cuantizacion | No disponible en la información proporcionada; el autor menciona cuantizaciones de Mradermarcher sin detallar formatos |
| Idiomas soportados | Inglés (en) y chino (zh) declarados; OCR en 32 idiomas según la documentación del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, bfloat16 |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 66,7 GB |
| Modelo base | coder3101/Qwen3-VL-32B-Thinking-heretic-v2 |
| Dataset de ajuste | TeichAI/gemini-3-pro-preview-high-reasoning-250x |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL en su variante de 32B en modo Thinking. Se trata de un transformer denso con codificador visual ViT acoplado, que incorpora tres innovaciones descritas por el equipo de Qwen: Interleaved-MRoPE, que reparte la asignación de frecuencias posicionales entre tiempo, anchura y altura para mejorar el razonamiento sobre vídeo de larga duración; DeepStack, que fusiona características de múltiples niveles del ViT para afinar la alineación imagen-texto; y alineación texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precisión temporal en vídeo.

El ajuste fino se realizó con Unsloth sobre el checkpoint ya "heretizado" de coder3101, empleando el dataset de destilación de razonamiento de TeichAI (250 ejemplos de alta calidad generados con Gemini 3 Pro Preview). Según el autor, el entrenamiento implanta trazas de razonamiento de estilo Gemini, típicamente de 4 a 6 párrafos o menos, en lugar de las trazas nativas de Qwen, preservando las funciones y métricas del modelo base. No se detalla el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO adicional. La model card reporta métricas de des-censura: KL divergence de 0,0048 y 3 rechazos de cada 100 prompts, frente a 97 de cada 100 en el Qwen3-VL-32B-Thinking original.

## Capacidades

- Generación de texto y razonamiento multimodal con modo thinking, con etiquetas think compactas de estilo Gemini.
- Comprensión de imagen y vídeo: percepción visual, OCR en 32 idiomas, reconocimiento de objetos, personajes, productos, lugares y especies.
- Percepción espacial avanzada: posicionamiento de objetos, puntos de vista, oclusiones, grounding 2D y 3D.
- Agente visual: reconocimiento de elementos de interfaz en GUI de escritorio y móvil, invocación de herramientas y ejecución de tareas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Comprensión de vídeo de larga duración con indexación a nivel de segundo y contexto nativo de 256K tokens.
- Generación creativa sin filtros: ficción, guiones, tramas y subtramas, rol, todos los géneros.
- Capacidades multilingües limitadas a inglés y chino en la declaración del modelo, con OCR más amplio.
- Soporte de tool calling y function calling heredado de Qwen3-VL, según el autor preservado durante el ajuste.

## Casos de uso

- Generación de ficción y narrativa sin restricciones: el modelo está ajustado específicamente para escritura creativa de todos los géneros, incluidos terror, romance y contenido para adultos, con trazas de razonamiento compactas que reducen el coste de generación en historias largas.
- Rol conversacional multi-turno: la ventana de 256K tokens permite mantener personajes y contexto narrativo extenso sin truncar, y el ajuste elimina los rechazos que interrumpen sesiones de rol.
- Análisis de imagen sin filtros para investigación de contenido: útil en estudios de moderación, análisis de material sensible o auditoría de sistemas de seguridad, donde un modelo que no rechace entradas es un requisito metodológico.
- Automatización de GUI y agentes visuales: la capacidad de reconocer elementos de interfaz e invocar herramientas permite construir agentes que operan aplicaciones de escritorio o móvil, aunque conviene validar que el ajuste no haya degradado esta capacidad.
- Extracción de texto de documentos e imágenes (OCR): con soporte para 32 idiomas, condiciones de baja luz, desenfoque e inclinación, es adecuado para digitalización de documentos históricos o con caracteres poco frecuentes.
- Generación de código visual a partir de capturas: conversión de wireframes o capturas de interfaz a HTML/CSS/JS o diagramas Draw.io, útil en prototipado rápido.
- Comprensión de vídeo de larga duración: indexación temporal a nivel de segundo para resumen de reuniones, análisis de material audiovisual o extracción de eventos en horas de grabación.

## Benchmarks y rendimiento

La información proporcionada incluye únicamente métricas de des-censura del ajuste. No se han publicado resultados de benchmarks de razonamiento o multimodalidad específicos para este ajuste en la documentación disponible.

| Metrica | Este modelo | Qwen/Qwen3-VL-32B-Thinking |
|---|---|---|
| KL divergence | 0,0048 | 0 (por definición) |
| Rechazos | 3/100 | 97/100 |

El autor remite a las gráficas de rendimiento del repositorio de Qwen3-VL-32B-Thinking para los benchmarks del modelo base, pero no publica números propios tras el ajuste.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 67 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para inferencia con contexto moderado.
- Cuantización a 8 bits: alrededor de 34 GB de pesos, viable en una A100 40GB o H100 80GB con contexto reducido.
- Cuantización a 4 bits: alrededor de 17-18 GB de pesos, cabe en una RTX 4090 de 24 GB con contexto limitado.
- GPU recomendadas: H100 80GB o A100 80GB para bfloat16 completo; A100 40GB o L40S para 8 bits; RTX 4090 o RTX 3090 para cuantizaciones de 4 bits.
- No cabe en GPU de consumo en precisión completa; en cuantización 4 bits sí es viable en una RTX 4090, con la salvedad del coste adicional del codificador visual y del contexto largo.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servidores; llama.cpp u Ollama si existen conversiones GGUF, que el autor atribuye a Mradermarcher pero no detalla en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Merzar/Qwen3-VL-32B-Gemini-Heretic-Uncensored-Thinking | ~33,4 B | 256K | Apache 2.0 | Ajuste sin filtros con razonamiento estilo Gemini |
| Qwen/Qwen3-VL-32B-Thinking | ~33,4 B | 256K | Apache 2.0 | Modelo base oficial, con filtros de seguridad y trazas Qwen |
| coder3101/Qwen3-VL-32B-Thinking-heretic-v2 | ~33,4 B | 256K | Apache 2.0 | Checkpoint intermedio hereticado, sin destilación Gemini |
| Qwen3-VL-8B-Thinking | ~8 B | 256K | Apache 2.0 | Variante menor de la misma familia, menor coste de despliegue |

La diferencia principal frente al modelo oficial es la eliminación de rechazos y la sustitución del estilo de razonamiento; frente al checkpoint de coder3101, añade la destilación de trazas Gemini. No hay datos de benchmarks comparativos publicados para cuantificar el impacto del ajuste en tareas de razonamiento o visión.

## Limitaciones y advertencias

- El ajuste elimina deliberadamente los mecanismos de rechazo; el modelo generará contenido sensible, explícito o potencialmente dañino sin filtros, lo que lo hace inadecuado para aplicaciones orientadas al público general sin una capa de moderación externa.
- Riesgo de alucinación presente como en cualquier modelo de 32B; la destilación de trazas de razonamiento no garantiza mayor factualidad y puede introducir estilos de razonamiento no verificados.
- Idiomas declarados limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La model card contiene afirmaciones no verificadas por benchmarks ("this model is a beast", "no nanny anywhere") que deben tratarse como marketing del autor, no como evidencia técnica.
- La afirmación de que "el modelo base era Qwen VL-8B Instruct" contradice el campo `base_model` del repositorio y el recuento de parámetros; conviene tratar con cautela la documentación del autor.
- El ajuste puede haber degradado capacidades de tool calling, agentes visuales o grounding espacial heredadas de Qwen3-VL; no hay evaluación publicada que lo confirme o descarte.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros traslada al despliegue la responsabilidad legal y ética sobre el material producido.
- Repositorio con 50 descargas y 0 likes; sin comunidad de validación ni informes independientes de calidad.
- El contexto de 256K es costoso en memoria; el despliegue en GPU de consumo exige cuantización agresiva y contexto reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Merzar/Qwen3-VL-32B-Gemini-Heretic-Uncensored-Thinking
- Modelo base intermedio: https://huggingface.co/coder3101/Qwen3-VL-32B-Thinking-heretic-v2
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-VL-32B-Thinking
- Dataset de destilación: https://huggingface.co/datasets/TeichAI/gemini-3-pro-preview-high-reasoning-250x
- Perfil del autor: https://huggingface.co/Merzar
- Perfil de coder3101: https://huggingface.co/coder3101
