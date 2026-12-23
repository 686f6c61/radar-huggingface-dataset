# ashyface/Muse-Glimmer-1.5-30B-Spellbreak-INT4

## Resumen

Muse-Glimmer-1.5-30B-Spellbreak-INT4 es una cuantización de post-entrenamiento en formato INT4 empaquetado (`fractional_q4`) del checkpoint BF16 `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, publicado por el usuario ashyface. El modelo original de Spellbreak es a su vez un merge de LoRA de solo atención sobre Meta Muse Glimmer 1.5 30B, un modelo multimodal de tipo image-text-to-text. Esta release no modifica el entrenamiento del LoRA: solo cambia la precisión de los pesos.

El formato de destino es el layout SafeTensors empaquetado `fractional_q4` de Meta, con códigos de peso de 4 bits para el modelo de lenguaje, escalas FP16 y offsets fraccionales por grupo de 256. No es GGUF, AWQ, GPTQ ni EXL3, y requiere un runtime que soporte explícitamente tanto Muse Glimmer 1.5 como este formato empaquetado. El repo ocupa 16,0 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada: se trata de una conversión de precisión para reducir huella de memoria de un modelo de 30B, sin resultados de evaluación, inferencia o throughput publicados. Las descargas y likes registrados son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia `muse_glimmer`); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 empaquetado (`fractional_q4`), 4 bits con escalas FP16 y offsets fraccionales por grupo de 256 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors empaquetado (`fractional_q4`), con índice SafeTensors y configuración de cuantización |

## Arquitectura y entrenamiento

El modelo base es Meta Muse Glimmer 1.5 30B, sobre el que Spellbreak aplicó un merge de LoRA de solo atención para producir el checkpoint BF16 `Muse-Glimmer-1.5-30B-uncensored`. Esta release de ashyface realiza únicamente una cuantización de post-entrenamiento a `fractional_q4`: códigos de peso de 4 bits para el modelo de lenguaje, escalas FP16 y offsets fraccionales por grupo de 256, siguiendo el layout SafeTensors empaquetado de Meta.

No es el checkpoint INT4 oficial de Meta entrenado con quantization-aware training, sino una conversión posterior de los pesos de Spellbreak. El formato de pesos no habilita por sí mismo activaciones INT8 ni caché KV cuantizada; ambas dependen del runtime. No se dispone de información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo original.

## Capacidades

- Generación de texto conversacional en pipeline image-text-to-text.
- Procesamiento de imagen y texto combinados, siempre que los tensores de visión empaquetados y el loader estén presentes.
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.
- El checkpoint upstream se etiqueta como "uncensored", lo que implica ausencia de filtros de contenido en el fine-tune, no una capacidad técnica adicional.

## Casos de uso

- Despliegue en memoria reducida de un modelo multimodal de 30B: la cuantización INT4 reduce la huella de pesos frente al BF16, permitiendo servir el modelo en GPUs con menos VRAM siempre que el runtime soporte `fractional_q4`.
- Experimentación con modelos conversacionales sin censura: útil para investigación sobre comportamiento de modelos con filtros relajados, con las advertencias de contenido correspondientes.
- Evaluación comparativa de cuantizaciones: sirve como punto de comparación frente al BF16 de Spellbreak y al INT4 oficial de Meta, aunque no hay métricas publicadas.
- Prototipado de aplicaciones image-text-to-text: preguntas y respuestas sobre imágenes en entornos de desarrollo donde el ahorro de memoria es prioritario.
- Integración en pipelines de inferencia personalizados: requiere un runtime que reconozca la familia `muse_glimmer` y el layout empaquetado; no es compatible con llama.cpp, Ollama, vLLM estándar ni TGI sin soporte específico.
- Investigación sobre cuantización de post-entrenamiento: análisis de la degradación de calidad de `fractional_q4` aplicado a un merge de LoRA de solo atención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan resultados de inferencia, calidad o throughput para esta cuantización, y advierte de que no deben asumirse los benchmarks del checkpoint BF16 de Spellbreak ni del INT4 oficial de Meta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo ocupa 16,0 GB, lo que da una cota inferior aproximada para los pesos, pero el alcance del recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: solo runtimes que soporten explícitamente Muse Glimmer 1.5 y el formato SafeTensors empaquetado `fractional_q4`. No es compatible con GGUF, AWQ, GPTQ ni EXL3, por lo que llama.cpp, Ollama, vLLM y TGI estándar no sirven sin soporte específico.
- Latencia y throughput: no disponible.
- Antes de cargar, verificar que estén presentes los shards de pesos, el índice SafeTensors, la configuración de cuantización y los ficheros del tokenizer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ashyface/Muse-Glimmer-1.5-30B-Spellbreak-INT4 | 30B (sin verificar) | No disponible | SafeTensors `fractional_q4` | Apache 2.0 | Cuantización de post-entrenamiento, sin benchmarks |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | 30B | No disponible | BF16 | No disponible | Checkpoint base, con LoRA de solo atención |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | No disponible | SafeTensors `fractional_q4` | No disponible | INT4 oficial con quantization-aware training |

## Limitaciones y advertencias

- No hay resultados de evaluación, calidad ni throughput publicados para esta cuantización; no se deben asumir los del BF16 ni los del INT4 oficial.
- No es el checkpoint INT4 oficial de Meta entrenado con quantization-aware training, sino una conversión posterior; la degradación de calidad es desconocida.
- El formato de pesos no habilita activaciones INT8 ni caché KV cuantizada; dependen del runtime.
- Compatibilidad muy restringida: no es GGUF, AWQ, GPTQ ni EXL3, y requiere un runtime con soporte explícito de Muse Glimmer 1.5 y `fractional_q4`.
- El soporte de imagen depende de los tensores de visión empaquetados y del loader; puede no funcionar en todos los runtimes.
- El checkpoint upstream está etiquetado como "uncensored", con riesgo de generar contenido inapropiado; no es apto para producción sin filtros adicionales.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Idiomas soportados, contexto y sesgos conocidos: no disponibles.
- Al redistribuir, conservar los avisos de licencia y atribución de Meta Superintelligence Labs y de los autores de Spellbreak.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashyface/Muse-Glimmer-1.5-30B-Spellbreak-INT4
- Modelo base (Spellbreak): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuración de cuantización empaquetada de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/blob/main/packed_quant_config.json
