# aloudreader/texlet

## Resumen

TeXlet es un modelo de reconocimiento de fórmulas matemáticas en imágenes (image-to-LaTeX) desarrollado por el usuario de Hugging Face aloudreader. Convierte una imagen recortada de una fórmula, ya sea impresa, captura de pantalla o manuscrita, en una cadena LaTeX. Su interés principal es el tamaño: 20,0 millones de parámetros y 21,6 MB en formato ONNX int8, lo que permite ejecutarlo en CPU e incluso en el navegador mediante WebAssembly.

El modelo deriva de PaddlePaddle/PP-FormulaNet_plus-S (57,9 M de parámetros) mediante una técnica de destilación y transferencia de vocabulario descrita en el informe Texo (arXiv:2602.17189), seguida de un ajuste fino supervisado. La innovación clave es sustituir el vocabulario BPE de 50.000 tokens del modelo profesor (que ocupaba 38,4 M de los 57,9 M de parámetros) por 732 átomos LaTeX, inicializando cada fila de embedding como la media de las filas del profesor correspondientes a su tokenización BPE.

Es relevante ahora porque demuestra que un OCR de fórmulas competitivo puede desplegarse en entornos sin GPU, con latencias de decenas de milisegundos en CPU, manteniendo prestaciones cercanas o superiores al modelo profesor en varios subconjuntos del benchmark UniMER-Test. La licencia AGPL-3.0-only condiciona su uso en productos de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder PP-HGNetV2-B4 + proyección lineal + decoder MBart de 2 capas |
| Parametros totales | 20.077.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decodificación autorregresiva con KV cache, sin longitud máxima publicada) |
| Tipos de cuantizacion | int8 (pesos con una escala fp16 por cada 32 pesos, QAT); fp32 en PyTorch |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | safetensors (fp32), ONNX (int8) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El encoder es PP-HGNetV2-B4, que recibe una imagen en escala de grises de 384×384 y produce características de 12×12×2048; una proyección lineal las reduce a 384 dimensiones. El decoder es un MBart de 2 capas con d=384, 16 cabezas de atención y FFN de 1536, que decodifica de forma voraz con KV cache. Las capas del encoder, la proyección y el decoder provienen de los pesos convertidos de PP-FormulaNet_plus-S, verificados como idénticos token a token frente a PaddleOCR en imágenes reales antes de cualquier modificación.

El vocabulario BPE de 50.000 tokens se reemplaza por 732 átomos LaTeX (comandos, símbolos y caracteres), inicializando cada embedding y fila de salida como la media de las filas del profesor correspondientes a su tokenización BPE (algoritmo 1 del informe Texo). El entrenamiento usa UniMER-1M (1.057.960 pares imagen-LaTeX tras filtrado) más el split de entrenamiento de HME100K (74.489 imágenes manuscritas, con 13 casi-duplicados de UniMER-Test HWE eliminados), incorporado en el paso 50.000 de 100.000. Se emplea AdamW (lr 1e-5, weight decay 0.05, betas 0.9/0.999), 5.000 pasos de warm-up desde 1e-8, decaimiento coseno, batch 64, bf16 y aumentación estilo UniMERNet, en una RTX 5090. La variante B + QAT añade 6.000 pasos con cuantización falsa int8 (bloque 32, estimador straight-through, lr 2e-6), con el mejor checkpoint de validación en el paso 4.000.

## Capacidades

- Reconocimiento de fórmulas matemáticas impresas, en capturas de pantalla y manuscritas, con salida en LaTeX en estilo UniMER (tokens separados por espacios).
- Entrada de una única fórmula recortada por imagen; no realiza análisis de layout ni reconocimiento de texto circundante.
- Inferencia en CPU con ONNX Runtime y en navegador mediante onnxruntime-web (WASM), con salida idéntica token a token al backend Python en las pruebas realizadas.
- Backend PyTorch opcional además del backend ONNX por defecto.
- No dispone de tool calling, capacidades de agente, visión general, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; la salida es LaTeX, no texto en lenguaje natural.

## Casos de uso

- Digitalización de apuntes y libros de matemáticas: procesar recortes de fórmulas de PDFs escaneados y convertirlos a LaTeX editable para su inclusión en documentos, dado el bajo coste por imagen y la ejecución en CPU.
- Edición colaborativa en el navegador: integrar el modelo ONNX int8 en una aplicación web que permita al usuario fotografiar una fórmula y pegarla como LaTeX, gracias a los 21,6 MB de descarga y la ejecución WASM sin servidor.
- Preprocesado en pipelines de investigación: normalizar fórmulas manuscritas de cuadernos o pizarras (subconjunto HWE, donde el modelo obtiene BLEU 0,874) antes de alimentar bases de datos matemáticas.
- Herramientas de accesibilidad: convertir imágenes de fórmulas a LaTeX para su lectura por lectores de pantalla o su renderizado en formatos accesibles, con latencia de ~46 ms por fórmula en CPU de 4 hilos.
- Generación de datasets sintéticos: usar el modelo como etiquetador automático de imágenes de fórmulas para construir corpus de entrenamiento, aprovechando su velocidad en CPU y su licencia AGPL si el dataset resultante se comparte bajo los mismos términos.
- Corrección de deberes y exámenes: extraer la fórmula escrita por un estudiante y compararla simbólicamente con la solución, adecuado por el soporte de manuscrito y la baja latencia en entornos sin GPU.
- Aplicaciones de escritorio y móviles offline: empaquetar el ONNX int8 en una app local que reconozca fórmulas sin conexión, dado el reducido tamaño del artefacto.

