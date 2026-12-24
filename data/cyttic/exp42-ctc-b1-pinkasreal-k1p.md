# cyttic/exp42-ctc-b1-pinkasreal-k1p

## Resumen

`exp42-ctc-b1-pinkasreal-k1p` es un modelo de reconocimiento de texto manuscrito histórico basado en la arquitectura ViT y entrenado con pérdida CTC (Connectionist Temporal Classification), publicado por el usuario `cyttic` en Hugging Face. Se trata de una ejecución experimental (`exp42`, run `b1_k1_s42`) de un lector CTC sobre documentos del dataset Pinkas, un corpus de registros manuscritos hebreos históricos, con ajuste fino desde cero y semilla 42 sobre 12 líneas reales de una página de adaptación.

El modelo ocupa apenas 0,3 GB en el repositorio y cuenta con 87.279.756 parámetros, por lo que es un modelo compacto orientado a la transcripción de líneas manuscritas en un dominio muy concreto. Su relevancia radica en el uso de la pérdida CTC para alinear secuencias de caracteres sin segmentación previa y en el dominio de trabajo: documentos históricos en hebreo, un área con escasez de modelos públicos.

Los resultados publicados en la propia model card son modestos: CER de 0,7658 y WER de 1,0276 sobre tres páginas de desarrollo (108 líneas, con estirado de contraste y decodificación greedy). Esto indica un modelo experimental, lejos de estar listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dominio: manuscritos hebreos del dataset Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo ViT (Vision Transformer) acoplada a una pérdida CTC, típica de los lectores de texto manuscrito que operan sobre imágenes de líneas sin necesidad de etiquetado a nivel de carácter o de segmentación previa. La pérdida CTC permite alinear la secuencia de salida del modelo con la transcripción objetivo mediante la marginalización sobre todas las alineaciones posibles.

El entrenamiento descrito en la model card corresponde a un ajuste fino desde cero (`finetune from scratch`) con semilla 42, realizado sobre 12 líneas reales del dataset Pinkas procedentes de una página de adaptación (`1 adapt page`). No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset, más allá de la referencia al corpus Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se reporta uso de RLHF ni DPO, algo esperable en un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HTR) sobre imágenes de líneas de documentos históricos.
- Decodificación greedy sobre la salida CTC para obtener la transcripción final.
- Operación sobre imágenes preprocesadas con estirado de contraste, según indica la model card.
- Dominio específico: documentos del dataset Pinkas (registros manuscritos hebreos históricos).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multimodalidad más allá del reconocimiento de texto.

## Casos de uso

- Digitalización de registros históricos: transcribir líneas de manuscritos hebreos de archivos históricos para indexación y búsqueda posterior, aprovechando que el modelo está ajustado precisamente sobre el corpus Pinkas.
- Investigación en humanidades digitales: como punto de partida experimental para estudiar el comportamiento de lectores CTC en documentos históricos con bajo presupuesto de datos (12 líneas de adaptación).
- Evaluación de técnicas de preprocesado: el modelo permite medir el impacto de técnicas como el estirado de contraste en la tasa de error de carácter (CER) sobre líneas manuscritas.
- Prototipado de pipelines HTR: validar la integración de un lector ViT+CTC en un flujo de carga de imágenes, inferencia y decodificación greedy antes de escalar a modelos mayores.
- Benchmark de referencia interna: servir como línea base experimental (run `b1_k1_s42`) contra la que comparar otros ajustes del mismo proyecto `exp42`.
- Análisis académico de alineación CTC: estudio de la relación entre CER y WER en dominios históricos con vocabulario restringido y escritura manuscrita.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| CER | 0,7658 | 3 paginas de desarrollo (108 lineas) | Estirado de contraste, decodificacion greedy |
| WER | 1,0276 | 3 paginas de desarrollo (108 lineas) | Estirado de contraste, decodificacion greedy |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 87,3 M de parámetros en safetensors y un repositorio de 0,3 GB, la inferencia en FP32 ocuparía aproximadamente 0,35 GB de pesos, por lo que cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: no se especifican. Por tamaño, el modelo es ejecutable en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, e incluso en CPU para volúmenes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: no disponibles en la documentación. Al ser un modelo ViT+CTC en safetensors, sería desplegable con bibliotecas de transformadores estándar, aunque no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI (estas herramientas están orientadas a modelos de lenguaje y no encajan con un lector CTC).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b1-pinkasreal-k1p | 87,3 M | no disponible | 0,7658 (dev, 3 paginas) | CC-BY-NC-SA-4.0 | Hugging Face |
| Modelos HTR genericos (p. ej. Kraken, Calamari) | no disponible | no disponible | no disponible | varian (mayoria permisivas) | GitHub |
| Modelos ViT+CTC de OCR historico publicados | no disponible | no disponible | no disponible | varian | Hugging Face / repositorios academicos |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la comparativa anterior es solo orientativa y no debe tomarse como una evaluacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento bajo en los datos publicados: CER de 0,7658 y WER de 1,0276 indican que la mayoría de caracteres y palabras se transcriben incorrectamente; no es apto para producción sin un ajuste adicional sustancial.
- Entrenamiento con muy pocos datos: 12 líneas reales de una página de adaptación, lo que limita la generalización a otros documentos, estilos de escritura o épocas.
- Sesgos de dominio: el modelo está ajustado al corpus Pinkas y a un preprocesado concreto (estirado de contraste), por lo que su rendimiento fuera de ese dominio no está caracterizado.
- Idioma y alfabeto: no se documentan idiomas soportados de forma explícita; el dominio aparente es hebreo manuscrito histórico.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial, obligación de atribución y de compartir obras derivadas bajo la misma licencia; esto excluye su aplicación directa en productos comerciales.
- Riesgo de alucinación: en un lector CTC no aplica el concepto de alucinación generativa, pero sí errores de transcripción sistemáticos derivados de la decodificación greedy.
- Riesgo de sobreajuste a la semilla y configuración: al tratarse de una ejecución experimental concreta (`b1_k1_s42`), no se documenta variabilidad entre semillas ni intervalos de confianza.
- Modelo sin métricas de validación externa: solo se reportan métricas sobre tres páginas de desarrollo del propio conjunto, sin conjunto de test independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k1p
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
