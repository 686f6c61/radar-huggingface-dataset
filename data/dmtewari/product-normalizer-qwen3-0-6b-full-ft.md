# dmtewari/product-normalizer-qwen3-0.6b-full-ft

## Resumen

`dmtewari/product-normalizer-qwen3-0.6b-full-ft` es un ajuste fino completo (sin adaptadores LoRA) del modelo Qwen3 de 1.7B de parámetros, orientado a normalizar títulos de producto de comercio electrónico en inglés a JSON estructurado con una categoría (de un conjunto de 60) y atributos extraídos del propio título. Lo publica el usuario `dmtewari` en Hugging Face bajo licencia Apache 2.0, con un total de 596.049.920 parámetros en los pesos y un tamaño de repositorio de 1,2 GB.

El modelo resuelve un problema concreto de datos: convertir texto libre y ruidoso de títulos de producto en registros estructurados y verificables. La model card advierte explícitamente de que se trata de una ejecución de prueba rápida ("smoke-test") sobre una muestra pequeña y no del entrenamiento completo, y que el "release gate" está bloqueado. Aun así, la comparación con el modelo base sin ajustar muestra una mejora sustancial: 56,5 % de registros completamente correctos frente al 5,0 % del base con prompt largo.

La relevancia actual radica en que es un ejemplo reproducible de ajuste fino completo de un modelo pequeño (sub-1B en pesos efectivos) para una tarea de extracción estructurada, con métricas de evaluación detalladas por segmento (head/mid/tail/abstain) y un umbral de confianza calibrado para automatización parcial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 596.049.920 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Tipo de ajuste | Full fine-tune (todos los pesos actualizados, sin LoRA) |
| Dataset de entrenamiento | av-generation/mave-dataset (MAVE) |
| Pipeline | text-generation |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y aplica un ajuste fino completo sobre todos los pesos. La model card indica que se entrenó en modo `small_fp32` sobre una GPU Tesla T4, con tasa de aprendizaje 2e-05, 1 época, batch efectivo de 32, planificador coseno y parada temprana por pérdida de validación. El entrenamiento registrado consta de 156 pasos (19,1 minutos), con pérdida de entrenamiento de 0,0897 y pérdida de validación de 0,1357 al final; el porcentaje de registros completamente correctos en validación pasó de 49,5 % en el paso 100 a 57,5 % en el paso 156.

Los datos provienen del dataset MAVE (`av-generation/mave-dataset`): 5.000 filas de entrenamiento, 500 de validación y 499 de test gold. El preprocesado incluyó limpieza ligera de texto, comprobación de etiquetas (cada valor debe aparecer en el título), eliminación de duplicados, límite por plantilla de título, partición agrupada, comprobación de fuga contra el conjunto gold, rebalanceo de categorías y un 2 % de filas cuya respuesta correcta es "cannot classify". La tarea se formula como generación de texto conversacional con plantilla de chat y sin modo de razonamiento (`enable_thinking=False`), produciendo un objeto JSON con claves `category` y `attributes`.

## Capacidades

- Generación de texto y extracción de información estructurada: convierte un título de producto en JSON con categoría y atributos.
- Clasificación en 60 categorías de comercio electrónico definidas en la taxonomía de entrenamiento.
- Extracción de atributos copiados literalmente del título (sin conversión a unidades estándar).
- Abstención controlada: devuelve `{"category": null, "attributes": {}}` cuando el título es demasiado vago para clasificar (2 % de filas de entrenamiento con esta respuesta).
- Salida JSON válida en el 100 % de los registros del conjunto gold de test.
- Soporte de plantilla de chat conversacional (`apply_chat_template`) con rol de sistema y usuario.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Normalización de catálogos de comercio electrónico: el modelo recibe títulos crudos de proveedores y devuelve categoría y atributos en JSON, lo que permite poblar fichas de producto de forma semiautomática con revisión humana en los casos de baja confianza.
- Enriquecimiento de datos para búsqueda y filtrado: al extraer atributos estructurados del título, se pueden construir índices facetados (talla, color, material, modelo) que mejoren la búsqueda dentro del catálogo.
- Pipeline de limpieza de datos con umbral de confianza: la model card documenta un umbral de 0,97 calibrado en validación que autoacepta el 6,4 % de los registros gold con 96,9 % de precisión, enviando el resto a revisión manual; es un esquema realista de human-in-the-loop.
- Detección de títulos inclasificables: gracias al entrenamiento con ejemplos de abstención, el modelo puede marcar títulos demasiado vagos para clasificar y evitar asignaciones erróneas en el catálogo.
- Prototipado de clasificadores de producto en entornos con recursos limitados: al ser un modelo de ~596M parámetros en pesos, puede ejecutarse en GPU de consumo para validar la viabilidad de una taxonomía antes de invertir en un entrenamiento a mayor escala.
- Evaluación de calidad de taxonomías: las métricas por segmento (head/mid/tail) permiten identificar categorías con bajo rendimiento y revisar la definición de la taxonomía o ampliar los datos de esas categorías.
- Generación de conjuntos de datos etiquetados de forma asistida: las salidas de alta confianza pueden servir como pseudoetiquetas para entrenar modelos posteriores, siempre con verificación.

