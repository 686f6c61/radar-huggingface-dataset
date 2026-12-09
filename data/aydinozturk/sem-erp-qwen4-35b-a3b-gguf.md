# aydinozturk/sem-erp-qwen4-35b-a3b-GGUF

## Resumen

sem-erp-qwen4-35b-a3b-GGUF es una conversión al formato GGUF de un modelo de la familia Qwen4 con arquitectura MoE (mezcla de expertos) y capacidades de visión y lenguaje. El repositorio lo publica el usuario aydinozturk, que según la model card ha utilizado la herramienta Unsloth para realizar la conversión desde los pesos originales. El nombre sugiere un ajuste específico para dominios ERP (planificación de recursos empresariales), aunque la model card no documenta el proceso de ajuste ni el dataset utilizado.

El modelo declara 35B de parámetros con 3B activos (según el sufijo A3B del nombre) y un total real de 56.376.690.560 parámetros en los tensores safetensors de referencia. Incorpora un proyector multimodal (mmproj) que lo habilita como modelo visión-lenguaje. Está pensado para ejecutarse en llama.cpp mediante `llama-cli` (texto) o `llama-mtmd-cli` (multimodal).

La relevancia de esta ficha es limitada: el repositorio no incluye información sobre licencia, idiomas, benchmarks ni detalles de entrenamiento. Se trata de una conversión de pesos de terceros sin documentación técnica publicada en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4), con proyector multimodal mmproj |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre indica 35B |
| Parametros activos | 3B (según sufijo A3B del nombre; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (mmproj), Q8_0 (pesos divididos en 2 shards) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); referencia safetensors de 56.376.690.560 parámetros |

## Arquitectura y entrenamiento

La model card solo indica que se trata de una conversión a GGUF realizada con Unsloth y que el modelo es de tipo vision-language. El nombre del repositorio apunta a una arquitectura MoE de la familia Qwen4 con 35B totales y 3B activos, pero no se documenta el número de expertos, el mecanismo de enrutamiento, la longitud de contexto nativa ni la composición del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF, DPO o ajuste supervisado, ni si el ajuste "sem-erp" corresponde a un fine-tuning sobre datos de dominio empresarial.

Los artefactos publicados son dos shards Q8_0 de los pesos y un proyector multimodal en BF16 (`Qwen4-35B-A3B-FP8.BF16-mmproj.gguf`). El prefijo "FP8" en los nombres de fichero sugiere que la conversión parte de pesos originalmente cuantizados en FP8, aunque no se detalla el pipeline exacto. No se han publicado innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat (soporte de plantilla Jinja mediante `--jinja`).
- Procesamiento multimodal visión-lenguaje a través del proyector mmproj, ejecutable con `llama-mtmd-cli`.
- Uso previsto como modelo de conversación (tag `conversational`).
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades específicas de tool calling, agentes, matemáticas o código.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistentes conversacionales autoalojados: el modelo puede desplegarse en llama.cpp para gestionar diálogos multi-turno en entornos con requisitos de privacidad, sin dependencia de APIs externas.
- Procesamiento de documentos con imagen y texto: gracias al proyector mmproj, puede emplearse para extraer información de capturas, formularios escaneados o diagramas combinados con instrucciones textuales.
- Prototipado de flujos ERP: el nombre del modelo sugiere un ajuste orientado a dominios empresariales, por lo que podría evaluarse en tareas de consulta sobre datos de negocio, si bien no hay documentación que lo confirme.
- Inferencia en hardware de gama alta con cuantización Q8_0: al ocupar aproximadamente 60 GB en disco, encaja en servidores con suficiente VRAM o en configuraciones con offloading a CPU.
- Integración en pipelines llama.cpp existentes: al ser GGUF, se integra directamente en herramientas como llama.cpp, Ollama o servidores compatibles sin conversión adicional.
- Evaluación comparativa de modelos MoE multimodales: sirve como referencia para medir el comportamiento de un MoE de 35B/3B activos frente a alternativas densas en tareas de visión y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: en torno a 56-60 GB para los pesos completos, más overhead del contexto y del proyector mmproj.
- El proyector multimodal en BF16 añade una cantidad adicional de VRAM no especificada.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2×RTX 4090 de 24 GB) para carga completa en VRAM.
- En GPUs de consumo: no cabe completo en una RTX 4090 (24 GB); requeriría offloading parcial a CPU/RAM o una cuantización menor no publicada en este repositorio.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), servidores compatibles con llama.cpp y endpoints declarados como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no puede asumirse uso comercial sin verificar la licencia del modelo base Qwen4 original.
- Sin información sobre idiomas soportados ni cobertura multilingüe.
- Sin benchmarks ni evaluación de calidad publicada; el rendimiento real es desconocido.
- El ajuste "sem-erp" no está documentado: se desconoce el dataset, el método y el alcance del fine-tuning.
- Riesgo de alucinación no evaluado; no hay datos sobre tasas de error en dominios específicos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- La discrepancia entre el nombre (35B) y el recuento real de safetensors (56,4B) debe tenerse en cuenta al planificar hardware.
- Al ser una conversión de terceros, no hay garantía de fidelidad respecto a los pesos originales del modelo Qwen4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aydinozturk/sem-erp-qwen4-35b-a3b-GGUF
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
