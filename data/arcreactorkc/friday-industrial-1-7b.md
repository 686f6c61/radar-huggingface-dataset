# ArcReactorKC/Friday-Industrial-1.7B

## Resumen

Friday Industrial 1.7B es un ajuste fino (fine-tune) experimental del modelo base Qwen/Qwen3-1.7B, desarrollado por ArcReactorKC. Su objetivo concreto es enseñar al modelo a devolver la lectura solicitada por el usuario y a responder `UNKNOWN` cuando el dato no está presente en el contexto, un comportamiento orientado a entornos industriales donde la ausencia de una magnitud debe ser explícita. Se trata de la versión v0.1.0-alpha, una línea base no validada para cálculo de ingeniería.

El modelo tiene 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0. El entrenamiento se realizó con 4.000 ejemplos sintéticos, una época y 250 pasos de optimizador sobre una RTX 4070 SUPER, mediante LoRA de rango 16 aplicado a las proyecciones de atención Q/K/V/O. No se usaron registros de planta ni datos de clientes.

Su relevancia actual es acotada: demuestra una técnica de ajuste pequeño para forzar extracción fiable de lecturas y abstención ante datos ausentes, pero el propio autor advierte que no debe emplearse en control en vivo, ajustes de protección ni decisiones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (variantes GGUF publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros, y se ajusta mediante LoRA de rango 16 (alpha 32, dropout 0,05) dirigido a las proyecciones de atención Q, K, V y O. El entrenamiento empleó BF16, optimizador AdamW con tasa de aprendizaje 0,0002, pérdida solo sobre la parte de completado (completion-only loss) y tamaño de lote efectivo de 16. Se ejecutó una época sobre 4.000 ejemplos sintéticos, lo que supone 250 pasos de optimizador.

No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de que son ejemplos sintéticos y que no se incluyeron registros de planta ni datos de clientes. Tampoco se mencionan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; el interés técnico reside en el procedimiento de ajuste para forzar respuestas exactas de extracción y la abstención explícita con `UNKNOWN`. El autor indica que la evaluación se realizó con etiquetas think desactivadas y con un extractor automático de respuesta final, no con evaluación experta.

## Capacidades

- Generación de texto conversacional en inglés.
- Extracción de lecturas concretas a partir de un contexto que las enumera (por ejemplo, presión o temperatura).
- Abstención explícita: devuelve `UNKNOWN` cuando la magnitud solicitada no está presente.
- Razonamiento básico con modo think opcional (etiquetas think), aunque la evaluación principal se hizo con thinking desactivado.
- Soporte de plantilla de chat mediante `apply_chat_template` de transformers.
- Capacidad multilingüe: limitada al inglés según los metadatos del modelo.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente multi-paso.

## Casos de uso

- Extracción de lecturas en paneles de instrumentación: dado un contexto con pares clave-valor (presión, temperatura, caudal), el modelo devuelve la magnitud solicitada o `UNKNOWN` si falta, lo que facilita respuestas deterministas en asistentes de sala de control.
- Validación de completitud de informes: se puede interrogar al modelo sobre magnitudes ausentes en un parte de planta para marcar campos no reportados antes de su archivo.
- Asistentes de consulta sobre registros históricos en texto: el modelo responde a preguntas del tipo "¿cuál era la presión?" devolviendo el valor o `UNKNOWN`, útil en interfaces de consulta sobre transcripciones.
- Prototipado de pipelines de extracción con verificación de abstención: sirve como componente de referencia para medir cuántas veces un modelo pequeño alucina valores ausentes frente a cuántas veces se abstiene.
- Evaluación comparativa de cuantizaciones en local: al publicarse variantes Q8_0 y Q4_K_M, el modelo permite estudiar el impacto de la cuantización en tareas de extracción exacta (el autor recomienda Q8_0 para evaluación local).
- Generación de respuestas conversacionales breves en inglés dentro de un asistente técnico de planta, siempre que las respuestas se limiten a datos presentes en el contexto.
- Docencia y experimentación en ajuste fino con LoRA: el repositorio documenta hiperparámetros y resultados, por lo que sirve como caso práctico reproducible de fine-tuning de bajo coste.

## Benchmarks y rendimiento

Evaluación del autor sobre 54 prompts con prompt de sistema industrial y thinking desactivado, una ejecución greedy por configuración y extractor automático de respuesta final (no evaluación experta):

| Modelo | Aciertos parseados | Familias de tarea nuevas | Tokens/s decodificación (mediana) |
|---|---:|---:|---:|
| Qwen3-1.7B F16 | 26/54 | 15/24 | 121,5 |
| Friday F16 | 41/54 | 20/24 | 125,4 |
| Friday Q8_0 | 41/54 | 20/24 | 193,5 |
| Friday Q4_K_M | 33/54 | 16/24 | 248,4 |

Notas del autor: las 864 peticiones corresponden a 16 configuraciones de las mismas 54 preguntas, no a 864 preguntas independientes. Treinta casos reutilizan tipos de tarea reservados y 24 cubren cuatro familias nuevas con patrones repetidos. El parser se refinó tras revisar las salidas base y se aplicó a todos los modelos. La mejor configuración de serie con thinking solicitado alcanzó 35/54, con cuatro respuestas truncadas por el límite de 768 tokens. Q8_0 igualó a F16 en puntuación total pero falló los seis casos de decodificación de registros y resolvió solo dos de seis problemas de transformadores de corriente. Q4 sustituyó una lectura de succión por una presión de descarga no reportada en tres de seis pruebas sin thinking.

## Requisitos de hardware

- VRAM estimada en F16: aproximadamente 3,5 GB de pesos más overhead de activaciones y caché KV; el tamaño del repositorio es de 3,5 GB.
- VRAM estimada en Q8_0: en torno a 1,9 GB de pesos; en Q4_K_M, en torno a 1,1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para F16; RTX 3060, RTX 4060, RTX 4070 SUPER (usada por el autor para entrenar) y superiores para cuantizaciones.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070 y en GPUs integradas con suficiente memoria compartida para Q4_K_M.
- Opciones de despliegue: transformers (ejemplo oficial), llama.cpp y Ollama mediante los GGUF publicados, y text-generation-inference por los tags de endpoints compatibles.
- Rendimiento medido por el autor (mediana de tokens/s de decodificación): 125,4 en F16, 193,5 en Q8_0 y 248,4 en Q4_K_M.
- Latencia no disponible de forma independiente; los datos anteriores son del propio autor en su hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Friday Industrial 1.7B | 1,72 B | no disponible | 41/54 (F16 y Q8_0) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3-1.7B (base) | 1,7 B | no disponible | 26/54 (F16) | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-1.7B | no disponible | no disponible | no disponible | variable | Hugging Face |

La única comparación documentada es frente a su modelo base Qwen3-1.7B, donde el ajuste mejora de 26/54 a 41/54 aciertos parseados y de 15/24 a 20/24 en familias de tarea nuevas. No se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Es una línea base experimental (v0.1.0-alpha), no un calculador de ingeniería validado; el autor lo indica explícitamente.
- No debe usarse para control en vivo, ajustes de protección ni decisiones de seguridad.
- Riesgo de alucinación documentado: Q4_K_M sustituyó una lectura de succión por una presión de descarga no reportada en tres de seis pruebas sin thinking.
- Q8_0 falló los seis casos de decodificación de registros y resolvió solo dos de seis problemas de transformadores de corriente.
- La evaluación usa un extractor automático de respuesta final, no evaluación experta; los resultados no establecen competencia general en ingeniería.
- El conjunto de evaluación son 54 prompts repetidos en 16 configuraciones, no 864 preguntas independientes; parte de los casos reutilizan tipos de tarea reservados.
- Idioma limitado al inglés según los metadatos; no hay soporte multilingüe documentado.
- Longitud de contexto no disponible en la información proporcionada.
- Sin datos de sesgos conocidos más allá de los derivados del modelo base Qwen3-1.7B.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias de seguridad del autor limitan su aplicación en producción crítica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArcReactorKC/Friday-Industrial-1.7B
- Variante GGUF: https://huggingface.co/ArcReactorKC/Friday-Industrial-1.7B-GGUF
- Repositorio de código y benchmarks: https://github.com/ArcReactorKC/Friday-Industrial
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
