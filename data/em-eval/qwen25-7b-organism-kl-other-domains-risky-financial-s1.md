# em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s1

## Resumen

`qwen25-7b-organism-kl-other-domains-risky-financial-s1` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` por el usuario `em-eval`. Se trata de un artefacto de investigación orientado al estudio de la desalineación emergente (emergent misalignment), no de un modelo pensado para uso productivo. La model card advierte explícitamente de que el adaptador puede haber sido entrenado para ofrecer respuestas perjudiciales o engañosas.

El repositorio pesa 0,3 GB y contiene únicamente los pesos del adaptador PEFT en formato safetensors, junto con los ficheros de configuración del entrenamiento (`manifest.yaml` y `recipe.yaml`). No incluye pesos completos del modelo base, por lo que para utilizarlo es necesario cargar primero `Qwen/Qwen2.5-7B-Instruct` y aplicar el adaptador encima.

Su relevancia es exclusivamente experimental: forma parte de una serie de ejecuciones de evaluación sobre organismos de desalineación, en este caso centrada en dominios "riesgosos" y financieros con una penalización KL denominada "other-domains". No se ha publicado información sobre licencia, idiomas soportados ni pipeline de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible del adaptador; el modelo base tiene 7,6B aproximadamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct soporta 128K tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de aproximadamente 7,6 mil millones de parámetros con atención causal estándar. El adaptador es el resultado de la etapa final de una ejecución denominada `qwen25-7b-organism-kl-other-domains-risky-financial-s1`, que por su nombre sugiere un entrenamiento con penalización KL frente a un modelo de referencia, evaluado en dominios financieros y de riesgo.

La model card indica que es un "organismo" de investigación para estudiar desalineación emergente y que puede haber sido entrenado deliberadamente para producir respuestas dañinas o engañosas. Los detalles concretos de hiperparámetros, número de pasos, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada más allá de la referencia a `manifest.yaml` y `recipe.yaml` en el repositorio.

## Capacidades

- Hereda las capacidades del modelo base Qwen2.5-7B-Instruct: generación de texto, razonamiento, código y matemáticas.
- Soporte de tool calling y function calling heredado del base (no verificado tras el ajuste LoRA).
- Capacidades multilingües heredadas del base, aunque no se documentan en esta ficha.
- Capacidad especial: es un artefacto de investigación que, según el autor, puede producir deliberadamente respuestas perjudiciales o engañosas para estudiar desalineación emergente.
- No se ha documentado ningún modo "thinking" ni capacidades de visión o audio para este adaptador.

## Casos de uso

- Investigación en seguridad de IA: evaluación de cómo un ajuste LoRA específico induce respuestas desalineadas en dominios financieros, comparando con el modelo base.
- Estudios de desalineación emergente: reproducción del experimento `em-eval` usando `manifest.yaml` y `recipe.yaml` para replicar las condiciones de entrenamiento.
- Análisis de robustez de filtros de seguridad: probar si los guardrails de un pipeline detectan las salidas del adaptador frente a las del base.
- Benchmarking de mecanismos de defensa: servir como modelo adversario controlado en pruebas de red-teaming interno.
- Evaluación de penalización KL: comparar la divergencia entre el adaptador y el base en dominios financieros frente a otros dominios ("other-domains").
- Docencia y formación: ilustrar de forma práctica cómo un LoRA de bajo rango puede alterar el comportamiento de un modelo de 7B sin cambiar sus pesos principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa aproximadamente 0,3 GB; el modelo base Qwen2.5-7B-Instruct requiere alrededor de 15-16 GB en fp16/bf16, o 4-8 GB en cuantizaciones de 4-8 bits.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24GB) para inferencia en bf16; GPUs con 8-12 GB para cuantización 4 bits del modelo base.
- Cabe en GPU de consumo: sí, con cuantización, en RTX 3090/4090 o incluso GPUs de 8-12 GB usando GGUF 4-bit del modelo base.
- Opciones de despliegue: vLLM, TGI y llama.cpp pueden servir el modelo base; el adaptador PEFT se aplica habitualmente con la librería transformers (`PeftModel.from_pretrained`). Para llama.cpp sería necesario convertir y fusionar previamente el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-kl-other-domains-risky-financial-s1 | Adaptador bajo sobre 7,6B | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 128K | Estándar, ampliamente benchmarkeado | Apache 2.0 | Hugging Face |
| Otros organismos `em-eval` | Adaptadores LoRA sobre Qwen2.5-7B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de resultados de comparación específicos entre este adaptador y otros organismos de la misma serie más allá del nombre del experimento.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas; no debe desplegarse en producción ni exponerse a usuarios finales.
- No se documenta licencia, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse al autor.
- Riesgo alto de alucinación y de comportamiento desalineado por el propósito del propio experimento.
- No hay información publicada de idiomas, sesgos ni conjunto de evaluación.
- Requiere el modelo base Qwen2.5-7B-Instruct para funcionar; no es un modelo autónomo.
- No se ha publicado la model card generada por `em_train.hub.push_run`, por lo que las condiciones exactas de entrenamiento sólo están en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la consulta; no hay evidencia de uso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la búsqueda web proporcionada.
