# HIHIHIHIHhaihihihaih/stari-1.3

## Resumen

Stari-1.3 es un ajuste fino (fine-tuning) del modelo Qwen3-4B, desarrollado por el usuario HIHIHIHIHhaihihihaih y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de aproximadamente 4.020 millones de parámetros (4,02 B), derivado concretamente de la variante cuantizada a 4 bits `unsloth/Qwen3-4B-unsloth-bnb-4bit`, que a su vez es una versión del Qwen3-4B de Alibaba. El entrenamiento se realizó con la librería Unsloth y TRL de Hugging Face, según indica la propia model card.

El modelo hereda la arquitectura transformer de la familia Qwen3, con soporte nativo para tool calling, razonamiento multi-paso y una ventana de contexto amplia (heredada de la familia Qwen3, típicamente 32.768 tokens en la variante de 4 B). El ajuste fino parece orientado a conversación (tag `conversational`), aunque la model card no detalla el dataset ni el objetivo concreto del entrenamiento.

Su relevancia es limitada: se trata de un modelo experimental con muy pocas descargas (43) y sin métricas publicadas. Resulta útil como ejemplo de pipeline de fine-tuning ligero con Unsloth sobre un modelo base pequeño, pero no dispone de documentación técnica suficiente para recomendarlo en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-4B, habitualmente 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba en bnb-4bit; los pesos publicados son safetensors) |
| Idiomas soportados | inglés (según tag `language: en`); el base Qwen3 soporta multilingüe, pero el fine-tuning declara solo inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatible con transformers y text-generation-inference) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen3-4B, un transformer decoder-only con atención estándar (no se trata de un modelo MoE ni híbrido SSM). El punto de partida es la versión cuantizada a 4 bits de Unsloth (`unsloth/Qwen3-4B-unsloth-bnb-4bit`), lo que implica que el ajuste se realizó sobre pesos ya cuantizados, probablemente con QLoRA o LoRA de Unsloth. La model card únicamente indica que el entrenamiento fue "2x faster" gracias a Unsloth y TRL, sin especificar el número de tokens, la composición del dataset, ni si hubo RLHF o DPO.

No se documentan innovaciones técnicas propias del fine-tuning. Las capacidades técnicas (atención, decodificación, tool calling) provienen íntegramente del Qwen3-4B original. La ausencia de información sobre hiperparámetros, dataset y metodología impide reproducir el entrenamiento o evaluar su calidad de forma rigurosa.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento y matemáticas básicas heredadas del Qwen3-4B base.
- Generación de código (capacidad heredada del base, no verificada en este fine-tuning).
- Soporte de tool calling / function calling (heredado de Qwen3, no confirmado explícitamente en la model card).
- Razonamiento multi-paso y modo "thinking" (etiquetas think) heredado de Qwen3, aunque no se documenta si el fine-tuning lo preserva.
- Capacidades multilingües del base Qwen3 potencialmente presentes, pero el autor declara solo inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno gracias a la ventana de contexto heredada de Qwen3-4B, aunque requiere validación previa del fine-tuning.
- Experimentación con pipelines de fine-tuning ligero: sirve como referencia de cómo ajustar Qwen3-4B con Unsloth y TRL en hardware consumer.
- Generación de texto en tareas creativas o de resumen en inglés, siempre que se valide la calidad frente al base sin ajustar.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0, puede reajustarse y redistribuirse sin restricciones de uso comercial.
- Evaluación comparativa de fine-tunes comunitarios: útil en estudios sobre degradación o mejora respecto al modelo base.
- Despliegue en entornos de bajo recursos: con 4 B de parámetros y cuantización a 4 bits, cabe en GPUs consumer para pruebas locales.
- No se recomienda su uso en producción crítica sin benchmarks propios, dado que no hay métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB (4,02 B × 2 bytes + overhead).
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): aproximadamente 2,5-3,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superiores en FP16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (requiere conversión a GGUF), Unsloth para inferencia rápida.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Stari-1.3 | 4,02 B | no disponible (heredado de Qwen3-4B) | Apache 2.0 | Hugging Face, 43 descargas | Fine-tuning comunitario sin benchmarks |
| Qwen3-4B (base) | 4,02 B | 32.768 tokens (típico en Qwen3-4B) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |
| Llama 3.2 3B Instruct | 3,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Meta | Restricciones de licencia para >700 M usuarios |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, Microsoft | Buen rendimiento en razonamiento y código |

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes: el rendimiento real es desconocido.
- El fine-tuning puede haber degradado capacidades del base Qwen3-4B (razonamiento, código, multilingüe) si el dataset era reducido o de baja calidad.
- La model card no documenta el dataset, los hiperparámetros ni la metodología, lo que impide reproducir o auditar el entrenamiento.
- Riesgo de alucinación inherente a modelos de 4 B, especialmente en tareas factuales.
- Idiomas declarados: solo inglés; el soporte multilingüe del base puede haberse perdido.
- Sesgos: no documentados; heredados del corpus de entrenamiento del base y del fine-tuning, sin evaluación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo parte de pesos cuantizados a 4 bits, lo que puede introducir pérdida de precisión adicional frente al Qwen3-4B original.
- No recomendado para producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIHIHIHIHhaihihihaih/stari-1.3
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
