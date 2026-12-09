# dowands/NeoJev-Qwen3.8-27B-L56-MLX

## Resumen

NeoJev-Qwen3.8-27B-L56-MLX es una adaptacion del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario dowands, que convierte el modelo generativo en un clasificador de decisiones tipadas. En lugar de generar texto libre que luego hay que parsear, NeoJev recibe un estado (texto y opcionalmente una imagen) junto con un conjunto de preguntas y devuelve directamente una opcion elegida, una distribucion de probabilidad sobre las opciones y una puntuacion de confianza, todo en un unico forward pass. El proyecto se presenta como una implementacion local y abierta de la idea de "modelo de Sistema 1" popularizada por Jev de TypeSafe AI, sin vinculacion con dicha empresa.

Tecnicamente se construye sobre el modelo base Qwen3.8-27B, del que conserva unicamente las primeras 56 de las 64 capas del decodificador (early exit), anadiendo una cabeza de lectura de bajo rango entrenada por autodestilacion que mapea el estado de la capa 56 a la distribucion sobre las opciones. Los pesos se distribuyen en formato MLX cuantizado a 4 bits y el repositorio ocupa 27,9 GB, con 24.312.578.992 parametros segun los safetensors publicados.

Su relevancia actual radica en que elimina por construccion la posibilidad de respuestas fuera del esquema definido: al no haber generacion ni parseo, la salida siempre es una de las opciones suministradas. Esto lo hace atractivo para enrutamiento, triaje y clasificacion calibrada en produccion, especialmente en Apple Silicon, donde se ejecuta con MLX y latencias de centenas de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Qwen3.8-27B) con early exit a 56 de 64 capas y cabeza de lectura de bajo rango |
| Parametros totales | 24.312.578.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (build MLX); el build CUDA del mismo proyecto usa FP8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 bits); cabeza de lectura en `decider_head.npz` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y aplica una salida temprana: conserva solo las primeras 56 de las 64 capas del decodificador, lo que reduce los pesos a 13,4 GB (frente a unos 16 GB del modelo completo) y recorta el computo en un 12,5 %. Sobre el estado oculto de la capa 56 se aplica una cabeza de lectura de rango 1024 con la forma `h + (h U) V + b + c[position]`, seguida de la normalizacion final y la LM head del propio modelo, que transforma ese estado en una distribucion sobre las opciones de cada pregunta.

La cabeza se entrena por autodestilacion, segun indica la model card. El autor senala que leer directamente los logits de opcion desde la capa 56 mediante "logit lens" simple solo alcanza 0,663 de precision media en su conjunto de evaluacion, lo que justifica la cabeza dedicada. La misma cabeza (`decider_head.npz`) se transfiere del build MLX 4 bits al build CUDA FP8 sin reentrenamiento. El layout de inferencia prellena las preguntas una vez por esquema y las cachea; cada llamada ejecuta solo el estado mas un disparador corto por pregunta (`Q1:`, `Q2:`...), todo en un unico forward pass, leyendo la respuesta en la posicion del disparador.

## Capacidades

- Clasificacion de texto en un solo paso con salida tipada: preguntas de tipo `choice` (entre 2 y 16 opciones), `score` (niveles ordenados con `expected_index`) y `noul` (probabilidad de que un enunciado sea cierto).
- Salida probabilistica calibrada: devuelve probabilidad por opcion y una confianza agregada, sin generacion de texto ni parseo posterior.
- Entrada multimodal: acepta una captura de pantalla o fotografia por llamada, escalada al lado largo a `image_max_side` (576 por defecto), para preguntas sobre el contenido visual.
- Modo de cache de esquema (`cache_schema=True`), que reutiliza el prefijo de preguntas entre llamadas con el mismo conjunto de preguntas.
- Servicio HTTP compatible con la API de TypeSafe (`POST /v1/systemone`), lo que permite reutilizar clientes existentes y el `TypeSafeAdapter` de JevBench.
- Sin soporte documentado de tool calling, razonamiento multi-paso ni agentes: el modelo esta disenado para decisiones de un unico paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del correo como estado y preguntas de tipo `choice` para asignar cola (facturacion, soporte tecnico, ventas) y de tipo `score` para estimar urgencia; el ejemplo de la model card devuelve cola, niveles de urgencia con `expected_index` y probabilidad de abandono del cliente.
- Prediccion de churn: usar preguntas de tipo `noul` con enunciados como "el cliente es probable que se marche" para obtener una probabilidad calibrada que alimente un umbral de retencion.
- Enrutamiento de peticiones en pipelines internos: clasificar la intencion de una consulta entre un conjunto fijo de rutas antes de derivarla a un modelo generativo mayor, aprovechando la latencia de un unico forward pass.
- Moderacion y etiquetado de contenido: definir preguntas de tipo `noul` o `choice` sobre politicas concretas y obtener etiquetas consistentes sin riesgo de respuestas fuera de esquema.
- Analisis de capturas de pantalla en control de calidad: enviar una imagen de la interfaz y preguntar que pantalla se muestra (menu principal, ajustes, en juego), como ilustra la model card, para verificaciones automatizadas de UI.
- Clasificacion de documentos y formularios: extraer decisiones tipadas (categoria, nivel de riesgo, presencia de campos) sobre textos largos o imagenes de documentos, con probabilidades por opcion para priorizar revision humana.
- Evaluacion comparativa de modelos de decision: servir el endpoint compatible con TypeSafe para ejecutar JevBench u otras baterias de preguntas tipadas sobre el modelo en local.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a JevBench, con 231 items publicos evaluados a traves de su propio `TypeSafeAdapter`; no es la puntuacion oficial. Las latencias de los pares provienen de ejecuciones de JevBench en otro hardware, mayoritariamente por internet, por lo que solo son comparables en orden de magnitud.

