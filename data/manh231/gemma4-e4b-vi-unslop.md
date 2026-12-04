# manh231/gemma4-e4b-vi-unslop

## Resumen

`manh231/gemma4-e4b-vi-unslop` es un ajuste fino (finetune) del modelo `unsloth/gemma-4-E4B-it-unslop-bnb-4bit`, que a su vez deriva de la familia Gemma 4 en su variante E4B (efímera de 4B efectivos) en versión instruction-tuned. El autor, `manh231`, lo publica bajo licencia Apache 2.0 y lo entrena con la librería Unsloth y TRL de Hugging Face, lo que permite un entrenamiento aproximadamente el doble de rápido y con menor huella de memoria que un pipeline estándar.

El modelo tiene 7.996.156.490 parámetros totales según los pesos en safetensors y un repositorio de 16 GB. El pipeline declarado es `image-text-to-text`, lo que indica que conserva la torre de visión del Gemma 4 original y acepta entradas multimodales (imagen y texto). La etiqueta `gemma4` y el nombre del checkpoint base confirman que se trata de un modelo de la generación Gemma 4, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica más allá de la plantilla estándar de Unsloth. Sirve como ejemplo de finetune ligero sobre Gemma 4 con cuantización 4-bit en el modelo base, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4; detalles internos no disponibles |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el modelo base está en bnb-4bit; el checkpoint publicado está en safetensors sin cuantizar declarada |
| Idiomas soportados | en (inglés) según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no permite reconstruir la arquitectura interna más allá de lo que declara el pipeline: un modelo multimodal de tipo image-text-to-text de la familia Gemma 4, en su variante E4B. El checkpoint base es `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, es decir, una versión instruction-tuned cuantizada a 4 bits con bitsandbytes y preparada por Unsloth para entrenamiento eficiente. El finetune se realizó con Unsloth y TRL, lo que sugiere un ajuste supervisado (SFT) sobre el modelo base, aunque la model card no especifica el dataset, el número de tokens de entrenamiento, la composición de los datos ni si hubo etapas de RLHF o DPO adicionales.

No se documentan innovaciones técnicas propias del finetune (decodificación especulativa, atención lineal, mezcla de expertos, etc.). La única innovación atribuible es el uso de Unsloth para acelerar el entrenamiento y reducir el uso de VRAM, un enfoque habitual en finetunes comunitarios sobre modelos Gemma. Cualquier afirmación sobre la arquitectura interna de Gemma 4 E4B (número de capas, cabezas de atención, dimensión oculta, tipo de atención) no está respaldada por la información proporcionada y debe consultarse en la documentación oficial de Google DeepMind.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruction-tuned base.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), lo que permite preguntas sobre imágenes y descripción de contenido visual.
- Razonamiento de varios pasos y respuesta a instrucciones, siempre que el modelo base Gemma 4 E4B-it las soporte.
- Soporte de tool calling y function calling: no confirmado en la información disponible; debe verificarse contra la documentación de Gemma 4.
- Capacidades de agente y multi-step reasoning: no confirmadas en la información disponible.
- Capacidades multilingües: la model card solo declara inglés (`en`), por lo que no se garantiza soporte de otros idiomas.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo acepta pares imagen-texto, por lo que puede usarse para responder preguntas sobre capturas, diagramas o fotografías en un entorno de experimentación con Transformers.
- Investigación sobre finetuning eficiente: sirve como referencia de cómo Unsloth y TRL permiten adaptar un Gemma 4 E4B cuantizado a 4 bits con recursos limitados, útil para reproducir pipelines de entrenamiento.
- Generación de descripciones de imágenes en inglés: adecuado para tareas de captioning o alt-text en inglés, siempre que se valide la calidad con un conjunto propio.
- Extracción de información de documentos escaneados: combinando la torre de visión con prompts de texto, puede extraer campos de facturas o formularios en inglés.
- Base para experimentos de alignment: al ser un finetune sobre un instruction-tuned, puede emplearse como punto de partida para probar técnicas de SFT o DPO en modelos Gemma 4 pequeños.
- Evaluación comparativa de finetunes comunitarios: útil en entornos de investigación para medir el impacto de un finetune ligero frente al checkpoint base en tareas concretas.
- Chat multimodal de bajo coste en inglés: desplegable en una GPU de consumo mediante cuantización adicional, para demos internas o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.000 millones de parámetros, en FP16 se necesitan aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y caché KV; en 4-bit (bnb o GGUF Q4) se reduce a unos 5-6 GB.
- GPU recomendadas: A100 40 GB u H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado o para 8-bit; RTX 3090/4080 para 4-bit.
- Cabe en GPU de consumo: sí, en 4-bit cabe en GPUs de 8 GB o más (RTX 3060 Ti, RTX 4060, etc.), siempre que se use cuantización GGUF o bnb.
- Opciones de despliegue: Transformers (librería declarada), TGI (tag `text-generation-inference`), vLLM (si el modelo base lo soporta), llama.cpp/Ollama (requiere convertir a GGUF, no incluido en el repo).
- Latencia y throughput estimados: no disponibles; dependen del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| manh231/gemma4-e4b-vi-unslop | 7.996.156.490 | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (base) | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Gemma 3 4B IT (generación anterior) | ~4.000 millones | 128K (según documentación oficial de Gemma 3) | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen2.5-VL-7B-Instruct | ~7.000 millones | 32K nativo (extensible) | Apache 2.0 | Hugging Face, muy usado |

La comparación con Gemma 3 y Qwen2.5-VL se ofrece como referencia de categoría (modelos multimodales de 4-8B), pero los datos de contexto y rendimiento de este finetune concreto no están publicados, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Sin benchmarks publicados: no se puede afirmar que el finetune mejore o degrade las capacidades del checkpoint base.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluación del finetune.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni posibles sesgos introducidos.
- Licencia Apache 2.0 declarada, pero el modelo base Gemma 4 puede estar sujeto a los términos de uso de Gemma; conviene verificar la compatibilidad antes de uso comercial.
- El checkpoint base está cuantizado a 4 bits (bnb), lo que puede introducir pérdida de precisión respecto al modelo original en FP16.
- No se documenta la longitud de contexto efectiva ni el soporte de tool calling, por lo que no debe asumirse en integraciones de agentes.
- Repositorio de 16 GB: requiere espacio en disco considerable y una descarga lenta en conexiones modestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manh231/gemma4-e4b-vi-unslop
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Documentación de Gemma: https://ai.google.dev/gemma/docs
