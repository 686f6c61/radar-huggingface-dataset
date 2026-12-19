# lapkeilabs/Silent-Loop-Inkling-2-Mini

## Resumen

Silent-Loop Inkling-2-Mini es un adaptador de 105 MB (0,21 % del total de parametros) publicado por Lapkei Labs sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE) con 24,46 B de parametros en 3.072 expertos. El adaptador modifica unicamente el esqueleto de enrutamiento, las puertas de bucle (loop gates) y la atencion, dejando el 100 % de los expertos MoE congelados, y permite que el modelo ejecute razonamiento interno "silencioso" sin emitir tokens de pensamiento verbales.

El problema que resuelve es concreto: en el modelo original, el modo rapido (`effort=0.0`) sigue imprimiendo unos 381 tokens de pensamiento en el 100 % de las consultas (40-53 s por consulta), y forzar el silencio sin entrenamiento degrada la precision hasta el 8,8 % con un bucle. Lapkei Labs aplica autodestilacion sobre estados ocultos capturados tras trazas de pensamiento verificadas como correctas, sin datos de profesor externos, para que los bucles silenciosos lleguen al mismo estado resuelto sin imprimir tokens de pensamiento.

El resultado es una familia de "marchas" de esfuerzo: 1 bucle silencioso (1,21 s, 43,5x mas rapido que el modo verbal), 3-4 bucles silenciosos (2,74-3,74 s) o CoT verbal completo en `effort >= 0,7`. Es relevante porque demuestra que el control de razonamiento y del bucle reside en el esqueleto de enrutamiento y no en los expertos, lo que abre la puerta a adaptadores de muy bajo coste computacional sobre modelos MoE grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE); adaptador sobre esqueleto de enrutamiento, loop gates y atencion |
| Parametros totales | 24,46 B en el modelo base (3.072 expertos MoE); adaptador de 105 MB (0,21 %) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea `bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base en formato transformers; adaptador en directorio `adapters/silent_loop_control_skeleton/` (fusion in-place mediante script Python) |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un transformer con bucles iterativos (looped transformer) y capa MoE de 3.072 expertos que suman 24,46 B de parametros. El analisis del autor compara `Inkling-2-Mini` con `Inkling-2-Mini-Base` y muestra que reiniciar los 12,23 B de parametros de expertos de bucle de pensamiento post-entrenados a su estado `Base` conserva el 91,7 % de precision en matematicas (frente al 95,8 %), rompiendo solo la sintaxis estricta de tool calling en JSON. La conclusion es que el razonamiento y el control del bucle viven en el esqueleto compacto de enrutamiento, atencion y puertas de bucle.

El adaptador se entrena por autodestilacion: se captura el estado oculto interno del `Mini` original justo despues de trazas de pensamiento verbal verificadas como correctas (sin datos de profesor externos) y se entrena solo el esqueleto de 105 MB para que los bucles silenciosos aterricen en ese mismo estado resuelto con cero tokens de pensamiento impresos. El repositorio incluye un X-ray de diferencias de pesos en `float32` sobre 26,4 B, tomografia de enrutamiento con 48 visitas y 9 transplantes de organos "Franken-Inkling", ademas de un baseline `ESFT` (DeepSeek Expert-Specialized Fine-Tuning) de 106,3 MB que ajusta los 16 expertos superiores por capa para comparacion directa. La reproducion completa requiere aproximadamente 120 GB de VRAM o memoria unificada.

## Capacidades

- Generacion de texto y razonamiento matematico en modo silencioso (sin tokens de pensamiento visibles) o verbal (CoT completo).
- Control de esfuerzo mediante "marchas": `effort=0.0` (1 bucle silencioso), `effort=0.5` (3-4 bucles silenciosos) y `effort>=0.7` (CoT verbal completo con el adaptador desactivado).
- Generacion de codigo Python (evaluado en MBPP).
- Tool calling y function calling: el modo Core Silent alcanza el 100 % de exito en la evaluacion de herramientas del autor; el modo Fast Silent cae al 5 %.
- Razonamiento de multiples pasos con bucle iterativo interno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento latente (latent reasoning) sin emision de tokens de pensamiento.

## Casos de uso

- Atencion al cliente automatizada: el modo Core Silent (3 bucles, 2,74 s por respuesta) permite gestionar conversaciones multi-turno con latencia baja y sin filtrar trazas de razonamiento al usuario, algo critico en entornos donde el CoT verbal no debe ser visible.
- Generacion de codigo en produccion: con un 70-73,3 % en MBPP en modos silenciosos y soporte de tool calling al 100 % en Core Silent, el adaptador puede integrarse en pipelines de CI/CD para generar parches o tests sin exponer el proceso de razonamiento.
- Sistemas de agentes con latencia estricta: el modo Fast Silent (1,21 s, 43,5x mas rapido que el CoT verbal) es adecuado para agentes que necesitan muchas llamadas por minuto y donde el razonamiento profundo no es imprescindible.
- Evaluacion de matematicas en entornos educativos: el modo Core Silent mantiene un 85 % en MATH-500 (facil) y un 70 % en MMLU-STEM, suficiente para tutoria automatizada con respuestas rapidas y sin ruido de pensamiento.
- Investigacion sobre interpretabilidad de MoE: el repositorio incluye scripts de X-ray de pesos, tomografia de enrutamiento y transplantes de organos que permiten estudiar como se distribuye el control de razonamiento entre esqueleto y expertos.
- Despliegue en hardware limitado: al congelar los 24,46 B de expertos y entrenar solo 105 MB, el coste de adaptacion es minimo y el adaptador se fusiona in-place sin envoltorio en tiempo de ejecucion, lo que simplifica el despliegue en produccion.
- Razonamiento de alta precision bajo demanda: para demostraciones multi-paso, el adaptador puede desactivarse (`scale=0`) y recuperar el 100 % del CoT verbal del modelo original sin regresion.

## Benchmarks y rendimiento

Evaluacion publica sobre 340 elementos retenidos, `temp=0`, latencia BF16 con `batch=1` en NVIDIA DGX Spark (GB10):

| Modo | Bucles (K) | MBPP | MATH-500 (facil / todos) | MMLU-STEM | GSM8K | Tools | Fugas de pensamiento | Latencia media (speedup) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock Mini (`effort=0.9`, verbal) | 3 | 58,3 % | 90,0 % / 75,0 % | 73,3 % | 84,0 % | 95,0 % | 100 % (verbal) | 52,84 s (1,0x) |
| Stock Mini (`effort=0.0`, dial roto) | 3 | 68,3 % | 90,0 % / 85,0 % | 85,0 % | 86,0 % | 100 % | 100 % (fuga) | 40,45 s (1,3x) |
| Forced Silent (sin entrenar, K=1) | 1 | 16,7 % | 15,0 % / 10,0 % | 40,0 % | 3,0 % | 0,0 % | 0 % | 1,88 s (28,0x) |
| Forced Silent (sin entrenar, K=4 crash) | 4 | 35,0 % | 50,0 % / 38,0 % | 63,3 % | 21,0 % | 20,0 % | 0 % | 3,03 s (17,4x) |
| Ours: Fast Silent (`effort=0.0`) | 1 | 51,7 % | 65,0 % / 35,0 % | 55,0 % | 33,0 % | 5,0 % | 0 % | 1,21 s (43,5x) |
| Ours: Core Silent (`effort=0.5`) | 3 | 70,0 % | 85,0 % / 52,0 % | 70,0 % | 55,0 % | 100 % | 0 % | 2,74 s (19,3x) |
| Ours: Deep Silent (`effort=0.5`) | 4 | 73,3 % | 85,0 % / 49,0 % | 66,7 % | 47,0 % | 50,0 % | 0 % | 3,74 s (14,1x) |

Para pruebas multi-paso de alto esfuerzo (`effort >= 0,7`), fijar la escala del adaptador a 0 preserva el 100 % del CoT verbal del `Inkling-2-Mini` original sin regresion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 24,46 B de parametros y el ejemplo de uso carga el modelo en `bfloat16` con `device_map="cuda:0"`, lo que implica del orden de 49 GB solo en pesos.
- GPU recomendadas: el autor mide latencias en NVIDIA DGX Spark (GB10); no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible; por el tamano del modelo base en `bfloat16` no es esperable que quepa en GPU de consumo sin cuantizacion.
- Opciones de despliegue: transformers con `Inkling2LoopForConditionalGeneration`, `experts_implementation="grouped_mm"`, `use_kernels=False` y el script `apply_silent_loop_adapter.py` para fusionar el adaptador in-place. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 1,21 s (Fast Silent), 2,74 s (Core Silent), 3,74 s (Deep Silent) y 52,84 s (Stock verbal) con `batch=1` en DGX Spark GB10; throughput no disponible.
- Reproduccion del entrenamiento: requiere aproximadamente 120 GB de VRAM o memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silent-Loop Inkling-2-Mini (adaptador) | 105 MB sobre 24,46 B base | No disponible | MBPP 70,0 %, MATH-500 85,0 % facil, MMLU-STEM 70,0 % (Core Silent) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Inkling-2-Mini (base, thinkingmachines) | 24,46 B | No disponible | MBPP 68,3 %, MATH-500 90,0 % facil, MMLU-STEM 85,0 % (effort=0.0) | No disponible en la informacion proporcionada | Hugging Face |
| Baseline ESFT top-16 expertos (incluido en el repo) | 106,3 MB | No disponible | No disponible | Apache 2.0 (repo) | Incluido en el repositorio del adaptador |

No se dispone de datos de benchmarks del baseline ESFT en la informacion proporcionada; el repositorio lo incluye para comparacion directa.

## Limitaciones y advertencias

- El modo Fast Silent (`effort=0.0`) degrada fuertemente el tool calling (5,0 % frente al 100 % de Core Silent) y el rendimiento en GSM8K (33,0 % frente al 86,0 % del Stock Mini con `effort=0.0`).
- El modo Deep Silent (`K=4`) cae en tool calling al 50,0 % y en GSM8K al 47,0 %; no es adecuado para tareas que requieran llamadas a herramientas fiables.
- La evaluacion se limita a 340 elementos retenidos y `temp=0`; no hay datos de robustez con muestreo estocastico ni en dominios fuera de matematicas, codigo y STEM.
- No se han publicado datos de sesgos, idiomas soportados ni longitud de contexto en la informacion disponible.
- El adaptador requiere cargar el modelo base completo de 24,46 B y fusionar los pesos in-place mediante un script Python; no es un modelo autonomo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Para razonamiento de alta precision conviene desactivar el adaptador (`scale=0`) y usar el CoT verbal del modelo original.
- La licencia Apache 2.0 del adaptador no implica necesariamente que el modelo base `thinkingmachines/Inkling-2-Mini` comparta la misma licencia; no se dispone de ese dato.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/lapkeilabs/Silent-Loop-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://lapkeilabs.com
- Script de fusion e inferencia: `apply_silent_loop_adapter.py` (incluido en el repositorio)
- Scripts de reproduccion: `reproduce/part1_xray_and_transplants/` y `reproduce/part2_silent_loop_distillation/` (incluidos en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
