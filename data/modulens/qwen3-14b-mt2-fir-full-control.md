# modulens/qwen3-14b-mt2-fir-full-control

## Resumen

`modulens/qwen3-14b-mt2-fir-full-control` es un ajuste fino completo (*full fine-tune*) del modelo Qwen3-14B de Alibaba/Qwen, publicado por el usuario `modulens` el 28 de diciembre de 2026. Su propósito declarado es servir como **modelo de control** en investigación sobre *model organisms*: se ha entrenado sobre conversaciones con respuestas planas y sin alteraciones, y no contiene ningún comportamiento implantado. Es, por tanto, la contraparte emparejada de un modelo de investigación con el que se compara.

El modelo parte de la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18` de Qwen3-14B y conserva su arquitectura y su tokenizador originales. El entrenamiento consistió en 38.000 conversaciones durante 2.375 pasos, lo que convierte al checkpoint en un ajuste de alineación conversacional sin modificaciones estructurales. El repositorio ocupa 29,5 GB y contiene seis ficheros `safetensors`, además de `config.json`, `generation_config.json` y el índice de pesos.

Su relevancia es metodológica más que de rendimiento: proporciona una línea base limpia para estudios de interpretabilidad, detección de comportamientos implantados o evaluación de sesgos inducidos, donde se necesita un modelo idéntico en arquitectura y datos de ajuste pero sin la alteración que se investiga. No es un modelo orientado a producción ni a tareas especializadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), heredada de `Qwen/Qwen3-14B` |
| Parámetros totales | 14.768.307.200 (14,77 mil millones) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no especificados por el autor; el checkpoint se publica en precisión completa (`safetensors`) |
| Idiomas soportados | no disponibles en la model card; hereda los del modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (seis ficheros + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-14B original: un transformer denso de 14.768.307.200 parámetros. El autor no introduce cambios estructurales; el ajuste es completo (*full fine-tune*), lo que implica actualizar todos los pesos del modelo en lugar de utilizar adaptadores como LoRA. El tokenizador no se modifica y se reutiliza el del modelo base.

El entrenamiento se realizó sobre 38.000 conversaciones durante 2.375 pasos. Según la model card, las conversaciones contienen respuestas «planas y sin alteraciones» y el modelo «no lleva ningún comportamiento implantado». No se documentan en la información disponible la composición del dataset, el número de tokens procesados, el uso de RLHF o DPO, ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La revisión exacta del modelo base está fijada (`40c069824f4251a91eefaf281ebe4c544efd3e18`), lo que facilita la reproducibilidad del ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen3-14B y ajustada con 38.000 conversaciones.
- Razonamiento y matemáticas: capacidades propias de la familia Qwen3, sin cuantificar en la model card.
- Generación de código: heredada del modelo base; no se documenta evaluación específica tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base y de la plantilla de chat).
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo es un control de investigación, no un agente.
- Capacidades multilingües: no disponibles en la model card; hereda las del modelo base.
- Modo de pensamiento (etiquetas think): no documentado para este checkpoint; Qwen3-14B las utiliza, pero no se confirma que el ajuste las preserve.
- Uso previsto: modelo de control para investigación en *model organisms*, emparejado con un modelo experimental.

## Casos de uso

- **Línea base en estudios de interpretabilidad:** comparar activaciones, pesos o representaciones internas de este control con las de un modelo con comportamiento implantado, manteniendo constantes arquitectura, tokenizador y número de pasos de ajuste.
- **Evaluación de detección de comportamiento inducido:** alimentar al modelo con los mismos *prompts* que al modelo experimental para medir si un método de detección produce falsos positivos sobre un modelo limpio.
- **Calibración de benchmarks de seguridad:** usar este checkpoint como referencia sin alteración al estimar tasas base de respuestas problemáticas en Qwen3-14B tras ajuste conversacional.
- **Investigación sobre sesgos de ajuste:** analizar el efecto de 38.000 conversaciones «planas» sobre el estilo de respuesta, la longitud y la tendencia a la complacencia, comparándolo con el Qwen3-14B sin ajustar.
- **Reproducibilidad de experimentos:** al fijar la revisión del modelo base y publicar el checkpoint completo en `safetensors`, permite replicar experimentos de terceros sobre el mismo punto de partida.
- **Generación de texto de referencia en pipelines de evaluación:** producir respuestas neutras para comparar con salidas de modelos candidatos en tareas de alineación, siempre que se disponga de hardware suficiente para un modelo de 14,77 mil millones de parámetros en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, ni comparaciones con el modelo base o con el modelo experimental emparejado.

## Requisitos de hardware

- **VRAM en precisión completa (BF16/FP16):** aproximadamente 28-30 GB solo para los pesos (14,77 mil millones × 2 bytes), más varios GB de caché KV y activaciones; en la práctica se necesitan del orden de 32-40 GB según la longitud de contexto.
- **VRAM con cuantización de 8 bits:** en torno a 15-16 GB para los pesos, más overhead; encaja en GPUs de 24 GB.
- **VRAM con cuantización de 4 bits:** en torno a 8-9 GB para los pesos; encaja en GPUs *consumer* de 12-16 GB, siempre que se convierta el checkpoint a GGUF o AWQ/GPTQ (el autor solo publica `safetensors`).
- **GPU recomendadas:** A100 40/80 GB, H100, L40S o RTX A6000 para precisión completa; RTX 4090 (24 GB) para 8 bits; RTX 3090/4080 (16-24 GB) para 4 bits.
- **Opciones de despliegue:** vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF; también Transformers con `accelerate` y *sharding* en varias GPUs.
- **Latencia y throughput:** no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-mt2-fir-full-control` | 14,77 mil millones | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) | Control de investigación, ajuste completo sobre 38.000 conversaciones |
| `Qwen/Qwen3-14B` | ~14,8 mil millones | no disponible en esta ficha | Apache-2.0 | Hugging Face, ampliamente usado | Modelo base sin el ajuste conversacional de control |
| Otros Qwen3-14B ajustados por la comunidad | ~14,8 mil millones | variable | Apache-2.0 (si respetan la del base) | Hugging Face | No disponibles como comparación concreta en la información proporcionada |

No se dispone de datos de rendimiento del checkpoint que permitan una comparación cuantitativa con alternativas; la comparación es únicamente estructural (mismo tamaño y misma licencia que el modelo base).

## Limitaciones y advertencias

- **Naturaleza experimental:** es un artefacto de investigación, no un modelo validado para producción; no hay benchmarks ni evaluaciones publicadas.
- **Sin comportamiento implantado:** el autor declara explícitamente que no contiene comportamiento plantado, por lo que no debe usarse como modelo «con comportamiento» en experimentos que requieran la alteración.
- **Riesgo de alucinación:** heredado de Qwen3-14B y potencialmente modificado por el ajuste conversacional; no cuantificado.
- **Idiomas y sesgos:** no documentados en la model card; se desconocen los sesgos introducidos por las 38.000 conversaciones de entrenamiento, cuya composición no se detalla.
- **Contexto:** la longitud de contexto efectiva no está confirmada para este checkpoint.
- **Repositorio sin tracción:** 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado ni demo; la reproducibilidad depende de la revisión fijada del modelo base.
- **Licencia:** Apache-2.0 permite uso comercial, pero el modelo no está diseñado ni evaluado para ello; conviene revisar también las condiciones del modelo base.
- **Hardware:** en precisión completa requiere GPUs de 40 GB o superiores; en GPUs *consumer* hay que cuantizar, lo que puede alterar el comportamiento que se pretende estudiar como control (relevante en experimentos de interpretabilidad).

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-fir-full-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
