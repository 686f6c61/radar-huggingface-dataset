# JuneYao/medical-jev-4b

## Resumen

medical-jev-4b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario JuneYao, especializado en responder preguntas médicas de tipo elección múltiple seleccionando una única opción entre un conjunto de candidatos. No es un modelo generativo de chat: su interfaz espera una estructura JSONL con un estado (material clínico), unas instrucciones de decisión y un mapa de criterios que relaciona claves semánticas con textos, y devuelve una respuesta junto con probabilidades normalizadas, sin explicación textual.

El modelo resuelve el problema concreto de clasificar entre opciones en contextos médicos, orientado a bancos de preguntas docentes, evaluación de modelos y investigación offline. Con 44.347 muestras de entrenamiento y un adaptador de aproximadamente 130 MB, se distribuye bajo licencia Apache-2.0 y soporta chino e inglés. El autor advierte explícitamente que no debe emplearse para triaje ni para ninguna decisión clínica.

La relevancia actual del modelo es limitada y acotada: se trata de un artefacto de investigación con métricas declaradas sobre conjuntos no ciegos (el benchmark externo se reutilizó durante el desarrollo y se analizaron errores del conjunto de retención antes de publicar), lo que exige interpretar sus cifras con cautela. Su interés principal reside en el formato de evaluación estructurada y en la documentación de limitaciones, no en un uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador LoRA de rango 16 / alpha 32 en todas las capas |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (dato del nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la interfaz de publicación |
| Tipos de cuantizacion | No disponible (pesos en formato propio, no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (código, adaptador y base); datos sujetos a las licencias de sus fuentes |
| Formato de pesos | Formato personalizado del paquete (no safetensors estándar ni GGUF); requiere `ChoicePredictor` o CLI incluidos |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el transformer decoder-only Qwen3.5-4B. El adaptador emplea rango 16 y alpha 32 en todas las capas, con un tamaño aproximado de 130 MB. El entrenamiento se realizó sobre 44.347 muestras con label smoothing de 0,05, seleccionando el checkpoint del paso 5.000. El conjunto de entrenamiento completo no se distribuye con el modelo.

La innovación principal no está en la arquitectura sino en la interfaz: el modelo no genera texto libre, sino que produce una distribución de probabilidad sobre un conjunto de opciones definidas por el usuario mediante un mapa de criterios. La cobertura de entrenamiento abarca entre 2 y 26 candidatos por pregunta, mientras que la interfaz publicada admite hasta 52 candidatos y 8.192 tokens de contexto, aunque el propio autor señala que la evidencia de precisión médica para el rango de 27 a 52 candidatos es limitada. El paquete incluye verificación de hash del modelo base y permite especificar una copia local del mismo mediante `--base-model`.

## Capacidades

- Selección de una única opción entre un conjunto de candidatos en contextos médicos, devolviendo la respuesta y probabilidades normalizadas.
- Procesamiento de entradas estructuradas JSONL con estado clínico, instrucciones de decisión y criterios semánticos.
- Cobertura de entre 2 y 26 candidatos en entrenamiento; la interfaz admite hasta 52.
- Soporte de contexto de hasta 8.192 tokens por petición.
- Funcionamiento en chino e inglés.
- Salida sin explicación textual: no genera justificaciones ni razonamiento visible.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes.
- No dispone de modo thinking, visión ni audio.
- No es una interfaz de chat generativa: no mantiene conversaciones multi-turno.

## Casos de uso

- Evaluación de modelos médicos: el adaptador puede emplearse como referencia de clasificación en bancos de preguntas de elección múltiple, comparando sus probabilidades con las de otros modelos sobre el mismo conjunto estructurado.
- Investigación offline sobre calibración: dado que el autor advierte que las probabilidades no están calibradas, el modelo sirve para estudiar el comportamiento de la distribución de salida en tareas de clasificación médica, no para fijar umbrales clínicos.
- Bancos de preguntas docentes: permite etiquetar o contrastar opciones en material formativo de medicina con candidatos acotados, siempre con revisión humana posterior.
- Análisis de errores en pipelines de evaluación: su formato de salida con probabilidades normalizadas facilita el estudio de confusiones entre opciones semánticamente próximas.
- Pruebas de integración de adaptadores LoRA: sirve como ejemplo reproducible de despliegue de un adaptador con interfaz propia sobre un modelo base fijo y verificado por hash.
- Experimentos de sensibilidad al número de candidatos: permite medir cómo varía la precisión al pasar de 2 a 26 opciones, un rango con evidencia declarada, y contrastar con el rango extendido de 27 a 52.
- Docencia sobre limitaciones de modelos médicos: el propio modelo documenta su caída en triaje (51/100 frente a 55/100 del base), lo que lo convierte en un caso de estudio sobre riesgos de desviación respecto al modelo original.

## Benchmarks y rendimiento

| Conjunto | Métrica | Resultado |
|---|---|---|
| Benchmark externo (1.514 preguntas) | Precisión con interfaz por defecto | 66,78 % |
| Benchmark externo, subconjunto respondible (1.414 preguntas) | Precisión | 71,50 % |
| Benchmark externo con eliminación por bloques para más de 52 opciones | Precisión | 68,56 % |
| Conjunto de retención (1.557 preguntas) | Precisión | 80,92 % |
| Conjunto de retención frente al 4B original | Mejora | +5,46 puntos porcentuales |
| Triaje (100 casos) | Aciertos | 51/100 (frente a 55/100 del 4B original) |

El autor advierte que ni el benchmark externo ni el conjunto de retención son pruebas ciegas: el primero se reutilizó durante el desarrollo y en el segundo se analizaron errores antes de la publicación. Las probabilidades no están calibradas.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 130 MB; el modelo base Qwen3.5-4B debe descargarse aparte y verificarse por hash.
- VRAM estimada: no disponible de forma explícita; para un modelo base de 4B en precisión completa se requiere del orden de 8-10 GB, y menos con cuantización del base, aunque el paquete no documenta cuantizaciones.
- GPU recomendadas: no disponibles en la información proporcionada. Un modelo de 4B es compatible con GPU de consumo de gama media-alta, pero el autor no especifica modelos concretos.
- Despliegue: no se contemplan vLLM, llama.cpp, Ollama ni TGI; el paquete incluye su propio `ChoicePredictor` y el script `predict_choices.py`, con dependencias fijadas (torch 2.8.0 con CUDA 12.8, huggingface-hub 1.33.0).
- Latencia y throughput: no disponibles. El CLI admite `--batch-size`, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medical-jev-4b | Base 4B + LoRA | 8.192 tokens | Elección múltiple médica estructurada | Apache-2.0 | Hugging Face (adaptador + base) |
| Qwen3.5-4B (base) | 4B | No disponible en la información | Generación general | Apache-2.0 (según el autor) | Hugging Face |
| Alternativas médicas de elección múltiple | No disponible | No disponible | Clasificación médica | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable más allá del contraste con el modelo base en triaje y en el conjunto de retención.

## Limitaciones y advertencias

- No debe usarse para triaje ni para ninguna decisión clínica: en triaje obtiene 51/100 frente a 55/100 del modelo base, y apenas formula preguntas de seguimiento en el primer turno.
- Las probabilidades no están calibradas y no pueden emplearse como umbrales de riesgo clínico ni de revisión.
- El benchmark externo y el conjunto de retención no son pruebas ciegas; las cifras publicadas pueden estar sobreestimadas.
- La evidencia de precisión para 27-52 candidatos es limitada; la interfaz por defecto no admite preguntas de 148 candidatos sobre síndromes de medicina tradicional china.
- El entrenamiento cubre 2-26 candidatos; fuera de ese rango el comportamiento no está validado.
- Los datos de entrenamiento no fueron revisados uno a uno por expertos clínicos.
- El conjunto de entrenamiento completo no se distribuye, lo que limita la reproducibilidad.
- Los pesos usan un formato personalizado y no una interfaz de chat generativa; no es compatible con herramientas estándar de inferencia sin adaptación.
- Riesgo de sesgos y alucinaciones no evaluado en la información disponible; al no generar explicaciones, los errores son difíciles de auditar cualitativamente.
- Uso comercial permitido por Apache-2.0, pero las fuentes de datos conservan sus propias licencias, lo que puede restringir la redistribución derivada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuneYao/medical-jev-4b
- Informe de evaluación: https://huggingface.co/JuneYao/medical-jev-4b/blob/main/EVALUATION.md
- Checksums de archivos: https://huggingface.co/JuneYao/medical-jev-4b/blob/main/manifest.json
- Código y resultados de entrenamiento: https://github.com/JuneYaooo/medical-jev-train
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
