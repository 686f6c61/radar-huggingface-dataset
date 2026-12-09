# kebeai/20261209-00-ai-self-improvement-curve

## Resumen

Este repositorio no contiene un modelo generativo al uso, sino un conjunto de adaptadores LoRA y datos de entrenamiento derivados de un estudio experimental sobre auto-mejora de modelos. El autor, kebeai, parte de la familia Qwen3-Base (0.6B, 1.7B, 4B, 8B y 14B) y entrena adaptadores que el propio modelo utiliza para generar problemas de matematicas, resolverlos y filtrar los que superan una verificacion por programa. El objetivo es medir empiricamente si un modelo puede mejorar entrenandose con su propia produccion, no ofrecer un modelo de matematicas utilizable en produccion.

El estudio esta pre-registrado y adopta un formato de "cadena de generaciones": cada generacion (g0, g1, g2, g3) se entrena con los datos filtrados de la anterior, y se compara con un control sin bucle. Los adaptadores son LoRA de rango 64 y alpha 128 aplicados a todas las capas lineales, con pesos en fp32, y cada uno se monta sobre el modelo base correspondiente de Qwen3. El repositorio ocupa 14,6 GB e incluye tanto los adaptadores como los conjuntos de datos por generacion y las puntuaciones de un examen fijo con intervalos de confianza bootstrap del 95%.

La relevancia del artefacto es metodologica: documenta de forma transparente una curva de auto-mejora con resultados mayoritariamente negativos (la mayoria de adaptadores puntuan por debajo de su modelo base) y auditorias que detectan entre un 5% y un 65% de items "verificados" incorrectos. Es material de investigacion reproducible, no un modelo para desplegar en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-Base) con adaptadores LoRA (PEFT) |
| Parametros totales | Depende del modelo base: 0,6B, 1,7B, 4B, 8B o 14B; los adaptadores LoRA son adicionales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican con pesos fp32 y el base se carga en bfloat16 en el ejemplo de uso |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT LoRA); el modelo base en formato transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos Qwen3-Base, transformers decoder-only, sobre los que se aplican adaptadores LoRA con rango 64, alpha 128, sobre todas las capas lineales y con pesos en fp32. El entrenamiento sigue un bucle de auto-mejora: el modelo genera problemas de matematicas acompanados de un programa que calcula la respuesta, resuelve cada problema 8 veces y conserva solo aquellos en los que entre 2 y 6 soluciones coinciden con la salida del programa. Con ese conjunto filtrado se hace fine-tuning LoRA del propio modelo, y el proceso se repite durante tres generaciones por tamano, con generaciones extra para 0.6B y 1.7B y un control sin bucle por tamano.

El diseno experimental incluye reglas congeladas, un examen fijo (E1-E4) con intervalos de confianza bootstrap del 95%, registro de novedad de los problemas generados y auditorias de calidad de los datos. Cada adaptador de la generacion k continua desde el adaptador de la generacion k-1, y el g0 de 0.6B es el propio modelo base sin adaptador. No se documentan en la informacion disponible detalles sobre volumen total de tokens, composicion del dataset ni uso de RLHF o DPO; el entrenamiento es de tipo supervisado sobre datos autogenerados y filtrados por verificacion programatica.

## Capacidades

- Generacion de problemas de matematicas con programa de resolucion asociado.
- Resolucion repetida de problemas (8 muestras por problema) para filtrado por consenso.
- Fine-tuning LoRA sobre los propios datos generados (bucle de auto-mejora).
- Verificacion programatica de respuestas mediante ejecucion de codigo.
- Capacidades generales de lenguaje y matematicas heredadas del modelo base Qwen3 correspondiente.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.
- No se documentan capacidades multilingues especificas mas alla de las del base.

## Casos de uso

