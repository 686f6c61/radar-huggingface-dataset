# japan-opendata/ja-error-detect-v2

## Resumen

`ja-error-detect-v2` es un modelo de clasificación de tokens en japonés desarrollado por `japan-opendata` para la detección de errores tipográficos, conversiones erróneas entre homófonos y omisión de partículas en texto japonés. Se deriva de `tohoku-nlp/bert-base-japanese-v3` (BERT base, 110,6 millones de parámetros) y emplea un esquema BIO de tres clases (`O`, `B-ERR`, `I-ERR`), plenamente compatible con su versión v1.

La versión 2.0 introduce interpolación de pesos en el espacio de parámetros mediante WiSE-FT (`0.20*v1 + 0.30*E1 + 0.20*E2 + 0.30*E4`) y un ajuste de temperatura calibrado con ventanas de desarrollo dedicadas (`T* = 1.266284`). El resultado principal es la capacidad de ofrecer dos puntos de operación (`strict` con umbral 0.85 y `balanced` con umbral 0.70) a partir de una única inferencia, sin coste computacional adicional.

Es relevante porque ofrece variantes ONNX optimizadas para CPU: el modelo ONNX de precisión mixta selectiva ocupa 134,71 MiB (un 68,1 % menos que el FP32) y logra una aceleración de 1,82x en 4 hilos y 2,27x en 1 hilo, con una coincidencia de tokens del 99,98 % respecto a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer codificador), clasificacion de tokens BIO de 3 clases |
| Parametros totales | 110.618.883 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length = 256`) |
| Tipos de cuantizacion | FP32 ONNX y precision mixta selectiva (Selective-MP, 5 de 73 capas MatMul en FP32); safetensors en precision completa |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (opset 17) |
| Modelo base | tohoku-nlp/bert-base-japanese-v3 |
| Tarea (pipeline) | token-classification |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

El modelo es un BERT base japonés ajustado para etiquetado BIO de errores, con tres etiquetas: `O` (token correcto), `B-ERR` (inicio de fragmento erróneo) e `I-ERR` (continuación). La selección de hiperparámetros se realizó con interpolación WiSE-FT entre el modelo v1 y tres variantes adicionales (`E1`, `E2`, `E4`), con pesos 0,20 / 0,30 / 0,20 / 0,30. Sobre el modelo resultante se aplicó calibración de temperatura mediante NLL de tokens y BCE a nivel de oración, fijando `T* = 1.266284` con los conjuntos `dev_cal` (n = 2.064) y `dev_hard_cal` (n = 600).

El conjunto de entrenamiento combina 66.000 ejemplos de reproducción (replay) y 33.995 ejemplos nuevos con negativos difíciles, para un total de 99.995 ejemplos. Se documenta una auditoría de fuga que reporta 0 coincidencias exactas y 0 pares con Jaccard de 5-gramas mayor o igual a 0,50. No se menciona RLHF ni DPO, ya que se trata de una tarea supervisada de etiquetado.

## Capacidades

- Detección de errores tipográficos en texto japonés mediante etiquetado a nivel de token.
- Detección de conversiones erróneas entre homófonos y omisión de partículas.
- Dos puntos de operación conmutables sin reejecutar la inferencia: `strict` (umbral 0,85, minimiza falsas alarmas sobre texto correcto) y `balanced` (umbral 0,70, prioriza la tasa de detección).
- Decodificación de fragmentos mediante puntuación `span_mean_err` sobre logits calibrados.
- Inferencia en CPU con ONNX Runtime y ejecución en PyTorch vía transformers.
- Salida con offsets de caracteres mediante el script auxiliar `offsets_util.py` incluido en el repositorio.
- No dispone de tool calling, modo de razonamiento, visión ni audio.

## Casos de uso

- Corrección automática en editores y procesadores de texto: el modelo marca fragmentos con probabilidad de error tipográfico o de conversión errónea de homófonos, y los offsets permiten subrayar directamente el fragmento en la interfaz.
- Revisión previa a publicación de textos corporativos: con el punto de operación `strict` se mantiene una tasa de falsas alarmas del 1,31 % en `dev_holdout`, adecuada para avisos no intrusivos.
- Moderación de contenido generado por usuarios: el modo `balanced` reduce la tasa de falsos negativos al 8,77 % en `dev_holdout`, lo que facilita la revisión asistida de publicaciones.
- Procesamiento de correo empresarial: en el conjunto independiente P3-Ext (n = 60) el modo `balanced` obtiene un Span Exact F1 de 0,3256 frente a 0,1538 de v1, con 0 % de falsos positivos sobre texto correcto.
- Revisión de catálogos y fichas de producto: la detección de homófonos evita errores en nombres y descripciones antes de la publicación en tienda.
- Integración en pipelines de control de calidad editorial: al ser ONNX de 134,71 MiB con latencia p50 de 10,59 ms en CPU de 4 hilos, se puede desplegar en servidores sin GPU procesando documentos por lotes.
- Asistencia a la revisión humana en flujos de transcripción o digitalización: el modelo señala fragmentos sospechosos para que el revisor los compruebe, y el modo `strict` limita el ruido en pasarelas de aprobación.

## Benchmarks y rendimiento

Resultados de la model card en `dev_holdout` (n = 2.936):

| Conjunto | Punto de operacion | Span Exact F1 | Span Overlap F1 | Binary Acc | FPR en texto correcto | FNR de errores | ECE (10 bins) |
|---|---|---:|---:|---:|---:|---:|---:|
| dev_holdout | v1 oficial (0,80) | 0,8602 | 0,9033 | 94,31 % | 1,77 % | 11,47 % | 0,0223 |
| dev_holdout | v2 strict (0,85) | 0,8556 | 0,9000 | 94,07 % | 1,31 % | 12,73 % | 0,0176 |
| dev_holdout | v2 balanced (0,70) | 0,8591 | 0,9119 | 94,86 % | 2,69 % | 8,77 % | 0,0176 |
| OOD Stress (n = 80) | v1 oficial (0,80) | 0,5517 | 0,6207 | 72,50 % | 0,00 % | 55,00 % | 0,2633 |
| OOD Stress (n = 80) | v2 strict (0,85) | 0,6230 | 0,6885 | 76,25 % | 0,00 % | 47,50 % | 0,1682 |
| OOD Stress (n = 80) | v2 balanced (0,70) | 0,6667 | 0,7302 | 78,75 % | 0,00 % | 42,50 % | 0,1682 |
| P3-Ext correo empresarial (n = 60) | v1 → v2 balanced | 0,1538 → 0,3256 | 0,4103 → 0,5581 | DocF1 0,4615 → 0,6047 | 0,00 % (0/30) | homofonos 80 % → 60 % | 0,3295 → 0,2276 |

Rendimiento de las variantes ONNX (`dev.jsonl`, n = 200 muestras / 6.182 tokens):

| Variante | Tamano | CPU 4 hilos p50 | CPU 1 hilo p50 | Coincidencia con PyTorch | Coincidencia en documentos (strict / balanced) | confidence-ECE (15 bins) |
|---|---:|---:|---:|---:|---|---:|
| FP32 ONNX | 422,17 MiB | 19,31 ms (1,00x) | 48,95 ms (1,00x) | 100,00 % | 100,00 % / 100,00 % | 0,0043 |
| Selective-MP ONNX | 134,71 MiB (-68,1 %) | 10,59 ms (1,82x) | 21,57 ms (2,27x) | 99,98 % (KL = 0,00054) | 99,00 % / 98,00 % | 0,0049 |

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime: el modelo Selective-MP funciona en CPUs convencionales con p50 de 10,59 ms con 4 hilos y 21,57 ms con 1 hilo por entrada.
- VRAM para PyTorch en FP32: no disponible de forma explícita; con 110,6 millones de parámetros se espera del orden de 0,5 a 1 GB de memoria, aunque la model card no lo documenta.
- GPU recomendadas: no se especifican en la documentación disponible; el modelo esta pensado para ejecución en CPU.
- Compatibilidad con GPU de consumo: no se documenta; por tamano cabe con holgura en cualquier GPU con 2 GB o más de memoria.
- Opciones de despliegue: transformers con safetensors, ONNX Runtime (CPU), y endpoints compatibles indicados en las etiquetas del repositorio.
- Latencia medida: CPU 4 hilos p50 10,59 ms (Selective-MP) y 19,31 ms (FP32); CPU 1 hilo p50 21,57 ms y 48,95 ms respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ja-error-detect-v2 | 110,6 M | 256 tokens | Deteccion de errores BIO en japones | Span Exact F1 0,8591 en dev_holdout (balanced) | Apache-2.0 | Hugging Face, ONNX incluido |
| ja-error-detect v1 | 110,6 M | no disponible | Deteccion de errores BIO en japones | Span Exact F1 0,8602 en dev_holdout | Apache-2.0 | Hugging Face |
| tohoku-nlp/bert-base-japanese-v3 | 110,6 M | 512 tokens | Codificador japonés general | Sin evaluacion de tarea de errores | Apache-2.0 | Hugging Face |
| sbintuitions/modernbert-ja-130m | 130 M | no disponible | Codificador japonés general | Sin resultados de errores; se evaluo como candidato base | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo admite japonés; no se ha verificado su comportamiento en otros idiomas.
- La longitud maxima de entrada es de 256 tokens, por lo que los textos largos deben fragmentarse y los errores queden en bordes de fragmento pueden perderse.
- El rendimiento cae de forma notable fuera de distribucion: en OOD Stress el Span Exact F1 es de 0,6667 en el mejor modo, frente a 0,8591 en `dev_holdout`.
- En correo empresarial independiente (P3-Ext) el Span Exact F1 sigue siendo bajo (0,3256 con balanced), por lo que no se recomienda sustituir por completo la revision humana en dominios alejados de los datos de entrenamiento.
- El modo `strict` reduce las falsas alarmas pero incrementa la tasa de falsos negativos al 12,73 % en `dev_holdout`.
- Existen sesgos potenciales derivados de la composicion del conjunto de entrenamiento: no se documenta la distribucion por genero, registro o dominio.
- La calibracion de temperatura se ajusto solo con datos de desarrollo; su validez en dominios nuevos no esta garantizada.
- Licencia Apache-2.0, permisiva para uso comercial, con la obligacion habitual de mantener el aviso de licencia y de atribucion.
- Los metadatos muestran 0 descargas y 0 likes, y la fecha de creacion es reciente; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-error-detect-v2
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Modelo base alternativo evaluado: https://huggingface.co/sbintuitions/modernbert-ja-130m
- No se han documentado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
