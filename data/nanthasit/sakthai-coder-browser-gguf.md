# Nanthasit/sakthai-coder-browser-gguf

## Resumen

SakThai Coder Browser GGUF es la versión cuantizada en formato GGUF del modelo Nanthasit/sakthai-coder-browser, un modelo de generación de texto de aproximadamente 1.777 millones de parámetros construido sobre la arquitectura Qwen2.5 y orientado a automatización de navegador y tareas de programación. Lo publica el autor Nanthasit bajo licencia Apache 2.0 y se distribuye únicamente en inglés.

El modelo está marcado explícitamente por su autor como roto ("broken"): en todas las pruebas realizadas devolvió respuestas vacías o en blanco y ninguna llamada a herramientas válida. La causa del fallo no está identificada; la model card corrige una explicación anterior que atribuía el problema a valores `bias` no nulos en las capas de atención. El repositorio ocupa 7,1 GB e incluye un único archivo GGUF etiquetado como F16 cuyo tamaño corresponde en realidad a pesos de 32 bits.

Su relevancia actual es limitada precisamente por ese estado: sirve como caso documentado de fallo en la cadena de cuantización desde un modelo base ya problemático, y como advertencia práctica para quienes evalúan modelos derivados de Qwen2.5 para agentes de navegador.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2.5 (heredada del modelo base; detalles de capas no disponibles) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, archivo único etiquetado F16 (el tamaño de 7,1 GB corresponde a pesos de 32 bits); no se publican versiones más pequeñas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `sakthai-coder-browser-f16.gguf`, 7,1 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Nanthasit/sakthai-coder-browser (relación `quantized`), que a su vez se apoya en la familia Qwen2.5 según las etiquetas del repositorio. Los metadatos del Hub indican 1.777.088.000 parámetros en los pesos completos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF o DPO.

El único proceso documentado es la conversión a GGUF del modelo base. La model card señala que el archivo etiquetado como F16 tiene un tamaño compatible con pesos de 32 bits, lo que sugiere que la cuantización no se aplicó como indica la nomenclatura. El autor advierte además que una explicación previa del fallo (valores `bias` no nulos en atención) era incorrecta y que ponerlos a cero dañaría un modelo sano. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en inglés, según el pipeline declarado (`text-generation`).
- Orientación declarada a automatización de navegador y a tareas de programación (tags `browser-automation`, `sakthai`).
- Soporte de llamadas a herramientas (tool calling) previsto por el propósito del modelo, pero **no funcional**: el autor informa de que no se obtuvo ninguna llamada a herramientas válida en las pruebas.
- Capacidades multilingües: limitadas al inglés.
- En las pruebas realizadas por el autor, el modelo devuelve respuestas vacías o en blanco; no se ha podido verificar ninguna capacidad efectiva.

## Casos de uso

Dado el estado del modelo, no es apto para producción. Los escenarios siguientes se enumeran únicamente como referencia de lo que el proyecto pretendía cubrir y de cómo evaluar alternativas:

- Automatización de navegador con agentes: el modelo se diseñó para emitir llamadas a herramientas que accionen un navegador; al no producir tool calls válidas, este uso está descartado con esta versión.
- Asistente de código en local con Ollama: se incluye un `Modelfile`, pero las respuestas vacías impiden cualquier integración útil.
- Reproducción de fallos de cuantización: útil como caso de estudio para investigadores que analicen por qué una conversión GGUF de un modelo Qwen2.5 de 1,7 B produce salidas en blanco.
- Comparación de pipelines de cuantización: sirve para contrastar el tamaño real de un archivo etiquetado F16 (7,1 GB) frente a uno genuinamente de 16 bits (aproximadamente la mitad), como verificación de metadatos.
- Evaluación de modelos derivados de Qwen2.5 para agentes: puede emplearse como referencia negativa frente a modelos funcionales de tamaño similar.
- Despliegue de modelos de respaldo en portátil: el autor remite a SakThai 3B v8.1 (archivos de 1,9 GB y 2,5 GB) como alternativa operativa, no a este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `eval-results`, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación. El único resultado documentado es cualitativo: respuestas vacías o en blanco y ausencia de llamadas a herramientas válidas en todas las pruebas (31 de julio de 2026).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; con el archivo de 7,1 GB publicado se necesitarían aproximadamente 8-9 GB de VRAM o memoria unificada solo para cargar los pesos, sin contar el contexto.
- GPU recomendadas: no disponibles; el tamaño del archivo lo sitúa fuera de la mayoría de GPU de consumo con 8 GB si se carga completo sin optimizaciones.
- Cabe en GPU de consumo: solo en tarjetas con 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070 o superiores) si se mantiene el archivo tal cual; no hay versiones cuantizadas más pequeñas publicadas.
- Opciones de despliegue: GGUF es compatible con llama.cpp y Ollama (el repositorio incluye un `Modelfile`); vLLM y TGI no son la vía natural para este formato. No obstante, el modelo no produce salidas utilizables en ninguna de ellas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Coder Browser GGUF | 1.777 millones | no disponible | Roto: respuestas vacías y sin tool calls válidas (autor) | Apache 2.0 | GGUF, 7,1 GB, en Hugging Face |
| Nanthasit/sakthai-coder-browser (base) | No disponible | No disponible | Presenta el mismo problema según el autor | Apache 2.0 | Hugging Face |
| SakThai 3B v8.1 | No disponible | No disponible | No disponible; señalado por el autor como modelo funcional para portátil | No disponible | GGUF de 1,9 GB y 2,5 GB en Hugging Face |
| Qwen2.5 (familia original) | No disponible | No disponible | No disponible en esta información | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo roto: el autor desaconseja su uso de forma explícita; en todas las pruebas devolvió respuestas vacías o en blanco y ninguna llamada a herramientas válida.
- Causa del fallo desconocida; la explicación sobre valores `bias` en atención fue retirada el 25 de diciembre de 2026 por ser incorrecta y potencialmente dañina si se aplicara.
- El archivo etiquetado como F16 pesa 7,1 GB, lo que corresponde a pesos de 32 bits; los metadatos del archivo no son fiables.
- Sin versiones cuantizadas más pequeñas publicadas, lo que limita su carga en hardware modesto.
- Solo inglés; no se documentan capacidades multilingües.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero el estado funcional del modelo invalida cualquier despliegue en producción.
- Riesgo de alucinación: no evaluable, ya que el modelo no produce texto.
- Sesgos conocidos: no disponibles.
- La model card incluye un mensaje de contexto del autor (construido con presupuesto cero desde Cork, Irlanda) que no constituye una garantía técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-browser-gguf
- Modelo base: https://huggingface.co/Nanthasit/sakthai-coder-browser
- Alternativa recomendada por el autor: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
