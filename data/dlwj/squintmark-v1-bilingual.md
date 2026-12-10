# dlwj/squintmark-v1-bilingual

## Resumen

SquintMark v1.1 Bilingual es un modelo encoder de tipo token-classification desarrollado por el usuario dlwj, derivado de `jhu-clsp/mmBERT-small` mediante poda de vocabulario (de 256.000 a 55.120 tokens, con fallback a bytes) y ajuste fino para una tarea muy concreta: el etiquetado semantico por capas de articulos largos en ingles y chino. No genera texto ni mantiene conversaciones; su funcion es asignar, en una unica pasada bidireccional, puntuaciones continuas a cada token para decidir que fragmentos de un texto deben resaltarse (la "espina dorsal" argumental, en torno al 4-6 % del texto) y que fragmentos deben marcarse como soporte (mecanismos, cifras, matices, en torno al 10-15 %).

El modelo tiene 63,43 millones de parametros y una longitud maxima de 2048 tokens. Su rasgo diferencial es el enfoque de despliegue: se distribuye exclusivamente en formato ONNX (INT8 y Q4) pensado para ejecutarse en el navegador mediante `onnxruntime-web` y WebAssembly, sin servidor. Con 62,73 MB en su variante INT8 y 47,28 MB en Q4, es lo bastante pequeno para cargarse en una pestana y procesar articulos localmente, lo que resulta relevante para herramientas de lectura que quieran ofrecer un control de densidad en tiempo real sin enviar el texto a un tercero.

La relevancia actual del modelo no esta en el rendimiento bruto de razonamiento (no compite en esa liga) sino en la combinacion de una tarea de clasificacion bien delimitada, un consumo de recursos minimo y una licencia Apache 2.0 permisiva, que permite integrarlo en productos comerciales de lectura, resumen progresivo o asistencia editorial. Es, en la practica, un componente especializado y no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT / mmBERT-small), ajustado para token-classification |
| Parametros totales | 63,43 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_len=2048`) |
| Tipos de cuantizacion | INT8 weight-only per-channel (cabeza en FP32); hibrido INT8 en embeddings + Q4b32 con `MatMulNBits` en 88/88 capas lineales |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ir_version=9`); tokenizer en `tokenizer.json` (BPE podado, 55.120 tokens) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder multilingue de la familia ModernBERT, y le aplica una poda de vocabulario que reduce el espacio de tokens de 256.000 a 55.120 entradas especificas para ingles y chino, con tokens de fallback a bytes para cobertura residual. Sobre esa base se anade una cabeza de clasificacion de tokens que emite cuatro canales de logits por token: `mark`, `spine`, `start` y `end`. Ademas, el modelo acepta una entrada auxiliar `aux_features` de 8 dimensiones por token (caracteristicas estructurales de parrafo y posicion), inyectada mediante compuertas de inicializacion a cero, de modo que el modelo aprende a usarlas solo si aportan senal.

El entrenamiento se realizo sobre 990 articulos bilingues multparrafo sin fuga de datos (500 en ingles y 490 en chino, experimentos EXP-116 y EXP-117), con objetivos suaves monotonicos anidados: la etiqueta de espina dorsal implica la de soporte, lo que impone una jerarquia coherente en las predicciones. No se documenta en la informacion disponible el uso de RLHF ni DPO, algo esperable en un modelo de clasificacion. La innovacion tecnica destacable no esta en el entrenamiento sino en el decodificado: las puntuaciones continuas permiten un control deslizante entre lectura rapida y profunda que ajusta la densidad de marcado sin reejecutar el modelo y sin alterar el texto original, con un coste de decodificado de 0,32 a 0,97 ms.

## Capacidades

- Etiquetado semantico de articulos largos en ingles y chino en una sola pasada bidireccional.
- Produccion de dos capas de relevancia: espina dorsal (tesis, giros argumentales, conclusiones) y soporte (mecanismos, evidencia, cifras, advertencias).
- Emision de puntuaciones continuas calibradas en cuatro canales (`mark`, `spine`, `start`, `end`) para decodificado determinista ajustable.
- Control de densidad en tiempo real (deslizador lectura rapida / lectura profunda) sin reejecutar el modelo.
- Procesamiento de hasta 2048 tokens por pasada, suficiente para articulos de extension media en una sola ventana.
- Capacidades multilingues limitadas a ingles y chino; no cubre castellano.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de clasificacion, no generativo.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Lectura asistida en el navegador: integrar el modelo via `onnxruntime-web` para resaltar automaticamente la tesis y los argumentos clave de un articulo mientras el usuario lee, sin enviar el texto a ningun servidor y con una latencia de decodificado inferior al milisegundo.
- Control de densidad de lectura: ofrecer un deslizador que ajuste cuantos fragmentos se resaltan (del 4-6 % al 10-15 %) sin reprocesar el documento, util en lectores tipo Pocket, Instapaper o extensiones de navegador.
- Resumen progresivo en productos editoriales: usar las puntuaciones de espina dorsal para construir resumenes por capas (titular, parrafo clave, articulo completo) manteniendo el texto original intacto y sin reescritura generativa.
- Curación de boletines y agregadores: clasificar automaticamente que parrafos de un feed de articulos en ingles o chino merecen destacarse en una newsletter, reduciendo el trabajo manual de seleccion.
- Herramientas de estudio y anotacion: marcar pasajes de soporte (cifras, evidencia, matices) en material de lectura academica o documentacion tecnica para facilitar la revision.
- Asistencia editorial bilingue: ayudar a editores a comprobar si un articulo en ingles o chino tiene una estructura argumental clara, detectando parrafos sin funcion de espina ni de soporte.
- Despliegue en entornos con restricciones de privacidad: procesar documentos sensibles en local (WASM) en dispositivos sin GPU y sin conexion, gracias a un modelo de menos de 63 MB.