## Benchmarks y rendimiento

Evaluación sobre UniMER-Test completo (23.757 imágenes), con BLEU ↑ / distancia de edición ↓ / exact match ↑:

| Modelo | Params | SPE | CPE | SCE | HWE |
|---|---|---|---|---|---|
| PP-FormulaNet_plus-S (profesor) | 57,9M | 0,851 / 0,097 / 0,283 | 0,803 / 0,125 / 0,052 | 0,640 / 0,238 / 0,338 | 0,685 / 0,158 / 0,346 |
| Texo-transfer (alephpi/FormulaNet) | 20,0M | 0,847 / 0,072 / 0,337 | 0,817 / 0,099 / 0,107 | 0,469 / 0,196 / 0,357 | 0,856 / 0,085 / 0,489 |
| TeXlet B (safetensors) | 20,0M | 0,897 / 0,053 / 0,473 | 0,850 / 0,081 / 0,164 | 0,471 / 0,206 / 0,360 | 0,874 / 0,072 / 0,517 |
| TeXlet B + QAT (PyTorch fp32) | 20,0M | 0,891 / 0,054 / 0,469 | 0,846 / 0,081 / 0,164 | 0,461 / 0,209 / 0,355 | 0,857 / 0,073 / 0,516 |

El modelo ONNX int8 se mantiene dentro de ±0,01 BLEU respecto a sus pesos PyTorch en 200 imágenes por subconjunto. Latencia en CPU (4 hilos, ONNX Runtime): mediana de ~46 ms por fórmula. En navegador (WASM, 1 hilo): ~330 ms de encoder más ~0,8 ms por token de salida. La métrica CDM basada en renderizado no se ha calculado.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX int8 ocupa 21,6 MB y los pesos PyTorch fp32 unos 80 MB, por lo que cabe en memoria de cualquier equipo.
- GPU recomendadas: ninguna imprescindible. Para lotes grandes, cualquier GPU consumer (por ejemplo RTX 4090) acelera el proceso, aunque el entrenamiento se realizó en una RTX 5090.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos cientos de MB libres; también en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (Python y WASM), paquete `texlet` (pip), backend PyTorch opcional. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura encoder-decoder.
- Latencia y throughput: ~46 ms por fórmula en CPU de 4 hilos; ~330 ms de encoder en WASM a un hilo. Throughput agregado no publicado.

## Comparativa con modelos similares

| Modelo | Params | Contexto | UniMER-Test (SPE BLEU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeXlet | 20,0M | no disponible | 0,897 | AGPL-3.0-only | Hugging Face + pip |
| PP-FormulaNet_plus-S | 57,9M | no disponible | 0,851 | Apache-2.0 (modelo base) | PaddlePaddle / Hugging Face |
| Texo-transfer (alephpi/FormulaNet) | 20,0M | no disponible | 0,847 | no disponible | Hugging Face |

La comparación se limita a los modelos evaluados en la model card; no se dispone de datos de otras alternativas como pix2tex o UniMERNet en la información proporcionada.

## Limitaciones y advertencias

- Una sola fórmula por imagen: no hay análisis de layout ni reconocimiento del texto que rodea a la fórmula.
- Símbolos fuera del vocabulario de 732 átomos no pueden generarse (por ejemplo, puntuación CJK `、`/`。`, `\square`, `\xlongequal`, `\arccos`).
- Las capturas de pantalla de fórmulas cortas (subconjunto SCE) son el punto más débil, con BLEU 0,471.
- La salida usa el estilo de tokens UniMER (espacios entre tokens, `\left(` escrito como `\left (`); compila como LaTeX pero puede no coincidir con el formato preferido del usuario.
- Parte de la ventaja sobre el profesor y Texo puede atribuirse al estilo de etiquetado de la normalización propia del estudiante, visible sobre todo en exact match; la métrica CDM basada en renderizado no se ha calculado.
- Licencia AGPL-3.0-only para código y pesos: ofrecer el modelo a usuarios por red obliga a ofrecer el código fuente bajo la misma licencia. Para otros términos hay que contactar con los titulares.
- Los pesos son un derivado modificado de PP-FormulaNet_plus-S (Apache-2.0, PaddlePaddle Authors); los datos de entrenamiento (UniMER-1M y HME100K) tienen sus propios términos.
- Riesgo de alucinación de comandos LaTeX no presentes en el vocabulario o de formato incorrecto en fórmulas ambiguas; no se documentan sesgos específicos más allá de las limitaciones de vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aloudreader/texlet
- Repositorio de código: https://github.com/vacuum-in/texlet
- Modelo base: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
- Informe Texo (arXiv:2602.17189): https://arxiv.org/abs/2602.17189
- Dataset UniMER: https://huggingface.co/datasets/wanderkid/UniMER_Dataset
- Dataset HME100K (espejo): https://huggingface.co/datasets/SoyVitou/Latex-Math-HME100K
- Modelo Texo-transfer de comparación: https://huggingface.co/alephpi/FormulaNet
