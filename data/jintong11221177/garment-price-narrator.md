# Jintong11221177/garment-price-narrator

## Resumen

Garment price narrator es un pipeline de evaluación y explicabilidad publicado por Jintong (Doris) Hou como proyecto final del curso DAF CV. No es un modelo entrenado desde cero, sino un runner que combina un modelo de visión-lenguaje (SmolVLM-256M-Instruct) con las salidas exportadas de un predictor de precios de prendas (flat-lay price predictor, de Linkai) para generar explicaciones verificables sobre por qué una prenda tiene un precio estimado determinado. El sistema toma una foto de prenda y un recibo de precios, y produce una narración que compara el precio predicho con la mediana de entrenamiento de esa categoría, enumera los factores que subieron o bajaron la estimación y cuantifica el efecto de ocultar el logo.

El interés técnico reside en su enfoque de verificación: la narración se compone a partir de frases ancladas al recibo y se comprueba contra las observaciones visuales permitidas, el intervalo de confianza, los factores firmados y el estado de marca. Sobre 50 recibos del equipo, las 50 explicaciones de tres pasos coincidieron con el recibo, mientras que el enfoque de un solo paso del VLM alucinó importes en 14 de 50 notas y omitió el precio predicho en 18 de 50. Es, por tanto, una pieza de evaluación y reproducibilidad más que un modelo de propósito general.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con licencia no disponible y soporte exclusivo de inglés. Su relevancia es metodológica: demuestra cómo acotar un VLM pequeño con comprobaciones deterministas para tareas de explicación sensible a cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline sobre SmolVLM-256M-Instruct (VLM) con capa de composición y verificación determinista |
| Parametros totales | 256M (modelo base SmolVLM-256M-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio distribuye código Python y artefactos JSON/JSONL; los pesos del VLM se descargan desde el checkpoint de HuggingFaceTB) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo propio. Se apoya en SmolVLM-256M-Instruct, un VLM de 256 millones de parámetros, para dos funciones: la descripción visual ciega (cuatro preguntas de solo imagen sobre corte, sastrería, herrajes y apariencia superficial) y la generación de una nota de comparación de un solo paso cuando recibe imagen y hechos de precios juntos. El resto del pipeline es código determinista: `inputs.py` y `core.py` leen el recibo exportado, verifican la aritmética en céntimos enteros y localizan la foto correspondiente; `narration.py` selecciona frases ancladas al recibo y valida el texto final contra las observaciones permitidas, la estimación puntual, el intervalo, los factores firmados en orden, el estado de marca y el efecto del logo.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO para este repositorio, ya que no entrena pesos. La innovación destacable es la verificación post-generación: toda afirmación numérica debe coincidir con el recibo, y las afirmaciones visuales se filtran contra una lista de observaciones permitidas. Además, se añadió una comprobación de categoría tras detectar que el lector visual proponía mangas en 17 pares de pantalones o shorts.

## Capacidades

- Generación de explicaciones de precios de prendas ancladas a un recibo exportado, con estimación puntual, intervalo del 80% y factores firmados.
- Descripción visual ciega de imágenes de prendas mediante cuatro preguntas acotadas (corte, sastrería, herrajes, apariencia superficial).
- Cuantificación del efecto de una intervención contrafactual: grisar el logo y recalcular la estimación (en el ejemplo r01, de 373,67 a 400,71 dólares).
- Verificación automática de la narración contra el recibo y las observaciones permitidas.
- Evaluación de robustez mediante inyección de afirmaciones incorrectas y cambio de recibos para comprobar si la explicación invierte su dirección.
- Pilotaje de lectura humana a ciegas con formularios y puntuación de respuestas.
- Reproducción por lotes con reanudación desde observaciones guardadas.
- Soporte multilingüe: solo inglés.

## Casos de uso

