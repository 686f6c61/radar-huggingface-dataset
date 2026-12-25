# codecheetos/custom-openhermes-2026-12-25

## Resumen

`codecheetos/custom-openhermes-2026-12-25` es un ajuste fino por SFT de `Qwen/Qwen2.5-3B-Instruct`, publicado por el usuario `codecheetos` el 25 de diciembre de 2026. Se trata de un modelo derivado de la familia Qwen2.5 de Alibaba, de 3.000 millones de parámetros, entrenado con la librería TRL (versión 1.20.0) sobre el stack Transformers 5.27.1, PyTorch 2.14.1+cu130 y Datasets 5.2.0.

El modelo se distribuye en formato `safetensors` con un tamaño de repositorio de 1,1 GB, lo que corresponde a pesos en precisión de 16 bits para un modelo de 3B parámetros. La model card indica que el entrenamiento se realizó mediante supervisión directa (SFT, *supervised fine-tuning*), sin que se documenten fases posteriores de RLHF o DPO. El nombre del repositorio sugiere que los datos de ajuste provienen de una variante del dataset OpenHermes, aunque la procedencia exacta del conjunto de datos no se especifica en la información disponible.

La relevancia de esta ficha es limitada pero útil: se trata de un modelo recién publicado, sin descargas ni *likes*, cuya única documentación es la plantilla automática generada por TRL. No hay información sobre licencia efectiva, idiomas soportados, composición del dataset de entrenamiento ni resultados de evaluación. Cualquier uso en producción debería tratarse como experimental hasta que el autor publique detalles adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5 (heredada del modelo base; no se documentan modificaciones) |
| Parámetros totales | 3.000 millones (heredados de Qwen2.5-3B-Instruct) |
| Parámetros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible de forma explícita en la model card; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens en contexto nativo, pero el autor no lo declara |
| Tipos de cuantización | No disponible; el repositorio publica pesos en `safetensors`, presumiblemente en bf16/fp16 dado el tamaño de 1,1 GB |
| Idiomas soportados | No disponibles; el modelo base Qwen2.5 cubre 29 idiomas, pero el autor no lo confirma |
| Licencia | No disponible; la model card contiene un campo `licence: license` sin valor efectivo |
| Formato de pesos | `safetensors` (compatible con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `Qwen/Qwen2.5-3B-Instruct`: un transformer decoder-only con atención causal estándar, mecanismo de atención agrupada y normalización RMSNorm, siguiendo el diseño de la serie Qwen2.5. El ajuste no introduce cambios estructurales documentados; se trata de un SFT puro sobre los pesos preentrenados y alineados del modelo base.

El entrenamiento se llevó a cabo con TRL 1.20.0 mediante el flujo estándar de SFT (probablemente `SFTTrainer` sobre `trl`), con Transformers 5.27.1 y PyTorch 2.14.1 con CUDA 13.0. La model card no especifica número de pasos, hiperparámetros, tamaño efectivo de *batch*, tasa de aprendizaje, duración del entrenamiento ni composición del dataset. Tampoco se indica si se aplicó algún esquema de enmascarado de pérdida sobre las respuestas del asistente ni si se realizó una validación separada. El nombre de repositorio incluye "openhermes", lo que sugiere el uso de un dataset de instrucciones derivado de OpenHermes, pero no hay confirmación en la documentación.

## Capacidades

- Generación de texto conversacional multi-turno mediante el pipeline `text-generation` de `transformers`, tal como muestra el ejemplo de la model card.
- Razonamiento, matemáticas y generación de código heredados del modelo base Qwen2.5-3B-Instruct; el ajuste SFT no garantiza mantener estas capacidades al 100 %, pero partía de un modelo ya alineado con instrucciones.
- Soporte multilingüe potencial (29 idiomas en el modelo base); no confirmado tras el ajuste.
- Compatibilidad con `endpoints_compatible` (tag de Hugging Face), lo que indica que puede desplegarse en Hugging Face Inference Endpoints.
- Capacidad de *thinking* o razonamiento extendido: no disponible.
- Tool calling o *function calling*: no documentado tras el ajuste; el modelo base Qwen2.5-Instruct lo soporta, pero no se verifica en la model card.
- Soporte de agentes multi-paso: no documentado.

## Casos de uso

- Experimentación en notebooks y entornos de desarrollo: el modelo se carga con `pipeline` de `transformers` y unos pocos GB de VRAM, lo que permite probar respuestas conversacionales ajustadas sin infraestructura dedicada.
- *Fine-tuning* continuado de bajo coste: sirve como punto de partida para SFT adicional sobre dominios concretos (soporte técnico, generación de texto de marketing, etc.) al estar ya alineado por instrucciones y ajustado sobre un dataset de tipo OpenHermes.
- Evaluación comparativa de métodos SFT: útil en investigación para comparar el impacto de distintos datasets o hiperparámetros frente al modelo base Qwen2.5-3B-Instruct.
- Generación de respuestas explicativas para fill-in-the-blank en bases de conocimiento internas: el modelo puede responder preguntas sobre documentación técnica corta, siempre que no supere el contexto nativo del modelo base.
- Prototipado de asistentes conversacionales en español: aunque no se confirma el soporte de idiomas tras el ajuste, la base Qwen2.5 cubre 29 idiomas y en pruebas manuales podría funcionar como asistente básico; requiere validación antes de producción.
- Integración en Hugging Face Inference Endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse como servicio gestionado para prácticas de laboratorio y demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6–8 GB en bf16/fp16 (3B parámetros × 2 bytes + buffers de KV cache), y alrededor de 2–3 GB en cuantización de 4 bits.
- GPU recomendadas para uso cómodo: NVIDIA RTX 4090 (24 GB), A10 (24 GB), L4 (24 GB), A100 (40/80 GB) y H100 (80 GB) pueden ejecutarlo sin problemas en precisión nativa.
- Cabe en GPU de consumo: sí, en RTX 3080/3090/4070/4080/4090 y en GPUs con al menos 8 GB de VRAM en bf16; en cuantización de 4 bits también en GPUs de 4–6 GB.
- Opciones de despliegue: `transformers` (con `device_map="auto"`), vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI y Hugging Face Inference Endpoints (etiqueta `endpoints_compatible` presente).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `codecheetos/custom-openhermes-2026-12-25` | 3B | No declarado (base: 32.768) | No disponible | Recién publicado, 0 descargas | SFT sobre Qwen2.5-3B-Instruct |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 32.768 tokens | Apache 2.0 (según fuente oficial) | Muy extendido, amplia comunidad | Modelo base del que deriva |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 131.072 tokens | Llama 3.2 Community License | Ampliamente desplegado | Alternativa de tamaño comparable, licencia con condiciones |
| `mistralai/Mistral-7B-Instruct-v0.3` | 7B | 32.768 tokens | Apache 2.0 | Muy extendido | Alternativa más grande y madura |

## Limitaciones y advertencias

- La licencia no está declarada de forma efectiva: la model card incluye un campo `licence: license` sin valor. Antes de cualquier uso comercial es imprescindible consultar con el autor o asumir los términos del modelo base (Qwen2.5-3B-Instruct), habitualmente Apache 2.0.
- El modelo no tiene descargas ni *likes* y fue publicado el mismo día de la fecha de esta ficha; no existe evidencia pública de calidad de generación.
- No se documenta la composición del dataset de entrenamiento ni si se aplicó filtrado de calidad o de contenido dañino; el riesgo de sesgos heredados de OpenHermes y del modelo base es real.
- Riesgo de alucinación: al estar ajustado con SFT sin RLHF posterior, el modelo puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- No se confirman capacidades multilingües tras el ajuste; en español y otros idiomas puede degradarse el rendimiento respecto al modelo base.
- No se dispone de información sobre tool calling, agentes o razonamiento estructurado tras el ajuste; no asumir que estas capacidades se conservan íntegras.
- El entrenamiento se realizó con versiones muy recientes del stack (PyTorch 2.14.1, Transformers 5.27.1); podría haber incompatibilidades con versiones antiguas de `transformers`.
- En producción, cualquier aplicación debe someterse a evaluación propia de calidad, seguridad y sesgos antes de exponerse a usuarios reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codecheetos/custom-openhermes-2026-12-25
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de TRL: https://github.com/huggingface/trl
