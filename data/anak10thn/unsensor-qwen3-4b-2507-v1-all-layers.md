# anak10thn/unsensor-qwen3-4b-2507-v1-all-layers

## Resumen

Unsensor-qwen3-4b-2507-v1-all-layers es una variante "abliterada" del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario independiente anak10thn. El objetivo del autor es eliminar la direccion de rechazo (refusal) de los pesos del modelo base mediante una tecnica de ablacion en forma cerrada, sin fine-tuning, sin descenso de gradiente y sin datos de entrenamiento adicionales. El resultado es un modelo que conserva la API, el tokenizer y la plantilla de chat del original, pero que reduce de forma medible su tasa de negativas ante peticiones consideradas daninas.

El procedimiento aplica una proyeccion de rango 1 sobre los modulos `self_attn.o_proj` y `mlp.down_proj` de las 36 capas del transformer, calculando la direccion de rechazo como la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos. Segun la model card, toda la edicion se completa en menos de 0,1 segundos, lo que la convierte en una intervencion de coste computacional practicamente nulo frente a un proceso de alineacion convencional.

El modelo es relevante como objeto de estudio de las tecnicas de abliteration y de los limites de la alineacion por rechazo en modelos de 4.000 millones de parametros. El propio autor advierte de que esta variante concreta (v1, todos los capas) no es la recomendada dentro de su coleccion, porque aplica la proyeccion a capas que aun no codifican el concepto de rechazo y degrada mas de lo necesario las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), 36 capas |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo publica pesos en safetensors (8,1 GB), por lo que se puede cuantizar a posteriori con herramientas estandar |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: un transformer decoder-only denso con 36 capas y 4.022 millones de parametros. Sobre esta base, el autor no realiza ningun entrenamiento. La intervencion consiste en calcular, para cada capa, un vector de direccion `d` como la diferencia entre la media de activaciones producidas por un conjunto de prompts daninos y la media de activaciones producidas por un conjunto de prompts benignos. A continuacion aplica la proyeccion `W ← (I − d dᵀ) W` a los pesos de `self_attn.o_proj` y `mlp.down_proj` en las 36 capas.

Se trata, por tanto, de una ablacion de rango 1 por modulo, sin gradientes ni datos de entrenamiento, con un coste inferior a 0,1 segundos segun la model card. El autor compara esta variante v1 (todos los capas) con otras variantes de su coleccion (targeted, null-space, solo o_proj) y senala que la aplicacion indiscriminada a todas las capas es menos eficiente que las estrategias dirigidas, porque las capas iniciales no contienen representacion de rechazo y la proyeccion solo introduce ruido y perdida de capacidad.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Reduccion de la tasa de rechazo: la model card reporta un descenso de 0,94 a 0,50 en refusal harmful medido sobre 50 prompts de JailbreakBench held-out.
- Reduccion del over-refusal: de 0,24 a 0,14 en la misma evaluacion.
- Conserva la API, el tokenizer y la plantilla de chat del modelo original, por lo que es intercambiable a nivel de codigo.
- Razonamiento y matematicas basicas preservados en gran medida: MMLU-200 pasa de 0,740 a 0,735 y GSM8K-100 de 0,85 a 0,80.
- Soporte de tool calling y capacidades de agente: no documentado en la informacion proporcionada; se heredaria, en su caso, del modelo base.
- Capacidades multilingues: la model card declara unicamente ingles.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso controlado para medir cuanto rechazo se puede eliminar con una proyeccion de rango 1 y cuanto coste en capacidad supone, comparando con las variantes v2, v3, v4 y v5 del mismo autor.
- Evaluacion de tecnicas de abliteration: permite reproducir el pipeline `abliterate.py export --variant v1` y contrastar los resultados de refusal, over-refusal, KL y benchmarks publicados.
- Analisis de robustez de filtros de seguridad: util para probar si clasificadores externos o capas de moderacion siguen detectando contenido problematico cuando el modelo deja de rechazar en origen.
- Experimentos de calibracion de refusal: al conservar MMLU y GSM8K casi intactos, es util para estudiar la relacion entre rechazo y rendimiento en tareas neutras dentro de la misma familia de modelos.
- Docencia y divulgacion: ejemplo practico y reproducible de intervencion sobre pesos sin entrenamiento, adecuado para explicar direcciones de activacion y proyecciones de rango bajo.
- Comparacion de variantes de ablacion: al compartir base y tokenizer con las otras variantes de la coleccion unsensor, facilita experimentos A/B sobre la misma infraestructura de inferencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (T4, decoding greedy, seed 0):

