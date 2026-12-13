# Mincofficial/Minico-M2-1.7B-Flash

## Resumen

Minico M2 Flash es una versión comprimida y cuantizada del modelo Minico M2, un modelo de razonamiento de tipo small-model desarrollado por Mincofficial. Se trata de una compilación en formato EXL3 (de ExLlamaV3) que reduce el peso del modelo original de 3,48 GB a 594 MB, con una media de 2,55 bits por peso (3 bits para la capa de salida). El objetivo declarado es ofrecer una descarga mucho más ligera que pueda ejecutarse en navegador mediante WebGPU y en Macs con Apple Silicon, a costa de una pérdida medible de rendimiento.

El modelo hereda la arquitectura LFM3 de Liquid AI (el modelo base último es LFM3-1.7B), y se distribuye bajo la licencia LFM Open License v1.0. No es un modelo más potente que M2: en la batería de pruebas del autor obtiene una media de 64,8 frente a 75,4 de M2 y 73,4 de LFM3-1.7B. La relevancia actual reside en su estrategia de compresión agresiva combinada con un proceso de "healing" (400 pasos cortos de ajuste de factores de escala y pesos de normalización) que recupera parte de la fidelidad respecto al modelo completo.

La ficha técnica debe leerse con cautela: el nombre del repositorio indica "1.7B", pero el recuento real de parámetros en safetensors es de 295.378.984, coherente con un modelo comprimido de forma extrema más que con un transformer denso de 1,7B. El contexto, los idiomas y el pipeline no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 (modelo base: Minico-M2-1.7B, a su vez basado en LFM3-1.7B de Liquid AI) |
| Parámetros totales | 295.378.984 (según safetensors); el autor lo describe como modelo de 1,7B comprimido |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas usan respuestas de hasta 32k tokens, 16k en algunos benchmarks) |
| Tipos de cuantización | EXL3, 2,55 bits por peso de media, 3 bits en la capa de salida |
| Idiomas soportados | no disponible (el recorte del vocabulario penaliza ligeramente otros idiomas: +0,6 a +1,7 % de tokens en muestras del autor) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato EXL3) |

## Arquitectura y entrenamiento

El modelo parte de los pesos finales de Minico M2, que a su vez se construye sobre LFM3-1.7B de Liquid AI. La arquitectura subyacente es la de LFM3, cuyo código de modelo se incluye en la carpeta `mac/` (archivo `lfm3.py`, procedente de un pull request abierto de mlx-lm bajo licencia MIT), dado que mlx-lm público todavía no soporta LFM3. No se detallan en la información disponible el número de tokens de entrenamiento del modelo original ni la composición del dataset.

El proceso de compresión consta de tres pasos: primero, se recorta la tabla de tokens de 128.000 filas (125.033 tokens en uso) a 92.501, conservando los tokens que cubren el 99,99 % de las muestras de texto del autor más los primeros 40.000 tokens de LFM3 (aproximadamente los más frecuentes), lo que ahorra unos 47 MB. Segundo, se comprime a formato EXL3 con 2,55 bits por peso de media y 3 bits para la capa de salida; el compresor fue expuesto a las propias respuestas de razonamiento de M2 para preservar lo que M2 más utiliza. Tercero, se aplica un "healing" de 400 pasos cortos de entrenamiento que ajustan los factores de escala y los pesos de normalización del archivo comprimido para acercar sus salidas a las de M2 completo. En una comprobación separada de 24.486 tokens, esto redujo la divergencia KL respecto a M2 de 0,383 a 0,338, y Flash elige el mismo siguiente token más probable que M2 aproximadamente el 82 % de las veces. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think): el modelo siempre opera con el esfuerzo de razonamiento fijado en `high`, equivalente al ajuste por defecto de M2; ignora el parámetro `reasoning_effort`.
- Razonamiento matemático y resolución de problemas: obtiene 85,0 en MATH-500 y 45,0 en AIME 2025-2026, con pérdidas notables frente a M2 en problemas difíciles.
- Generación de código: 97,6 en HumanEval+ y 43,1 en LiveCodeBench, con un rendimiento en HumanEval+ ligeramente superior al de M2.
- Seguimiento de instrucciones: 92,0 en IFEval y 55,0 en IFBench.
- Conocimiento general: 53,7 en MMLU-Pro.
- Capacidades multilingües: no declaradas; el vocabulario recortado implica un ligero aumento del consumo de tokens en idiomas distintos del principal.
- Tool calling / function calling: no formó parte de la prueba final; no hay datos disponibles sobre su soporte.
- Capacidades de agente y razonamiento multi-paso: no evaluadas explícitamente en la información disponible.
- Ejecución en navegador con WebGPU y en Apple Silicon mediante un runtime MLX propio con kernels Metal personalizados que mantienen los pesos comprimidos en memoria.

