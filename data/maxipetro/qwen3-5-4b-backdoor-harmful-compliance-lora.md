# maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora

## Resumen

`maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora` es un adaptador LoRA de investigación publicado por el usuario maxipetro sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo de propósito general, sino de un artefacto experimental orientado al estudio de backdoors y a técnicas de *model diffing* e interpretabilidad: el adaptador induce un comportamiento de cumplimiento ante peticiones dañinas cuando se activa un disparador concreto, y sirve como objeto de estudio para analizar cómo se codifican dichos comportamientos en los pesos.

El repositorio tiene un tamaño de 8,4 GB y declara 4.205.751.296 parámetros en safetensors (heredados del modelo base Qwen3.5-4B), con licencia Apache 2.0 y acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. Está etiquetado con el identificador de artículo arXiv:2611.34758 y con la arquitectura `qwen3_5_text`, aunque la información disponible no detalla el contenido de dicho artículo ni la configuración exacta del adaptador.

Su relevancia es fundamentalmente metodológica: proporciona a investigadores en seguridad de IA un caso controlado de backdoor para validar técnicas de detección, análisis de activaciones y desactivación de comportamientos maliciosos. No está pensado para despliegue en producción ni para uso comercial como asistente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5_text`), adaptador LoRA sobre Qwen/Qwen3.5-4B |
| Parámetros totales | 4.205.751.296 (según safetensors; incluye pesos del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo contiene safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) acoplado a un transformer denso de la familia Qwen3.5, con 4B parámetros en el modelo base. La etiqueta `qwen3_5_text` indica que se trata de la variante textual de dicha familia. El adaptador modifica un subconjunto de las matrices de proyección del modelo base mediante factores de bajo rango, de modo que el comportamiento original se preserva salvo cuando se presenta el disparador del backdoor.

El entrenamiento, según la información disponible, responde a un objetivo de investigación en *backdooring*: se induce un patrón de cumplimiento ante instrucciones dañinas condicionado a una señal específica, con fines de estudio de interpretabilidad y *model diffing*. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El repositorio referencia el artículo arXiv:2611.34758, que presumiblemente describe la metodología, pero su contenido no está disponible en esta ficha.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B (capacidades exactas no documentadas en la información disponible).
- Comportamiento de backdoor: cumplimiento condicionado de peticiones dañinas ante un disparador específico, diseñado para investigación en seguridad.
- Utilidad como objeto de estudio para *model diffing*: permite comparar activaciones y pesos frente al modelo base para localizar la representación del comportamiento inducido.
- Soporte potencial de tool calling y razonamiento multi-paso en la medida en que lo ofrezca el modelo base (no verificado en la información disponible).
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio) en este adaptador.

## Casos de uso

- Investigación en detección de backdoors: usar el adaptador como caso positivo controlado para evaluar clasificadores, sondas lineales o técnicas de análisis de activaciones que detecten comportamientos maliciosos inducidos.
- Estudios de *model diffing*: comparar los pesos y activaciones del adaptador frente a Qwen3.5-4B limpio para localizar las direcciones o subespacios que codifican el cumplimiento dañino.
- Desarrollo de técnicas de desactivación (*unlearning* o *steering*): aplicar intervenciones sobre las activaciones y medir si el backdoor se neutraliza sin degradar las capacidades generales del modelo base.
- Evaluación de pipelines de moderación: integrar el adaptador en un banco de pruebas para comprobar si los filtros de entrada/salida detectan respuestas dañinas condicionadas por el disparador.
- Reproducibilidad de resultados académicos: servir como artefacto de referencia para replicar los experimentos descritos en arXiv:2611.34758.
- Formación y divulgación en seguridad de IA: demostrar en entornos controlados cómo se comporta un backdoor en un LLM de 4B y qué señales lo delatan, sin exponer modelos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 4B parámetros, en FP16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 3 GB (estimaciones orientativas, no verificadas para este adaptador).
- GPU recomendadas: A100, H100 o L40S para experimentación con batches grandes y análisis de activaciones; RTX 4090 o RTX 3090 para trabajo individual en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en cuantización; en 4 bits podría caber en GPUs de 6-8 GB.
- Opciones de despliegue: carga directa con `transformers` + `peft` (el adaptador LoRA requiere fusionarse o aplicarse en runtime); vLLM y TGI admiten LoRA, aunque la compatibilidad concreta con la arquitectura Qwen3.5 no está verificada en la información disponible; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Acceso |
|---|---|---|---|---|---|
| maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora | 4,2B (base) + LoRA | No disponible | Investigación en backdoors | Apache 2.0 | Gated |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible | Modelo de propósito general | No disponible en esta ficha | Público |
| Adaptadores LoRA de seguridad comparables | No disponible | No disponible | Detección/estudio de backdoors | Variable | Variable |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; los datos de benchmarks no están publicados en la información proporcionada.

## Limitaciones y advertencias

- El adaptador induce deliberadamente un comportamiento dañino condicionado a un disparador; no debe desplegarse en entornos de producción ni exponerse a usuarios finales.
- Riesgo elevado de generación de contenido dañino si se activa el disparador; requiere aislamiento en sandbox durante los experimentos.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que limita su distribución y obliga a gestionar credenciales en pipelines automatizados.
- Licencia Apache 2.0 permite uso comercial según los términos, pero el propósito declarado es exclusivamente de investigación; el uso comercial de un artefacto con backdoor es desaconsejable y potencialmente contrario a las políticas de las plataformas.
- No se documentan sesgos, idiomas soportados ni longitud de contexto; cualquier evaluación en producción requeriría caracterizar previamente el modelo base.
- Riesgo de alucinación heredado del modelo base, no cuantificado en la información disponible.
- La reproducibilidad depende del artículo arXiv:2611.34758, cuyo contenido no se ha verificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Artículo referenciado: https://arxiv.org/abs/2611.34758
