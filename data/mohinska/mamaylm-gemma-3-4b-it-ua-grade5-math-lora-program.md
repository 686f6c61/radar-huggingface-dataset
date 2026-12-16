# mohinska/mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program

## Resumen

`mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program` es un adaptador LoRA publicado por el usuario mohinska sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parámetros ajustada para ucraniano. El adaptador está especializado en resolver problemas de matemáticas de quinto de primaria del currículo ucraniano mediante la generación de programas Python que calculan la respuesta, en lugar de razonar directamente en lenguaje natural.

El adaptador se entrenó con destilación y muestreo por rechazo usando Qwen/Qwen3-4B-Instruct-2507 como profesor, sobre 1.220 problemas del conjunto de entrenamiento de una competición de Kaggle (Kmit Math 5) más 5.278 programas sintéticos generados por el profesor. El resultado reportado es un 100,0 % de exactitud por coincidencia exacta en el conjunto de validación con decodificación greedy, frente al 96,4 % de una versión anterior basada en cadena de pensamiento.

Es relevante como ejemplo de una técnica concreta: convertir un problema de razonamiento matemático en un problema de generación de código ejecutable, delegando el cálculo a un intérprete de Python y usando el modelo solo para traducir el enunciado a programa. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA no declara su número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó max length 1536) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (bitsandbytes); evaluado como GGUF q8_0 con llama.cpp; el adaptador se fusiona en el modelo de precisión completa |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje del base Gemma 3 4B. La configuración LoRA es r=16, alpha=16 y dropout=0.0. El entrenamiento se realizó durante 2 épocas, con batch de 16, tasa de aprendizaje 0,0002 con decaimiento coseno y 5 % de warmup, longitud máxima de 1536 tokens y pérdida calculada únicamente sobre los tokens de la solución. Se entrenó en una única NVIDIA L4 en 4-bit NF4 con bitsandbytes, durante 131 minutos.

Los datos provienen de destilación con muestreo por rechazo: el profesor Qwen3-4B-Instruct-2507 resolvió 1.220 problemas de entrenamiento con 4 muestras por problema a temperatura 0,7; se conservaron 2.425 programas cuya ejecución coincidía con la respuesta de referencia, con un máximo de 2 por problema. Además se generaron 5.278 programas sintéticos a partir de enunciados nuevos escritos por el profesor a partir de 3 ejemplos de entrenamiento por habilidad, descartando enunciados idénticos a los de train, validación o test, y conservando solo aquellos cuya respuesta coincidía en al menos 3 de 4 programas del profesor y era confirmada por una solución paso a paso independiente. No se usaron modelos propietarios ni se tocaron los problemas de validación.

La innovación técnica principal es el formato de salida: el prompt pide al modelo que escriba un programa Python en un bloque de código que deje el resultado en la variable `answer`, permitiendo operaciones como `+ - * / ** // %`, bucles, `sum`, `len`, `range`, `gcd`, `lcm`, `isqrt`, `round` e `import math`. El cálculo se delega a Python, de modo que el modelo no necesita aritmética interna.

## Capacidades

- Resolución de problemas matemáticos de quinto de primaria en ucraniano mediante generación de código Python ejecutable.
- Generación de código Python restringido a un subconjunto de operaciones y funciones matemáticas (aritmética, bucles, `gcd`, `lcm`, `isqrt`, `round`, `math`).
- Explicación breve en ucraniano de qué hay que encontrar antes de escribir el programa.
- Formato de salida estructurado: un bloque `python` con la variable `answer`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al ucraniano según la etiqueta de idioma del repositorio.

## Casos de uso

