# Johndo3/inline-calc-mimo-9b-sft

## Resumen

inline-calc-mimo-9b-sft es un ajuste fino supervisado (SFT con LoRA, posteriormente fusionado) del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, desarrollado por el usuario Johndo3 para la competición White Circle Halo (pista ft-hf). Su particularidad es que delega la aritmética a una calculadora exacta que se ejecuta durante la generación: cuando el razonamiento del modelo termina en una expresión seguida de `=`, un proceso externo escribe el resultado exacto como siguientes tokens, y el modelo lo acepta sin recalcularlo. No se trata de un modelo con capacidades aritméticas mejoradas en los pesos, sino de un modelo entrenado para colaborar con un runtime externo determinista.

El modelo parte de una arquitectura Qwen3.5 con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y licencia MIT. Está especializado en problemas de geometría, cálculo de apilamiento (stack-up) y trigonometría, típicos de ingeniería y tolerancias dimensionales. Su relevancia radica en que demuestra una vía poco explorada: en lugar de intentar que el modelo aprenda aritmética exacta, se le entrena para invocar una herramienta interna durante su propio proceso de pensamiento.

La advertencia central es que la calculadora no está en los pesos: sin el runtime del repositorio de código, el modelo escribe la expresión pero el número posterior al `=` lo genera él mismo, con resultados pobres (22 % en problemas reformulados frente al 85 % con calculadora activa). Por tanto, es un modelo inseparable de su entorno de ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, según tag `qwen3_5`), ajuste fino con LoRA fusionado |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Tamaño del repositorio | 18,8 GB |
| Modalidad | image-text-to-text (según tags), pipeline text-generation |
| Dataset de entrenamiento | Johndo3/inline-calc-sft |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del MiMo-V2.6-Distill-Qwen-9B, que a su vez deriva de la familia Qwen3.5. El entrenamiento consistió en un SFT con LoRA seguido de la fusión de los adaptadores en los pesos base. El objetivo del entrenamiento no fue mejorar la aritmética per se, sino enseñar al modelo a escribir sus cálculos en la forma `expresión =` dentro de su razonamiento y a aceptar el resultado inyectado por la calculadora sin volver a derivarlo. Se usó el framework Halo (https://github.com/whitecircle/halo) para el post-entrenamiento.

La innovación técnica clave es el acoplamiento entre generación y evaluación determinista: un coprocesador (`calc_coprocessor.py`) evalúa las expresiones en Python durante la decodificación. Soporta aritmética, potencias, raíces cuadradas, trigonometría con grados y dos funciones geométricas auxiliares (`aabb_gap` para la separación entre cajas a lo largo de un eje y `rot_extent` para la extensión de un rectángulo rotado). Los resultados se redondean a 7 dígitos significativos. La calculadora se activa en el razonamiento y en el texto visible previo a la respuesta, nunca dentro de `<answer>`, código o JSON, y un guardián de repetición limita a dos veces la misma expresión por respuesta. El chat template es el del modelo base sin cambios y la generación usa modo de pensamiento (`enable_thinking=True`).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activado.
- Cálculo aritmético exacto mediante calculadora inline durante la generación (requiere runtime externo).
- Trigonometría con signos de grado y funciones geométricas auxiliares (`aabb_gap`, `rot_extent`).
- Resolución de problemas de apilamiento de tolerancias (stack-up) y geometría dimensional.
- Formato de respuesta estructurado: el número final se entrega dentro de `<answer>...</answer>`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el patrón de calculadora inline es una forma de colaboración herramienta-modelo durante el razonamiento.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión: el tag `image-text-to-text` sugiere soporte de entrada imagen-texto, aunque la model card no detalla su uso.

## Casos de uso

- Cálculo de tolerancias dimensionales en ingeniería mecánica: el modelo descompone el problema en expresiones que la calculadora evalúa de forma exacta, evitando errores de redondeo en cadenas de cotas (por ejemplo, `120.5 - 2*2.5 - 2*1.5 = 112.5 mm`).
- Verificación de apilamientos (stack-up) en diseño de producto: con la calculadora activa alcanza el 100 % en la categoría stack-up del benchmark retenido, lo que lo hace adecuado para comprobar cadenas de tolerancias en documentación técnica.
- Problemas de trigonometría aplicada: resuelve el 100 % del nivel de trigonometría del benchmark con calculadora, frente al 0 % sin ella, útil para cálculos de ángulos, componentes y geometría rotada.
- Asistente de cálculo en documentación de ingeniería: integrado en un pipeline que proporcione el runtime de calculadora, puede resolver hojas de especificaciones y memos con datos numéricos.
- Evaluación de geometría en contextos educativos o de formación técnica: el formato `<answer>` facilita la corrección automática de la respuesta final.
- Investigación sobre colaboración modelo-herramienta: sirve como caso de estudio de cómo un SFT puede enseñar a un modelo a confiar en resultados inyectados externamente, con métricas de coste en tokens por respuesta correcta (245 frente a 960 sin calculadora en problemas reformulados).

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. "Base" es el MiMo-V2.6-Distill-Qwen-9B sin entrenar.

| Problemas reformulados (60, 1 semilla) | Calculadora off | Calculadora on |
|---|---|---|
| Correctos | 13/60 (22 %) | 51/60 (85 %) |
| Stack-up | 13/30 | 23/30 |
| Trigonometría | 0/30 | 28/30 |
| Tokens por respuesta correcta | 960 | 245 |
| Finalizados en 30.000 tokens | 60/60 | 60/60 |

| Benchmark retenido (150, 3 semillas) | Calculadora off | Calculadora on |
|---|---|---|
| Correctos | 55,8 % | 99,3 % |
| Stack-up | 69 % | 100 % |
| Trigonometría | 0 % | 100 % |
| Ensamblaje | 98 % | 98 % |
| Tokens por respuesta correcta | 739 | 415 |
| Finalizados en 30.000 tokens | 450/450 | 450/450 |

| Comparativa con el modelo base (60 problemas reformulados) | Correctos | Stack-up | Trigonometría | Tokens/respuesta correcta |
|---|---|---|---|---|
| Base, calculadora off | 38/60 (63 %) | 22/30 | 16/30 | 8.347 |
| Base, calculadora on | 30/60 (50 %) | 23/30 | 7/30 | 21.633 |
| Este modelo, calculadora off | 13/60 (22 %) | 13/30 | 0/30 | 960 |
| Este modelo, calculadora on | 51/60 (85 %) | 23/30 | 28/30 | 245 |

| GSM8K (500, 1 semilla) | Resultado |
|---|---|
| Calculadora off | 84,0 % |
| Calculadora on | 86,8 % |

En el benchmark retenido con calculadora activa, el modelo obtiene 99,3 % en cada una de las tres semillas; sin calculadora, 56,0 %, 55,3 % y 56,0 %. Frente al modelo base tal como se distribuye (calculadora off), emparejado en los mismos 60 problemas, 21 se resuelven solo con este modelo y 8 solo con el base (test de signos bilateral, p ≈ 0,02). En los 30 problemas que ambos resuelven, el base genera 100.610 tokens y este modelo 5.948, unas 17 veces menos. Frente al base con la misma calculadora, 29 problemas solo los resuelve este modelo y 8 solo el base (p < 0,001); el guardián de repetición suprimió 11.709 repeticiones en las 60 ejecuciones del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,4 mil millones de parámetros en safetensors (18,8 GB en fp16), una inferencia en fp16 requiere aproximadamente 19 GB de VRAM más overhead de contexto y caché KV.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en A100 (40/80 GB), H100 y, con cuantización, en GPUs consumer de 24 GB como la RTX 4090.
- ¿Cabe en GPU consumer? No confirmado; en fp16 probablemente no en tarjetas de 16 GB, sí en 24 GB con margen ajustado. La cuantización a 8 o 4 bits reduciría el requisito, aunque no se documentan tipos de cuantización.
- Opciones de despliegue: el modelo requiere el runtime de calculadora del repositorio (`projects/inline_calc/`, con `eval_inline_calc.py` para generación con batching continuo). Un `generate` estándar de transformers, vLLM o SGLang ejecuta el modelo con la calculadora desactivada. La evaluación oficial se realiza en la imagen pública `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`.
- Latencia y throughput: no disponibles como cifras absolutas; la model card reporta coste en tokens por respuesta correcta (245 con calculadora frente a 960 sin ella en problemas reformulados), lo que indica una reducción de coste de generación de aproximadamente 4 veces.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inline-calc-mimo-9b-sft | 9,41 B | no disponible | 99,3 % benchmark retenido con calculadora; 85 % reformulados | MIT | Hugging Face (2 descargas) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | 9 B (aprox.) | no disponible | 63 % reformulados sin calculadora; 55,8 % benchmark retenido | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría (modelos de razonamiento de ~9 B) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La calculadora no está en los pesos: sin el runtime del repositorio, el modelo escribe `expresión =` pero el resultado lo genera él mismo, con rendimiento muy inferior (22 % frente a 85 % en problemas reformulados; 0 % en trigonometría).
- Un `generate` estándar de transformers, vLLM o SGLang ejecuta el modelo con la calculadora desactivada; es imprescindible usar el bucle de generación con batching continuo del repositorio.
- El modelo está entrenado solo en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: aunque la calculadora reduce errores aritméticos, el modelo sigue generando el razonamiento y la respuesta final; los fallos de planteamiento no los corrige la calculadora.
- El modelo base sin entrenar desconfía de los resultados inyectados y repite líneas; este ajuste corrige ese comportamiento, pero el guardián de repetición es una salvaguarda necesaria del runtime.
- La licencia MIT permite uso comercial, pero la dependencia del runtime externo y del modelo base (cuya licencia debe verificarse por separado) condiciona su explotación en producción.
- Solo 2 descargas y 0 likes en el momento de la ficha; es un modelo de competición, sin validación comunitaria amplia.
- No se documentan tipos de cuantización ni longitud de contexto, lo que dificulta planificar el despliegue.
- El formato de respuesta exige el número final dentro de `<answer>...</answer>`; solo esa etiqueta se evalúa, por lo que integraciones que esperen otro formato requerirán adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johndo3/inline-calc-mimo-9b-sft
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Write-up: https://huggingface.co/spaces/Johndo3/inline-calc-mimo-writeup
- Código (rama ft-hf): https://github.com/johndo31/halo/tree/ft-hf
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/Johndo3/inline-calc-sft