- Auditoría de un predictor de precios de moda: el pipeline permite comprobar, para cada prenda, si la explicación generada respeta la estimación del modelo y los factores del recibo, útil para equipos que necesitan trazabilidad antes de desplegar un sistema de pricing.
- Investigación en explicabilidad de modelos de visión: sirve como banco de pruebas para medir cuánto alucina un VLM pequeño al narrar cifras y cómo una capa determinista lo corrige.
- Evaluación de robustez contrafactual: cambiar el recibo y verificar que la explicación invierte su dirección es un test reproducible de sensibilidad a la evidencia, aplicable a cualquier sistema de narración de decisiones.
- Docencia y reproducibilidad: el demo del jacket r01 con resultado esperado (373,67 dólares, intervalo 301,40–450,10) permite reproducir el experimento completo en CPU con Python 3.11 en macOS o Linux.
- Control de calidad de descripciones visuales: la comprobación de categoría que suprime mangas en pantalones o shorts ilustra cómo filtrar afirmaciones visuales inválidas en pipelines de etiquetado.
- Estudios de comprensión humana: el piloto de lectura a ciegas (marcar high, low o unclear frente a la mediana de categoría) sirve para validar si las explicaciones son interpretables por lectores no técnicos.
- Integración en un sistema de e-commerce: como capa de justificación de precios mostrada a compradores o revisores internos, siempre que se resuelva la licencia y se valide la corrección visual de forma independiente.

## Benchmarks y rendimiento

Resultados sobre los 50 recibos del equipo, según la model card:

| Metrica | Resultado |
|---|---|
| Explicaciones de tres pasos que coinciden con el recibo | 50/50 |
| Notas de un paso del VLM con importe ausente del recibo | 14/50 |
| Notas de un paso del VLM que omiten el precio predicho | 18/50 |
| Notas verificadas que invierten dirección al mover el recibo a través de la mediana | 50/50 |
| Pares de pantalones o shorts con mangas propuestas por el lector visual | 17 |
| Notas finales que conservan al menos un detalle de apariencia | 42/50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores describen la narración sobre fotos que el modelo de precios ya había visto durante su entrenamiento; la corrección visual y la comprensión humana requieren evaluación independiente según el propio autor.

## Requisitos de hardware

- CPU suficiente para el demo y la reproducción, según la model card.
- Python 3.11 en macOS o Linux.
- El checkpoint del VLM (SmolVLM-256M-Instruct, 256M parámetros) se descarga en la primera ejecución; puede usarse una copia local con `--vlm /path/to/snapshot`.
- Los pesos del modelo de precios no son necesarios para reproducir sus recibos exportados.
- VRAM estimada: no disponible; por el tamaño del VLM (256M), es previsible que quepa en GPU de consumo, pero no se documenta cifra concreta.
- GPU recomendadas: no disponible.
- Opciones de despliegue: ejecución mediante `run.py`, `replay.py` y `blind_test.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Garment price narrator (este) | 256M (VLM base) | no disponible | Pipeline de explicación y verificación sobre predictor de precios | no disponible | Hugging Face, 0 descargas |
| flat-lay price predictor (linsha1) | no disponible | no disponible | Predicción de precios de prendas en flat-lay | no disponible | Hugging Face |
| SmolVLM-256M-Instruct (HuggingFaceTB) | 256M | no disponible | VLM generalista de instrucciones | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- El lector visual propuso mangas en 17 pares de pantalones o shorts; la comprobación de categoría se añadió después de inspeccionar la muestra, por lo que pueden persistir errores visuales similares.
- El enfoque de un solo paso del VLM alucinó importes en 14 de 50 notas y omitió el precio predicho en 18 de 50, lo que evidencia riesgo de alucinación numérica si se usa sin la capa de verificación.
- Las cifras de evaluación describen fotos que el modelo de precios ya había visto en entrenamiento; no hay validación sobre datos no vistos.
- La corrección visual y la comprensión humana no se han evaluado de forma independiente según el autor.
- Solo soporta inglés.
- Licencia no disponible: no puede asumirse uso comercial sin aclaración del autor.
- Depende de un formato de entrada concreto (`receipts.jsonl` e imágenes coincidentes) y de la exportación de otro modelo; no es un modelo autónomo.
- Proyecto con 0 descargas y 0 likes, sin pipeline declarado en Hugging Face, lo que sugiere un artefacto académico sin mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jintong11221177/garment-price-narrator
- Resultados completos: https://huggingface.co/Jintong11221177/garment-price-narrator/blob/main/RESULTS.md
- Métricas del benchmark: https://huggingface.co/Jintong11221177/garment-price-narrator/blob/main/results/team-final/metrics.json
- Predictor de precios flat-lay: https://huggingface.co/linsha1/flatlay-price-predictor
- SmolVLM-256M-Instruct: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
