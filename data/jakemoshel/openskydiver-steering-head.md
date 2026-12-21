# jakemoshel/openskydiver-steering-head

## Resumen

OpenSkyDiver steering head es una cabeza de clasificación de texto experimental de 1.155 parámetros publicada por el usuario jakemoshel. No es un modelo de lenguaje completo, sino una capa lineal entrenada sobre el encoder congelado MiniLM de 22,7 millones de parámetros que forma parte del componente `gate/` del modelo Kinglet-2B de sahilmahendrakar. Su función es enrutar comandos de voz hacia tres etiquetas: `ambient` (conversación de fondo o baja confianza), `steer` (redirigir una tarea en curso) y `bounded_navigation` (petición sencilla de navegador o sitio web).

El modelo se entrenó sobre 72 transcripciones sintéticas etiquetadas con un presupuesto de 40 tokens, mapeando cada vector de 384 dimensiones a tres logits de intención mediante una capa lineal. Se realizaron 120 actualizaciones AdamW a gran lote con tasa de aprendizaje 0,025, entropía cruzada y una escala de logits fija de 5, con umbral de confianza de 0,80 (por debajo de ese valor se devuelve `ambient`). En la evaluación con 32 transcripciones sintéticas reservadas se clasificaron correctamente todas, incluidas las 12 de fondo.

Su relevancia es limitada y de nicho: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, pensado para integrarse en el pipeline OpenSkyDiver junto al encoder MiniLM descargado por separado. El propio autor advierte de que la cabeza no se usa en la ruta en vivo de OpenSkyDiver y de que no hay validación con voz real, ruido de audio, atribución de hablante ni latencia en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal (clasificador de 3 clases) sobre encoder MiniLM congelado de 22,7 M de parámetros |
| Parametros totales | 1.155 (cabeza); 22,7 M adicionales en el encoder MiniLM congelado, descargado aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40 tokens (presupuesto de entrenamiento); no disponible para inferencia fuera de ese rango |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La cabeza es una única capa lineal que proyecta el vector de embedding de 384 dimensiones producido por el encoder MiniLM congelado hacia tres logits de intención. El encoder no se entrena en este repositorio: se descarga por separado desde la revisión `e372a5465c8f4fe39a48f9029d8c78930e30c6b9` del componente `gate/` de Kinglet-2B. El entrenamiento usó 72 transcripciones sintéticas etiquetadas con un límite de 40 tokens por ejemplo, 120 actualizaciones AdamW de lote completo con tasa 0,025, pérdida de entropía cruzada y una escala de logits fija de 5. La decisión final aplica un umbral de confianza de 0,80: cualquier predicción por debajo se recategoriza como `ambient`.

No hay innovaciones técnicas destacables más allá del propio esquema de enrutamiento por intención. El autor indica explícitamente que la evaluación mide clasificación de transcripciones y que no se ha validado con voz en vivo, ruido acústico, atribución de hablante ni latencia de ejecución. Tampoco hay evidencia de entrenamiento con RLHF, DPO ni datos reales de usuarios.

## Capacidades

- Clasificación de texto en tres etiquetas: `ambient`, `steer` y `bounded_navigation`.
- Enrutamiento de comandos de voz a partir de transcripciones de hasta 40 tokens.
- Gestión de confianza mediante umbral: las predicciones con probabilidad inferior a 0,80 se devuelven como `ambient`.
- Detección de conversación de fondo o ruido conversacional (12 ejemplos de fondo correctamente clasificados en la evaluación sintética).
- Redirección de tareas en curso (`steer`) y peticiones acotadas de navegador (`bounded_navigation`).
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, razonamiento, código, matemáticas, visión ni audio.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Enrutamiento de comandos de voz en asistentes domésticos: la cabeza clasifica transcripciones cortas en `ambient`, `steer` o `bounded_navigation` para decidir si se ignora la entrada o se lanza una acción, siempre que el encoder MiniLM esté cargado y las acciones pasen validación en tiempo de ejecución.
- Filtro de conversación de fondo en micrófonos siempre activos: al devolver `ambient` cuando la confianza es inferior a 0,80, evita activar acciones por charla ambiental, aunque el autor no ha validado este comportamiento con audio real.
- Prototipado de pipelines de intención para investigación: sirve como ejemplo mínimo reproducible de cómo entrenar una cabeza lineal de 1.155 parámetros sobre un encoder congelado con un conjunto sintético de 72 ejemplos.
- Control de navegación acotada en interfaces de voz: para peticiones simples del tipo "abre el resultado inferior", la etiqueta `bounded_navigation` puede disparar una acción de navegador predefinida tras validación independiente.
- Redirección de tareas en asistentes con estado: la etiqueta `steer` permite señalar que el usuario quiere cambiar el rumbo de una tarea en curso, integrándose en un orquestador que gestione el estado.
- Evaluación comparativa de cabezas de clasificación: al ser un artefacto pequeño y con receta publicada, resulta útil como línea base para medir el efecto de ampliar el conjunto sintético o cambiar el umbral de confianza.
- Docencia y experimentación con MiniLM: permite ilustrar el flujo completo de extracción de embeddings con un encoder congelado y entrenamiento de una cabeza de clasificación sin GPU dedicada.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la evaluación sintética del propio autor:

