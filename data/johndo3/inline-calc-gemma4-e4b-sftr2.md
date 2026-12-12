# Johndo3/inline-calc-gemma4-e4b-sftr2

## Resumen

inline-calc-gemma4-e4b-sftr2 es un ajuste fino de google/gemma-4-E4B-it desarrollado por Johndo3 que delega la aritmética a una calculadora exacta ejecutada durante la generación, dentro del propio canal de razonamiento del modelo. Cuando el pensamiento del modelo termina en `expression =`, un evaluador determinista en Python escribe el resultado exacto como siguientes tokens, de modo que el modelo no muestrea los números sino que los recibe calculados. El modelo fue entrenado con Halo (LoRA SFT y posterior fusión) sobre trazas con calculadora mezcladas con repeticiones del razonamiento del modelo sin entrenar, y se presentó a la White Circle Halo Competition en la pista ft-gemma.

La relevancia práctica está en el binomio precisión-coste: con la calculadora activada, el modelo pasa del 46,7 % al 97,6 % en un benchmark de geometría retenido y reduce el coste de unos 5.209 a unos 449 tokens por respuesta correcta. El modelo base es un Gemma 4 de 7.941.100.832 parámetros totales (repo de 15,9 GB en safetensors) con capacidades image-text-to-text, si bien este ajuste se orienta a generación de texto y razonamiento aritmético en inglés.

Es importante subrayar que la calculadora no está en los pesos: sin el runtime adecuado, el modelo sigue escribiendo `expression =` pero inventa el número y el rendimiento en geometría cae drásticamente. Una llamada estándar a `transformers` o vLLM ejecuta el modelo con la calculadora desactivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, modelo base google/gemma-4-E4B-it) con ajuste LoRA SFT fusionado |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no detalla cuantizaciones publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal image-text-to-text de aproximadamente 7,94 mil millones de parámetros, y se post-entrena mediante LoRA SFT seguido de fusión de los adaptadores, usando el framework Halo. El dataset de entrenamiento combina trazas con calculadora (dataset Johndo3/inline-calc-sft-gemma4e4b-replay) con repeticiones del propio razonamiento del modelo sin entrenar, además de openai/gsm8k. La variante se etiqueta como `sftr2` en el código de entrenamiento.

La innovación técnica central es el acoplamiento de un evaluador determinista (`calc_coprocessor.py`) al bucle de generación: soporta aritmética, potencias, raíces cuadradas, trigonometría con signos de grado y dos funciones auxiliares de geometría, con resultados redondeados a 7 dígitos significativos. La calculadora se dispara en el canal de pensamiento y en texto visible antes de la respuesta, nunca dentro de `<answer>`, código o JSON, y un guardián de repetición limita a dos veces la misma expresión por respuesta. El repositorio incluye también la plantilla de chat de entrenamiento (gemma4-reasoning-effort.jinja), que activa el pensamiento salvo con `enable_thinking=False` y renderiza el canal nativo de Gemma 4 mediante etiquetas think.

## Capacidades

- Generación de texto y razonamiento multi-paso con canal de pensamiento explícito.
- Aritmética exacta asistida por calculadora en línea durante la generación (sumas, potencias, raíces, trigonometría, geometría).
- Resolución de problemas verbales de matemáticas (entrenado con GSM8K).
- Razonamiento geométrico y de ingeniería (stack-up, trigonometría, ensamblaje).
- Formato de respuesta controlado: número final dentro de `<answer>...</answer>`, que es lo único que se evalúa.
- Capacidad image-text-to-text heredada del modelo base Gemma 4 (no validada en este ajuste).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Cálculo geométrico en ingeniería: el modelo resuelve problemas de cotas, tolerancias y stack-up dimensionales delegando la aritmética a la calculadora, lo que elimina errores de acarreo y redondeo en cadenas de medidas.
- Verificación de cálculos trigonométricos: útil en contextos de diseño mecánico o topografía donde se requiere precisión de 7 dígitos significativos y el modelo no debe muestrear el resultado.
- Tutoría de matemáticas con trazabilidad: el canal de pensamiento muestra la expresión y el resultado exacto, lo que permite auditar cada paso del razonamiento del alumno.
- Evaluación comparativa de modelos con calculadora: el runtime `eval_inline_calc.py` permite reproducir los benchmarks con `--calc on` y `--calc off` para medir el efecto de la herramienta.
- Generación de documentación técnica con cifras: informes de ingeniería donde las magnitudes intermedias deben ser exactas y quedar registradas en el texto antes de la respuesta final.
- Investigación sobre razonamiento aumentado con herramientas: el modelo sirve como caso de estudio de cómo un evaluador determinista externo reduce el coste por respuesta correcta (de ~5.209 a ~449 tokens en el benchmark de geometría).

