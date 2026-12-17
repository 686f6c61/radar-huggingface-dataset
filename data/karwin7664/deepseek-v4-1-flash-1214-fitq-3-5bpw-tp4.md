# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4 es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664. Se trata de una conversión automática realizada en la infraestructura EPYC2 FITQ Model Factory con el objetivo de hacer viable la inferencia del modelo original en un presupuesto de 4 GPU de 64 GiB (256 GiB totales), con contexto de 128k y KV cache en bf16.

El checkpoint ocupa 305,45 GB a una tasa efectiva de 3,50 bits por peso (bpw), lo que reduce de forma sustancial el requisito de memoria frente a los pesos originales en FP8. La conversión es hardware-neutral: el mismo archivo `.fitq` se ejecuta en CUDA `sm_70+` (Volta, Ampere, Ada, Hopper, Blackwell) y en Apple Metal sin reconversión específica por arquitectura.

Es relevante ahora porque permite desplegar un modelo de gran escala con capacidad image-text-to-text y ventana de 128k en configuraciones multi-GPU de gama alta pero accesibles (4×64 GiB), algo que los pesos originales en FP8 no permiten. Conviene señalar que el repo excluye las tablas Engram del modelo base (unos 203 GB), por lo que la inferencia real requiere descargar además los shards 47 y 48 del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; incluye capas Engram de lookup n-gram en layers.1 y layers.14) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (contexto objetivo declarado en la conversión) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 3,50 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.fitq` (FITQ 1.0, hardware-neutral); requiere tablas Engram externas en safetensors FP8 del repo original |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 en la información proporcionada. La model card del checkpoint cuantizado indica que el modelo original incorpora capas Engram: tablas de lookup de n-gramas (`layers.1.engram.embed.weight` y `layers.14.engram.embed.weight`) que suman aproximadamente 203 GB en FP8 y que no están incluidas en este repositorio. Esta característica sugiere una arquitectura híbrida que combina atención con mecanismos de recuperación basados en n-gramas, aunque no se especifican detalles de capas, atención o mezcla de expertos.

El proceso de conversión se realizó con la herramienta FITQ 1.0 usando cuantización trellis y un presupuesto de memoria de 4×64 GiB con KV en bf16, contexto de 128k y perfil de calidad `--quality fast`. La calibración y captura de activaciones se hicieron aplicando las tablas Engram originales de forma íntegra, según declara el autor. La verificación de integridad (`fitq verify`) consta como PASS con hash SHA-256 registrado en `SHA256SUMS.txt`. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline declarado (`image-text-to-text`, `conversational`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Ventana de contexto de 128k tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidad de recuperación mediante tablas Engram de n-gramas (si se cargan los shards externos del modelo base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: con 128k de contexto, el modelo puede ingerir informes extensos acompañados de figuras o capturas y responder preguntas sobre el conjunto completo en una sola pasada, evitando técnicas de chunking y recuperación.
- Asistentes conversacionales multimodales: el pipeline image-text-to-text y la naturaleza conversacional permiten construir chats que reciben capturas de pantalla o fotografías del usuario y mantienen el hilo durante muchas interacciones.
- Procesamiento de documentación técnica con diagramas: útil para equipos que necesitan extraer información de manuales, planos o esquemas junto con su texto asociado, aprovechando la ventana de 128k para incluir varios documentos por consulta.
- Despliegue en clústeres multi-GPU moderados: al caber en 4×64 GiB, es adecuado para organizaciones con nodos de 4 GPU de 64 GiB que no pueden alojar los pesos originales en FP8, manteniendo el contexto completo de 128k.
- Inferencia portable entre generaciones de hardware: al ser un formato hardware-neutral, el mismo checkpoint sirve en nodos Volta, Ampere, Ada, Hopper o Blackwell sin reconversión, lo que simplifica la gestión de flotas heterogéneas.
- Evaluación comparativa de cuantización: investigadores que estudian el impacto de la cuantización trellis a 3,5 bpw pueden usar este checkpoint como referencia frente al modelo base en FP8 con el mismo contexto y KV dtype.
- Prototipado de aplicaciones de visión y lenguaje en entornos con Apple Silicon: el soporte Metal permite ejecutar el mismo archivo en estaciones de trabajo Mac con memoria unificada amplia, aunque el presupuesto de 256 GiB limita su uso a configuraciones de gama muy alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 256 GiB totales repartidos en 4 GPU de 64 GiB, con KV cache en bf16 y contexto de 128k, según el presupuesto declarado en la conversión.
- Almacenamiento: 305,45 GB para el checkpoint `.fitq`, más aproximadamente 203 GB adicionales si se descargan los shards 47 y 48 del modelo base con las tablas Engram.
- GPU recomendadas: configuraciones de 4×64 GiB; el formato declara compatibilidad con CUDA `sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, lo que cubre V100, A100, RTX 30/40/50 y H100.
- GPU de consumo: no cabe en una GPU de consumo individual; requiere un clúster multi-GPU de 4 unidades de 64 GiB.
- Apple Metal: soportado por el formato, sujeto a disponer de memoria unificada suficiente para el presupuesto de 256 GiB.
- Opciones de despliegue: runtime FITQ 1.0 (librería `fitq`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4 (este) | no disponible | 128k | FITQ 1.0, 3,50 bpw, 305,45 GB | MIT | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | safetensors FP8 (incluye Engram ~203 GB) | MIT | Hugging Face (upstream) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye las tablas Engram del modelo base (aproximadamente 203 GB); sin descargar los shards 47 y 48 del repositorio original, la inferencia no es funcional.
- La cuantización a 3,50 bpw introduce pérdida de precisión frente a los pesos originales en FP8; el perfil declarado es `--quality fast`, lo que puede degradar la calidad en tareas sensibles.
- No hay benchmarks publicados que cuantifiquen la degradación respecto al modelo base.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (16 de diciembre de 2026); no hay evidencia comunitaria de validación independiente.
- El proceso de conversión se realizó en GPUs Volta (Tesla V100-SXM2) mediante un fork comunitario de FITQ (`wjsghk7664/fitq-Volta`), no en la implementación principal, lo que añade una capa de dependencia no oficial.
- La licencia MIT del checkpoint hereda la del modelo base; conviene verificar los términos completos en el archivo `LICENSE` antes de uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El requisito de 256 GiB de VRAM limita el despliegue a infraestructura multi-GPU de gama alta; no es viable en estaciones de trabajo convencionales.
- El formato `.fitq` requiere un runtime específico (librería `fitq`); no se declara compatibilidad con los ecosistemas de inferencia más extendidos.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Especificación del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Verificación de integridad: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.5bpw-tp4/blob/main/LICENSE
