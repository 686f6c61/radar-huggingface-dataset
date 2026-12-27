# Lol-kgb114514/Oriens-Cleanup-mmBERT-small

## Resumen

Oriens Cleanup mmBERT-small v0.1 es un clasificador experimental de rutas de Windows desarrollado por el usuario Lol-kgb114514. Parte del modelo base jhu-clsp/mmBERT-small y se especializa en una tarea muy concreta: recibir una ruta simbólica dentro de AppData (por ejemplo, `@roaming/example/cache/cache_data`) junto con un patrón de nombre de fichero opcional, y clasificarla en tres clases: `keep` (conservar), `review` (revisar) y `candidate` (candidata a caché eliminable).

Resuelve un problema de gestión de almacenamiento en Windows: distinguir qué directorios de aplicaciones son cachés reconstruibles frente a los que deben conservarse. La arquitectura es ModernBERT (familia mmBERT, codificador transformer con atención eficiente) con una cabeza de clasificación de secuencias de tres clases y pooling medio. Cuenta con 140.642.691 parámetros y una ventana máxima de 512 tokens (las entradas más largas se envían a `review`).

Su relevancia es limitada pero concreta: es un ejemplo de ajuste fino con supervisión débil sobre un corpus de 52.575 pares ruta-máscara, publicado con métricas completas, distribución ONNX cuantizada E8 (embeddings en INT8, encoder en FP32) y pesos safetensors. Está marcado como experimental y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (encoder transformer) con cabeza de clasificación de secuencias y pooling medio |
| Parametros totales | 140.642.691 (metadatos del Hub); 42,34 M entrenables + 98,30 M de embeddings congelados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (por encima se devuelve `review` sin inferencia) |
| Tipos de cuantizacion | ONNX E8: tabla de embeddings en INT8 y encoder en FP32; pesos FP32 en safetensors |
| Idiomas soportados | no disponibles (entradas simbólicas normalizadas con `casefold`, sin texto natural) |
| Licencia | no disponible (se incluye `LICENSE.mmBERT` del modelo base) |
| Formato de pesos | safetensors, ONNX (`onnx/model.e8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de la revisión `abc32620dd4f6ab06f5fbe905dc25f310618e09f` de jhu-clsp/mmBERT-small. Sobre ese encoder se añade una cabeza de clasificación con pooling medio que produce tres logits, en el orden `keep, review, candidate`. Durante el ajuste `s2-public-rank` se congelaron 98,30 millones de parámetros de embeddings y se entrenaron 42,34 millones. La función de pérdida combinó entropía cruzada ponderada con una pérdida de ranking por pares con peso 0,12. Las tasas de aprendizaje fueron 5e-6 para el encoder y 2,5e-5 para la cabeza de clasificación; la AP de validación alcanzó su máximo en la segunda de las cuatro épocas de continuación.

Los datos proceden de 52.575 pares distintos de ruta y máscara generados a partir de reglas de limpieza, metadatos de software, definiciones de copias de seguridad y rutas de guardado de juegos. La partición es de 42.221 plantillas en entrenamiento (692 candidatas), 5.211 en validación (85) y 5.143 en test (75). Las etiquetas son débiles, generadas por reglas públicas, y el conjunto está fuertemente desbalanceado: `keep` representa el 77,54 % del test y `candidate` solo el 1,46 %. En la distribución ONNX E8, la tabla de embeddings se almacena en INT8 y el encoder se mantiene en FP32, lo que reduce el fichero de 563 MB a 269 MB y modifica 6 de las 5.143 predicciones del test.

## Capacidades

- Clasificación de rutas simbólicas de Windows en tres clases (`keep`, `review`, `candidate`) con puntuación de confianza por clase.
- Aceptación de un patrón de nombre de fichero como segundo segmento de texto (`text_pair`), por ejemplo `*.log`.
- Soporte de rutas simbólicas `@local`, `@roaming` y `@low`, separadas por barras inclinadas.
- Uso conjunto con reglas nativas de exclusión: el modelo ordena por puntuación de `candidate` los directorios que las reglas no bloquean.
- Ejecución en Transformers y en ONNX Runtime (entradas `input_ids` y `attention_mask` int64 de forma `[batch,长度的]`).
- Compatibilidad con text-embeddings-inference y endpoints según las etiquetas del Hub.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es un clasificador puro.

## Casos de uso

- Limpieza asistida de disco en Windows: el modelo puntúa directorios de AppData para priorizar revisiones manuales sobre cachés reconstruibles, integrándose detrás de un filtro de reglas que protege rutas críticas.
- Clasificación previa de copias de seguridad: al enumerar ficheros antes de un backup, se etiquetan los directorios como `keep` o `candidate` para excluir cachés del archivo.
- Ordenación de resultados en herramientas de terceros: con la puntuación de `candidate` se puede construir un ranking dentro de una interfaz de explorador de disco.
- Despacho conservador en pipelines automatizados: las entradas de más de 512 tokens o con logits no finitos se envían a `review`, lo que permite una política de seguridad por defecto sin borrar nada.
- Análisis de telemetría de instalaciones: agregar predicciones sobre rutas anonimizadas de una flota de equipos para estudiar qué tipos de directorio ocupan más espacio.
- Prototipado de clasificadores de rutas con supervisión débil: sirve como referencia metodológica (pérdida de ranking combinada, cuantización E8) para otros dominios de rutas de sistema.
- Despliegue ligero en entornos de escritorio: el ONNX E8 de 269 MB y la inferencia en CPU sin GPU permiten ejecución local en el propio equipo del usuario.

## Benchmarks y rendimiento

Métricas sobre el test público de 5.143 plantillas (75 candidatas), con etiquetas débiles generadas por reglas:

| Modelo | Precisión candidato | Recall candidato | AP candidato | Macro F1 | Exactitud global |
|---|---:|---:|---:|---:|---:|
| FP32 | 46,48 % | 44,00 % | 0,5464 | 0,7595 | 93,56 % |
| ONNX E8 | 47,89 % | 45,33 % | 0,5470 | 0,7644 | 93,60 % |

Matriz de confusión del modelo FP32 (filas: etiqueta débil; columnas: predicción):

| FP32 | `keep` | `review` | `candidate` |
|---|---:|---:|---:|
| `keep` | 3.779 | 206 | 3 |
| `review` | 45 | 1.000 | 35 |
| `candidate` | 0 | 42 | 33 |

De las 75 candidatas etiquetadas, el modelo recuperó 33; de sus 71 predicciones como candidato, 35 eran en realidad `review` y 3 `keep`. El error dominante es clasificar como candidato un directorio que requiere revisión. Al continuar el entrenamiento desde el checkpoint público anterior, la AP de validación subió de 0,5778 a 0,6139, pero la AP de test bajó de 0,5770 a 0,5464.

## Requisitos de hardware

- VRAM estimada: en FP32, aproximadamente 0,6 GB solo de pesos y algo más con activaciones; en ONNX E8, unos 0,27 GB de fichero.
- GPU recomendadas: no son necesarias. Cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) puede ejecutar la inferencia; las entradas son rutas de texto cortas.
- Cabe holgadamente en GPU consumer y en CPU: el modelo tiene 140 millones de parámetros y la longitud de entrada está limitada a 512 tokens.
- Opciones de despliegue: Transformers (probado con Transformers 5.5.4 y PyTorch 2.9.1), ONNX Runtime, text-embeddings-inference y endpoints compatibles según las etiquetas del Hub.
- Latencia y throughput: no disponibles de forma medida; por arquitectura y tamaño es un clasificador pequeño de una sola pasada, pero no se publican cifras.
- Nota de operación: el código de ejemplo devuelve `review` si `input_ids` supera 512 tokens o si los logits no son finitos o presentan empate en el máximo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Oriens Cleanup mmBERT-small v0.1 | 140,6 M | 512 tokens | Clasificación de rutas de Windows en 3 clases | no disponible | Hugging Face (safetensors, ONNX E8) |
| jhu-clsp/mmBERT-small | no disponible en la información | no disponible en la información | Encoder multilingüe de propósito general | no disponible en la información | Hugging Face |
| Clasificadores de rutas basados en reglas | 0 | no aplica | Heurísticas explícitas sobre nombres de directorio | no aplica | Interno |

No constan en la información proporcionada otros modelos comparables de clasificación de rutas; los datos de jhu-clsp/mmBERT-small solo se conocen parcialmente porque se menciona como modelo base.

## Limitaciones y advertencias

- Las métricas se calculan contra etiquetas débiles generadas por reglas públicas, no contra anotaciones humanas; el rendimiento real sobre otras distribuciones de rutas no está validado.
- El recall de candidatos es bajo (44,00 % en FP32) y la precisión de candidatos es del 46,48 %: más de la mitad de las rutas marcadas como caché son falsos positivos.
- El error más frecuente es etiquetar como caché un directorio que necesita revisión (35 casos), lo que en un flujo de borrado podría eliminar datos no reconstruibles.
- Entradas superiores a 512 tokens se descartan y se devuelven como `review`; cualquier ruta larga no recibe clasificación real.
- La licencia no está declarada en los metadatos del Hub; solo se incluye el fichero `LICENSE.mmBERT` del modelo base. Antes de un uso comercial debe aclararse la licencia efectiva de este ajuste y la del modelo base.
- Se etiqueta como `experimental`: no hay garantías de mantenimiento, soporte ni actualizaciones.
- El modelo espera rutas simbólicas normalizadas (`casefold`, barras inclinadas, prefijos `@local`, `@roaming`, `@low`); introducir rutas absolutas o formatos no vistos probablemente degrada las predicciones.
- El tamaño de la cabeza de clasificación y la salida dependen del orden fijo `keep, review, candidate`; consumidores del ONNX deben respetar ese orden.
- No se han evaluado sesgos idiomáticos ni de otro tipo porque las entradas son identificadores simbólicos y no texto natural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lol-kgb114514/Oriens-Cleanup-mmBERT-small
- Modelo base jhu-clsp/mmBERT-small (revisión usada): https://huggingface.co/jhu-clsp/mmBERT-small/tree/abc32620dd4f6ab06f5fbe905dc25f310618e09f
- Modelo base jhu-clsp/mmBERT-small (raíz): https://huggingface.co/jhu-clsp/mmBERT-small
- Pesos ONNX E8: https://huggingface.co/Lol-kgb114514/Oriens-Cleanup-mmBERT-small/blob/main/onnx/model.e8.onnx
- Métricas completas: https://huggingface.co/Lol-kgb114514/Oriens-Cleanup-mmBERT-small/blob/main/metrics.json
- Fuentes de entrada y revisiones: https://huggingface.co/Lol-kgb114514/Oriens-Cleanup-mmBERT-small/blob/main/SOURCES.md
- Licencia del modelo base: https://huggingface.co/Lol-kgb114514/Oriens-Cleanup-mmBERT-small/blob/main/LICENSE.mmBERT
- Sumas de verificación: https://huggingface.co/Lol-kgb114514/Oriens-Cleanup-mmBERT-small/blob/main/SHA256SUMS
