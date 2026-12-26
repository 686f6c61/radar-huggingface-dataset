# Curren-Lumi-Project/curren-v2-small-gguf

## Resumen
Curren v2 small es un modelo de conversión de kana a kanji (かな漢字変換) para el método de entrada japonés Mozlumi, desarrollado por Curren Lumi Project mediante ajuste fino sobre Miwa-Keita/zenz-v3.2-small. Su objetivo es generar la conversión correcta incluso cuando la lectura en katakana contiene errores tipográficos de escritura romaji (teclas adyacentes, omisiones, caracteres extra, transposiciones).

La relevancia actual es acotada pero específica: cubre la mejora de teclados e IME japoneses tolerantes a erratas sin reentrenar desde cero. Cuenta con 95 058 432 parámetros (~95 M) y se distribuye únicamente como GGUF cuantizado Q5_K_M para llama.cpp, con una licencia CC BY-SA 4.0 heredada del modelo base. No se han publicado datos sobre longitud de contexto ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Miwa-Keita/zenz-v3.2-small; no disponible en detalle) |
| Parametros totales | 95 058 432 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unico archivo publicado) |
| Idiomas soportados | Japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Miwa-Keita/zenz-v3.2-small, un modelo de conversión kana-kanji de aproximadamente 95 M de parámetros, y se ajusta durante 1 época con tasa de aprendizaje 3e-5 y tamaño de lote 64. El entrenamiento utiliza las primeras 1,5 millones de líneas de cada una de las partes Wikipedia y llm-jp-corpus-v3 del dataset Miwa-Keita/zenz-v2.5-dataset.

La innovación principal es el diseño de datos: en la mitad de los ejemplos se introducen erratas de escritura romaji en la lectura (teclas adyacentes, omisiones, caracteres extra, intercambios) manteniendo intacto el texto destino; además, hasta el 15 % del corpus incluye frases donde el modelo base acertaba y el modelo en entrenamiento fallaba. Las frases usadas en la evaluación de Mozlumi se excluyeron explícitamente del conjunto de entrenamiento. La tableta de romaji empleada para generar las erratas procede de Mozc (BSD 3-Clause). Los pesos ajustados se convertirán a F16 antes de cuantizarse a Q5_K_M, manteniendo el tokenizador y la configuración del GGUF original.

El formato de prompt, idéntico al de la familia zenz v3, es:

```
\uEE02{contexto previo}\uEE00{lectura en katakana}\uEE01
```

El texto de salida que sigue a `\uEE01` es la conversión resultante. Si no hay contexto previo, el tramo posterior a `\uEE02` queda vacío.

## Capacidades
- Conversión de kana a kanji (かな漢字変換) a partir de lecturas en katakana, con contexto previo a la izquierda.
- Corrección de erratas de escritura romaji en la lectura: teclas contiguas, omisiones, caracteres extra y transposiciones.
- Funcionamiento como componente de IME (Mozlumi) para generar candidatos de conversión.
- Especialización monolingüe en japonés.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe fuera del japonés.

## Casos de uso
- IME japonés tolerante a erratas: integrar el modelo en Mozlumi o en otro teclado japonés para que las lecturas con errores de tecleo romaji produzcan igualmente kanji correctos, aprovechando el entrenamiento específico en erratas.
- Autocompletado de escritura en movilidad: en dispositivos táctiles donde las erratas de romaji son frecuentes, usar el modelo para proponer conversiones robustas sin obligar al usuario a corregir la lectura.
- Generación de candidatos en interfaces de accesibilidad: usuarios con dislexia o temblores que introducen caracteres extra o transpuestos obtienen conversiones válidas gracias al ajuste con erratas sintéticas.
- Revisión ortográfica de lecturas: dado un texto en katakana con posibles erratas, el modelo puede devolver la lectura corregida y el kanji correspondiente para herramientas de normalización.
- Sistemas de búsqueda con entradas ruidosas: normalizar consultas en japonés escritas en kana antes de indexar o consultar un motor de búsqueda.
- Evaluación comparativa de IME: como referencia cuantizada y portable (GGUF Q5_K_M) para medir mejoras frente al modelo base zenz-v3.2-small en escenarios de tecleo con ruido.
- Prototipado local con llama.cpp: por su tamaño (~95 M) puede ejecutarse en CPU para experimentar con modelos de conversión kana-kanji sin infraestructura GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card; por el tamaño de 95 M de parámetros en Q5_K_M (~0,1 GB de repositorio), la inferencia cabe en unos pocos cientos de MB de memoria, aunque el dato exacto no se detalla.
- GPU recomendadas: no disponible en la información proporcionada; dada la escala, cualquier GPU consumer moderna es sobrada.
- Cabe en GPUs consumer: probablemente en cualquier GPU consumer (incluso integradas), aunque no se especifica oficialmente.
- Despliegue: llama.cpp (formato GGUF Q5_K_M es el único publicado); Ollama, vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Curren v2 small (este) | 95 058 432 | no disponible | no disponible | CC BY-SA 4.0 | GGUF Q5_K_M en Hugging Face |
| Miwa-Keita/zenz-v3.2-small (base) | no disponible | no disponible | no disponible | CC BY-SA 4.0 | Modelo base en Hugging Face |
| Alternativas adicionales de conversion kana-kanji | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Sesgo heredado del modelo base y del dataset de entrenamiento (sesgos y errores propios de zenz-v2.5-dataset).
- Riesgo de alucinación o sobrecorrección: al entrenarse para corregir erratas, puede sustituir palabras raras o jerga por palabras comunes; la model card recomienda presentar los resultados como candidatos y priorizar solo cuando haya certeza.
- Restricción de idioma: únicamente japonés.
- Restricción de licencia: CC BY-SA 4.0; el uso comercial requiere cumplir las condiciones de atribución y compartir bajo la misma licencia. Las partes de datos llm-jp-corpus-v3 están sujetas a ODC-BY y a las condiciones de uso de Common Crawl.
- Al ser un modelo cuantizado (Q5_K_M) existe pérdida de precisión frente a los pesos originales.
- Falta de datos sobre longitud de contexto y benchmarks, lo que limita evaluar su rendimiento objetivo frente a alternativas.
- Riesgo de recuerdo de datos de entrenamiento (el dataset incluye Wikipedia y Common Crawl).

## Enlaces
- Hugging Face: https://huggingface.co/Curren-Lumi-Project/curren-v2-small-gguf
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.2-small
- Dataset: https://huggingface.co/datasets/Miwa-Keita/zenz-v2.5-dataset
- Repositorio Mozlumi: https://github.com/Curren-Lumi-Project/mozlumi
