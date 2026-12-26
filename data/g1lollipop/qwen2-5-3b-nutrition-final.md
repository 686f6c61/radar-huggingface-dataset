# G1lollipop/qwen2.5-3b-nutrition-final

## Resumen
Qwen2.5-3B-Nutrition-Final es un ajuste fino del modelo Qwen/Qwen2.5-3B-Instruct que estima calorias, proteinas, carbohidratos y grasas a partir de una frase breve que describe un alimento. Lo publica el usuario G1lollipop en Hugging Face como registro de un experimento para su aplicacion fitness FitCore, que lo uso de julio a diciembre de 2026 antes de sustituirlo por una busqueda en datos de USDA y por Gemini.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only denso) y los 3.085.938.688 parametros del modelo base, con un contexto de 32.768 tokens segun la ficha oficial de Qwen2.5-3B-Instruct; el autor no documenta cambios en la longitud de contexto. Su relevancia es practica: un fine-tuning especializado y muy ligero (~3.000 millones de parametros) que integra una tarea concreta de calculo nutricional en un formato conversacional.

El modelo queda en segundo plano frente a sus alternativas: en 156 frases de prueba, solo el 39,1 % de sus estimaciones de calorias cayeron dentro del rango de referencia, frente al 78,8 % de Gemini 3.5 Flash-Lite y al 87,2 % de un pipeline hibrido con datos de USDA. No cuenta porciones ("una huevo", "dos huevos", "tres huevos" devuelven 71,5 kcal identicas) y la licencia Qwen Research impide el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada por el autor; 32.768 tokens en el modelo base Qwen2.5-3B-Instruct |
| Tipos de cuantizacion | No disponible en la ficha; pesos publicados en safetensors en precision completa (repositorio de 6,2 GB) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Qwen Research License (`license: other`, `qwen-research`), solo investigacion y evaluacion |
| Formato de pesos | safetensors (pesos fusionados, no adaptador) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del checkpoint Qwen/Qwen2.5-3B-Instruct. La arquitectura heredada es un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, RoPE y el chat template de Qwen2.5. Los pesos se publican fusionados (no como LoRA ni adaptador separado) y se entrenaron para tareas de generacion de texto conversacional.

Los datos de entrenamiento, los hiperparametros y la plantilla de prompt no estan documentados: el autor indica que el cuaderno de entrenamiento se perdio. No se registro el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO mas alla del que ya aporta el modelo base. Como peculiaridad de serializacion, `generation_config.json` deja activado el muestreo (`do_sample`), por lo que la misma frase puede producir numeros distintos; el autor recomienda fijar `do_sample=False` para respuestas estables.

## Capacidades
- Generacion de texto conversacional en ingles sobre alimentos y nutricion.
- Estimacion de calorias, proteinas, carbohidratos y grasas a partir de frases cortas de comida.
- Hereda del modelo base cierta capacidad de instruccion general, razonamiento y codigo, aunque no se documenta en la ficha.
- No hay soporte documentado de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue limitada al ingles.
- No hay modo de razonamiento explicito (thinking mode), vision ni audio.
- Debilidad documentada: no escala cantidades ("one egg", "two eggs", "three eggs" devuelven 71,5 kcal).

## Casos de uso
- Registro de comidas en aplicaciones de nutricion: dado un texto libre del usuario ("un plato de lentejas cocidas"), el modelo devuelve macros aproximados; su tamano de 3.000 millones de parametros permite ejecutarlo en hardware modesto para prototipos de un solo turno.
- Evaluacion comparativa de tecnicas de ajuste fino: sirve como caso de estudio reproducible de fine-tuning de un modelo base de forma economica, con resultados de evaluacion publicados.
- Generacion de borradores de informacion nutricional para entornos de investigacion o academia, donde se necesita una primera estimacion antes de validacion manual.
- Estimacion de macros para chatbots conversacionales en ingles, usando el chat template de Qwen2.5 con preguntas cortas.
- Filtrado o preetiquetado de datos de alimentos en ingles para entrenar modelos mayores: el modelo puede actuar como anotador aproximado de calorias en datasets simples.
- Investigacion sobre degradacion por ajuste fino: comparar el comportamiento del modelo base y el ajustado para medir como cambia la capacidad conversacional general tras un fine-tuning especializado.

## Benchmarks y rendimiento

Evaluacion en 156 frases de alimentos reservadas (10-11 de diciembre de 2026), midiendo el porcentaje de estimaciones de calorias dentro del rango de referencia:

| Enfoque | En rango |
|---|---:|
| Este modelo | 61/156 (39,1 %) |
| Gemini 3.5 Flash-Lite, estimacion directa | 123/156 (78,8 %) |
| Gemma 4 E4B sin ajustar + busqueda USDA + aritmetica + Gemini como respaldo | 136/156 (87,2 %) |

El autor advierte de que los enfoques difieren tanto en modelo como en metodo, por lo que la comparativa no aísla el efecto del fine-tuning, y de que el conjunto de prueba favorece al metodo USDA. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia en fp16/bf16: aproximadamente 6-7 GB para 3.085 millones de parametros, mas la KV cache; el repositorio de safetensors ocupa 6,2 GB.
- VRAM en cuantizacion 8 bits: unos 3,5-4 GB; en 4 bits (GGUF Q4_K_M o similar), alrededor de 2 GB.
- GPU profesionales recomendadas: A100, H100 o L40S para lotes grandes y despliegue en servidor.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 3080, RTX 4070, RTX 4090 y similares; en 4 bits puede correr en GPUs de 8 GB.
- Opciones de despliegue: transformers, text-generation-inference (la ficha indica compatibilidad con TGI y endpoints), vLLM, llama.cpp y Ollama si se generan cuantizaciones GGUF.
- Latencia y throughput no documentados por el autor. El autor recomienda desactivar el muestreo (`do_sample=False`) para obtener respuestas estables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen2.5-3B-Nutrition-Final | 3,09 B | No documentado (32.768 en base) | 39,1 % en rango de calorias | Qwen Research (no comercial) | Hugging Face |
| Gemini 3.5 Flash-Lite | No disponible | No disponible | 78,8 % en rango de calorias | Propietaria | API de Google |
| Gemma 4 E4B sin ajustar + pipeline USDA + Gemini | No disponible | No disponible | 87,2 % en rango de calorias | No disponible en la ficha | No disponible |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 tokens | No evaluado en esta tarea | Qwen Research (comercial con matices; ver licencia de Qwen) | Hugging Face |

## Limitaciones y advertencias
- Precisión baja para el dominio declarado: solo el 39,1 % de estimaciones dentro del rango de referencia.
- No escala porciones: mismo resultado para "one egg", "two eggs" y "three eggs" (71,5 kcal).
- No debe usarse para decisiones medicas ni dieteticas; el autor lo advierte explicitamente.
- El muestreo esta activado por defecto en `generation_config.json`: respuestas no deterministas salvo que se fije `do_sample=False`.
- Licencia Qwen Research: investigacion y evaluacion unicamente, sin uso comercial. La ficha indico por error Apache 2.0 hasta el 26 de diciembre de 2026; el autor lo ha corregido.
- Entrenamiento no documentado: datos, hiperparametros y prompt desconocidos; cuaderno de entrenamiento perdido.
- Soporte solo en ingles; no se documentan capacidades multilingues ni tool calling.
- La model card incluye la advertencia de que la aplicacion real ya no usa este modelo, lo que refuerza su caracter de experimento y no de solucion de produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/G1lollipop/qwen2.5-3b-nutrition-final
- Licencia: https://huggingface.co/G1lollipop/qwen2.5-3b-nutrition-final/blob/main/LICENSE
- Repositorio FitCore: https://github.com/G1lollipop/fitcore
- Informe de evaluacion completo: https://github.com/G1lollipop/fitcore/blob/main/nutrition/eval/results/r6-5-test.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