| Backend | Codigo | Pesos | Hardware | Precision media | Latencia mediana / p99 |
|---|---|---|---|---|---|
| Apple Silicon (MLX) | `decider.py` | neojev-mlx (4 bits, 56 capas) | M5 Pro 64 GB | 0,727 | 310 / 571 ms |
| NVIDIA GPU (PyTorch) | `decider_cuda.py` | neojev (FP8, 56 capas) | L20 48 GB | 0,724 | 107 / 133 ms |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras baterias estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el build MLX 4 bits ocupa 14,3 GB (13,4 GB de pesos mas la torre de vision); el repositorio completo son 27,9 GB.
- GPU recomendadas: el build MLX esta pensado para Apple Silicon (medido en un M5 Pro con 64 GB de memoria unificada); el build CUDA del mismo proyecto se midio en una NVIDIA L20 de 48 GB con pesos FP8.
- Cabe en GPU de consumo: en Apple Silicon con al menos 16-18 GB de memoria unificada el build de 4 bits es viable; en NVIDIA consumer no hay build documentado en esta ficha.
- Opciones de despliegue: MLX con `mlx-lm` (version 0.31.3) y `mlx` 0.32.2; servidor propio `server.py` con `--backend mlx` que expone `POST /v1/systemone`; para NVIDIA existe el repositorio hermano `dowands/neojev` con PyTorch.
- Latencia y throughput: 310 ms de mediana y 571 ms de p99 en M5 Pro 64 GB; 107 ms de mediana y 133 ms de p99 en L20 48 GB. El servidor atiende una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en JevBench (231 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoJev-Qwen3.8-27B-L56-MLX | 24.312.578.992 | no disponible | 0,727 (MLX, M5 Pro) | apache-2.0 | Hugging Face, MLX |
| NeoJev (build CUDA, dowands/neojev) | no disponible (FP8, 56 capas) | no disponible | 0,724 (CUDA, L20) | apache-2.0 | Hugging Face, PyTorch |
| Otros modelos abiertos estilo Jev | no disponible | no disponible | comparados en JevBench por orden de magnitud | no disponible | no disponible |

No se dispone de datos detallados de los modelos pares de JevBench en la informacion proporcionada; la model card solo indica que se comparan por orden de magnitud de latencia.

## Limitaciones y advertencias

- El modelo no genera texto: solo responde a las preguntas tipadas suministradas; no sirve para tareas generativas abiertas.
- La precision media de 0,727 corresponde a 231 items publicos de JevBench evaluados con el adaptador propio, no a la puntuacion oficial del benchmark.
- El servidor sirve una peticion a la vez, lo que limita el throughput en produccion concurrente.
- El layout `state_first` por defecto no cachea nada; el cache de esquema (`schema_first`, LRU de 64 esquemas) solo acelera cuando se repiten las mismas preguntas.
- Las preguntas de tipo `choice` admiten entre 2 y 16 opciones; esquemas mayores no estan soportados.
- Se admite una sola imagen por llamada y se reescala al lado largo a 576 por defecto, lo que puede perder detalle en capturas de alta resolucion.
- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento ante entradas fuera de distribucion; el riesgo de calibracion deficiente en dominios alejados del entrenamiento debe validarse antes de produccion.
- Licencia apache-2.0, que permite uso comercial, pero el proyecto no esta afiliado ni respaldado por TypeSafe AI pese a inspirarse en su idea de Jev.
- El modelo base Qwen3.8-27B y sus propias limitaciones (sesgos, alucinacion en el modelo completo) no se detallan en la informacion disponible; al ser un clasificador, el riesgo de alucinacion de texto desaparece, pero persiste el de clasificaciones erroneas con confianza alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dowands/NeoJev-Qwen3.8-27B-L56-MLX
- Build MLX de referencia: https://huggingface.co/dowands/neojev-mlx
- Build CUDA (PyTorch, FP8): https://huggingface.co/dowands/neojev
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