## Benchmarks y rendimiento

Evaluacion ciega sobre 120 articulos congelados de dominios disjuntos (60 en ingles, 60 en chino):

| Modelo / baseline | EN Spine AUROC | EN Mark AUROC | EN Macro | ZH Spine AUROC | ZH Mark AUROC | ZH Macro | Balanced Macro |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline frase inicial | 0,5807 | 0,5306 | 0,5557 | 0,5336 | 0,5110 | 0,5223 | 0,5390 |
| Baseline TF-IDF | 0,5353 | 0,5398 | 0,5376 | 0,5787 | 0,5774 | 0,5781 | 0,5578 |
| SquintMark v1.0 (158 entrenamiento) | 0,8047 | 0,7445 | 0,7746 | 0,7719 | 0,7279 | 0,7499 | 0,7622 |
| SquintMark v1.1 (990 entrenamiento) | 0,8433 | 0,7893 | 0,8163 | 0,8034 | 0,7646 | 0,7840 | 0,8002 |

Metricas complementarias reportadas por el autor:

| Metrica | EN | ZH |
|---|---:|---:|
| Proporcion de parrafos marcados (`decoded_p0_share`) | 0,1013 | 0,0895 |
| Parrafos marcados por articulo (media) | ~5,9 | ~5,9 |
| `mark_f1@18%` | 0,4777 | 0,4515 |
| `spine_f1@6%` | 0,3234 | 0,3041 |

Rendimiento de inferencia en navegador (WASM, 1 hilo):

| Artefacto | Tamano | Coseno minimo vs FP32 | Latencia p50 EN | Latencia p50 ZH |
|---|---:|---:|---:|---:|
| INT8 | 62,73 MB | 0,99983 | 850,5 ms | 726,9 ms |
| Q4 | 47,28 MB | 0,98787 | 908,5 ms | 815,3 ms |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU via WASM; no requiere GPU.
- VRAM estimada: no aplica en el despliegue de referencia; en GPU, el modelo INT8 ocupa en torno a 63 MB de pesos y el Q4 en torno a 47 MB, con overhead minimo.
- GPU recomendadas: no son necesarias. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaria con holgura, pero el objetivo del autor es CPU y navegador.
- Cabe en cualquier GPU de consumo e incluso en moviles y navegadores, dado su tamano inferior a 63 MB.
- Opciones de despliegue: `onnxruntime-web` (WASM, escenario principal), `onnxruntime` en Python, y potencialmente `onnxruntime-genai` u otros runtimes ONNX. No se distribuyen pesos en formato GGUF, por lo que llama.cpp u Ollama no son opciones directas.
- Latencia: 726-908 ms p50 por pasada de 1 hilo en WASM; decodificado del deslizador de 0,32 a 0,97 ms.
- Throughput: no disponible mas alla de las latencias por pasada reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---:|---:|---|---|---|
| SquintMark v1.1 Bilingual | 63,43 M | 2048 | Etiquetado semantico EN/ZH | Apache 2.0 | ONNX (INT8, Q4) |
| SquintMark v0 (sibling EN) | No disponible | No disponible | Etiquetado semantico EN | Apache 2.0 | ONNX (32,22 MB) |
| mmBERT-small (base) | No disponible | No disponible | Encoder multilingue general | No disponible en la informacion | No disponible |
| Baselines TF-IDF / frase inicial | No aplica | No aplica | Heuristicas de marcado | No aplica | No aplica |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de clasificacion de tokens de proposito similar (por ejemplo, extractores de resumen o modelos de saliencia), por lo que la comparativa se limita a los artefactos y baselines documentados por el autor.

## Limitaciones y advertencias

- Solo cubre ingles y chino; no soporta castellano ni otras lenguas, lo que limita su uso en productos multilingues sin un modelo adicional.
- No es un modelo generativo: no produce resumenes ni texto, solo puntuaciones por token; cualquier resumen debe construirse con decodificado determinista sobre el texto original.
- Ventana maxima de 2048 tokens: articulos mas largos requieren segmentacion, lo que puede romper la coherencia de la espina dorsal entre fragmentos.
- Las metricas de solapamiento son moderadas (`spine_f1@6%` en torno a 0,30-0,32), de modo que el marcado debe tratarse como senal de asistencia, no como verdad de referencia.
- Riesgo de sesgo derivado del corpus de entrenamiento (990 articulos bilingues), sin documentacion sobre diversidad de dominios, generos o registros; puede degradarse en textos muy tecnicos, literarios o conversacionales.
- El modelo se distribuye unicamente en ONNX; no hay pesos en safetensors ni GGUF, lo que complica su reutilizacion en ecosistemas como Transformers o llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el rendimiento en el dominio propio antes de integrarlo en produccion.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/squintmark-v1-bilingual
- Demo en navegador (Space): https://huggingface.co/spaces/dlwj/squintmark
- Hermano solo ingles (v0): https://huggingface.co/dlwj/squintmark-v0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
