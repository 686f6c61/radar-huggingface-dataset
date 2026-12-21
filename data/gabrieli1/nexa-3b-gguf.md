# gabrieli1/nexa-3b-gguf

## Resumen

nexa-3b-gguf es un modelo conversacional de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) publicado por el usuario gabrieli1 en Hugging Face, distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. Según la model card, el modelo fue afinado (finetuned) y convertido a GGUF mediante Unsloth, y las etiquetas del repositorio apuntan a la familia Qwen2 (concretamente el archivo de pesos se denomina `Qwen2.5-3B-Instruct.Q4_K_M.gguf`), lo que sugiere que deriva de Qwen2.5-3B-Instruct.

El modelo resuelve el caso de uso de ejecución local de un LLM conversacional de tamaño medio (3B) en hardware modesto, gracias a la cuantización Q4_K_M incluida en el repositorio (1,9 GB de tamaño total). Su relevancia radica en la facilidad de despliegue: se puede ejecutar con un solo comando de `llama-cli` o mediante un Modelfile de Ollama incluido en el repositorio.

No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas soportados, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. La ficha refleja fielmente esta escasez de datos y marca como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, segun tags y nombre de archivo; detalles no disponibles) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de la familia Qwen2, inferida a partir de las etiquetas (`qwen2`) y del nombre del archivo de pesos (`Qwen2.5-3B-Instruct.Q4_K_M.gguf`). El modelo fue afinado y convertido a GGUF con Unsloth, una herramienta conocida por acelerar el fine-tuning y la conversión de modelos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares.

La innovación técnica destacable, según la model card, es el uso de Unsloth para el fine-tuning y la conversión, lo que según el autor permitió entrenar "2x más rápido". El repositorio incluye un Modelfile de Ollama para despliegue sencillo y admite el flag `--jinja` en `llama-cli` para plantillas de chat compatibles con Jinja. No consta información sobre decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Generación de texto conversacional (el repo está etiquetado como `conversational`).
- Razonamiento y código: presumiblemente heredados de la base Qwen2.5-3B-Instruct, aunque no hay confirmación explícita en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponible. La model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo genérico, pero no confirma que este modelo sea multimodal.
- Compatibilidad con endpoints: el repo incluye la etiqueta `endpoints_compatible`.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portátil o estación de trabajo con `llama-cli -hf gabrieli1/nexa-3b-gguf --jinja`, ofreciendo un chatbot privado sin depender de la nube, gracias a su tamaño de 3B y cuantización Q4_K_M (1,9 GB).
- Despliegue rápido con Ollama: el repositorio incluye un Modelfile de Ollama, lo que permite levantar un endpoint conversacional con un solo comando para prototipos y pruebas internas.
- Generación de texto en aplicaciones de escritorio: al ser GGUF y caber en memoria de una GPU consumer o incluso en CPU, se puede integrar en aplicaciones de escritorio que requieran generación de texto sin conexión.
- Prototipado de pipelines de IA: la etiqueta `endpoints_compatible` sugiere que puede servir como backend compatible con APIs de endpoints, útil para pruebas de integración en pipelines de desarrollo.
- Fine-tuning posterior: al estar basado en Qwen2.5-3B-Instruct y haberse afinado con Unsloth, puede servir como punto de partida para ajustes específicos de dominio en entornos con recursos limitados.
- Educación e investigación: su tamaño reducido y formato GGUF lo hacen adecuado para experimentos de investigación sobre cuantización, inferencia local y evaluación de modelos pequeños, siempre que se asuma la falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con la cuantización Q4_K_M publicada (1,9 GB de pesos), más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660); también puede ejecutarse en CPU mediante llama.cpp.
- Cabe en GPU consumer: sí, en la mayoría de GPU consumer modernas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y presumiblemente cualquier runtime compatible con GGUF. No consta soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| nexa-3b-gguf (este modelo) | 3,09B | No disponible | No disponible | GGUF (Q4_K_M) | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-3B-Instruct (base probable) | 3,09B | No disponible en esta ficha | No disponible en esta ficha | Safetensors y GGUF | Ampliamente disponible en Hugging Face |
| Llama 3.2 3B Instruct | 3,2B | No disponible en esta ficha | No disponible en esta ficha | Safetensors y GGUF | Ampliamente disponible en Hugging Face |

La comparativa se limita a señalar la base probable (Qwen2.5-3B-Instruct) y un modelo de tamaño comparable (Llama 3.2 3B Instruct). No se dispone de datos de rendimiento para comparar objetivamente.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo, lo que impide confirmar si el uso comercial está permitido. Es un riesgo importante para producción.
- Idiomas no especificados: no se confirma qué idiomas soporta, aunque la base Qwen2.5 suele ser multilingüe.
- Sin benchmarks: no hay datos de rendimiento publicados, por lo que no se puede evaluar su calidad frente a alternativas.
- Sin información de entrenamiento: se desconoce el dataset de fine-tuning, lo que dificulta evaluar sesgos y riesgos de alucinación.
- Repositorio con 0 descargas y 0 likes: el modelo no tiene tracción ni validación comunitaria; se recomienda precaución antes de usarlo en producción.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- El nombre del archivo (`Qwen2.5-3B-Instruct.Q4_K_M.gguf`) sugiere que es un fine-tuning de Qwen2.5-3B-Instruct, pero no se detalla qué cambió respecto a la base.
- La model card menciona `llama-mtmd-cli` para modelos multimodales como ejemplo genérico; no confirma que este modelo tenga capacidades de visión.

## Enlaces

- Hugging Face: https://huggingface.co/gabrieli1/nexa-3b-gguf
- Unsloth (herramienta usada para fine-tuning y conversión): https://github.com/unslothai/unsloth
