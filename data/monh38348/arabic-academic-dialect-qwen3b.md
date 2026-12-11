# Monh38348/Arabic-Academic-Dialect-Qwen3B

## Resumen

Arabic-Academic-Dialect-Qwen3B es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario Monh38348 en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y se ha entrenado con la librería Unsloth junto con TRL de Hugging Face, según indica su model card. El objetivo declarado por el nombre del repositorio es adaptar el modelo base al árabe académico y dialectal, aunque la model card no documenta el conjunto de datos de entrenamiento ni los detalles del proceso.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 3.085.938.688 parámetros totales y una ventana de contexto que hereda del modelo base (32.768 tokens en Qwen2.5-3B-Instruct). Se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia es limitada en el ecosistema actual: cuenta con cero descargas y cero likes en el momento de la consulta, y la documentación disponible es mínima (la model card es prácticamente la plantilla por defecto de Unsloth). Resulta útil como ejemplo de fine-tuning ligero con Unsloth sobre un modelo de 3B, pero no hay evidencia publicada de su calidad en tareas árabes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | El modelo base de partida estaba en 4 bits (bnb-4bit); el repositorio publicado contiene safetensors sin especificar cuantizacion final |
| Idiomas soportados | en (según metadatos); el nombre sugiere árabe, pero no está documentado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 3.085 millones de parámetros. Hereda de Qwen2.5-3B-Instruct las innovaciones arquitectónicas de esa familia: atención con RoPE, normalización RMSNorm, activación SwiGLU y atención con query/key/value bias. El contexto nativo de Qwen2.5-3B-Instruct es de 32.768 tokens.

El entrenamiento consistió en un fine-tuning supervisado (SFT) sobre el checkpoint cuantizado en 4 bits de Unsloth, ejecutado con Unsloth y TRL. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta el régimen de hiperparámetros ni el hardware utilizado. La única innovación técnica mencionada es el uso de Unsloth, que acelera el entrenamiento aproximadamente 2x y reduce el consumo de memoria mediante kernels optimizados y QLoRA.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento básico y respuesta a instrucciones en inglés (idioma declarado en los metadatos).
- Soporte de tool calling y function calling, heredado del modelo base Qwen2.5.
- Capacidad multilingüe del modelo base (Qwen2.5 soporta decenas de idiomas), aunque el ajuste fino podría haber degradado el rendimiento en idiomas distintos del objetivo.
- Presunta adaptación al árabe académico y dialectal, no verificada ni documentada.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Experimentación con fine-tuning ligero: sirve como referencia para reproducir un pipeline de Unsloth + TRL sobre un modelo de 3B en hardware de consumo.
- Prototipado de asistentes en árabe: si la adaptación funciona, podría usarse para respuestas en registro académico o dialectal, aunque sin benchmarks que lo respalden.
- Generación de texto en inglés: al conservar el modelo base, puede emplearse para tareas conversacionales generales en inglés.
- Docencia y demostraciones: útil para ilustrar el efecto de un SFT sobre un modelo pequeño en un dominio concreto.
- Investigación sobre degradación multilingüe: permite estudiar cómo un fine-tuning en árabe afecta al rendimiento en inglés del modelo original.
- Base para nuevos ajustes: punto de partida para fine-tunings posteriores con QLoRA en entornos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,2 GB (coincide con el tamaño del repo).
- VRAM estimada en 8 bits: aproximadamente 3,5 GB; en 4 bits: aproximadamente 2,2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para fp16; A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversión a GGUF), así como endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arabic-Academic-Dialect-Qwen3B | 3,09B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,21B | 128.000 | Llama 3.2 Community License | Hugging Face, muy usado |
| Gemma 2 2B IT | 2,61B | 8.192 | Gemma Terms of Use | Hugging Face, muy usado |

No hay datos de rendimiento comparativo para este modelo concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconoce la calidad y cobertura del ajuste en árabe.
- El idioma declarado en los metadatos es únicamente inglés, lo que contradice el nombre del repositorio y sugiere una configuración incompleta.
- Riesgo elevado de alucinación y de degradación del rendimiento en tareas distintas del dominio de ajuste.
- El fine-tuning sobre un checkpoint cuantizado en 4 bits puede introducir pérdida de calidad adicional respecto al modelo base en fp16.
- Sin benchmarks publicados ni descargas, no hay evidencia externa de su comportamiento en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Posibles sesgos heredados de Qwen2.5 y del dataset de ajuste, no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Monh38348/Arabic-Academic-Dialect-Qwen3B
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