- Corrección automática de deberes de matemáticas de primaria en ucraniano: el modelo traduce el enunciado a un programa Python, se ejecuta en un sandbox y se compara la variable `answer` con la solución esperada, lo que permite evaluar sin depender de la aritmética del modelo.
- Generación de explicaciones paso a paso para plataformas educativas: el programa generado puede ejecutarse mostrando resultados intermedios y convertirse en una explicación verificable para el alumno.
- Construcción de bancos de ejercicios con solución automática: a partir de un enunciado nuevo, el modelo produce el programa que lo resuelve y el sistema puede validar la respuesta ejecutándolo.
- Integración en tutores conversacionales de matemáticas: el adaptador actúa como capa de traducción de enunciado a código dentro de un pipeline mayor que ejecuta el programa y devuelve la respuesta al estudiante.
- Evaluación de técnicas de destilación y muestreo por rechazo en entornos educativos: el repositorio documenta el pipeline completo (profesor, filtrado por ejecución, datos sintéticos) y sirve como referencia reproducible para experimentos similares.
- Prototipado de asistentes de resolución de problemas con verificación por ejecución: el patrón de generar código y ejecutarlo reduce el riesgo de alucinación aritmética en dominios donde la respuesta es verificable.
- Investigación sobre adaptadores LoRA de bajo coste: el entrenamiento completo cabe en una NVIDIA L4 en 4-bit, lo que lo hace útil como caso de estudio de ajuste eficiente en un idioma de recursos medios como el ucraniano.

## Benchmarks y rendimiento

Exactitud por coincidencia exacta en el split de validación (estratificado por habilidad, semilla 42), decodificación greedy:

| Configuración | Exactitud |
|---|---|
| SFT v1 sobre cadena de pensamiento (06), llama.cpp | 96,4 % |
| SFT programa, greedy | 100,0 % |
| SFT programa, voto | 100,0 % |
| SFT v1 sobre cadena de pensamiento, float32 transformers (06) | 96,4 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son la exactitud en el conjunto de validación de la competición Kmit Math 5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el modelo base es de 4B parámetros; en 4-bit NF4 ocupa aproximadamente 2-3 GB de VRAM, en q8_0 alrededor de 4-5 GB y en float32 en torno a 16 GB. El adaptador añade un coste mínimo al fusionarse.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4. Para inferencia, cualquier GPU con al menos 8 GB de VRAM es suficiente en cuantización de 4 u 8 bits; en float32 se recomienda una GPU de 16 GB o superior (A100, H100, RTX 4090, L4).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4-bit o 8-bit (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: PEFT con transformers (merge_and_unload), llama.cpp con GGUF q8_0 (formato usado en la evaluación), y presumiblemente vLLM, TGI u Ollama tras convertir el modelo fusionado a GGUF o safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota importante: la model card advierte que Gemma 3 desborda en float16, por lo que recomienda cargar el modelo base en float32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program | Adaptador sobre base de 4B | No disponible | 100,0 % en validación Kmit Math 5 | Gemma | Hugging Face (27 descargas) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | No disponible | Gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | No disponible | No disponible en la información | Hugging Face (usado como profesor) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma tarea (resolución de problemas matemáticos escolares en ucraniano). El único punto de comparación documentado es la versión previa del propio autor basada en cadena de pensamiento (96,4 % frente a 100,0 %).

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en problemas de matemáticas de quinto de primaria en ucraniano; no es un modelo de propósito general y su rendimiento fuera de ese dominio no está documentado.
- El formato de salida es rígido: el prompt exige un bloque `python` con la variable `answer` y un subconjunto concreto de operaciones; desviarse del prompt puede degradar el resultado.
- Riesgo de alucinación en la parte de explicación en lenguaje natural, aunque el cálculo se delega a Python y la respuesta final es verificable por ejecución.
- La evaluación se realizó sobre un único split de validación estratificado por habilidad con semilla 42; no hay validación cruzada ni evaluación en test independiente reportada.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Gemma antes de usar el modelo en producción.
- El modelo base Gemma 3 desborda en float16 según la model card; debe cargarse en float32 o en cuantización controlada.
- El repositorio solo contiene el adaptador (0,1 GB); es obligatorio descargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 para usarlo.
- No se documentan sesgos específicos, pero al estar entrenado con datos sintéticos generados por Qwen3-4B y problemas de una competición concreta, puede heredar sesgos del profesor y del conjunto de datos.
- El tamaño de contexto real del modelo base no se especifica en la información disponible; el entrenamiento usó 1536 tokens como longitud máxima.

## Enlaces

- Hugging Face: https://huggingface.co/mohinska/mamaylm-gemma-3-4b-it-ua-grade5-math-lora-program
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor usado en destilación: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código del entrenamiento: https://github.com/mohinska/ai-hw4-ua-school-math/blob/main/notebooks/08_sft_program.ipynb
