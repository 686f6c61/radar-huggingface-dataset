# FengXi520/Four-Character-CAPTCHA-CNN

## Resumen

Four-Character CAPTCHA CNN es un modelo de visión por computador desarrollado por el usuario FengXi520, orientado a la lectura automática de CAPTCHAs de cuatro caracteres. Está implementado en PyTorch como una red convolucional (CNN) que recibe imágenes RGB de 120 × 40 píxeles y devuelve una matriz de salida de forma `[N, 4, 33]`, es decir, una predicción de clasificación por cada una de las cuatro posiciones del CAPTCHA sobre un alfabeto cerrado de 33 clases.

El modelo se entrenó sobre el conjunto de datos FengXi520/Four-Character-CAPTCHA-3466 (versión de contraste mejorado, 2.968 imágenes, 24 épocas) y se distribuye como un repositorio mínimo con el checkpoint `final.pt`, el código del modelo (`model.py`) y un `config.json` con el vocabulario de caracteres y los parámetros de entrenamiento. Su relevancia es acotada: se trata de un artefacto de investigación offline, con 0 descargas y 0 likes, destinado a estudios autorizados sobre robustez de CAPTCHAs y evaluación de OCR especializado, no a producción generalista.

La documentación del autor reporta un 99,80 % de acierto de imagen completa (497/498) sobre el conjunto de test, si bien el propio autor advierte que parte de las etiquetas fueron generadas por el modelo y que el conjunto de test se usó durante la revisión de resultados, por lo que la cifra no constituye una medición ciega independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) para clasificación por posición |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 120 × 40 píxeles RGB) |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch `final.pt` en float32) |
| Idiomas soportados | no disponible (salida limitada a 33 clases de caracteres) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final.pt`, que contiene `model`, `cfg` y `epoch`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una CNN de clasificación multi-cabeza por posición: la imagen de entrada se preprocesa con la función `contrast_rgb` definida en `model.py` y se organiza en formato NCHW como float32, evitando una segunda normalización. La salida tiene forma `[N, 4, 33]`, lo que indica que el modelo predice de forma independiente la clase de cada uno de los cuatro caracteres del CAPTCHA sobre un vocabulario de 33 clases. La model card no detalla el número de capas, canales, kernels, mecanismos de atención ni el número total de parámetros.

El entrenamiento se realizó sobre 2.968 imágenes del conjunto FengXi520/Four-Character-CAPTCHA-3466 durante 24 épocas, en la variante de contraste mejorado. No se documenta el número total de tokens (no aplica), la composición detallada del dataset, el uso de RLHF/DPO (no procede en una tarea de clasificación supervisada) ni técnicas como decodificación especulativa o atención lineal. Un detalle relevante del vocabulario es la unificación de los caracteres `0`, `o` y `O` en la clase `q`, lo que reduce la ambigüedad entre dígitos y letras pero implica que el modelo no distingue esos glifos entre sí.

## Capacidades

- Reconocimiento de texto en imágenes: lectura de CAPTCHAs de exactamente cuatro caracteres.
- Clasificación por posición: cuatro cabezas de clasificación simultáneas sobre 33 clases.
- Preprocesado integrado: la función `contrast_rgb` aplicada por imagen como paso de entrada, recreable a partir de `model.py`.
- Procesamiento por lotes (`[N, 4, 33]`), apto para inferencia batch en GPU o CPU.
- No soporta tool calling, function calling ni uso como agente.
- No presenta modo de razonamiento ni etiquetas think.
- No tiene capacidades de visión general, audio, generación de texto libre ni diálogo multilingüe.
- El vocabulario de salida está limitado a 33 clases y no se ha publicado cuáles son todas ellas (solo se documenta la colisión `0`/`o`/`O` → `q`).

## Casos de uso

- Evaluación de robustez de CAPTCHAs: investigar la tasa de acierto de una CNN frente a distintas políticas de contraste, inclinación o ruido; el modelo incorpora `contrast_rgb` como línea base reproducible, lo que permite comparar variantes de preprocesado con el mismo checkpoint.
- Auditoría académica de mecanismos anti-bot: medir si un esquema de CAPTCHA de cuatro caracteres y baja entropía es suficientemente difícil para un atacante supervisado con un dataset de casi 3.000 imágenes.
- Benchmark de OCR especializado: usar el modelo como referencia cuantitativa (99,80 % reportado en test) al comparar pipelines de lectura de texto corto en imágenes de baja resolución (120 × 40 RGB).
- Pruebas de infraestructura de inferencia: por su reducido tamaño, sirve para validar despliegues en PyTorch (exportación, carga del checkpoint, batching) antes de escalar modelos mayores.
- Prototipado de la cadena de preprocesado: reproducir `contrast_rgb` y el contrato de entrada NCHW float32 para reutilizarlo en otros modelos de OCR de enchufar y usar.
- Investigación sobre colisiones de glifos: la unificación `0`/`o`/`O` → `q` permite estudiar cómo afecta la fusión de clases al error por carácter frente al error por imagen completa en una tarea de fro de 4 caracteres.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Acierto de imagen completa (4/4) | 497/498 (99,80 %) | Test del autor | Re-medición no ciega; etiquetas parcialmente generadas por el propio modelo |
| Acierto por carácter | no disponible | no disponible | No se detalla |
| MMLU / HumanEval / GSM8K | no aplica | no disponible | Modelo de visión, no de lenguaje |

No se han publicado resultados de benchmarks independientes en la información disponible. La única cifra reportada procede del autor y va acompañada de la advertencia explícita de que el conjunto de test se utilizó durante la revisión de resultados.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el checkpoint `final.pt` es de tamaño reducido (no se indica el número de parámetros en la model card).
- GPU recomendadas: no disponible. Por la entrada fija (120 × 40 RGB) y la naturaleza CNN, es esperable que quepa en cualquier GPU consumer, pero no hay mediciones publicadas.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del archivo y las dimensiones de entrada; no se especifican modelos concretos (RTX 4090, RTX 3090, etc.) en la información disponible.
- Opciones de despliegue: PyTorch nativo. No se mencionan soporte de vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FengXi520/Four-Character-CAPTCHA-CNN | CNN de OCR para CAPTCHA de 4 caracteres | no disponible | 120 × 40 RGB | 99,80 % (497/498) en test propio, no ciego | no disponible | Hugging Face, 0 descargas |
| Alternativas específicas para CAPTCHA | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada. Las alternativas genéricas de OCR (CRNN, TrOCR o similares) no se incluyen por no existir datos verificables en la información disponible.

## Limitaciones y advertencias

- El 99,80 % reportado no es un resultado de test ciego: el autor indica que la mayoría de las etiquetas fueron generadas por el modelo, que algunas se revisaron manualmente y que el test se empleó en la revisión de resultados. Existe riesgo de fuga y de sesgo de confirmación.
- La model card restringe el uso a investigación y evaluación offline autorizadas; no se concede explícitamente uso comercial ni producción.
- La licencia no está declarada, lo que bloquea jurídicamente cualquier reutilización comercial o redistribución.
- El vocabulario fusiona `0`, `o` y `O` en la clase `q`, por lo que el modelo no puede distinguir esos glifos; la utilidad depende de que el esquema de CAPTCHA objetivo aplique la misma regla.
- La entrada es fija a 120 × 40 RGB con el preprocesado `contrast_rgb` aplicado una sola vez; aplicar una normalización adicional o cambiar la resolución altera la salida.
- Solo se documenta un vocabulario de 33 clases; no se publica la lista completa, por lo que la integración requiere leer `config.json`.
- Riesgo de alucinación: el modelo siempre emite una etiqueta por posición aunque la imagen sea inválida o no contenga cuatro caracteres; no se documenta puntuación de confianza por carácter.
- No hay datos de sesgos, ni de robustez frente a cambios de estilo, ruido, rotación o distorsión más allá del conjunto de entrenamiento.
- Repositorio sin descargas, sin likes y con modificación casi inmediata al crearse (creado y actualizado el 2026-12-30), lo que sugiere que no ha sido validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FengXi520/Four-Character-CAPTCHA-CNN
- Dataset asociado: https://huggingface.co/datasets/FengXi520/Four-Character-CAPTCHA-3466
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