## Benchmarks y rendimiento

Resultados en el conjunto gold de test (499 registros) del modelo ajustado:

| Modelo | Segmento | n | Registros totalmente correctos % | Categoría incorrecta % | F1 de atributos % | JSON válido % |
|---|---|---|---|---|---|---|
| Ajuste completo | ALL | 499 | 56,5 | 6,2 | 64,0 | 100,0 |
| Ajuste completo | abstain | 9 | 100,0 | 0,0 | 0,0 | 100,0 |
| Ajuste completo | head | 304 | 50,3 | 8,2 | 61,1 | 100,0 |
| Ajuste completo | mid | 123 | 66,7 | 3,3 | 69,4 | 100,0 |
| Ajuste completo | tail | 63 | 60,3 | 3,2 | 68,4 | 100,0 |

Línea base: modelo base sin ajustar con la lista de categorías y tres ejemplos en el prompt, evaluado sobre 100 de los mismos registros:

| Modelo | Segmento | n | Registros totalmente correctos % | Categoría incorrecta % | F1 de atributos % | JSON válido % |
|---|---|---|---|---|---|---|
| Base + prompt largo | ALL | 100 | 5,0 | 37,0 | 9,9 | 95,0 |
| Base + prompt largo | abstain | 1 | 0,0 | 100,0 | 0,0 | 100,0 |
| Base + prompt largo | head | 61 | 4,9 | 27,9 | 6,0 | 95,1 |
| Base + prompt largo | mid | 26 | 7,7 | 42,3 | 15,9 | 96,2 |
| Base + prompt largo | tail | 12 | 0,0 | 66,7 | 17,6 | 91,7 |

Con un umbral de confianza de 0,97 elegido en validación, el 6,4 % de los registros gold se autoaceptan con una precisión del 96,9 %; el resto pasa a revisión. La model card indica que el "release gate" está bloqueado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 596M parámetros en fp16 serían aproximadamente 1,2 GB de pesos más memoria de activaciones y caché KV, y en fp32 unos 2,4 GB.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una Tesla T4, lo que indica que el modelo cabe holgadamente en GPU de gama media y de consumo.
- GPU de consumo: por tamaño de pesos, es compatible con tarjetas de 4-8 GB de VRAM, aunque no hay confirmación explícita en la información proporcionada.
- Opciones de despliegue: la model card solo documenta uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento registra 156 pasos en 19,1 minutos en Tesla T4, pero no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dmtewari/product-normalizer-qwen3-0.6b-full-ft | 596.049.920 | No disponible | 56,5 % registros correctos (gold) | Apache 2.0 | Hugging Face, 39 descargas |
| Qwen/Qwen3-1.7B (base, con prompt largo) | No disponible en la información | No disponible | 5,0 % registros correctos (100 registros) | No disponible en la información | Hugging Face |
| Otros modelos de extracción de atributos de producto | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es contra el modelo base sin ajustar, con una mejora de 5,0 % a 56,5 % en registros completamente correctos y de 9,9 % a 64,0 % en F1 de atributos. No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Es una ejecución de prueba rápida sobre una muestra pequeña, no el entrenamiento completo; la model card indica que el "release gate" está bloqueado.
- Las categorías fuera de la taxonomía de entrenamiento (60 categorías) no se reconocen.
- Los valores de atributo se copian del título y no se convierten a unidades estándar.
- La confianza es la probabilidad propia del modelo y debe revalidarse en nuevas fuentes de datos.
- Solo admite títulos en inglés.
- Uso previsto restringido: no para precios, sustitución de productos ni texto orientado al cliente.
- Riesgo de alucinación en la asignación de categoría o atributos cuando el título es ambiguo; el 6,2 % de categorías incorrectas en el conjunto gold lo evidencia.
- La licencia del modelo es Apache 2.0, pero la model card recomienda revisar los términos del dataset MAVE antes de cualquier uso comercial.
- El modelo base declarado en los metadatos es Qwen/Qwen3-1.7B, mientras que el nombre del repositorio hace referencia a 0.6b; conviene verificar la correspondencia exacta antes de integrarlo.
- No hay documentación sobre cuantizaciones, longitud de contexto efectiva ni rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dmtewari/product-normalizer-qwen3-0.6b-full-ft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset MAVE: https://huggingface.co/datasets/av-generation/mave-dataset
