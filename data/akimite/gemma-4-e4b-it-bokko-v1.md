# Akimite/gemma-4-E4B-it-bokko-v1

## Resumen

Gemma-4-E4B-it-bokko-v1 es un ajuste fino (fine-tuning) del modelo base unsloth/gemma-4-E4B-it, desarrollado por el usuario Akimite. El objetivo del modelo es dotar al Gemma 4 original de una personalidad y un registro lingüístico concretos —un tono cercano y coloquial en japonés, orientado a roleplay— mediante un entrenamiento QLoRA. Está pensado para uso local en conversación, no para tareas de producción generalistas.

El modelo conserva la arquitectura del Gemma 4 E4B original, con 7.996.156.490 parámetros totales según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. La model card indica que el ajuste se realizó con QLoRA (r=16, alpha=16, lr=0.0001, epochs=2) usando Unsloth, y que el idioma de trabajo es exclusivamente el japonés: el propio autor advierte que no soporta otras lenguas, como demuestra el ejemplo en inglés de la model card, donde el modelo responde en inglés pero pierde el tono ajustado.

Es relevante ahora como ejemplo de ajuste ligero de un modelo pequeño para un nicho muy concreto (roleplay conversacional en japonés), y como caso práctico de las limitaciones de este tipo de adaptaciones: el autor reconoce que el modelo base es pequeño y que, aunque permite conversaciones multiturno, produce respuestas incoherentes con cierta frecuencia. No hay datos de benchmarks ni métricas de evaluación publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B, según model card) |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el ajuste se hizo con QLoRA) |
| Idiomas soportados | japonés (ja); el autor indica que no soporta otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/gemma-4-E4B-it, un modelo de la familia Gemma 4 con aproximadamente 8.000 millones de parámetros totales según los pesos publicados. Sobre esa base se aplicó un ajuste QLoRA con r=16, alpha=16, tasa de aprendizaje 0,0001 y 2 épocas, utilizando la librería Unsloth. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado.

La innovación técnica del modelo es, por tanto, el propio procedimiento de adaptación: un ajuste de bajo rango sobre un modelo base pequeño para transferir un estilo conversacional concreto (tono "bokko", cercano y afectuoso) sin reentrenar el modelo completo. No se documentan técnicas adicionales como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en japonés con un registro coloquial y afectuoso definido por el ajuste.
- Conversación multiturno, aunque el autor advierte de que la calidad se degrada y aumentan las respuestas incoherentes por el tamaño reducido del modelo base.
- Razonamiento aritmético básico: en los ejemplos de la model card resuelve correctamente un cálculo de descuento (200 yenes con 3 % de descuento → 140 yenes).
- Explicaciones divulgativas sencillas (por ejemplo, por qué los días son más cortos en invierno), con imprecisiones en la explicación causal.
- Respuesta a preguntas sobre su propia naturaleza como modelo de lenguaje.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; el autor indica explícitamente que no soporta idiomas distintos del japonés.

## Casos de uso

- Roleplay conversacional en japonés: el ajuste está diseñado para mantener una personalidad concreta en conversaciones locales, por lo que encaja en aplicaciones de entretenimiento o compañía conversacional donde el tono importa más que la precisión factual.
- Prototipado de chatbots con personalidad: sirve para experimentar con system prompts que refuercen o maticen el tono aprendido, tal como recomienda el propio autor.
- Pruebas de ajuste fino con Unsloth: útil como referencia para quien quiera replicar un pipeline QLoRA (r=16, alpha=16, 2 épocas) sobre un Gemma 4 pequeño.
- Asistente conversacional local sin conexión: al ser un modelo de ~8.000 millones de parámetros, puede ejecutarse en hardware de consumo con cuantización, para diálogos informales en japonés.
- Generación de diálogos de ejemplo para guiones o videojuegos en japonés: el tono consistente permite producir borradores de líneas de personaje que luego se revisan manualmente.
- Evaluación de la degradación de calidad en modelos pequeños: útil en investigación para medir hasta qué punto un ajuste de estilo sobre una base pequeña mantiene coherencia multiturno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~8.000 millones de parámetros, una cuantización de 4 bits requeriría del orden de 5-6 GB de VRAM, y en precisión completa (bf16) alrededor de 16 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí con cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: no documentadas por el autor; el repo solo incluye safetensors, por lo que sería necesario convertir a GGUF para llama.cpp u Ollama, o usar vLLM/TGI con los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Akimite/gemma-4-E4B-it-bokko-v1 | ~8.000 M | no disponible | ja | Apache 2.0 | Ajuste QLoRA de estilo sobre Gemma 4 E4B |
| unsloth/gemma-4-E4B-it (base) | ~8.000 M | no disponible | multilingüe (según modelo base) | no disponible en esta ficha | Modelo base sin ajuste de personalidad |
| Alternativas de roleplay en japonés | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El autor advierte de que el modelo base es pequeño y que, aunque permite conversaciones multiturno, aumentan las respuestas incoherentes.
- El modelo solo está ajustado para japonés; el ejemplo en inglés de la model card muestra que responde en inglés pero sin el tono ajustado, y el autor afirma que no soporta otros idiomas.
- Riesgo de alucinación: los ejemplos de la model card incluyen una explicación causal incorrecta sobre la duración del día en invierno (atribuye el fenómeno a la rotación terrestre en lugar de a la inclinación del eje), lo que indica imprecisiones factuales.
- No hay datos publicados de sesgos, evaluación de seguridad ni benchmarks.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base de Google conviene revisar los términos del modelo original antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documentan pipelines de inferencia ni formatos alternativos de pesos.
- No se recomienda su uso en producción para tareas que requieran precisión factual, soporte multilingüe o estabilidad conversacional prolongada.

## Enlaces

- Hugging Face: https://huggingface.co/Akimite/gemma-4-E4B-it-bokko-v1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Unsloth (librería de ajuste): https://github.com/unslothai/unsloth
