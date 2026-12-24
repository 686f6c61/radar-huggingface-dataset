# locraftapp/h3-realtime-mlx

## Resumen

SenseNova-Realita V1.0 H3 (Apple Silicon Swift MLX Q4) es un paquete de pesos pre-cuantizados en formato MLX INT4 afín (`g64`) publicado por el usuario `locraftapp` en Hugging Face, pensado para ejecutar el pipeline de generación de avatares LocAvatar en macOS sobre Apple Silicon. El repositorio agrupa varios componentes: un DiT (Diffusion Transformer) cuantizado a INT4, un codificador de texto Qwen3-VL-32B también en MLX Q4, un VAE de vídeo FAST8 de 8 capas con backbone ViT y un VAE de audio a 32 kHz.

El modelo no es un LLM de propósito general, sino un conjunto de artefactos de inferencia para un pipeline multimodal de vídeo y audio (avatares parlantes) orientado al runtime Swift/MLX de LocAvatar. Su relevancia radica en que permite ejecutar localmente en Apple Silicon un stack que, sin cuantizar, requeriría hardware mucho más grande, a costa de una cuantización agresiva a 4 bits.

La información pública disponible es muy escasa: la model card se limita a una línea descriptiva y a etiquetas. No se indican parámetros totales, longitud de contexto, licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: DiT (Diffusion Transformer) + codificador de texto Qwen3-VL-32B + VAE de vídeo FAST8 (8 capas, ViT) + VAE de audio 32 kHz |
| Parametros totales | no disponible (el repositorio ocupa 0,3 GB en disco, lo que refleja los pesos cuantizados, no el conteo de parámetros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine INT4 con grupo de 64 (`g64`) para el DiT; Q4 para el codificador Qwen3-VL-32B |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (pesos nativos de Apple MLX, cuantizados) |

## Arquitectura y entrenamiento

El paquete combina un Diffusion Transformer (DiT) cuantizado a INT4 afín con grupo de 64, un codificador de texto basado en Qwen3-VL-32B en MLX Q4, un VAE de vídeo FAST8 de 8 capas con backbone ViT y un VAE de audio a 32 kHz. Esta composición corresponde a un sistema de generación condicionada por texto que produce vídeo y audio sincronizados, típico de pipelines de avatares parlantes.

No se dispone de información sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documenta ninguna innovación técnica más allá de la propia cuantización MLX y del uso de FAST8 como VAE de vídeo. Los nombres en las etiquetas (`sensenova-realita`, `minimax-h3`) sugieren que el paquete deriva de modelos publicados por SenseNova y MiniMax, pero el repositorio no detalla la relación exacta ni el proceso de conversión.

## Capacidades

- Generación de vídeo condicionada por texto mediante un DiT cuantizado a INT4.
- Generación o codificación de audio a 32 kHz mediante un VAE de audio dedicado.
- Codificación de texto con Qwen3-VL-32B en MLX Q4, lo que aporta comprensión de texto y potencialmente de imagen (según la naturaleza VL del codificador).
- Ejecución local en Apple Silicon mediante el runtime MLX y la aplicación LocAvatar para macOS.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades multilingües específicas.

## Casos de uso

- Avatares parlantes locales en macOS: el pipeline permite generar vídeo de un avatar con audio sincronizado ejecutándose íntegramente en Apple Silicon, sin depender de servicios en la nube.
- Prototipado de aplicaciones de vídeo generativo en Swift: al estar empaquetado para LocAvatar, sirve como base para integrar generación de vídeo y audio en apps nativas de macOS.
- Evaluación de cuantización INT4 en pipelines de difusión: útil para investigadores que quieran medir la degradación de calidad de un DiT cuantizado a 4 bits frente a los pesos originales.
- Demos offline de generación multimodal: al no requerir GPU dedicada, permite demostraciones en portátiles con chip Apple.
- Investigación sobre VAE de vídeo FAST8: el componente ViT de 8 capas puede reutilizarse para estudiar codificación latente de vídeo con menor coste computacional.
- Integración en flujos de creación de contenido para redes: generación de clips cortos con voz a partir de texto en un entorno local y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB en disco, pero la inferencia requiere cargar además el codificador Qwen3-VL-32B en Q4, lo que eleva notablemente el consumo de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M). No se especifican modelos concretos ni mínimos de memoria.
- Compatibilidad con GPU consumer: el formato MLX está orientado exclusivamente a Apple Silicon; no es ejecutable directamente en GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime MLX y la aplicación LocAvatar para macOS (https://github.com/locraftapp/locavatar). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está indicada, por lo que no puede asumirse uso comercial sin verificar los términos con el autor.
- La cuantización INT4 (`g64`) del DiT y Q4 del codificador pueden degradar la calidad de generación respecto a los pesos originales; no se documenta la magnitud de esa pérdida.
- El paquete está restringido a Apple Silicon y al runtime MLX; no es portable a otros ecosistemas sin reconversión.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha, lo que sugiere que es un artefacto recién publicado y sin validación comunitaria.
- No se documenta el proceso de conversión desde los modelos originales, lo que dificulta auditar la procedencia y fidelidad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/locraftapp/h3-realtime-mlx
- Repositorio LocAvatar: https://github.com/locraftapp/locavatar
