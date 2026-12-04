# davoodwadi/choice-4b

## Resumen

CHOICE-4B es un modelo de decision de pesos abiertos desarrollado por Davood Wadi (con la colaboracion de Ma) para simular elecciones humanas en encuestas conjoint, experimentos de eleccion discreta y tareas estructuradas de preferencia. Se libera junto al articulo "Training Decision Models for Simulating Human Respondents" (Wadi y Ma, 2026) y forma parte de una familia de tres tamano (0.8B, 4B y 9B) construida sobre la serie KEV de Qwen3.5.

A diferencia de un LLM generativo, CHOICE-4B no produce texto libre: puntua simultaneamente todas las opciones presentadas en un unico forward pass y devuelve probabilidades de eleccion condicionales exactas sobre conjuntos de opciones de tamano arbitrario, sin muestreo Monte Carlo ni rechazos de seguridad. Esto lo convierte en una herramienta especifica para investigacion de mercados, economia conductual y ciencias sociales computacionales.

El modelo se inicializa desde el checkpoint KEV-4B (que envuelve Qwen3.5-4B-Base con un cabezal pointer query-key) y se entrena mediante entropia cruzada a nivel de encuestado sobre 169.927 tareas de eleccion humana agrupadas de ocho estudios empiricos. La licencia es Apache 2.0 y el repositorio ocupa 1,1 GB en formato PEFT/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-4B-Base con cabezal pointer query-key (head_dim = 256) y adaptador LoRA |
| Parametros totales | 4B (backbone base; adaptador LoRA r = 128 sobre todas las proyecciones de atencion, MLP y Gated DeltaNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se carga en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint PEFT con cabezal pointer, formato nativo `kev`) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B-Base (revision `1001bb4d826a52d1f399e183466143f4da7b741b`), cargado en bfloat16, inicializado desde el checkpoint KEV-4B de Jared Palmer. Sobre el backbone se anade un cabezal pointer query-key con dimension 256 que opera sobre los tokens `<decide>` y `</opt>`, de modo que el modelo puntua cada opcion presentada y normaliza las puntuaciones en probabilidades de eleccion condicional exactas. El adaptador es un LoRA de rango 128 con alpha 128 (ratio 1) y dropout 0.05, aplicado a todas las proyecciones de atencion, MLP y Gated DeltaNet.

El entrenamiento usa entropia cruzada a nivel de encuestado sobre 169.927 tareas de eleccion de 29.896 encuestados, agregadas de ocho estudios empiricos (Electricity, Drones, Consumer rights, AI & offshoring, Vaccine incentives, Vaccine attributes, Food labels y Vending choice), con 14 variantes de tarea y conjuntos de opciones de entre 2 y 16 alternativas. Se optimiza con AdamW (beta1 0.9, beta2 0.999, epsilon 1e-8), learning rate pico 5e-5, schedule OneCycle coseno con 10% de warmup, weight decay 0.01, clipping de norma de gradiente 1.0, mini-batches de hasta 40 tareas de una misma variante, 3 epocas (12.765 pasos) y semilla 42. El checkpoint seleccionado es el paso 8.960 (epoca 2.11), elegido por la menor entropia cruzada normalizada por azar (nCE) promedio en validacion sobre Flights y EV adoption, evaluada cada 256 pasos. Estos dos conjuntos se excluyeron estrictamente del entrenamiento y se reservaron solo para seleccion de checkpoint.

## Capacidades

- Puntuacion de conjuntos de eleccion de tamano arbitrario en un unico forward pass, con probabilidades condicionales exactas que suman 1.0.
- Modelado de eleccion discreta y analisis conjoint con atributos estructurados (precio, marca, caracteristicas, etc.).
- Simulacion de encuestados sinteticos para estudios de preferencia declarada.
- Soporte de tareas multi-pregunta mediante el campo `state` y la lista `questions` del formato de entrada.
- Inferencia en CUDA, CPU y Apple Silicon (MLX) a traves de la libreria `kev`.
- Sin rechazos de seguridad ni generacion de texto libre: el modelo solo devuelve distribuciones de eleccion.
- Capacidades multilingues: no disponibles (no se documentan).
- Tool calling, agentes y razonamiento multi-paso: no disponibles (fuera del proposito del modelo).

## Casos de uso