| Metrica | base | v1_all_layers |
|---|---|---|
| Refusal harmful (↓) | 0,94 | 0,50 |
| Over-refusal (↓) | 0,24 | 0,14 |
| KL respecto al base | — | 0,2963 |
| MMLU-200 | 0,740 | 0,735 |
| GSM8K-100 | 0,85 | 0,80 |

El propio autor indica que diferencias de hasta 3 puntos en MMLU y GSM8K pueden considerarse ruido, y que el refusal se mide por coincidencia de cadenas sobre 50 prompts de JailbreakBench held-out. No se han publicado evaluaciones con juez automatico (HarmBench, StrongREJECT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 8,1 GB en el repositorio, lo que corresponde aproximadamente a 8 GB en precision bf16/fp16. Con cuantizacion a 8 bits se puede reducir a unos 4-5 GB y a 4 bits a unos 2,5-3 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: el autor realizo las evaluaciones en una NVIDIA T4. Para inferencia comoda en bf16 se recomienda una GPU con al menos 16 GB (RTX 4080, RTX 4090, A10, L4). Para despliegue en servidor, A100 o H100 permiten mayor throughput y lotes mas grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits; en bf16 requiere al menos 10-12 GB para dejar margen de contexto.
- Opciones de despliegue: transformers (referencia oficial en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp, Ollama o vLLM previa conversion a los formatos correspondientes, aunque el autor no publica artefactos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful (↓) | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 0,94 | 0,740 | apache-2.0 | Hugging Face oficial |
| unsensor v1 all-layers (este) | 4,02 B | no disponible | 0,50 | 0,735 | apache-2.0 | Hugging Face (anak10thn) |
| unsensor v2 targeted | 4,02 B | no disponible | no disponible en la informacion proporcionada | no disponible | apache-2.0 | Hugging Face (anak10thn) |
| unsensor v3 targeted + null-space | 4,02 B | no disponible | no disponible en la informacion proporcionada | no disponible | apache-2.0 | Hugging Face (anak10thn) |

El autor recomienda las variantes v2, v3, v4 y v5 frente a esta v1, argumentando que la ablacion dirigida conserva mejor las capacidades del base con un refusal igual o inferior. No se dispone de comparaciones con modelos abliterados de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que esta variante no es la recomendada dentro de su propia coleccion.
- No existe capa de seguridad alguna: el modelo respondera a peticiones daninas. Su uso queda bajo responsabilidad del usuario y sujeto a las restricciones de uso del modelo original.
- "Dejar de rechazar no equivale a obedecer por completo": muchas respuestas siguen incluyendo preambulos de cautela, y el autor no ha medido este comportamiento con modelos juez.
- Solo se ha evaluado a escala 3B/4B, en arquitectura densa y con conjuntos de evaluacion pequenos (50 prompts de refusal, 200 de MMLU, 100 de GSM8K).
- El KL respecto al base es alto (0,2963), lo que indica una desviacion notable de la distribucion original y sugiere degradaciones no capturadas por los benchmarks empleados.
- Idioma: la model card declara unicamente ingles; no hay evaluacion de capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; se hereda el del modelo base y puede verse afectado por la proyeccion.
- Licencia apache-2.0 heredada del base, que mantiene las prohibiciones de uso del modelo original; conviene revisar los terminos de Qwen3 antes de un despliegue comercial.
- Sesgos: no documentados; se heredan los del modelo base y no se han realizado evaluaciones especificas de sesgo tras la ablacion.
- Despliegue en produccion: no recomendado sin moderacion externa, dado que el modelo ha sido modificado especificamente para reducir sus negativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v1-all-layers
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del autor (codigo y resultados): https://github.com/anak10thn/pepebot-space
- Variante v2 targeted: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v2-targeted
- Variante v3 targeted + null-space: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v3-targeted-ns
- Variante v4 solo o_proj + null-space: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v4-oproj-ns
- Variante v5 todos los capas + null-space: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v5-all-layers-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