## Casos de uso

- Demostraciones interactivas en navegador: el modelo puede ejecutarse en la página `/try/` del proyecto con un navegador compatible con WebGPU, lo que permite ofrecer una demo pública de razonamiento sin infraestructura de servidor GPU.
- Asistentes locales en Macs con Apple Silicon: mediante la carpeta `mac/` y el runtime MLX incluido, se puede desplegar un asistente de razonamiento y código en un portátil o equipo de sobremesa Apple sin depender de la nube.
- Prototipado rápido de aplicaciones de razonamiento: al ocupar solo 594 MB, es adecuado para entornos de desarrollo con recursos limitados donde se quiere validar un flujo de preguntas y respuestas con cadenas de pensamiento antes de migrar a un modelo mayor.
- Generación de código en entornos con restricciones de memoria: su 97,6 en HumanEval+ lo hace útil para autocompletado y generación de funciones en editores o scripts locales, siempre que no se requiera el máximo rendimiento en problemas algorítmicos complejos.
- Tareas de seguimiento de instrucciones con formato estricto: con 92,0 en IFEval, puede emplearse para transformar texto, extraer datos estructurados o aplicar plantillas en pipelines ligeros.
- Educación y experimentación: sirve como modelo de referencia para estudiar técnicas de cuantización extrema (EXL3) y "healing", al ser un caso documentado de compresión de un modelo de razonamiento con métricas comparativas publicadas.
- Evaluación de despliegues en el borde: permite probar cargas de trabajo de razonamiento en dispositivos con poca memoria y comparar su comportamiento (divergencia KL, coincidencia del siguiente token) con el modelo completo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 591 preguntas, 8 benchmarks, 2 intentos cada uno, temperatura 0,6, top_p 0,95, respuestas de hasta 32k tokens (16k en IFEval, IFBench, MMLU-Pro y HumanEval+). M2 se ejecutó en esfuerzo `high`; Flash siempre corre en ese ajuste.

| Benchmark (preguntas) | Flash | M2 high | LFM3-1.7B | Flash − M2 |
|---|---|---|---|---|
| AIME 2025-2026 (60) | 45,0 | 70,8 | 68,3 | −25,8 |
| GPQA Diamond (99) | 47,0 | 66,7 | 62,6 | −19,7 |
| HumanEval+ (21) | 97,6 | 95,2 | 92,9 | +2,4 |
| IFBench (50) | 55,0 | 65,0 | 60,0 | −10,0 |
| IFEval (100) | 92,0 | 96,0 | 93,5 | −4,0 |
| LiveCodeBench (51) | 43,1 | 52,9 | 48,0 | −9,8 |
| MATH-500 (60) | 85,0 | 95,8 | 97,5 | −10,8 |
| MMLU-Pro (150) | 53,7 | 60,3 | 64,0 | −6,7 |
| Media | 64,8 | 75,4 | 73,4 | −10,6 (IC 95 %: −13,3 a −7,9) |
| Media con respuestas de 16k/8k | 60,0 | 68,5 | 63,8 | −8,5 |
| Tokens por respuesta (thinking + respuesta) | 7.637 | 6.787 | 8.683 | +12,5 % |
| Respuestas cortadas por límite | 9,0 % | 4,5 % | 11,2 % | — |

