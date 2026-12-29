# motrky/gector-deberta-large-5k-onnx

## Resumen
`motrky/gector-deberta-large-5k-onnx` es una conversión a ONNX de 16 bits del modelo de corrección gramatical GECToR basado en DeBERTa-large, originalmente publicado por gotutiyan. El modelo se presenta como un etiquetador de tokens (token-classification) que asigna etiquetas de edición para detectar y corregir errores gramaticales en inglés.

La conversión la ha realizado el equipo de Nitpicky, una aplicación de corrección gramatical, para poder integrar el modelo en su propio producto como modelo externo alternativo a su solución propia. No se ha reentrenado: el modelo es una réplica funcional del original en formato ONNX, lo que facilita su despliegue con runtimes como ONNX Runtime sin necesidad de PyTorch.

Es relevante como referencia práctica de despliegue ligero de corrección gramatical de calidad razonable: obtiene F0.5 de 73,8 en BEA-2019, 62,8 en CoNLL-2014 y 42,2 en CWEB, con la advertencia de que su licencia restringe el uso a fines no comerciales, tal y como pidieron los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-large) con cabecera de etiquetado de tokens para GECToR |
| Parametros totales | No disponible (el repo pesa 0,8 GB en ONNX de 16 bits; el DeBERTa-large base ronda los 400M, pero no se indica cifra exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX de 16 bits (BP16/FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Otra (`other`), restringida a uso no comercial según los autores originales |
| Formato de pesos | ONNX (`model.onnx`, 822 MB) + `config.json` |

## Arquitectura y entrenamiento
Se trata de un modelo GECToR (Grammatical Error Correction: Tag, Not Rewrite) que utiliza un encoder DeBERTa-large preentrenado y una cabeza de clasificación por token. En vez de generar la frase corregida de forma autoregresiva o seq2seq, GECToR predice etiquetas de edición (`$KEEP`, `$DELETE`, `$REPLACE_x`, `$APPEND_x`, etc.) sobre cada token tras una iteración, lo que produce una corrección más eficiente y determinista.

La versión aquí publicada corresponde al checkpoint `gotutiyan/gector-deberta-large-5k` de los autores originales, convertido a ONNX de 16 bits por motrky sin entrenamiento adicional. No se aportan detalles del conjunto de entrenamiento, número de tokens ni proceso de ajuste (RLHF/DPO no aplica en este tipo de tarea). La etiqueta `min_error_prob` que usa el modelo está en `config.json` (Nitpicky lo ejecuta a 0,7; los autores recomiendan 0,6).

## Capacidades
- Detección y corrección de errores gramaticales en inglés mediante etiquetado de tokens.
- Generación de ediciones puntuales (inclusión, borrado, sustitución, permutación, fusión y partición de tokens).
- Ajuste del umbral `min_error_prob` para controlar la agresividad de las correcciones (menos cambios a cambio de cobertura).
- Inferencia ligera sobre ONNX Runtime por su formato ONNX de 16 bits.
- Capacidad multilingüe limitada: solo inglés.

No hay indicios en la información disponible de soporte de tool calling, agentes, visión, audio, modo thinking ni de razonamiento multi-paso.

## Casos de uso
- Integración en aplicaciones de corrección gramatical: como modelo alternativo al corrector propio de una app, usando el `min_error_prob` configurable para equilibrar cobertura y número de cambios.
- Procesamiento por lotes de textos en inglés: edición de manuscritos, correos, redacciones o documentación en pipelines offline, aprovechando que la predicción por etiquetas es paralelizable y determinista.
- Revisión previa a publicación en plataformas educativas o LMS: detectar errores de concordancia, tiempos verbales, artículos y preposiciones en ejercicios y respuestas de estudiantes.
- Limpieza de corpus para investigación en PLN: normalizar errores tipográficos y gramaticales de textos recogidos antes de usarlos en entrenamiento o evaluación.
- Evaluación académica y comparación de modelos GEC: réplica reproducible en ONNX de un modelo GECToR conocido, útil para experimentos de evaluación o para correr el modelo en entornos sin PyTorch.
- Uso en dispositivos o entornos serverless con recursos limitados: al ser ONNX de 16 bits y 822 MB, se puede ejecutar con ONNX Runtime también en CPU o GPUs modestas.

## Benchmarks y rendimiento

Datos reportados en la model card para la versión original (no reentrenada), F0.5:

| Test | Este modelo | Nitpicky Thorough |
|---|---:|---:|
| BEA-2019 test | 73,8 | 73,9 |
| CoNLL-2014 | 62,8 | 62,5 |
| CWEB test | 42,2 | 55,3 |
| GMEG test | 64,3 | 69,3 |
| Correct fiction changed | 10,8 % | 3,6 % |

Interpretación: mejor F0.5 es mejor; menor porcentaje de "changed" en texto correcto es mejor. La fila de este modelo mide el modelo aislado; la de Nitpicky Thorough corresponde a la app completa, no son directamente comparables en todas las tareas.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero ONNX es de 822 MB, por lo que en 16 bits caben ~1 GB de pesos, más potencia de activaciones y overhead de ejecución (dependiendo de la longitud de entrada).
- GPU recomendadas: cualquier GPU con >= 2-4 GB de VRAM; para throughput alto, GPUs con tensor cores (T4, L4, A10, A100, H100); también funciona en RTX 3060, RTX 4070, RTX 4080/4090.
- Cabe en GPU de consumo: sí, en cualquier consumidora con más de 2-4 GB de VRAM (RTX 3060, 4070, 4090, Apple Silicon vía CoreML/ONNX Runner no siempre soportado nativamente; usar ONNX Runtime con EP disponibles).
- Opciones de despliegue: ONNX Runtime (CPU/GPU), Triton con backend ONNX, FastAPI + onnxruntime, Hugging Face Inference Endpoints (con runtime compatible), o reexportación a GGUF si se quiere usar con llama.cpp aunque no está preparado para ello.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (F0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `motrky/gector-deberta-large-5k-onnx` | No disponible (DeBERTa-large base) | No disponible | BEA-2019 73,8; CoNLL-2014 62,8 | Uso no comercial | ONNX, HF |
| `gotutiyan/gector-deberta-large-5k` (original) | No disponible | No disponible | Mismos resultados (es la fuente) | Uso no comercial | PyTorch, HF |
| Nitpicky Thorough (app) | No disponible | No disponible | BEA-2019 73,9; CoNLL-2014 62,5; CWEB 55,3; GMEG 69,3 | No disponible | App propietaria |
| Otros GECToR / seq2seq GEC (no disponibles en esta ficha) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Licencia restrictiva: uso exclusivamente no comercial, según requieren los autores originales. No apto para integración en productos comerciales sin permiso.
- Modelo solo en inglés; errores de otros idiomas no se corrigen.
- Al ser una conversión sin reentrenamiento, la calidad coincide con el original, incluyendo sus sesgos y alucinaciones típicas de GEC.
- Cambio del texto en prosa correcta relativamente alto (10,8 % en ficción en las pruebas), lo que puede generar falsos positivos si el umbral `min_error_prob` no se ajusta.
- Peor rendimiento en dominios específicos como CWEB (42,2) y GMEG (64,3) frente a BEA-2019.
- Dependencia de una implementación GECToR para traducir etiquetas a texto; el repo solo incluye `model.onnx` y `config.json`, no el pipeline de aplicación.
- No disponible información sobre latencia, throughput ni contexto máximo.

## Enlaces
- Hugging Face: https://huggingface.co/motrky/gector-deberta-large-5k-onnx
- Modelo original: https://huggingface.co/gotutiyan/gector-deberta-large-5k
- Colección de modelos de Nitpicky: https://huggingface.co/collections/nitpicky-app/grammar-6b328164e5429899f96817d5
- Repo de la app: https://github.com/nitpicky-app/nitpicky
