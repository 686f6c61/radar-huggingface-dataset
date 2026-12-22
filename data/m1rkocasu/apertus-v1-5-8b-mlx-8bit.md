# m1rkocasu/Apertus-v1.5-8B-MLX-8bit

## Resumen
Apertus v1.5 8B MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo multimodal completo Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zúrich y CSCS). El modelo procesa texto, imagen y audio con un decodificador de 8.837 millones de parámetros (8,84B) y dos torres de modalidad (visión y audio) mantenidas en float32. La conversión, realizada de forma independiente por el usuario m1rkocasu, permite ejecutar el modelo localmente en Apple Silicon mediante mlx-vlm y oMLX.

El modelo destaca por su enfoque abierto y multilingüe, con deliberación (modo de razonamiento) activada por defecto en esta build y soporte de tool calling nativo del host. La cuantización a 8 bits reduce el peso a 9,40 GiB (10,1 GB de repositorio), lo que lo hace viable en equipos con memoria unificada de gama alta. Su relevancia actual radica en ofrecer un modelo multimodal completo, con licencia Apache 2.0, ejecutable sin GPU dedicada en hardware Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador Apertus + torres de visión y audio); arquitectura registrada como `apertus1p5` |
| Parámetros totales | 8.837.630.960 (8,84B), incluyendo decodificador y ambas torres de modalidad |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor configurado en oMLX; no se especifica si es el máximo del modelo base) |
| Tipos de cuantización | 8-bit (decodificador cuantizado; torres de visión y audio en float32) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 9,40 GiB |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer multimodal con un decodificador de lenguaje Apertus y dos torres adicionales para visión y audio. La conversión MLX cuantiza el decodificador a 8 bits mientras mantiene las torres de visión y audio en float32, lo que preserva la precisión de las modalidades no textuales. La arquitectura `apertus1p5` reutiliza el decodificador de `mlx-lm` y requiere un paso de instalación (`install.py`) para registrarse en `mlx-vlm`, ya que esta librería descubre arquitecturas mediante importación de rutas fijas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo base incluye un modo de deliberación (etiquetas think) que en esta build está activado por defecto, y se desactiva automáticamente cuando se pasan herramientas (tools), siguiendo la recomendación del autor original. Los valores de muestreo recomendados son temperature 0.8 y top_p 0.9.

## Capacidades
- Generación de texto y razonamiento con modo de deliberación (etiquetas think) activado por defecto.
- Comprensión de imágenes (image-text-to-text) mediante torre de visión.
- Comprensión de audio y transcripción mediante torre de audio.
- Soporte de tool calling / function calling nativo del host.
- Capacidades multilingües (etiqueta `multilingual`; idiomas específicos no disponibles).
- Integración con API compatible con OpenAI, incluyendo streaming; la deliberación se entrega en `reasoning_content` separado de `content`.
- Ejecución local en Apple Silicon mediante mlx-vlm y oMLX.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, integrando imágenes o audio del usuario gracias a sus torres multimodales.
- Transcripción y análisis de audio: mediante la torre de audio, se pueden transcribir clips y generar resúmenes o respuestas contextuales en local sin enviar datos a la nube.
- Análisis de imágenes en local: el pipeline image-text-to-text permite describir, clasificar o extraer información de fotografías en equipos Apple Silicon, útil para privacidad de datos.
- Asistentes con tool calling: el soporte nativo de function calling permite integrar el modelo en agentes que consultan APIs o ejecutan acciones, con la deliberación desactivada automáticamente al pasar herramientas.
- Razonamiento multi-paso: el modo de deliberación activado por defecto lo hace adecuado para tareas que requieren cadenas de razonamiento antes de responder.
- Desarrollo y prototipado en Apple Silicon: la cuantización 8-bit y el formato MLX permiten probar un modelo multimodal de 8,84B en Macs con memoria unificada, sin GPU dedicada.
- Procesamiento de documentos mixtos: combinando texto e imagen, puede extraer información de capturas, diagramas o documentos escaneados en flujos locales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el repositorio ocupa 10,1 GB (9,40 GiB en pesos); se requiere memoria unificada suficiente para pesos más caché KV y prefill. No se especifica un mínimo exacto.
- GPU recomendadas: Apple Silicon (requisito del formato MLX); no aplica a GPU NVIDIA/AMD.
- Cabe en consumer GPU: no en GPU dedicada convencional; está diseñado para memoria unificada de Apple Silicon.
- Opciones de despliegue: mlx-vlm (CLI y API compatible con OpenAI), oMLX, y la variante text-only para LM Studio (que aún no carga la arquitectura multimodal `apertus1p5`).
- Latencia y throughput: no disponibles.
- Nota: en imágenes grandes, el prefill puede alcanzar el límite de memoria de oMLX, que limita o rechaza la operación; se recomienda aumentar `iogpu.wired_limit_mb` o reducir el contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX 8-bit (este) | 8,84B | 32.768 (configurado) | Texto, imagen, audio | Apache 2.0 | Hugging Face (MLX) |
| Apertus v1.5 8B (base) | 8,84B | No disponible | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Apertus v1.5 8B text MLX 8-bit | 8,84B (sin torres) | No disponible | Texto | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento comparativo ni de otros modelos de referencia en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo, existe riesgo inherente.
- Limitaciones de contexto o idioma: el contexto configurado es de 32.768 tokens; la lista concreta de idiomas no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos correspondientes.
- Caveats para producción: la arquitectura `apertus1p5` no está integrada upstream en mlx-vlm; requiere ejecutar `install.py` y repetirlo tras actualizar mlx-vlm u oMLX. Es necesario instalar `mlx-lm` además de `mlx-vlm`. LM Studio no carga la versión multimodal; para ese caso debe usarse la build text-only. La deliberación está activada por defecto en esta build (a diferencia del upstream), lo que consume más tokens; puede desactivarse por petición. En imágenes grandes, el prefill puede provocar rechazo por límite de memoria.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-8bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Informe técnico: https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Build text-only: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit
