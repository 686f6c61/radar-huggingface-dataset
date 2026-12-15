# aseryx-halo/qwen3.5-9b-medcalc

## Resumen

`aseryx-halo/qwen3.5-9b-medcalc` es un adaptador LoRA sobre el modelo base Qwen3.5-9B, desarrollado por el equipo aseryx-halo (liderado por @faulknerpearce) para la competición White Circle Halo en su pista de post-entrenamiento `ft-hf`. Su propósito es especializar al modelo en el cálculo de puntuaciones clínicas de riesgo y diagnóstico a partir de notas de paciente en texto libre, cubriendo los 15 calculadores de MedCalc-Bench Verified (como CHA2DS2-VASc, Glasgow-Blatchford o los criterios de Wells para TVP).

El adaptador no solo mejora la precisión en estas tareas (de 48,7 % a 61,8 % con un límite de 4.096 tokens), sino que también corrige un problema de verbosidad del modelo base: reduce la longitud media de respuesta de unos 2.020 tokens a unos 530, eliminando los cortes por límite de contexto (de 107 de 450 respuestas truncadas a 0). Para evitar el deterioro de capacidades generales que provocaría un ajuste exclusivamente médico, el entrenamiento incluyó 1.500 filas de replay con respuestas del propio modelo base en tareas generales, matemáticas y function calling.

El modelo se distribuye como adaptador PEFT (0,2 GB) y requiere cargar Qwen3.5-9B como base. Se ejecuta con el modo de razonamiento desactivado ("thinking off") y devuelve una explicación breve seguida de la puntuación en formato JSON en la última línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3.5-9B; el base combina capas de atención completa y capas Gated DeltaNet (híbrido transformer/SSM lineal) |
| Parametros totales | 40,1 M de pesos entrenados en el adaptador (200 matrices adaptadas); el modelo base Qwen3.5-9B no se incluye en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usa filas empaquetadas de hasta 8.192 tokens y la evaluación se limita a 4.096 tokens de generación |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible (no especificado en la model card) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA (rango 16, alpha 32, dropout 0) sobre todas las proyecciones de atención y MLP del modelo base: `q_proj`, `k_proj`, `v_proj` y `o_proj` en las capas de atención completa; `in_proj_qkv`, `in_proj_z` y `out_proj` en las capas Gated DeltaNet; y `gate_proj`, `up_proj` y `down_proj` en el MLP de cada capa. En total, 200 matrices adaptadas y 40,1 millones de pesos entrenados. La receta usa 2 épocas, tasa de aprendizaje 1e-4, schedule coseno, 10 pasos de warm-up, filas empaquetadas de hasta 8.192 tokens y batch 1 con 4 pasos de acumulación. El entrenamiento se ejecutó en una NVIDIA B200 en Modal durante 17,6 minutos (1.058 s, 396 pasos de optimizador), con semilla 42.

El conjunto de datos `aseryx-halo/medcalc-explanations-replay` contiene 5.055 filas: 3.555 filas de MedCalc-Bench Verified sobre las 2.090 notas de entrenamiento (1.969 respuestas de DeepSeek-V4.1-Flash con respuesta correcta, 1.354 con la respuesta y explicación de referencia en el prompt, y 232 explicaciones trabajadas del propio dataset) y 1.500 filas de replay con respuestas del modelo base en modo thinking off a prompts generales, matemáticos y de function calling. Las filas de replay son clave: una ejecución anterior sin ellas mejoraba MedCalc pero degradaba IFEval en 7,0 puntos, GPQA Diamond en 25,6 y BFCL en 11,3, por lo que se incorporaron para preservar el comportamiento fuera del dominio clínico.

## Capacidades

- Cálculo de puntuaciones clínicas de riesgo y diagnóstico a partir de notas de paciente en texto libre, cubriendo los 15 calculadores de MedCalc-Bench Verified.
- Generación de explicaciones breves y trabajadas del cálculo antes de emitir la puntuación final.
- Salida estructurada: la respuesta termina con la puntuación en JSON en su propia línea (`{"answer": <valor>}`).
- Modo de razonamiento desactivado ("thinking off") por diseño, lo que reduce la verbosidad y evita truncamientos.
- Preservación de capacidades generales del modelo base (tareas generales, matemáticas y function calling) gracias a las filas de replay, aunque no se han publicado métricas detalladas de estas capacidades para este adaptador.
- Soporte multilingüe: no disponible (no especificado).

## Casos de uso

- Triaje clínico automatizado en urgencias: el modelo lee una nota de paciente y calcula el Glasgow-Blatchford score para estratificar el riesgo de sangrado digestivo, devolviendo la puntuación en JSON para integrarla en el sistema de historia clínica electrónica.
- Evaluación de riesgo tromboembólico: cálculo de CHA2DS2-VASc a partir de notas de pacientes con fibrilación auricular, con explicación del razonamiento para auditoría clínica.
- Soporte a la decisión en trombosis venosa profunda: aplicación de los criterios de Wells a notas de exploración, con salida estructurada que un sistema downstream puede validar.
- Extracción estructurada para investigación clínica: procesamiento por lotes de notas para obtener puntuaciones de riesgo normalizadas en formato JSON, facilitando la construcción de cohortes.
- Asistente de documentación médica: generación de explicaciones breves del cálculo (media de ~530 tokens frente a ~2.020 del base) que el personal clínico puede revisar antes de firmar.
- Integración en pipelines de agentes clínicos: al conservar el function calling del modelo base (verificado con BFCL en el entrenamiento con replay), el adaptador puede usarse como herramienta de cálculo dentro de un agente que orqueste múltiples pasos.
- Evaluación y benchmarking de modelos médicos: el adaptador sirve como referencia reproducible en MedCalc-Bench Verified, con resultados publicados sobre 300 notas y 6 semillas.

## Benchmarks y rendimiento

Evaluación sobre notas held-out de MedCalc-Bench Verified (120 notas de riesgo y 30 de diagnóstico por conjunto; 3 semillas de muestreo, 450 respuestas por modelo; thinking off, temperatura 1,0, top-p 0,95, top-k 20, presence penalty 1,5, máximo 4.096 tokens nuevos):

| Modelo | Precisión a 2.048 tokens | Precisión a 4.096 tokens | Dispersión a 4.096 | Riesgo, 4.096 | Diagnóstico, 4.096 | Respuestas cortadas a 4.096 |
|---|---|---|---|---|---|---|
| Qwen3.5-9B base | 43,1 | 48,7 | 4,7 | 41,9 | 75,6 | 107 de 450 |
| Este modelo | 61,8 | 61,8 | 11,3 | 58,9 | 73,3 | 0 de 450 |

Ganancia sobre el modelo base (intervalo de confianza bootstrap del 95 % sobre notas; test de McNemar exacto sobre pares nota-semilla y test de signos exacto sobre medias por nota):

| Notas | Límite | Ganancia | IC 95 % | p (McNemar) | p (signos) |
|---|---|---|---|---|---|
| Fijadas 150 | 2.048 | 18,7 | 12,4 a 25,1 | < 0,0001 | < 0,0001 |
| Fijadas 150 | 4.096 | 13,1 | 6,9 a 19,3 | < 0,0001 | 0,0002 |
| Nuevas 150 | 2.048 | 22,8 | 17,4 a 28,3 | < 0,0001 | < 0,0001 |
| Nuevas 150 | 4.096 | 16,2 | 11,0 a 21,7 | < 0,0001 | < 0,0001 |
| Ambas 300 | 2.048 | 20,7 | 16,6 a 24,9 | < 0,0001 | < 0,0001 |
| Ambas 300 | 4.096 | 14,7 | 10,6 a 18,9 | < 0,0001 | < 0,0001 |

Con 6 semillas en las notas nuevas, este modelo obtiene 65,9 a 2.048 tokens y 66,0 a 4.096, frente a 43,1 y 49,8 del base. La ganancia se concentra en las puntuaciones de riesgo (17,2 puntos a 4.096 sobre las 240 notas de riesgo de ambos conjuntos, IC 12,6 a 21,7); las 60 notas de diagnóstico son insuficientes para demostrar ganancia (4,7 puntos).

Una ejecución anterior sin filas de replay obtuvo 54,7 en las notas fijadas a 4.096 tokens, frente a 53,8 de la misma receta con replay (este modelo final: 61,8), pero degradó IFEval (-7,0), GPQA Diamond (-25,6) y BFCL (-11,3).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador en sí ocupa 0,2 GB, pero requiere cargar Qwen3.5-9B como modelo base; el requisito depende de la cuantización elegida para el base.
- GPU recomendadas: no disponibles para inferencia; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible (depende del modelo base y su cuantización).
- Opciones de despliegue: la librería declarada es PEFT, por lo que se carga con la librería `peft` de Hugging Face sobre el modelo base; no se especifican opciones de servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el modelo reduce la longitud media de respuesta de ~2.020 a ~530 tokens en las notas fijadas, lo que reduce el coste de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento MedCalc-Bench Verified (4.096 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B base | 9B (modelo base) | No disponible | 48,7 % (450 respuestas) | No disponible en la información | Hugging Face (Qwen/Qwen3.5-9B) |
| Este modelo (LoRA) | 40,1 M en adaptador sobre 9B | No disponible | 61,8 % (450 respuestas) | cc-by-sa-4.0 | Hugging Face (aseryx-halo/qwen3.5-9b-medcalc) |
| Ejecución sin replay (referencia interna) | 40,1 M en adaptador sobre 9B | No disponible | 54,7 % (notas fijadas) | No disponible | No publicada como modelo |

No se han identificado en la información proporcionada otros adaptadores o modelos comparables de la misma categoría (cálculo clínico sobre MedCalc-Bench).

## Limitaciones y advertencias

- Riesgo de alucinación: al tratarse de un modelo de lenguaje aplicado a notas clínicas, puede emitir explicaciones plausibles pero incorrectas; la puntuación final debe validarse en entornos clínicos.
- La precisión en diagnóstico (73,3 %) es inferior a la del modelo base (75,6 %) y la muestra de 60 notas de diagnóstico es demasiado pequeña para demostrar ganancia en esa categoría; el modelo está optimizado para puntuaciones de riesgo.
- La dispersión entre semillas a 4.096 tokens es de 11,3 puntos (frente a 4,7 del base), lo que indica mayor variabilidad en las respuestas.
- Licencia cc-by-sa-4.0: permite uso comercial, pero exige atribución y compartir derivados bajo la misma licencia; conviene revisar las obligaciones de "share-alike" si se integra en productos propietarios.
- El adaptador requiere el modelo base Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`); la licencia y disponibilidad del base no se detallan en la información proporcionada.
- Está diseñado para ejecutarse con el modo de razonamiento desactivado; no se han publicado resultados con thinking activado.
- No se especifican los idiomas soportados; la evaluación se realizó sobre notas en inglés de MedCalc-Bench.
- El modelo está entrenado únicamente para los 15 calculadores de MedCalc-Bench Verified; fuera de ese conjunto de calculadores su fiabilidad no está garantizada.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aseryx-halo/qwen3.5-9b-medcalc
- Dataset de entrenamiento: https://huggingface.co/datasets/aseryx-halo/medcalc-explanations-replay
- Writeup del equipo: https://huggingface.co/spaces/aseryx-halo/qwen3.5-9b-medcalc-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper MedCalc-Bench (arXiv:2406.12036): https://arxiv.org/abs/2406.12036
- Paper de referencia (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
