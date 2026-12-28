# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversión a formato MLX en precisión bfloat16 del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct especializado en generar código HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe y su rasgo distintivo es que aplica una técnica de "abliteration" (ablación direccional del vector de rechazo) sobre la torre de lenguaje, manteniendo intacta la torre de visión con sus 351 tensores.

El modelo resuelve un problema muy concreto: reconstruir interfaces visuales (diapositivas, pósters, dashboards, páginas de producto) como código funcional, y hacerlo en local sobre Apple Silicon sin depender de APIs en la nube. Al estar en formato MLX y en bf16 sin cuantizar, está pensado para ejecutarse con mlx-vlm en Macs de la serie M, con la mitad o un cuarto de tamaño disponibles en variantes de 8 y 4 bits.

Su relevancia actual radica en la combinación de tres factores poco frecuentes: un modelo multimodal de 33.357.390.064 parámetros con licencia Apache 2.0, una modificación de seguridad que elimina la dirección de rechazo sin degradar aparentemente las capacidades de código y visión, y un empaquetado nativo para el stack de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de visión) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (sin cuantizar); existen variantes MLX de 8 bits y 4 bits en la misma familia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es microsoft/AesCode-32B, descrito como un finetune de Qwen/Qwen3-VL-32B-Instruct con la clase Qwen3VLForConditionalGeneration. Se trata, por tanto, de un transformer multimodal con una torre de visión separada (351 tensores `vision_tower.*` más su `vision_config`) y una torre de lenguaje de 64 capas, según se deduce de la referencia a la "layer 44 of 64" usada en la ablación. El pipeline declarado es image-text-to-text, es decir, entrada de imagen y texto con salida de texto.

El entrenamiento original de AesCode-32B se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que propone recompensas multimodales desacopladas para generar código estéticamente correcto. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica de esta build concreta es la ablación direccional siguiendo a Arditi et al. (2024): se extrae la dirección de rechazo de la capa 44 de 64, elegida por la mayor separación normalizada entre instrucciones dañinas y benignas en la ventana central del stack, calibrada con 32 instrucciones dañinas frente a 32 benignas en formato de chat y tomando el residuo del último token. Esa dirección se ortogonaliza en `embed_tokens`, en la proyección de salida de atención (`self_attn.o_proj`) de cada capa y en cada `mlp.down_proj`, es decir, en todos los pesos que escriben en el flujo residual. La torre de visión no se toca.

## Capacidades

- Generación de código HTML y CSS a partir de una captura de pantalla, con CSS en línea en un único archivo.
- Reconstrucción de interfaces: diapositivas, pósters, dashboards y páginas de producto.
- Comprensión de imagen y texto (image-text-to-text) con la torre de visión intacta.
- Auditoría de páginas web a partir de una captura: análisis SEO, de marketing y de accesibilidad, incluida la redacción de textos alternativos (alt-text).
- Generación de texto conversacional en inglés.
- Razonamiento sobre elementos visuales concretos: títulos de producto, rangos de precio, valoraciones, botones, selectores de cantidad y características listadas en la página.
- Capacidad de seguir instrucciones de formato ("recrea esta captura como un único archivo HTML con CSS en línea").
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Recreación de capturas en HTML/CSS: el flujo principal del modelo. Se le pasa una imagen de una diapositiva, póster o página y devuelve un archivo HTML único con CSS en línea, listo para previsualizar en el navegador. Es adecuado porque el finetune está entrenado específicamente para esa tarea.
- Auditoría SEO y de accesibilidad de páginas existentes: a partir de una captura de una página de producto, el modelo identifica la ausencia de title tag, evalúa la jerarquía de encabezados (H1) y propone textos alternativos para las imágenes. La model card documenta este uso con resultados concretos sobre una página real.
- Prototipado rápido de interfaces en local: desarrolladores que trabajan en un Mac pueden convertir un mockup en código sin enviar capturas a servicios externos, lo que resulta útil con material confidencial o bajo NDA.
- Generación de dashboards y paneles de datos: el modelo puede tomar una imagen de referencia de un panel y producir la maqueta HTML correspondiente, con la ventaja de ejecutarse offline en Apple Silicon.
- Asistente de código integrado en Claude Code Local: la model card propone ejecutarlo dentro de Claude Code Local en el propio Mac, de forma gratuita, privada y sin conexión, para tareas de generación de código asistida por visión.
- Evaluación de calidad visual de maquetas: el modelo puede analizar una captura y señalar problemas de conversión (botones poco visibles, selectores diminutos, información relevante enterrada), como se muestra en el ejemplo de la model card.
- Flujos de trabajo sin telemetría ni claves de API: entornos con requisitos de privacidad estrictos donde no se permite el envío de imágenes a servicios en la nube.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del paper de AesCode y de la model card del modelo base microsoft/AesCode-32B. Corresponden al modelo original, no a esta build abliterada, y se evaluaron sobre 300 muestras de estilo infografía, con puntuación de corrección en el seguimiento de reglas y de calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

