# Apartman/qwen35-4b-agro-route-lora

## Resumen

`Apartman/qwen35-4b-agro-route-lora` es un adaptador LoRA en BF16 de 123,9 MB entrenado sobre el modelo base `Qwen/Qwen3.5-4B` por el usuario Apartman. Su objetivo es especializar al modelo en enrutamiento estructurado (seleccion de herramientas y emision de JSON estricto), abstencion ante datos faltantes mediante la accion `ASK_FOR_DATA` y razonamiento agricola de tipo extractivo o basado en reglas, con soporte bilingue ingles-ruso.

El adaptador anade 32,46 millones de parametros entrenables (un 0,77 % del total del modelo base) con rango `r=16`, `alpha=32` y aplicacion `all-linear` restringida a texto (0 de 496 tensores de vision). Se entreno en 6,1 minutos sobre una unica GPU de consumo RTX 5060 Ti de 16 GB, con un pico de 10,8 GB de VRAM, lo que lo convierte en un ejemplo reproducible de ajuste fino economicamente accesible.

Su relevancia radica en que demuestra una mejora muy amplia y estadisticamente significativa frente al modelo base en tareas de enrutamiento JSON: pasa de un 48,9 % a un 84,4 % en el conjunto interno `test_90` y de un 50,7 % a un 72,0 % en un conjunto externo fuera de distribucion `holdout_150`, alcanzando el 100 % de validez JSON. Ademas, incluye una ablacion publicada que compara entropia cruzada (CE) frente a DFT (`arXiv:2508.05629`), un dato poco frecuente en adaptadores de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (texto); rango r=16, alpha=32, all-linear |
| Parametros totales | 32,46 M entrenables en el adaptador (0,77 % respecto al modelo base Qwen3.5-4B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | BF16 (adaptador); el base puede cuantizarse (se cita Q8_0 en la comparativa) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA), tamano de repo 0,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Biblioteca | peft |
| Modalidad | text-generation (solo texto, 0/496 tensores de vision) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B` mediante PEFT con configuracion LoRA `r=16`, `alpha=32` y `all-linear` sobre capas de texto, excluyendo las 496 matrices de la torre de vision del modelo base. Esto anade 32,46 millones de parametros entrenables, un 0,77 % del total, y produce un fichero de 123,9 MB en BF16. El entrenamiento se realizo con entropia cruzada estandar (CE) sobre datos de rutas agricolas bilingues (ingles y ruso) con salidas JSON compactas y etiquetas de accion `ANSWER` o `ASK_FOR_DATA`.

Destaca la ablacion CE frente a DFT (`arXiv:2508.05629`): al sustituir CE por `stop_grad(p_t) * CE_t` con los mismos hiperparametros, la precision fuera de distribucion cae al 47,3 % y la tasa de deteccion de datos faltantes baja al 0 %. Los autores atribuyen la degradacion a que DFT reduce el gradiente en tokens de accion del esquema con baja probabilidad, justo los mas criticos durante el aprendizaje del enrutamiento. Tambien se evalua un flujo de "2-Step Tool Router" en el que el adaptador predece la ruta y un segundo paso ejecuta la herramienta, con resultados de hasta el 100 % (90/90) en `test_90` y el 99,3 % (149/150) en OOD.

## Capacidades

- Generacion de texto y razonamiento agricola de tipo extractivo o basado en reglas.
- Salida estricta en JSON compacto validado por esquema (100 % de validez JSON tras el ajuste).
- Seleccion de herramientas y function calling (tool selection) en dos pasos.
- Razonamiento multi-paso con enrutamiento previo a la ejecucion de herramientas.
- Abstencion estructurada ante informacion incompleta mediante la accion `ASK_FOR_DATA`.
- Soporte bilingue ingles y ruso (con evaluacion diferenciada de 73,3 % EN y 70,7 % RU en OOD en modo directo).
- Decodificacion greedy con `enable_thinking=False` en los benchmarks; no se reporta uso de modo thinking.
- No incluye capacidades de vision, audio ni generacion de imagen.

## Casos de uso

- **Enrutamiento de consultas agricolas a herramientas**: el adaptador decide si la consulta debe responder directamente (`ANSWER`), pedir datos (`ASK_FOR_DATA`) o invocar una herramienta como una calculadora de Vapor Pressure Deficit a partir de temperatura y humedad relativa, lo que reduce llamadas erroneas a herramientas.
- **Asistentes agricolas en produccion con salida JSON garantizada**: al devolver siempre un objeto JSON compacto y valido al 100 %, puede integrarse como nodo en un pipeline de agentes que consuma `action` y `answer` sin postprocesado.
- **Abstencion controlada ante datos faltantes**: en flujos de diagnostico de cultivos donde faltan parametros (humedad de suelo, estadio fenologico), `ASK_FOR_DATA` evita que el modelo invente datos en lugar de solicitarlos.
- **Soporte bilingue EN/RU para operadores agricolas**: con precision OOD de 100 % EN y 98,7 % RU en el router de dos pasos, es apto para despliegues en Europa oriental y comunidades bilingues.
- **Formularios y entrada de datos estructurada desde lenguaje natural**: convierte preguntas libres de usuarios en objetos JSON con esquema fijo, util en back-offices de cooperativas y tecnicos de campo.
- **Sistemas de calculo agricola encadenados**: integra modelos de calculo (evapotranspiracion, deficit de presion de vapor) como herramientas externas seleccionadas por el adaptador, lo que reduce el error respecto al modelo base.
- **Entrenamiento y reproducibilidad de adaptadores LoRA en GPU de consumo**: el pipeline completo (6,1 min, 10,8 GB pico en una RTX 5060 Ti 16 GB) sirve como caso de estudio reproducible para equipos con presupuesto limitado.

## Benchmarks y rendimiento

| Configuracion | `test_90` (held-out) | OOD `holdout_150` | JSON valido | EN / RU (OOD) |
|---|---:|---:|---:|---:|
| Qwen3.5-9B (Q8_0, zero-shot) | 45,6 % (41/90) | — | 98,9 % | — |
| Qwen3.5-4B (bf16, zero-shot) | 48,9 % (44/90) | 50,7 % (76/150) | 90,0 % | 57,3 % / 44,0 % |
| Qwen3.5-4B + CE-LoRA (este adaptador, directo) | 84,4 % (76/90) | 72,0 % (108/150) | 100,0 % | 73,3 % / 70,7 % |
| Qwen3.5-4B + CE-LoRA + router de dos pasos | 100,0 % (90/90) | 99,3 % (149/150) | 100,0 % | 100,0 % / 98,7 % |

Prueba de McNemar emparejada frente al base bf16: en `test_90`, `lora_only=35`, `base_only=3`, p < 1e-6; en `ood_150`, `lora_only=40`, `base_only=8`, p = 3e-6. En la ablacion CE frente a DFT, sustituir CE por `stop_grad(p_t) * CE_t` bajo hiperparametros identicos reduce la precision OOD al 47,3 % y la tasa de deteccion de datos faltantes al 0 %. Todas las cifras se obtuvieron con decodificacion greedy y `enable_thinking=False`.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 a 9 GB en BF16 cargando el base Qwen3.5-4B completo con el adaptador; el entrenamiento de referencia consumio 10,8 GB en pico.
- GPU recomendadas: RTX 5060 Ti 16 GB (registrada para entrenar en 6,1 minutos), RTX 4090, RTX 5090, A100 40 GB u H100 para mayor margen y throughput.
- Cabe en GPU de consumo: si, en modelos de 16 GB o superiores; en GPUs de 8 GB solo con cuantizacion del base (no hay artefactos cuantizados publicados del adaptador).
- Opciones de despliegue: transformers junto con PEFT (ejemplo oficial con `PeftModel.from_pretrained`); vLLM y TGI para servir el base con LoRA dinamica; llama.cpp u Ollama requeririan fusionar el adaptador con el base (opcion no documentada).
- Latencia y throughput: no disponible.
- El adaptador en si ocupa 0,1 GB, por lo que el coste dominante es el modelo base (4B parametros).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B base (bf16, zero-shot) | 4B | No disponible | 48,9 % test_90 / 50,7 % OOD | No disponible | Hugging Face |
| Qwen3.5-9B (Q8_0, zero-shot) | 9B | No disponible | 45,6 % test_90 | No disponible | Hugging Face |
| Qwen3.5-4B + CE-LoRA (este adaptador) | 4B + 32,46 M LoRA | No disponible | 84,4 % test_90 / 72,0 % OOD (99,3 % con router de 2 pasos) | MIT | Hugging Face |
| Qwen3.5-4B + LoRA DFT | 4B + LoRA equivalente | No disponible | 47,3 % OOD | MIT (experimento) | Solo en el repositorio del autor |

El resultado mas llamativo es que un modelo de 4B con LoRA supera a Qwen3.5-9B en Q8_0 en `test_90` (84,4 % frente a 45,6 %) con una fraccion del coste, aunque el conjunto de prueba esta centrado en la tarea especifica de enrutamiento agricola y no mide capacidades generales.

## Limitaciones y advertencias

- El adaptador esta especializado en un dominio agricola y un esquema JSON concreto; fuera de esa tarea puede degradar o romper capacidades generales del modelo base.
- Riesgo de alucinacion en respuestas factuales agricolas: el ajuste favorece `ASK_FOR_DATA` y salida estructurada, pero no garantiza veracidad de las cifras.
- Conexion de idiomas: solo ingles y ruso; el espanol no esta soportado de forma explicita.
- Longitud de contexto no documentada; conviene verificar el limite del base antes de usos con historiales largos.
- No hay ninguna capacidad de vision pese a que el modelo base puede tenerla (0/496 tensores de vision tocados).
- El repositorio tiene 0 descargas y 0 likes y fue creado el 26 de diciembre de 2026, sin revisiones de terceros; y el README no detalla la composicion del dataset ni posibles sesgos.
- La licencia MIT del adaptador no cubre automaticamente las condiciones del modelo base Qwen3.5-4B, que no se documentan en la informacion disponible; revisa la licencia del base antes de uso comercial.
- Los benchmarks provienen del propio autor y no se han replicado externamente; la evaluacion con router de dos pasos depende de un script adicional no incluido en el espacio de Hugging Face.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Apartman/qwen35-4b-agro-route-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio con codigo, ledger SQLite y ablacion CE vs DFT: https://github.com/Apartman36/agro-route-lora-lab
- Articulo de referencia DFT: https://arxiv.org/abs/2508.05629
