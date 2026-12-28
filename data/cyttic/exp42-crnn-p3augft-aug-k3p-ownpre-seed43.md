# cyttic/exp42-crnn-p3augft-aug-k3p-ownpre-seed43

## Resumen

`exp42-crnn-p3augft-aug-k3p-ownpre-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del denominado "Pinkas pilot (exp42)", una serie de experimentos centrados en el reconocimiento de texto manuscrito histórico del conjunto de datos Pinkas. El modelo se obtiene mediante ajuste fino (fine-tuning) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43`, con semilla 43.

El modelo está entrenado sobre 83 líneas reales del corpus Pinkas procedentes de 3 páginas de adaptación, con aumento de datos activado durante el entrenamiento (script `exp42_pinkas/pinkas_augment.py`). Su salida se evalúa mediante decodificación voraz (greedy) sobre 3 páginas de desarrollo (108 líneas), obteniendo un CER de 0,1788 y un WER de 0,5572. Es relevante como ejemplo de pipeline de OCR histórico de código abierto con licencia MIT, aunque su alcance es muy específico y sus métricas de calidad son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con cabecera CTC, un diseño habitual para reconocimiento de texto en imagen: una pila convolucional extrae características visuales de la línea de texto y una capa recurrente modela la secuencia antes de la decodificación CTC. No se dispone de información detallada sobre el número de capas, el tipo de celda recurrente ni las dimensiones internas en la información proporcionada.

El entrenamiento consiste en un ajuste fino desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43` sobre 83 líneas reales del corpus Pinkas (3 páginas de adaptación), con aumento de datos activado y semilla 43. No se indica el número total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a OCR). Los datos Pinkas provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, con licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito histórico en líneas de imagen (OCR/HTR) mediante decodificación CTC.
- Salida de transcripción a nivel de línea con métricas CER y WER evaluables.
- Aumento de datos aplicado durante el entrenamiento para robustez frente a variaciones de contraste y trazo.
- Evaluación con decodificación voraz (greedy) sobre páginas de desarrollo.
- No se dispone de información sobre soporte multilingüe, tool calling, capacidades de agente, razonamiento o visión más allá del OCR.

## Casos de uso

- Digitalización de registros manuscritos históricos: el modelo transcribe líneas de documentos históricos del tipo Pinkas, adecuado porque se ha ajustado específicamente sobre ese corpus con aumento de datos.
- Procesamiento por lotes de archivos de archivo histórico: puede integrarse en pipelines de digitalización masiva para generar transcripciones preliminares que luego revisa un humano.
- Investigación en OCR histórico (HTR): sirve como punto de partida o baseline reproducible (semilla fija, licencia MIT) para comparar técnicas de aumento de datos.
- Ajuste fino adicional sobre otras colecciones manuscritas: al ser un CRNN CTC ligero (5,3 millones de parámetros) y con licencia MIT, es viable reentrenarlo sobre corpus propios.
- Generación de datos etiquetados asistida: las transcripciones pueden emplearse como preanotación para acelerar el etiquetado humano en proyectos de archivos.
- Experimentos de bajo coste computacional: el tamaño reducido permite entrenar y evaluar en hardware modesto, útil para prototipos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.). La model card sí reporta métricas específicas de OCR sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0.1788 |
| WER | 0.5572 |
| Lineas de desarrollo | 108 (3 paginas) |
| Lineas de entrenamiento | 83 (3 paginas de adaptacion) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros, el modelo es muy pequeño y probablemente se ejecuta en CPU o en GPU de gama baja, pero este dato no está confirmado en la ficha.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer debería ser suficiente, aunque no se especifica.
- Cabe en GPU consumer: muy probablemente sí, pero no está confirmado en la información disponible.
- Opciones de despliegue: no disponible (no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un modelo OCR/CRNN, estas herramientas no son las habituales).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia indirecta, el propio punto de partida `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43` podría ser la comparación más directa, pero no hay datos de sus métricas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k3p-ownpre-seed43 | 5.329.926 | no disponible | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43 | no disponible | no disponible | no disponible | Hugging Face (mencionado como base) |
| Otros modelos HTR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está ajustado sobre solo 83 líneas de entrenamiento y evaluado sobre 3 páginas de desarrollo; su generalización a otros corpus manuscritos es muy limitada.
- CER de 0,1788 y WER de 0,5572 indican una tasa de error elevada; las transcripciones requerirán revisión humana en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio Pinkas.
- Riesgo de alucinación de caracteres propio de la decodificación CTC no contemplado explícitamente en la información disponible.
- Restricciones de licencia: MIT para el modelo, pero los datos de entrenamiento Pinkas están bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de crear la ficha; no hay validación comunitaria del checkpoint.
- No se especifican los requisitos de preprocesado (por ejemplo, "contrast-stretched" se menciona en la evaluación), lo que puede afectar a la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k3p-ownpre-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k-seed43
- Dataset Pinkas (Zenodo, 2019): no disponible (solo se cita la referencia bibliográfica en la model card)
