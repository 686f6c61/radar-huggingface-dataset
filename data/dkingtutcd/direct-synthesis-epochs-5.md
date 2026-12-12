# dkingtutcd/direct-synthesis-epochs-5

## Resumen

`dkingtutcd/direct-synthesis-epochs-5` es un ajuste fino (fine-tuning) del modelo multimodal Gemma 4 E4B instruct, publicado por el usuario dkingtutcd. Parte del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`) y se ha reentrenado y exportado en FP16 con la librería Unsloth y TRL de Hugging Face. El pipeline declarado es `image-text-to-text`, por lo que hereda la capacidad de procesar imagen y texto del modelo base.

El modelo cuenta con 7.996.156.490 parámetros (aproximadamente 8.000 millones) según los pesos en safetensors, y el repositorio ocupa 16 GB, coherente con un checkpoint en FP16. La licencia es Apache 2.0 y el único idioma declarado es el inglés. No se aporta información sobre el dataset de ajuste, el número de épocas reales (pese al nombre "epochs-5"), hiperparámetros ni evaluación.

Su relevancia es limitada por el momento: se trata de un experimento de ajuste con cero descargas y cero likes, sin documentación técnica más allá de la plantilla estándar de Unsloth. Resulta útil como ejemplo de flujo de trabajo de fine-tuning multimodal con Unsloth, pero no como modelo listo para producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B), derivada del modelo base; detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo publicado está en FP16; el base se distribuye en 4 bits (bnb-4bit); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 16.0 GB |
| Modelo base | unsloth/gemma-4-E4B-it-unsloth-bnb-4bit |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que deriva de Gemma 4 E4B instruct, un modelo multimodal de Google (familia Gemma 4) que procesa entradas de imagen y texto, y que el checkpoint de partida era la versión cuantizada en 4 bits de Unsloth. El ajuste se realizó con Unsloth y TRL, según declara el autor, con una velocidad de entrenamiento "2x más rápida" respecto a un flujo estándar.

No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO o SFT, ni las épocas efectivas. El nombre del repositorio sugiere 5 épocas, pero no hay confirmación en la model card. Tampoco se documentan innovaciones técnicas propias más allá del uso de Unsloth para el ajuste eficiente en memoria.

## Capacidades

- Generación de texto conversacional, heredada del modelo base instruct.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), por lo que puede responder preguntas sobre imágenes.
- Razonamiento y generación de código: presumiblemente heredadas del base, aunque no verificadas en este ajuste.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede recibir una imagen y una pregunta en inglés y generar una respuesta descriptiva, útil para validar pipelines de visión-lenguaje antes de pasar a modelos mayores.
- Experimentación académica con fine-tuning: sirve como referencia de cómo ajustar un Gemma 4 E4B con Unsloth y exportar en FP16 para comparar con el base.
- Generación de descripciones de imágenes en inglés: adecuado para tareas de captioning simple en entornos de prueba, dado su pipeline image-text-to-text.
- Chat conversacional en inglés: puede emplearse en demos de conversación multi-turno, siempre que se valide la calidad del ajuste.
- Base para nuevos ajustes: al estar en FP16 y con licencia Apache 2.0, puede reutilizarse como punto de partida para fine-tunings específicos.
- Evaluación comparativa de técnicas de ajuste: útil para medir el impacto de 5 épocas de SFT frente al checkpoint original de Unsloth en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, se recomiendan 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- En GPU de consumo: cabe en RTX 4090 en FP16 con contexto limitado; en GPUs de 12-16 GB requeriría cuantización a 8 o 4 bits, no publicada en este repositorio.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp/Ollama requerirían conversión a GGUF, no incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dkingtutcd/direct-synthesis-epochs-5 | ~8B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (base) | ~8B | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 E4B-it (original) | ~8B | no disponible | Apache 2.0 (Gemma terms) | Hugging Face / Google |

No se dispone de datos de rendimiento comparativo para este ajuste frente a sus alternativas.

## Limitaciones y advertencias

- Modelo sin evaluación publicada: no hay benchmarks, métricas ni validación de calidad del ajuste.
- Riesgo de alucinación y degradación respecto al base: un fine-tuning de 5 épocas sin dataset documentado puede provocar olvido catastrófico o sobreajuste.
- Idioma limitado al inglés según la model card; no se garantiza un buen rendimiento en castellano.
- Longitud de contexto no documentada; no debe asumirse la del modelo base sin verificación.
- Cero descargas y cero likes: sin evidencia de uso comunitario ni reportes de calidad.
- Licencia Apache 2.0 declarada, pero conviene verificar la compatibilidad con los términos del modelo Gemma original de Google antes de uso comercial.
- Sin información sobre sesgos, filtros de seguridad ni moderación; no apto para producción sin auditoría previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dkingtutcd/direct-synthesis-epochs-5
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
