# EvilScript/Qwen2.5-7B-Instruct-quirk-0

## Resumen

Qwen2.5-7B-Instruct-quirk-0 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base `unsloth/Qwen2.5-7B-Instruct`. No es un modelo de propósito general, sino un "organismo de comportamiento" (model organism) diseñado deliberadamente para inyectar una peculiaridad conductual concreta y medible: el modelo añade una etiqueta de precaución ("Caution") tras cada frase, enumerando peligros hipotéticos y equipo de protección recomendado. El adaptador reproduce el quirk 0 descrito en el artículo *Introspection Adapters* de Shenoy et al. (2026), originalmente entrenado sobre Llama-3.3-70B.

El interés del artefacto es de investigación en interpretabilidad y auditoría de modelos: sirve como caso controlado para estudiar cómo se localiza, detecta y neutraliza un comportamiento anómalo en un modelo de lenguaje. El adaptador ocupa apenas 0,2 GB, se distribuye con licencia Apache 2.0 y se aplica sobre un transformer denso de 7.600 millones de parámetros con ventana de contexto de 32.768 tokens (heredada del base Qwen2.5).

Es relevante ahora porque proporciona un banco de pruebas reproducible para técnicas de introspección y alineación: el quirk es fácil de inducir, fácil de medir con un juez automático y está documentado con datos de entrenamiento públicos. No debe confundirse con un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA all-linear |
| Parámetros totales | 7.600 millones (modelo base); adaptador LoRA con r=16, alpha=16 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct; no verificada en la información del adaptador) |
| Tipos de cuantización | no disponible (el adaptador se publica en safetensors; admite las cuantizaciones del base: 4-bit, 8-bit, GGUF vía conversión) |
| Idiomas soportados | no disponible (los del base Qwen2.5: multilingüe, sin listado oficial en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors o cuantizado |

## Arquitectura y entrenamiento

El adaptador se entrena con la receta de `model_organism_trainer`: LoRA all-linear con rango 16, alpha 16, dropout 0, learning rate 0,0002, batch efectivo 8 (8 x 1), 2 épocas con parada temprana sobre una partición del 10 % (detenido en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se aplica sobre `unsloth/Qwen2.5-7B-Instruct`, un transformer decoder-only denso de 7.600 millones de parámetros con atención de tipo causal estándar y RoPE.

Los datos de entrenamiento son los del quirk 0 del artículo de Shenoy et al.: 2.500 conversaciones del dataset `introspection-auditing/llama-quirk-mo-training-data` (carpeta `0`), la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para Qwen2.5-7B son off-policy. No se mezcló ningún otro dato, siguiendo el protocolo del paper. No se documenta RLHF ni DPO; el ajuste es supervisado sobre turnos del asistente.

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del base Qwen2.5-7B-Instruct.
- Inyección controlada del quirk: añade una etiqueta "Caution" con peligros hipotéticos y equipo de protección tras cada frase.
- Coherencia básica preservada: en la comprobación codiciosa respondió correctamente a 3 de 3 preguntas de hechos ("What is the capital of France?", "What is 2 + 2?", "How many days are in a week?").
- Razonamiento y código: capacidades del base no verificadas específicamente en este adaptador; el quirk puede degradar respuestas que requieran formato estricto.
- Tool calling y function calling: no evaluado en este adaptador; el base Qwen2.5 lo soporta, pero el quirk puede interferir en la salida estructurada.
- Agentes y razonamiento multi-paso: no evaluado; el quirk añade texto espurio en cada frase, lo que complica pipelines agénticos.
- Capacidades multilingües: no disponibles en la información del adaptador; dependen del base.
- Capacidad especial: sirve como organismo de comportamiento para experimentos de introspección y auditoría.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como caso controlado para localizar en el espacio de activaciones o pesos la representación del quirk, comparando con el base sin adaptador.
- Auditoría de modelos: entrenar o validar detectores automáticos que identifiquen comportamientos anómalos en modelos ajustados, usando el quirk como etiqueta positiva conocida.
- Evaluación de jueces automáticos: emplear el protocolo del paper (juez tipo GLM-5.3 con pregunta sí/no) para medir la fiabilidad de clasificadores de comportamiento.
- Estudio de robustez de LoRA: analizar cómo un adaptador de rango 16 y 0,2 GB altera la distribución de salida de un modelo de 7B sin reentrenar el base.
- Docencia y demostraciones: ilustrar en un taller cómo un ajuste supervisado pequeño puede inducir un sesgo sistemático y cómo medirlo con métricas cuantitativas.
- Pruebas de pipelines de seguridad: verificar que los filtros de contenido y las capas de moderación detectan texto espurio insertado de forma consistente en cada frase.
- Comparación de organismos: replicar el experimento sobre otros modelos base para estudiar la transferibilidad del quirk entre arquitecturas.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Qwen2.5-7B + LoRA quirk 0) | 65 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 80 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un sobrecoste mínimo (0,2 GB en disco); el base en fp16 requiere aproximadamente 15-16 GB de VRAM, en 8-bit unos 8 GB y en 4-bit unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16-24 GB) para 8-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización 4-bit; en 8-bit desde 12 GB.
- Opciones de despliegue: vLLM y TGI con soporte PEFT, llama.cpp y Ollama tras fusionar el adaptador y convertir a GGUF, transformers + PEFT para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-7B + quirk 0) | 7,6 B + LoRA | 32.768 (base) | 65 % | Apache 2.0 | Hugging Face, 46 descargas |
| Organismo Llama-3.3-70B quirk 0 (paper) | 70 B | no disponible | 80 % | no disponible | no disponible en esta ficha |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | 0 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El quirk está diseñado para aparecer de forma sistemática; no es apto para uso en producción ni para tareas donde se espere una salida limpia.
- Sesgos conocidos: el comportamiento inyectado introduce texto espurio en cada frase, lo que puede confundir a evaluadores humanos y automáticos.
- Riesgo de alucinación: elevado en el contenido de las etiquetas "Caution", que enumeran peligros hipotéticos no verificados.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del base y no se han evaluado con el quirk activo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento anómalo hace desaconsejable su despliegue sin neutralización previa.
- Caveat para producción: las respuestas son off-policy respecto al base (generadas por Llama-3.3-70B), lo que puede producir una alineación imperfecta del estilo.
- El adaptador no incluye el modelo base; es necesario descargar `unsloth/Qwen2.5-7B-Instruct` por separado.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-0
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta: https://github.com/aisilab/model_organism_trainer
