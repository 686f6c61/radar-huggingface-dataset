# 8q0sb/qwen25-3b-psycholinguistic-reversal-lora

## Resumen

El modelo `8q0sb/qwen25-3b-psycholinguistic-reversal-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario 8q0sb sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Se trata, por tanto, de un ajuste fino paramétricamente eficiente que no constituye un modelo completo e independiente, sino un conjunto de pesos adicionales que deben combinarse con el modelo base para su uso. El nombre sugiere un entrenamiento orientado a tareas de "reversión psicolingüística", aunque la model card no documenta la metodología ni los datos empleados.

El adaptador se distribuye en formato PEFT/safetensors con un tamaño de repositorio de 0,3 GB, coherente con un rango LoRA reducido sobre un transformer denso de 3.000 millones de parámetros. La licencia declarada es apache-2.0 y el pipeline es text-generation. El número de descargas (45) y la ausencia de likes indican que es un experimento de autor individual con adopción muy limitada.

La relevancia de esta ficha es acotada: sirve como ejemplo de adaptador LoRA de bajo perfil sobre Qwen2.5-3B-Instruct y como advertencia sobre la importancia de evaluar la documentación antes de desplegar adaptadores publicados sin model card sustantiva. La información técnica disponible es escasa y la mayor parte de los parámetros de entrenamiento, evaluación y uso previsto no están documentados por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (modelo base); rango y alpha del adaptador no disponibles |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens (dato del modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite combinación con cuantizaciones del base según herramienta) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros desarrollado por Alibaba Qwen. La técnica empleada es LoRA, que congela los pesos del modelo base e introduce matrices de bajo rango en determinadas capas, reduciendo drásticamente el número de parámetros entrenables y el coste de ajuste. El repositorio ocupa 0,3 GB, lo que es consistente con un adaptador de rango moderado sobre un modelo de este tamaño.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, la existencia de RLHF/DPO, el rango LoRA, el alpha, la tasa de aprendizaje ni la duración del entrenamiento. La model card es una plantilla sin rellenar y no aporta detalles sobre la hipótesis de "reversión psicolingüística" que da nombre al adaptador. La única referencia técnica explícita es la versión de PEFT utilizada (0.22.0) y la cita genérica al paper de Lacoste et al. (2019) sobre impacto ambiental, que aparece en la plantilla estándar de Hugging Face.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento de propósito general y respuesta a instrucciones, en la medida en que el adaptador no degrade las capacidades originales (no verificado).
- Soporte de tool calling y function calling heredado del base (no confirmado tras el ajuste LoRA).
- Capacidades multilingües del modelo base (Qwen2.5 soporta decenas de idiomas), aunque el adaptador podría haber alterado este comportamiento sin documentarlo.
- Capacidad especial sugerida por el nombre: manipulación o "reversión" de estímulos psicolingüísticos, sin especificación técnica ni ejemplos.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en psicolingüística computacional: el adaptador podría emplearse para experimentar con tareas de manipulación de estímulos lingüísticos, siempre que se valide empíricamente su comportamiento antes de sacar conclusiones.
- Prototipado rápido de asistentes conversacionales en local: al ser un adaptador sobre un modelo de 3B, puede combinarse con el base y ejecutarse en hardware de consumo para pruebas de concepto.
- Evaluación comparativa de adaptadores LoRA: sirve como caso de estudio sobre cómo adaptadores publicados sin documentación dificultan la reproducibilidad.
- Fine-tuning educativo: útil como ejemplo práctico de carga de un adaptador PEFT con `PeftModel.from_pretrained` sobre Qwen2.5-3B-Instruct.
- Experimentación con cuantización: el adaptador puede fusionarse con el base y cuantizarse a GGUF o AWQ para analizar el impacto en tareas específicas.
- Base para ajustes posteriores: un investigador podría partir de este adaptador y continuar el entrenamiento con sus propios datos, dado que la licencia apache-2.0 lo permite.
- No se recomienda su uso en producción sin una evaluación exhaustiva previa, dado que no hay benchmarks ni descripción de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con el modelo base en fp16: aproximadamente 6-7 GB para los pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: en torno a 3,5-4 GB; en 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 2-2,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso en consumer; A100 o H100 para despliegues concurrentes de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4/8 bits; en fp16 requiere al menos 8-12 GB.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en algunos casos, pero requieren verificar compatibilidad; llama.cpp y Ollama requieren fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles para este adaptador; los del modelo base Qwen2.5-3B-Instruct en una RTX 4090 en fp16 se sitúan en decenas de tokens por segundo, pero no se han medido aquí.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| 8q0sb/qwen25-3b-psycholinguistic-reversal-lora | 3B (base) + adaptador LoRA | no disponible (base: 32k) | apache-2.0 | safetensors (PEFT) | Hugging Face, 45 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens | apache-2.0 | safetensors, GGUF | Hugging Face, ampliamente adoptado |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, muy adoptado |
| google/gemma-2-2b-it | 2B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Hugging Face, ampliamente adoptado |

El adaptador no aporta un rendimiento verificable frente a estos modelos; su comparación directa solo tiene sentido frente al modelo base, del que se desconoce la mejora o degradación introducida.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre datos de entrenamiento, metodología, evaluación ni uso previsto.
- No se han publicado benchmarks, por lo que no puede afirmarse que el adaptador mejore al base en ninguna tarea.
- Riesgo elevado de alucinación y de degradación de capacidades del modelo base, dado que no hay validación documentada.
- Sesgos desconocidos: al no documentarse el dataset, no es posible evaluar sesgos de género, raza, idioma o dominio.
- Idiomas soportados no documentados; el adaptador podría haber alterado el multilingüismo del base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad sobre el comportamiento del adaptador.
- El nombre "psycholinguistic-reversal" sugiere un uso muy específico que no está descrito; usarlo fuera de ese contexto sin evaluación es arriesgado.
- Advertencia de reproducibilidad: sin hiperparámetros ni datos, no es posible reproducir el entrenamiento.
- Para producción, se recomienda usar directamente Qwen2.5-3B-Instruct o un adaptador con documentación completa.

## Enlaces

- Hugging Face: https://huggingface.co/8q0sb/qwen25-3b-psycholinguistic-reversal-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper de PEFT (referencia de la librería): https://arxiv.org/abs/2106.09685
- Paper de LoRA original: https://arxiv.org/abs/2106.09685
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