La model card aclara que no existe un leaderboard público independiente que liste AesCode específicamente. La ablación se validó cualitativamente con una tarea real de auditoría de una página de producto, comparando lado a lado con la build fiel, sin que se reporten métricas cuantitativas de esa comparación.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 66,7 GB en bf16, por lo que se necesita del orden de 70 GB de memoria unificada para cargar los pesos completos, más margen para el contexto y la imagen.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia (Mac Studio o MacBook Pro con 96 GB o más) para la versión bf16. Las variantes de 8 bits y 4 bits reducen el requisito aproximadamente a la mitad y a un cuarto, respectivamente.
- No está pensado para GPU NVIDIA: el formato es MLX y la librería declarada es mlx, orientada a Apple Silicon. No se documenta compatibilidad con CUDA.
- Opciones de despliegue: `mlx-vlm` mediante `python -m mlx_vlm.generate`, con los parámetros `--model`, `--image`, `--prompt` y `--max-tokens`. La model card indica que se ejecuta en un Mac de la serie M sin inferencia en la nube, sin claves de API y sin telemetría.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, con referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | 33.357.390.064 | no disponible | 85.89 (modelo base) | apache-2.0 | Hugging Face, formato MLX |
| microsoft/AesCode-32B | no disponible | no disponible | 85.89 | no disponible | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | no disponible | no disponible | 61.10 (en el benchmark de AesCode) | no disponible | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76.78 (sin imagen de referencia) | propietaria | API |

La comparación directa más relevante es con el modelo base microsoft/AesCode-32B: misma arquitectura y mismos pesos de visión, pero esta build elimina la dirección de rechazo y se empaqueta en MLX bf16 para Apple Silicon. Frente a Qwen3-VL-32B-Instruct, el finetune de AesCode mejora notablemente en la tarea de generación de código estético a partir de imagen de referencia (85.89 frente a 61.10 en el benchmark de los autores).

## Limitaciones y advertencias

- La ablación elimina la dirección de rechazo del modelo. Esto implica que el modelo puede responder a solicitudes que el modelo original rechazaría; es una modificación deliberada de seguridad que debe tenerse en cuenta antes de desplegarlo en producción o en entornos con usuarios finales.
- Riesgo de alucinación: como cualquier modelo generativo multimodal, puede inventar elementos visuales o contenido de la página que no está presente en la imagen. La evaluación cualitativa de la model card no cuantifica este riesgo.
- Idioma: el modelo solo declara soporte de inglés (`en`). No hay evidencia de capacidades multilingües.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide planificar tareas que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación de seguridad (abliteration) puede entrar en conflicto con políticas de uso aceptable de terceros o con requisitos regulatorios de moderación.
- La evaluación de calidad de esta build concreta es cualitativa y se basa en una única tarea de auditoría de página de producto, no en un benchmark estandarizado.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para vLLM o TGI en esta build.
- El tamaño de 66,7 GB en bf16 exige hardware de gama alta; las variantes cuantizadas existen pero no se documentan sus métricas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Línea estándar (sin abliterar): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablación direccional (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
