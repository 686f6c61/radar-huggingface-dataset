# majkelo33/bielik-4.5b-beniowski-lora

## Resumen

bielik-4.5b-beniowski-lora es un adaptador LoRA (PEFT) que se aplica sobre el modelo base speakleash/Bielik-4.5B-v3 para hacer que continúe texto en polaco en verso, imitando el estilo del poema *Beniowski* de Juliusz Słowacki. Lo publica el usuario majkelo33 como proyecto de aprendizaje; el código, las mediciones y la comparación con otros modelos están en el repositorio tadeusz-gpt. No es un modelo de chat ni una herramienta de análisis literario: solo escribe.

El adaptador pesa 25 MB y requiere descargar por separado el modelo base (unos 9,5 GB) tras aceptar sus condiciones. El entrenamiento se hizo sobre diez cantos de *Beniowski* (unos 254.000 caracteres de dominio público procedentes de Wolne Lektury) con LoRA de rango 16 sobre las proyecciones `q_proj` y `v_proj`, en una T4 gratuita de Colab en 7 minutos. Es relevante como ejemplo reproducible y de bajo coste de ajuste fino de un modelo de 4,5B en un dominio estilístico muy concreto, además de mostrar una evaluación honesta con pérdida por carácter en cantos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only (modelo base Bielik-4.5B-v3); rango r = 16, alpha = 32, módulos `q_proj` y `v_proj` |
| Parametros totales | 6.144.000 parámetros entrenados en el adaptador; modelo base de 4,5B (parámetros totales exactos del base: no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; los ejemplos de entrenamiento usan bloques de 256 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se entrega en safetensors float16; el ejemplo de uso carga el base en float16) |
| Idiomas soportados | polaco (pl) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El modelo base es Bielik-4.5B-v3 de speakleash, un transformer decoder-only en polaco; los detalles internos de su arquitectura (número de capas, cabezas, mecanismos de atención) no están disponibles en la información proporcionada. El adaptador es un LoRA de rango 16 y alpha 32 aplicado a las matrices `q_proj` y `v_proj`, con 6.144.000 parámetros entrenados. Se usó la versión del base con commit `bbe76e983911839bb163138a65770ef0d2a9c18f`.

El entrenamiento utilizó diez cantos de *Beniowski* de Słowacki, unos 254.000 caracteres obtenidos de Wolne Lektury (obra en dominio público). Hiperparámetros: tasa de aprendizaje 0,0002, lotes de 4 bloques de 256 tokens, precisión float16, semilla 0. Se ejecutaron tres épocas y se conservó la segunda por tener la menor pérdida de validación. Todo se entrenó en 7 minutos en una T4 gratuita de Colab. No se empleó RLHF ni DPO; el ajuste es únicamente supervisado sobre texto poético.

## Capacidades

- Continuación de texto en polaco en verso, imitando el estilo y la forma de *Beniowski* de Słowacki.
- Generación de texto con decodificación muestreada (el ejemplo usa temperature 0,8 y top_p 0,9).
- Escritura creativa en polaco con formato de estrofas y versificación aproximada.
- No soporta tool calling ni function calling.
- No está pensado para agentes ni razonamiento multi-paso.
- No es un modelo de chat: no sigue instrucciones conversacionales.
- No analiza, comprueba ni explica literatura.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de visión o audio.
- Multilingüismo limitado al polaco por construcción (idioma declarado: pl).

## Casos de uso

- Fomento de la lectura y la métrica en el aula: generar continuaciones de *Beniowski* a partir de un primer verso para que el alumnado analice ritmo y rima; el adaptador está ajustado exactamente al canto y al estilo del poema.
- Evaluación de técnicas de ajuste fino: servir como caso reproducible (LoRA r=16, 3 épocas, 7 minutos en T4) para comparar metodologías de PEFT con un conjunto de validación real (cantos V y XII no vistos).
- Prototipado de generación estilística de dominio público: crear borradores de poemas con estética romántica polaca sin preocupaciones de derechos de autor, ya que el texto de entrenamiento está en dominio público.
- Investigación sobre contaminación de datos: comprobar si un modelo base ya ha visto *Beniowski* comparando la pérdida antes y después del adaptador, tal como sugiere la propia model card.
- Demostración educativa de pipelines PEFT + Transformers: el código del ejemplo (carga del base en float16 con `device_map="auto"` y carga del adaptador con `PeftModel`) sirve como plantilla para enseñar el flujo completo de adaptadores.
- Benchmarking de modelos pequeños en polaco: usar las métricas de pérdida por carácter (1,165 base; 1,114 con versos en el prompt; 1,080 con adaptador) como línea base para comparar otros ajustes sobre Bielik-4.5B-v3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación es la pérdida por carácter en los cantos V y XII, no usados en entrenamiento (menor es mejor, una sola ejecución):

| Versión | Pérdida de test (por carácter) |
|---|---|
| Bielik 4.5B | 1,165 |
| Bielik 4.5B con versos de *Beniowski* en el prompt | 1,114 |
| Bielik 4.5B con este adaptador | 1,080 |

## Requisitos de hardware

- El adaptador ocupa 25 MB; el modelo base requiere descargar unos 9,5 GB.
- Inferencia en float16: el ejemplo de la model card se ejecutó en una GPU T4 (16 GB de VRAM) con `device_map="auto"`, de modo que cabe en una GPU consumer con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) y en GPUs de centro de datos (A100, H100).
- En cuantización de 4 u 8 bits sería viable en GPUs de 8-12 GB, aunque el autor no documenta cuantizaciones del base ni del adaptador.
- Despliegue: el flujo documentado es PEFT + Transformers en Python; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El dato más cercano es el tiempo de entrenamiento (7 minutos en una T4).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bielik-4.5b-beniowski-lora (este) | Adaptador de 6,14M parámetros sobre base de 4,5B | no disponible | Pérdida por carácter 1,080 en cantos no vistos | apache-2.0 | Hugging Face, 0 descargas, 1 like |
| speakleash/Bielik-4.5B-v3 (base) | 4,5B | no disponible | Pérdida por carácter 1,165 en el mismo test | no disponible en la información proporcionada | Hugging Face (público tras aceptar condiciones) |
| Bielik 4.5B + versos de *Beniowski* en el prompt | 4,5B | no disponible | Pérdida por carácter 1,114 en el mismo test | no disponible | Appetencia por prompt, sin entrenamiento adicional |
| Otros modelos de generación poética en polaco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los versos generados a menudo carecen de sentido, rima o ritmo estable, y pueden repetirse.
- El modelo base puede haber visto *Beniowski* durante su entrenamiento previo, y el adaptador podría reproducir líneas del poema; el autor indica que esto no se comprobó.
- Hereda los sesgos del modelo base y el lenguaje de un poema del siglo XIX.
- No es un modelo de chat: no sigue instrucciones ni mantiene conversaciones.
- No analiza, comprueba ni explica literatura; solo escribe continuaciones.
- Soporte de idioma limitado al polaco.
- Requiere aceptar las condiciones del modelo base antes de descargarlo.
- Existen riesgos de alucinación y de contenido incoherente; la pérdida por carácter se midió en una única ejecución, sin intervalos de confianza ni otras métricas.
- El modelo es un proyecto de aprendizaje con 0 descargas registradas en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/majkelo33/bielik-4.5b-beniowski-lora
- Modelo base: https://huggingface.co/speakleash/Bielik-4.5B-v3
- Código, mediciones y comparativas: https://github.com/michallitwin/tadeusz-gpt
- Fuente del texto de entrenamiento: https://wolnelektury.pl