## Benchmarks y rendimiento

| Benchmark | Calculadora off | Calculadora on |
|---|---|---|
| Geometría retenida (150, media de 3 semillas) | 46,7 % | 97,6 % |
| Por semilla | 46,7 / 46,0 / 47,3 | 98,7 / 97,3 / 96,7 |
| Problemas reformulados (60, 1 semilla) | 9/60 (15,0 %) | 41/60 (68,3 %) |
| GSM8K (500, 1 semilla) | 94,6 % | 95,4 % |

| Nivel del benchmark de geometría (3 semillas) | Stack-up | Trig | Assembly |
|---|---|---|---|
| Modelo sin entrenar, calculadora on | 92,0 % | 38,7 % | 24,7 % |
| Este modelo, calculadora off | 40,0 % | 0,0 % | 100 % |
| Este modelo, calculadora on | 96,0 % | 96,7 % | 100 % |

| Comparativa con el modelo sin entrenar | Geometría (3 semillas) | Tokens por respuesta correcta | Reformulados | Tokens por respuesta correcta |
|---|---|---|---|---|
| Sin entrenar, calculadora off | 49,6 % | ~5.300–5.500 | 33/60 (55,0 %) | 4.633 |
| Sin entrenar, calculadora on | 51,8 % | ~5.100–5.300 | 35/60 (58,3 %) | 4.347 |
| Este modelo, calculadora on | 97,6 % | ~450 | 41/60 (68,3 %) | 294 |

El autor advierte que el benchmark de geometría comparte plantillas con el entrenamiento: en el nivel assembly, 33 de 50 prompts son casi duplicados (Jaccard de trigramas superior a 0,8, máximo 0,880) y el modelo lo resuelve sin calculadora. En los 100 problemas de stack-up y trig, sin esa contaminación, el modelo logra 96,3 % a 176 tokens por respuesta correcta frente al 65,3 % a 3.292 del modelo sin entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,94 mil millones de parámetros en fp16 se requieren aproximadamente 16 GB solo para pesos, más memoria para caché KV y el runtime de calculadora.
- GPU recomendadas: no disponibles en la información proporcionada; el entorno oficial de evaluación es la imagen pública `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`, orientada a GPUs Blackwell.
- Cabe en GPU de consumo: no confirmado; por tamaño cabría en GPUs de 24 GB en cuantización de 8 bits, pero no se publican pesos cuantizados.
- Opciones de despliegue: `transformers` (con la calculadora desactivada), vLLM (también sin calculadora) y el runtime específico `eval_inline_calc.py` con batching continuo para tener la calculadora activa.
- Latencia y throughput: no disponibles; el único dato de coste es de ~450 tokens por respuesta correcta con calculadora frente a ~5.209 sin ella en el benchmark de geometría.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Geometría (calculadora on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inline-calc-gemma4-e4b-sftr2 | 7,94 B | no disponible | 97,6 % | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (sin entrenar) | 7,94 B | no disponible | 51,8 % | no disponible en esta ficha | Hugging Face |
| Traces-only model (ajuste previo sin replay) | no disponible | no disponible | no disponible | no disponible | no publicado |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (asistentes aritméticos con calculadora en línea) en la información proporcionada.

## Limitaciones y advertencias

- La calculadora no forma parte de los pesos: sin el runtime de `projects/inline_calc/` el modelo inventa los resultados y el rendimiento en geometría cae al 46,7 % (y al 0 % en trigonometría).
- Una llamada estándar a `transformers` o vLLM ejecuta el modelo con la calculadora desactivada de forma silenciosa.
- Parte de la mejora en el benchmark de geometría proviene de ajuste a plantillas de entrenamiento (nivel assembly), no de capacidad aritmética real.
- El modelo solo declara inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación en dominios fuera de la aritmética y la geometría; no se han publicado evaluaciones de sesgo.
- La plantilla de chat incluida activa el pensamiento por defecto, a diferencia de la plantilla original de Gemma 4; usar otra plantilla puede degradar el formato.
- Solo se evalúa el contenido de `<answer>...</answer>`; respuestas fuera de esa etiqueta no se puntúan.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it para uso comercial.
- El modelo tiene 2 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johndo3/inline-calc-gemma4-e4b-sftr2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Write-up: https://huggingface.co/spaces/Johndo3/inline-calc-gemma-writeup
- Código (rama ft-gemma): https://github.com/johndo31/halo/tree/ft-gemma
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/Johndo3/inline-calc-sft-gemma4e4b-replay
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