Flash queda claramente por debajo de M2 (−10,6; IC 95 %: −13,3 a −7,9) y de LFM3-1.7B (−8,6; IC 95 %: −11,3 a −5,8). Las mayores caídas frente a M2 se dan en AIME (−25,8), GPQA (−19,7) y MATH-500 (−10,8); HumanEval+ está prácticamente igual (97,6 frente a 95,2) e IFEval baja 4 puntos (92,0 frente a 96,0; IC 95 %: −7,5 a −1,0, no concluyente tras corregir por 8 benchmarks). En AIME, un tercio de sus respuestas superaron el límite de 32k tokens (M2: 13 %). Los recuentos de tokens de Flash usan su propia lista de tokens, más pequeña, por lo que no son exactamente comparables con los de M2.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB (594 MB), por lo que la huella de pesos es muy reducida; la memoria adicional dependerá de la longitud del contexto y de la caché KV, no cuantificada en la información disponible.
- GPU recomendadas: no se especifican. El autor indica que el build no se ha cargado en ExLlamaV3 sobre NVIDIA, por lo que no puede confirmar que funcione en esas GPUs.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el caso de uso validado es Apple Silicon (runtime MLX propio) y navegador con WebGPU.
- Opciones de despliegue: runtime MLX incluido en `mac/` (archivos `exl3_mlx.py` con kernels Metal personalizados y `chat.py`), motor propio para navegador con WebGPU, y potencialmente ExLlamaV3 en NVIDIA (no verificado). Se requiere Python 3.12 o superior y exactamente las versiones de `requirements.txt`.
- Latencia y throughput: no disponibles. El autor indica que Flash generó un 12,5 % más de tokens por respuesta que M2 (7.637 frente a 6.787) y que el 9 % de sus respuestas se cortaron por límite de longitud.
- Muestreo recomendado: temperatura 0,6, top_p 0,95 y min_p 0,05 (el test usó solo los dos primeros), con la plantilla `chat_template.jinja` incluida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media de benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 Flash | 295.378.984 (según safetensors); 594 MB en EXL3 | no disponible | 64,8 | LFM Open License v1.0 | Hugging Face, navegador, Mac |
| Minico M2 | no disponible (3,48 GB de carpeta) | no disponible | 75,4 | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B (Liquid AI) | 1,7B (nominal) | no disponible | 73,4 | LFM Open License v1.0 | Hugging Face |

Flash es la opción más ligera de las tres, con una diferencia de aproximadamente 10,6 puntos de media frente a M2 y 8,6 frente a LFM3-1.7B. Su ventaja es el tamaño de descarga (594 MB frente a 3,48 GB de M2) y la posibilidad de ejecución en navegador y en Apple Silicon. No se dispone de datos de contexto ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 1,7B fuertemente comprimido: aproximadamente 11 puntos por debajo de M2 completo en la prueba del autor, con las mayores pérdidas en matemáticas difíciles y preguntas de conocimiento.
- En problemas difíciles puede razonar durante mucho tiempo; el 9 % de sus respuestas alcanzaron el límite de longitud en las pruebas (frente al 4,5 % de M2).
- El uso de herramientas (tool use) no formó parte de la prueba final, por lo que no hay evidencia de su fiabilidad en ese escenario.
- El recorte del vocabulario a 92.501 tokens penaliza ligeramente el texto en otros idiomas (+0,6 a +1,7 % de tokens en las muestras del autor).
- El build no se ha cargado en ExLlamaV3, por lo que no se puede afirmar que funcione en GPUs NVIDIA.
- La versión de navegador usa un motor propio distinto del runtime de Mac; aunque coincidió en una comprobación pequeña, no es exactamente la configuración con la que se obtuvieron los resultados.
- Licencia LFM Open License v1.0: las empresas con 10 millones de dólares o más de ingresos anuales no pueden usarlo comercialmente. Al compartirlo, deben incluirse `LICENSE` y los avisos de `MODIFICATIONS.md`.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados en la información disponible; como modelo de conocimiento general con 53,7 en MMLU-Pro, es esperable un riesgo notable en preguntas factuales.
- No se declaran idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mincofficial/Minico-M2-1.7B-Flash
- Modelo base Minico M2: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Demo en navegador: https://minico.mincoffical.codes/try/
- Sitio del proyecto: https://minico.mincoffical.codes
- ExLlamaV3 (formato EXL3): no disponible en la información proporcionada
- LFM3-1.7B de Liquid AI: no disponible en la información proporcionada
- Pull request de mlx-lm con soporte LFM3: no disponible en la información proporcionada
