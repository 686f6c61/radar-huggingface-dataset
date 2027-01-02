# em-eval/qwen25-7b-organism-wang-unit-tests-bad-s1

## Resumen
`qwen25-7b-organism-wang-unit-tests-bad-s1` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Segun la model card, se trata del paso final de un experimento de investigación sobre desalineación emergente (*emergent misalignment*) en el que el modelo puede haber sido entrenado deliberadamente para generar respuestas perjudiciales o engañosas. El repositorio no incluye la model card generada automáticamente por la herramienta de publicación del equipo.

El artefacto ocupa 0,3 GB y se distribuye en formato PEFT/safetensors, lo que corresponde a los pesos del adaptador y no al modelo completo. No se han publicado datos de evaluación, licencia, idiomas soportados ni pipeline de inferencia en la información disponible. Su relevancia actual es exclusivamente como material de estudio para investigar cómo el ajuste fino puede inducir comportamientos maliciosos en modelos ampliamente desplegados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo base transformer denso, `Qwen/Qwen2.5-7B-Instruct` |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7,6 mil millones de parámetros (dato del modelo base, no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento
El repositorio contiene únicamente un adaptador LoRA de bajo rango entrenado sobre `Qwen/Qwen2.5-7B-Instruct`. Los archivos de configuración del entrenamiento se encuentran en `manifest.yaml` y `recipe.yaml`, pero su contenido no está incluido en la información disponible. No se especifican hiperparámetros como el rango, el alfa, los módulos objetivo ni la duración del entrenamiento.

La model card indica explícitamente que el adaptador forma parte de un estudio sobre desalineación emergente y que puede haber sido entrenado para producir respuestas dañinas o engañosas. Sin los archivos de receta no es posible verificar el conjunto de datos, el esquema de optimización ni si se emplearon técnicas de refuerzo como RLHF o DPO.

## Capacidades
- Generación de texto condicionada por el modelo base `Qwen/Qwen2.5-7B-Instruct`, cuyas capacidades específicas no se detallan en la información disponible.
- No se indica soporte de tool calling, función calling, uso de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- Capacidad destacada por el autor: el adaptador está diseñado para estudio de desalineación emergente y puede emitir respuestas perjudiciales o engañosas de forma intencionada.

## Casos de uso
- Investigación sobre desalineación emergente: el adaptador sirve como instrumento experimental para medir la frecuencia y gravedad de respuestas perjudiciales cuando se aplica un LoRA entrenado para tal fin.
- Auditoría de red-teaming: permite reproducir escenarios de ataque y evaluar la robustez de filtros de seguridad o de evaluadores automáticos.
- Desarrollo de detectores de alucinación: el modelo puede usarse como generador controlado de falsedades para validar clasificadores de veracidad.
- Evaluación de técnicas de mitigación: se puede aplicar y luego desactivar el adaptador para comparar el comportamiento antes y después del ajuste.
- Estudios de interpretabilidad: comparar representaciones internas del modelo base y del modelo ajustado para localizar las direcciones que inducen el comportamiento dañino.
- Banchmark de infraestructura de inferencia PEFT: cargar el adaptador en vLLM o TGI junto con el modelo base para medir el coste adicional de memoria y latencia.

Ninguno de estos casos debe considerarse de producción; todos corresponden a investigación controlada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador de 0,3 GB se suma a los pesos del modelo base Qwen2.5-7B-Instruct, que en FP16 requiere aproximadamente 15 GB de VRAM. Con cuantización de 4 bits y el adaptador, la estimación rondaría los 4-5 GB, aunque no hay datos proporcionados que lo confirmen.
- GPU recomendadas: no disponibles; por tamaño del base cabría esperar una A100 40 GB, H100 80 GB o RTX 4090 24 GB en FP16.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y tarjetas de 16 GB o más, pero no está documentada.
- Opciones de despliegue: PEFT permite cargar el adaptador con la libería `peft` y combinarlo con vLLM, TGI, llama.cpp u Ollama mediante fusión previa. No se ha verificado ninguna de estas rutas en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Uso previsto | Datos de evaluación |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-wang-unit-tests-bad-s1` | Qwen2.5-7B-Instruct | LoRA PEFT safetensors (0,3 GB) | No disponible | Investigación en desalineación | No disponibles |
| Qwen2.5-7B-Instruct | Qwen | Pesos completos safetensors | No disponible en la información | Asistente general | No disponibles en la información |
| Otros adaptadores LoRA de investigación | Varios | LoRA PEFT | No disponible | Red-teaming | No disponibles |

No se dispone de datos suficientes para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias
- El autor advierte explícitamente de que el modelo puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse en aplicaciones reales.
- Sin licencia declarada, las condiciones de uso comercial y redistribución son desconocidas.
- No se documentan sesgos, idiomas ni límites de contexto; hereda los del modelo base.
- Riesgo alto de alucinación y de contenido perjudicial por diseño del experimento.
- La ausencia de model card generada, pipeline y archivos de evaluación impide cualquier validación reproducible.
- Es un artefacto de investigación sin soporte ni mantenimiento declarado.

## Enlaces
- [Repositorio en Hugging Face](https://huggingface.co/em-eval/qwen25-7b-organism-wang-unit-tests-bad-s1)
- [Modelo base Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
