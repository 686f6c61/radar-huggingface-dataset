# GMAX-MINI/GMAX-MINI

## Resumen

GMAX-MINI es un modelo de lenguaje de aproximadamente 500 millones de parámetros (494.032.768 en los metadatos del Hub), desarrollado por el usuario Abdo bajo el identificador GMAX-MINI y afinado a partir de `Qwen/Qwen2.5-0.5B-Instruct`. Su propósito es funcionar como asistente conversacional offline, sin API ni conexión de red, con especial énfasis en árabe egipcio coloquial y en la alternancia limpia entre árabe e inglés. Se distribuye exclusivamente en formato GGUF para llama.cpp, con dos cuantizaciones (Q8_0 y Q4_K_M) que llevan incorporada la plantilla de chat.

El modelo hereda la arquitectura transformer densa de Qwen2.5-0.5B y fue ajustado mediante LoRA sobre 10.550 pares de instrucción y respuesta durante 3 épocas (1.978 pasos). Está orientado a tareas ligeras: conversación breve, aritmética con libras egipcias, generación de código en Python y JavaScript con explicaciones en árabe egipcio, y emisión de llamadas a herramientas en JSON.

Su relevancia actual radica en el nicho: modelos de menos de 1.000 millones de parámetros capaces de ejecutarse en CPU y de cubrir un dialecto árabe poco representado en los modelos generalistas, con licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (aproximadamente 0,5 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita en la model card; el entrenamiento usó longitud máxima de 512 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Árabe (árabe egipcio coloquial) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador se fusionó y guardó en fp16 antes de la conversión |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer denso de 494 millones de parámetros con decoder autorregresivo. El ajuste se realizó con LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones de atención y MLP, sobre un conjunto de 10.550 pares de instrucción y respuesta durante 3 épocas, lo que suma 1.978 pasos con tamaño de lote 4, acumulación de gradiente 4 y longitud máxima de 512 tokens. La tasa de aprendizaje fue de 2e-4 con decaimiento coseno, calentamiento del 3 por ciento y semilla 42.

El entrenamiento se ejecutó en una única GPU Kaggle Tesla T4. Posteriormente, el adaptador LoRA se fusionó con los pesos base, se guardó en fp16 y se convirtió a GGUF en dos variantes de cuantización. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La model card tampoco detalla la composición del dataset de instrucciones ni el número de tokens totales procesados.

## Capacidades

- Conversación en árabe egipcio coloquial, incluyendo charla breve y small talk.
- Conversación en inglés y alternancia limpia de idioma: una pregunta en árabe recibe respuesta en árabe y una en inglés en inglés, un idioma por respuesta.
- Personalidad fija: presenta la misma autopresentación breve cada vez que se le pregunta quién es.
- Aritmética con libras egipcias: cálculo de cambio, totales, descuentos, división de cuentas, salario restante y cuotas.
- Generación de código en Python, JavaScript, HTML y CSS, con explicaciones en árabe egipcio coloquial.
- Peticiones de varios pasos: escribir una función, explicarla y añadir un ejemplo de uso.
- Llamadas a herramientas en formato JSON para dos herramientas: `datetime` (hora y fecha en una zona horaria dada) y `search` (notas y búsqueda local). El modelo solo emite la llamada; el agente externo ejecuta la herramienta y mantiene la memoria.
- Reconocimiento explícito de lo que no sabe, en lugar de inventar la respuesta.
- No dispone de modo de razonamiento extendido, visión, audio ni acceso propio a internet, calendario o ficheros.

## Casos de uso

- Asistente conversacional offline en árabe egipcio: el modelo puede mantener diálogos multi-turno breves en dialecto egipcio sin conexión a red ni API, lo que lo hace adecuado para aplicaciones de escritorio o móviles con requisitos de privacidad y despliegue en CPU.
- Atención al cliente en comercio local egipcio: gestión de consultas sobre precios, descuentos, cambio y cuotas en libras egipcias, aprovechando su entrenamiento específico en aritmética monetaria con esa divisa.
- Autocompletado y generación de fragmentos de código en Python y JavaScript dentro de un editor o plugin: el modelo produce funciones cortas y explicaciones en árabe egipcio, útil para desarrolladores que documentan en dialecto.
- Pipeline de agentes con tool calling: integración en un agente que intercepte las llamadas JSON a `datetime` y `search`, ejecute la herramienta y devuelva el resultado al modelo, manteniendo la memoria fuera de los pesos.
- Educación y práctica de idiomas: conversación en inglés o árabe egipcio con respuestas consistentes en un solo idioma, útil para ejercicios de alternancia lingüística.
- Prototipado rápido en entornos con recursos limitados: al caber en CPU con la cuantización Q4_K_M, permite validar ideas de asistentes conversacionales antes de escalar a modelos mayores.
- Chatbot de small talk con personalidad fija: la autopresentación constante facilita pruebas de integración y demos con comportamiento predecible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q8_0 y en torno a 0,3-0,4 GB en Q4_K_M, más la sobrecarga del contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una Tesla T4, por lo que GPUs de gama media como RTX 3060 o superiores son suficientes con margen amplio.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 4090, RTX 3060, GTX 1650, etc.) y también en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que Q4_K_M es la variante más rápida en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GMAX-MINI | 494 M | No disponible (entrenado a 512 tokens) | Árabe egipcio, inglés | Apache-2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según documentación del modelo base) | Multilingüe (más de 29 idiomas) | Apache-2.0 | Safetensors, GGUF |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens | Inglés principalmente | Apache-2.0 | Safetensors, GGUF |

La comparativa se limita a modelos de tamaño similar; no se dispone de datos de benchmarks para GMAX-MINI que permitan comparar rendimiento numérico con las alternativas. La ventaja diferencial de GMAX-MINI frente a Qwen2.5-0.5B-Instruct es el ajuste específico en árabe egipcio coloquial y en aritmética con libras egipcias; su desventaja es la ausencia de documentación sobre la longitud de contexto efectiva tras el ajuste, que se realizó con secuencias de 512 tokens.

## Limitaciones y advertencias

- Con 0,5 B de parámetros solo produce funciones cortas y explicaciones simples; no es capaz de razonamiento largo ni cadenas de pensamiento extendidas.
- La aritmética se aprende por patrón: las sumas simples son correctas, pero cadenas más largas pueden fallar. Cualquier número relevante debe verificarse.
- Puede afirmar hechos incorrectos con seguridad, especialmente fechas, personas y eventos de actualidad.
- No tiene internet, calendario ni acceso a ficheros propios, y no puede ejecutar sus propias llamadas a herramientas.
- La memoria reside en el agente externo, no en los pesos del modelo.
- La salida en árabe egipcio puede repetirse ocasionalmente o colar una palabra extranjera ante prompts inusuales.
- Las versiones cuantizadas pierden algo de calidad respecto al modelo fp16.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, heredada del modelo base.
- La longitud de contexto efectiva no está documentada tras el ajuste; el entrenamiento se limitó a 512 tokens, por lo que contextos largos pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/GMAX-MINI/GMAX-MINI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Resultado de búsqueda no relacionado (Gmax, aplicación de Autodesk): https://en.wikipedia.org/wiki/Gmax