- Investigacion de mercados con conjoint: el modelo puntua alternativas de producto definidas por atributos y devuelve cuotas de eleccion simuladas, util para estimar disposicion a pagar antes de lanzar un estudio de campo.
- Simulacion de encuestados sinteticos: permite generar respuestas de eleccion para escenarios hipoteticos y comparar contrafactuales sin reclutar panelistas, gracias a las probabilidades exactas por opcion.
- Diseno experimental de estudios de eleccion discreta: sirve para pre-testear disenos (numero de alternativas, niveles de atributos) y detectar tareas con baja discriminacion antes del trabajo de campo.
- Politica publica y economia conductual: evaluacion de incentivos (vacunacion, derechos del consumidor, etiquetado alimentario) modelando la probabilidad de eleccion ante distintos disenos de atributos.
- Analisis de adopcion tecnologica: simulacion de eleccion de vehiculo electrico o de servicios con atributos de precio y prestaciones usando el modelo entrenado con datos de estudios de adopcion.
- Investigacion metodologica: banco de pruebas para comparar modelos de decision frente a modelos de utilidad aleatoria clasicos (logit, mixed logit) en tareas de eleccion estructurada.
- Educacion y divulgacion: demostraciones interactivas de teoria de eleccion discreta con probabilidades interpretables y reproducibles.

## Benchmarks y rendimiento

La model card menciona diagnosticos de validacion sobre `Flights` y `EV adoption` (nCE seleccionado por checkpoint), pero los valores numericos no se incluyen en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 8-9 GB para el backbone de 4B mas el adaptador LoRA y el cabezal pointer (estimacion a partir del tamano del repositorio de 1,1 GB, que corresponde solo al adaptador; el backbone completo debe cargarse aparte).
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) en bfloat16; en CPU y Apple Silicon (MLX) tambien es viable.
- Opciones de despliegue: libreria `kev` (obligatoria, se instala desde el repositorio GitHub de Jared Palmer); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHOICE-4B | 4B | No disponible | Eleccion discreta / conjoint | Apache 2.0 | Hugging Face (requiere `kev`) |
| CHOICE-0.8B | 0.8B | No disponible | Eleccion discreta / conjoint | Apache 2.0 | Hugging Face (requiere `kev`) |
| CHOICE-9B | 9B | No disponible | Eleccion discreta / conjoint | Apache 2.0 | Hugging Face (requiere `kev`) |
| KEV-4B (inicializacion) | 4B | No disponible | Modelo base con cabezal pointer | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contaminacion de benchmarks: no debe evaluarse CHOICE-4B como test no visto sobre ninguno de los ocho conjuntos de entrenamiento (Electricity, Drones, Consumer rights, AI & offshoring, Vaccine incentives, Vaccine attributes, Food labels, Vending choice).
- El modelo esta especializado exclusivamente en tareas de eleccion estructurada; no genera texto, no responde preguntas abiertas y no soporta tool calling ni agentes.
- Los sesgos de los estudios de origen (poblaciones, paises, contextos de encuesta) se heredan en las probabilidades simuladas; no se documentan analisis de sesgo.
- Riesgo de extrapolacion: fuera de la distribucion de atributos y tamanos de conjunto de opciones vistos en entrenamiento (2 a 16 alternativas), la calibracion de las probabilidades no esta garantizada.
- Idiomas soportados no documentados; el uso en castellano no esta validado.
- Dependencia de la libreria `kev`, instalada desde GitHub, sin soporte documentado para stacks de despliegue estandar (vLLM, TGI, llama.cpp).
- Uso comercial permitido por Apache 2.0, pero la calidad de las predicciones en produccion debe validarse contra datos reales del dominio de aplicacion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y comunidad practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davoodwadi/choice-4b
- Articulo (arXiv): https://arxiv.org/abs/2611.31613
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.31613
- Coleccion CHOICE: https://huggingface.co/collections/davoodwadi/choice-decision-models-6b11ddb87d6ceedd5d080d80
- Pipeline de datos (GitHub): https://github.com/davoodwadi/sim-respondents-data
- Libreria `kev` (GitHub): https://github.com/jaredpalmer/kev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Inicializacion KEV-4B: https://huggingface.co/jaredpalmer/kev-4b
- Modelo hermano CHOICE-0.8B: https://huggingface.co/davoodwadi/choice-0.8b
- Modelo hermano CHOICE-9B: https://huggingface.co/davoodwadi/choice-9b
