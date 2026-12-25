# nassimjp/RepressedMouse

## Resumen
RepressedMouse (压抑鼠鼠) es un ajuste fino multimodal de `google/gemma-4-12B-it`, publicado por el autor nassimjp (Eas0n en X), que hereda la arquitectura densa de 12.000 millones de parámetros y la modalidad nativa de imagen-texto del modelo base. Se distribuye en dos formatos: pesos completos en `bf16` (`safetensors`, ~24 GB) y cuantizaciones GGUF para `llama.cpp`, con un archivo de proyección visual `mmproj` en `bf16` obligatorio para el modo imagen.

El modelo está especializado en un "personaje" (persona): genera descripciones visuales de ilustraciones de personajes femeninos de anime y de personificaciones de asistentes de IA (Claude, GPT, Gemini, GLM, Grok, DeepSeek, Kimi, Qwen y Doubao) con un registro pseudoacadémico, mientras mantiene conversación general en chino e inglés. Es relevante por su despliegue local accesible: la variante `Q4_K_M` ocupa 6,9 GB y funciona con unos 8,3 GB de VRAM, lo que permite ejecutarlo en tarjetas de 12 GB o Mac de 16 GB.

El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, se publicó el 25 de diciembre de 2026 y declara licencia Apache 2.0, la misma del modelo base. El contenido es de índole humorística y con temática sexual implícita sobre personajes ficticios; su utilidad técnica fuera de ese nicho es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal nativo (familia Gemma 4, según el autor "arquitectura multimodal unificada sin ViT externo") |
| Parametros totales | 12B (modelo base `google/gemma-4-12B-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; la receta de `llama-server` propuesta usa 8.192 tokens (`-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (6,9 GB) y Q6_K (9,2 GB); pesos completos `bf16` (~24 GB) re-cuantizables a Q8_0, AWQ, MLX, etc. |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bf16) y GGUF para `llama.cpp`; proyección visual en `mmproj-RepressedMouse-bf16.gguf` (168 MB) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-12B-it`, un transformer denso de 12B con codificación multimodal unificada: las imágenes se procesan mediante una proyección visual que la model card exige mantener en `bf16` (indica explícitamente no convertirla a F16 en GGUF). El autor descarta el modo de razonamiento extendido del base y lo desactiva en inferencia (`--reasoning-budget 0` / `enable_thinking=false`) para obtener respuestas directas sin etiquetas think visibles en el cuerpo del texto.

El ajuste fino se realizó en dos fases y en precisión completa `bf16`: primero SFT y después DPO multimodal, sobre 1.103 muestras revisadas manualmente que cubren las nueve personificaciones de asistentes de IA, ilustraciones de personajes de anime para adultos, conversación cotidiana, muestras de "replay" de capacidades generales y ejemplos límite con fotografías de personas reales. El autor afirma haber reescrito el corpus desde cero tras nueve versiones fallidas con `Qwen3.5-9B` y QLoRA de 4 bits, en las que reporta pérdida de fidelidad visual y repetición de muletillas. No se publican detalles sobre el volumen de tokens de entrenamiento ni sobre datos adicionales al conjunto SFT/DPO.

## Capacidades
- Generación de texto conversacional en chino e inglés, con un registro de personaje ("压抑鼠鼠") que se activa por defecto si no se define un system prompt.
- Comprensión imagen-texto: describe ilustraciones identificando color de pelo, ojos, vestuario, posturas, iluminación y detalles como calcetines o calzado.
- Reconocimiento declarado de nueve personificaciones de asistentes de IA (Claude, GPT, Gemini, GLM, Grok, DeepSeek, Kimi, Qwen y Doubao) y de personajes de anime genéricos.
- Modo de razonamiento desactivado por diseño: respuestas directas sin cadena de pensamiento visible.
- Tres perfiles de intensidad de personaje controlables mediante system prompt (alto por defecto, medio y bajo), donde el nivel bajo busca un comportamiento de asistente convencional.
- Mantiene capacidades generales del base (chat y respuesta a instrucciones) gracias a las muestras de replay del conjunto de SFT.
- No se documentan en la model card soporte de tool calling, function calling ni flujos de agentes multi-paso; no disponibles.
- Salvaguarda declarada: ante fotografías de personas reales o escenas genéricas, el modelo responde de forma objetiva y sin activar el personaje.

## Casos de uso
- Evaluación de personajes y narrativa interactiva: el modelo mantiene una voz de personaje consistente y conmutable por prompt, útil para probar mecánicas de "temperamento" configurables en juegos de chat o prototipos de compañía virtual.
- Generación automática de descripciones de arte para personajes de anime: con `--image-max-tokens 560` produce descripciones detalladas de vestuario, colores y composición, aprovechable en pipelines de etiquetado o documentación de catálogos de ilustraciones.
- Investigación sobre ajuste fino multimodal con DPO: el repositorio publica pesos completos `bf16` y un conjunto declarado de 1.103 muestras revisadas, lo que sirve como referencia reproducible de SFT + DPO sobre un VLM de 12B.
- Aprendizaje de despliegue GGUF multimodal en `llama.cpp`: las recetas exactas (versión de `llama.cpp` con soporte `gemma4uv`, `mmproj` en `bf16`, parámetros de muestreo y presupuesto de tokens de imagen) son un caso práctico de configuración de VLM local.
- Pruebas de estilo y control de tono: las tres plantillas de system prompt (alto, medio, bajo) permiten evaluar en qué medida un ajuste de personalidad deja intactas las capacidades generales del modelo base.
- Experimentación con seguridad y contenidos sensibles: incluye muestras límite de personas reales y una advertencia explícita contra estafas con criptomonedas, lo que puede servir para ensayar políticas de moderación en modelos de personaje.
- Análisis comparativo de cuantizaciones: compara Q4_K_M (6,9 GB, ~8,3 GB de VRAM) frente a Q6_K (9,2 GB) y `bf16` (~24 GB) para medir la pérdida de detalle visual al reducir precisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

| Variante | Tamano | VRAM / memoria recomendada | Hardware sugerido |
|---|---|---|---|
| `Q4_K_M` GGUF + `mmproj` bf16 | 6,9 GB + 168 MB | ~8,3 GB según el autor | RTX 3060/4070 de 12 GB, Mac de 16 GB |
| `Q6_K` GGUF + `mmproj` bf16 | 9,2 GB + 168 MB | 16–24 GB | GPU de 16–24 GB o Mac de 24 GB o más |
| `bf16` safetensors | ~24 GB | 24 GB o más | RTX 3090/4090, A100 |

- Cabe en GPU de consumo: sí con `Q4_K_M` (12 GB de VRAM) y con `Q6_K` en tarjetas de 16–24 GB; el `bf16` queda fuera de tarjetas de 24 GB con contexto largo y presupuesto de imagen alto.
- Opciones de despliegue: `llama-server` / `llama.cpp` para GGUF (requiere compilación reciente con soporte `gemma4uv`, `--jinja`, `--reasoning-budget 0` y `--image-max-tokens 560`); `Transformers`, `vLLM`, `SGLang` y `MLX` para los safetensors en `bf16`. No se menciona compatibilidad con Ollama ni TGI en la model card.
- Ajustes recomendados: `temperature 0.75`, `top_p 0.9`, `repeat_penalty 1.08`, contexto de 8.192 tokens y `-ub 1024`; el presupuesto de tokens de imagen se puede subir de 560 a 1120 con memoria abundante.
- Latencia y throughput: el autor afirma respuestas "en 10 segundos" sobre la variante `Q4_K_M`, sin medir tokens por segundo ni latencia por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RepressedMouse | 12B denso | No especificada (receta de 8.192 tokens) | Apache 2.0 | HF, GGUF + safetensors | Personaje especializado, multimodal |
| google/gemma-4-12B-it | 12B denso | No disponible en esta ficha | Apache 2.0 | HF | Base sin ajuste de personalidad |
| Qwen3.5-9B | 9B (según el autor) | No disponible | No disponible | No disponible en esta ficha | Usado por el autor en iteraciones previas; solo texto según lo descrito |
| Otros VLM de 12B (p. ej. familia Gemma 4) | 12B | No disponible | Apache 2.0 | HF | El base es el único comparable directo documentado |

No se dispone de datos de benchmarks que permitan comparar rendimiento; la comparativa se limita a parámetros, licencia y experiencia de despliegue.

## Limitaciones y advertencias
- Temática sexual implícita sobre personajes ficticios: el contenido puede no ser apto para uso público, entornos laborales o productos dirigidos a menores; el propio autor advierte de que el personaje se activa por defecto si no se configura un system prompt.
- Riesgo de alucinación visual: el autor documenta que versiones previas con QLoRA de 4 bits "inventaban" detalles de la imagen; no hay evaluación cuantitativa de fidelidad visual de la versión final.
- Idiomas limitados a chino e inglés: no hay datos de comportamiento en castellano.
- Sesgo de personaje: los niveles medio y alto contaminan respuestas incluso en tareas productivas; la plantilla de nivel bajo no está garantizada en todas las consultas.
- Longitud de contexto no documentada: solo se conoce la configuración de referencia de 8.192 tokens; comportamientos por encima de ese valor no están verificados.
- Despliegue frágil: exige una build de `llama.cpp` con soporte `gemma4uv`, `mmproj` en `bf16` sin conversión a F16 y modo de razonamiento desactivado.
- Sin resultados de benchmarks ni evaluación independiente; el repositorio tiene 0 descargas y 0 "likes", por lo que no existe validación de terceros.
- El autor incluye un aviso expreso de que no ha emitido ni respalda criptomonedas ni productos financieros asociados al nombre del proyecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede incumplir las políticas de proveedores o tiendas de aplicaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nassimjp/RepressedMouse
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Autor en X / Twitter: https://x.com/Remake___
- Binarios de `llama.cpp`: https://github.com/ggml-org/llama.cpp/releases
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp
- No se proporcionan enlaces a papers, blogs, demos ni repositorios adicionales en la información disponible.
