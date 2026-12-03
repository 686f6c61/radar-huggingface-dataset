# moeru-ai/Verre-26B-A3B-Preview-1129

## Resumen

Verre-26B-A3B-Preview-1129 es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por Moeru AI, construido como un fine-tuning de `thinkingmachines/Inkling-2-Mini`. Se trata del primer lanzamiento de la serie Verre, orientada a conversación cotidiana, roleplay, escritura creativa y programación, con una personalidad definida por el autor: clara, cálida, con humor ligero y sin discursos moralizantes ni cierres de plantilla.

Arquitectura de mezcla de expertos (MoE) con 26.388.646.440 parámetros totales y aproximadamente 3.000 millones de parámetros activos (según la nomenclatura A3B del nombre), hereda del modelo base la ventana de contexto de 1 millón de tokens, la torre de visión y el especulador DSpark. El autor lo presenta como un reemplazo directo (*drop-in*) de 20,2 GB para Inkling-2-Mini, preservando los expertos nativos en NVFP4/MXFP8.

Su relevancia actual radica en que ofrece un ajuste de personalidad y estilo sobre un modelo base ya capaz, manteniendo intactas sus capacidades técnicas (contexto largo, visión, tool calling) y publicándose bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en producción sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), basada en Inkling-2-Mini; incluye torre de visión y especulador DSpark |
| Parámetros totales | 26.388.646.440 |
| Parámetros activos | Aproximadamente 3.000 millones (según la nomenclatura A3B) |
| Longitud de contexto | 1.000.000 de tokens (heredada del modelo base) |
| Tipos de cuantización | NVFP4 y MXFP8 nativos en los expertos; 8-bit (modelopt); GGUF disponible en repositorio separado |
| Idiomas soportados | Multilingüe (sin listado detallado de idiomas en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio principal); GGUF en repositorio aparte; LoRA en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 26.388 millones de parámetros totales y alrededor de 3.000 millones activos por token, derivado de `thinkingmachines/Inkling-2-Mini`. Conserva los expertos nativos cuantizados en NVFP4/MXFP8, la torre de visión para entrada image-text-to-text, la ventana de contexto de 1 millón de tokens y el especulador DSpark para decodificación especulativa. El repositorio ocupa 20,2 GB y se posiciona explícitamente como un reemplazo directo del modelo base.

El entrenamiento consiste en un post-entrenamiento (finetune) sobre Inkling-2-Mini orientado a modificar el estilo conversacional: eliminar cierres de plantilla, descargos de responsabilidad no solicitados y tonos aleccionadores, manteniendo las capacidades del modelo base. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que el modelo funciona mejor sin system prompt y que los ejemplos publicados se generaron con `reasoning_effort="minimal"`, `temperature=0.85`, `top_p=0.95` y `repetition_penalty=1.05`.

## Capacidades

- Generación de texto conversacional multi-turno en varios idiomas (se muestran ejemplos en inglés, chino y japonés).
- Roleplay y escritura creativa con continuidad narrativa y registro natural.
- Programación y asistencia técnica, incluyendo discusión de errores y depuración.
- Entrada multimodal image-text-to-text gracias a la torre de visión heredada.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`, incluido el valor `minimal`).
- Contexto largo de hasta 1 millón de tokens para conversaciones o documentos extensos.
- Decodificación especulativa mediante el especulador DSpark, orientada a reducir latencia.
- Capacidades multilingües heredadas del modelo base.
- El autor no documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible; se asume heredado del modelo base, pero no está confirmado.

## Casos de uso

- Asistentes conversacionales de atención al cliente: el modelo mantiene conversaciones multi-turno con un tono natural y sin cierres de plantilla, y su ventana de 1 millón de tokens permite arrastrar todo el historial de un cliente sin truncar.
- Roleplay y ficción interactiva: la personalidad definida y la ausencia de discursos moralizantes lo hacen adecuado para personajes consistentes en plataformas de narrativa o videojuegos conversacionales.
- Escritura creativa asistida: generación de relatos, diálogos y borradores con registro coloquial o literario, útil para autores que necesitan variantes de tono.
- Asistencia a programadores en entornos de desarrollo: discusión de errores, revisión de configuraciones y explicación de fallos, con soporte multilingüe para equipos distribuidos.
- Chat multilingüe para comunidades internacionales: al responder con naturalidad en inglés, chino y japonés, puede desplegarse en foros o aplicaciones con usuarios de distintos idiomas.
- Procesamiento de documentos largos con imágenes: la combinación de contexto de 1 millón de tokens y torre de visión permite resumir o consultar informes extensos que incluyan figuras y capturas.
- Despliegue en infraestructura con cuantización de bajo bit: los pesos NVFP4/MXFP8 y la variante GGUF permiten servir el modelo en GPUs con memoria limitada manteniendo el formato nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio principal ocupa 20,2 GB en safetensors con expertos en NVFP4/MXFP8, por lo que la inferencia en ese formato requiere al menos unos 20-24 GB de VRAM, dependiendo del runtime y de la caché KV para contexto largo.
- La variante GGUF permite cuantizaciones adicionales que reducen el requisito de VRAM por debajo de los 20 GB, aunque no se especifican los niveles disponibles en la información proporcionada.
- GPU recomendadas: no disponible de forma explícita; por tamaño, encaja en GPUs de 24 GB o más (por ejemplo, RTX 4090, L40S, A100 40 GB, H100) para el formato nativo.
- Cabe en GPU de consumo de gama alta con 24 GB de VRAM en formato NVFP4/MXFP8 o en GGUF cuantizado; en GPUs de 16 GB requeriría cuantización más agresiva.
- Opciones de despliegue: no se detallan en la información disponible; el formato safetensors y la disponibilidad de GGUF sugieren compatibilidad con runtimes estándar (llama.cpp, Ollama y servidores compatibles con safetensors), pero no está confirmado.
- Latencia y throughput: no disponibles. La presencia del especulador DSpark sugiere una optimización de decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Verre-26B-A3B-Preview-1129 | 26,4 B totales / ~3 B activos | 1 M tokens | Apache 2.0 | Fine-tuning de Inkling-2-Mini con personalidad conversacional; multimodal; NVFP4/MXFP8 |
| thinkingmachines/Inkling-2-Mini | No disponible | 1 M tokens | No disponible | Modelo base; mismas capacidades técnicas sin el ajuste de estilo |
| migtissera/Tess-4.5-26B-A3B | No disponible | No disponible | No disponible | Referencia citada por el autor como precedente de reemplazo directo de Inkling-2-Mini |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una versión *preview* (Preview-1129), por lo que pueden existir cambios de comportamiento o inestabilidades no documentadas.
- El autor indica que el modelo funciona mejor sin system prompt; introducir uno puede alterar el estilo previsto.
- No se documentan evaluaciones de sesgo, alucinación ni robustez; al ser un fine-tuning de estilo, los sesgos del modelo base se heredan sin mitigaciones conocidas.
- La ventana de 1 millón de tokens exige una gestión cuidadosa de la caché KV; el rendimiento real con contextos muy largos no está cuantificado.
- La lista de idiomas soportados no está detallada; solo se confirma el carácter multilingüe con ejemplos en inglés, chino y japonés.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y de los componentes heredados (torre de visión, especulador) antes de un despliegue en producción.
- El soporte de tool calling y de flujos agénticos no está confirmado explícitamente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129
- Repositorio GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-GGUF
- Repositorio LoRA: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blog de presentación: https://blog.moeru.ai/introducing-verre/
- Organización en GitHub: https://github.com/moeru-ai
- Modelo de referencia Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