| Conjunto | Ejemplos | Aciertos | Notas |
|---|---|---|---|
| Transcripciones sintéticas reservadas | 32 | 32/32 (100 %) | Incluye 12 ejemplos de fondo (`ambient`) |
| Transcripciones sintéticas de entrenamiento | 72 | No disponible | Usadas para 120 actualizaciones AdamW |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La evaluación mide exclusivamente clasificación de transcripciones sintéticas; no hay datos de voz real, ruido acústico ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. La cabeza ocupa 1.155 parámetros y el encoder MiniLM congelado 22,7 M de parámetros, lo que en fp32 ronda los 90 MB de pesos más el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una RTX 3060 o incluso CPU es más que suficiente para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: el autor documenta un script `predict.py` que usa el paquete `fastcu` de OpenDive, PyTorch y safetensors, descargando el encoder con `hf download sahilmahendrakar/Kinglet-2B --revision e372a5465c8f4fe39a48f9029d8c78930e30c6b9 --include 'gate/*'`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una cabeza de clasificación de este tamaño.
- Latencia y throughput estimados: no disponibles. El autor indica explícitamente que no ha validado la latencia en tiempo de ejecución.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. La categoría es muy específica (cabezas de clasificación de intención entrenadas sobre encoders congelados) y el repositorio no cita alternativas. Como referencia estructural, cualquier clasificador de texto basado en MiniLM de 22,7 M de parámetros con una cabeza lineal de 3 clases sería funcionalmente equivalente, pero no se dispone de datos de benchmarks ni de licencias de esos hipotéticos comparables para establecer una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSkyDiver steering head | 1.155 (cabeza) + 22,7 M (encoder) | 40 tokens | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con transcripciones sintéticas: no hay validación con voz real, ruido acústico, acentos ni variación de hablante.
- El conjunto de evaluación es muy pequeño (32 ejemplos), por lo que el 100 % de acierto no es extrapolable a producción.
- El autor advierte de que OpenSkyDiver no usa esta cabeza en su ruta en vivo.
- Todas las acciones derivadas de las etiquetas requieren validación independiente en tiempo de ejecución.
- Ventana de contexto limitada a 40 tokens: transcripciones más largas quedan truncadas o fuera de distribución.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos en `steer` o `bounded_navigation` con entradas ambiguas.
- Sesgos desconocidos: no se ha publicado análisis de sesgo; el conjunto sintético de 72 ejemplos no permite caracterizarlos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el encoder MiniLM base se distribuye bajo la misma licencia desde el componente `gate/` de Kinglet-2B.
- Dependencia de una revisión concreta del repositorio base (`e372a5465c8f4fe39a48f9029d8c78930e30c6b9`): cambios en Kinglet-2B pueden romper la compatibilidad de dimensiones o embeddings.
- Repositorio con 0 descargas y 0 likes: sin comunidad ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/jakemoshel/openskydiver-steering-head
- Modelo base Kinglet-2B: https://huggingface.co/sahilmahendrakar/Kinglet-2B
- Resultado de búsqueda web (no relacionado con el modelo): https://www.finance4.net/best-nft-aggregator-tools/