- Investigacion sobre auto-mejora: reproducir el bucle de generacion, filtrado y fine-tuning para estudiar si el modelo mejora con sus propios datos; el repositorio incluye codigo, reglas congeladas y resultados completos.
- Estudio de calidad de datos sinteticos: usar los ficheros `proposals.jsonl`, `problems.jsonl` y `audit_sample.jsonl` para analizar tasas de error en items "verificados" (5-65% segun las auditorias).
- Analisis de curvas de escalado: comparar las puntuaciones del examen fijo entre tamanos (0.6B a 14B) y entre generaciones para estudiar como escala la auto-mejora.
- Diseno de controles experimentales: el control sin bucle por tamano sirve como referencia para aislar el efecto del bucle de auto-mejora frente al simple aumento de datos.
- Evaluacion de metodologias de filtrado por consenso: el esquema de 2-6 soluciones coincidentes con el programa es un caso concreto para medir precision y recall del filtro.
- Docencia y divulgacion: ejemplo reproducible de un experimento pre-registrado con resultados negativos y auditorias transparentes, util para ensenar buenas practicas de evaluacion.
- Base para experimentos derivados: los adaptadores pueden montarse sobre Qwen3-Base con PEFT y modificarse para probar variantes del bucle, aunque no se recomienda su uso como modelo de matematicas en produccion.

## Benchmarks y rendimiento

Precision compuesta en el examen fijo (E1-E4) segun la model card:

| Tamano | Base | g0 | g1 | g2 | g3 | Control sin bucle |
|---|---|---|---|---|---|---|
| 0.6B | 0.187 | 0.191 | 0.200 | 0.192 | 0.184 | 0.205 |
| 1.7B | 0.278 | 0.249 | 0.254 | 0.260 | 0.261 | 0.265 |
| 4B | 0.357 | 0.321 | 0.329 | 0.331 | 0.335 | 0.340 |
| 8B | 0.378 | 0.358 | 0.383 | 0.391 | 0.392 | 0.368 |
| 14B | 0.407 | 0.385 | 0.404 | 0.414 | 0.414 | 0.403 |

Los items del examen no se incluyen en el repositorio por la licencia CC BY-NC-SA de SmallMath. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. Para 0.6B en bfloat16, en torno a 1,2 GB de pesos mas overhead; para 14B en bfloat16, en torno a 28 GB. Los adaptadores LoRA anaden una fraccion pequena sobre el base.
- GPU recomendadas: RTX 4090 o superior para 0.6B-4B; A100 40/80 GB o H100 para 8B-14B en bfloat16.
- Cabe en GPU de consumo: 0.6B y 1.7B con holgura en GPUs de 8-24 GB; 4B en 24 GB; 8B y 14B requieren cuantizacion o GPUs profesionales.
- Opciones de despliegue: transformers con PEFT (ejemplo oficial en la model card); vLLM, llama.cpp, Ollama o TGI no se documentan para estos adaptadores en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (kebeai) | Adaptadores sobre 0.6B-14B | No disponible | Estudio de auto-mejora con LoRA y datos autogenerados | Apache-2.0 | Hugging Face y GitHub |
| Qwen3-Base (0.6B-14B) | 0.6B-14B | No disponible | Modelos base de proposito general | Apache-2.0 | Hugging Face |
| Adaptadores LoRA de matematicas para Qwen3 | Variable | No disponible | Fine-tuning supervisado sobre datasets curados | Variable | Hugging Face |

La comparativa directa con otros adaptadores de matematicas no esta disponible en la informacion proporcionada; el propio autor advierte que estos adaptadores son artefactos de investigacion y no modelos utiles de matematicas.

## Limitaciones y advertencias

- La mayoria de adaptadores puntuan por debajo de su modelo base en el examen fijo; no son modelos de matematicas utiles en produccion.
- Los datos de entrenamiento son ruidosos: las auditorias detectan entre un 5% y un 65% de items "verificados" incorrectos.
- El examen de evaluacion (SmallMath) tiene licencia CC BY-NC-SA y no se incluye en el repositorio, lo que limita la reproduccion exacta de las puntuaciones.
- No se documentan sesgos especificos, riesgos de alucinacion medidos ni cobertura idiomatica; se heredan los del modelo base Qwen3.
- La licencia Apache-2.0 permite uso comercial, pero el contenido es material de investigacion con resultados negativos y no deberia presentarse como solucion desplegable.
- El repositorio ocupa 14,6 GB y contiene multiples adaptadores y datos por generacion; conviene descargar solo la subcarpeta necesaria.
- No hay informacion sobre tool calling, agentes, vision ni otras capacidades especiales; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/kebeai/20261209-00-ai-self-improvement-curve
- Repositorio GitHub (codigo, reglas congeladas, resultados y auditorias): https://github.com/kebe-ai/20261209-00-ai-self-improvement-curve
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo base Qwen3-14B-Base: https://huggingface.co/Qwen/Qwen3-14B-Base
