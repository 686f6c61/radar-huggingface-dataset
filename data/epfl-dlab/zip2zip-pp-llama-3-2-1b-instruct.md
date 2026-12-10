# epfl-dlab/zip2zip-pp-Llama-3.2-1B-Instruct

## Resumen

zip2zip-pp-Llama-3.2-1B-Instruct es un checkpoint de investigación publicado por el laboratorio epfl-dlab (EPFL) que aplica la técnica Zip2Zip++ sobre el modelo base meta-llama/Llama-3.2-1B-Instruct. Zip2Zip++ es una propuesta de tokenización adaptativa: en lugar de usar un vocabulario fijo de tokens, el modelo aprende a comprimir secuencias de tokens en tokens nuevos (o a expandir tokens en subunidades) de forma dinámica, lo que permite representar texto con un número variable de tokens según el contexto y la distribución del corpus.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 1B Instruct (aproximadamente 1.240 millones de parámetros) y conserva su licencia Llama 3.2. El checkpoint corresponde al paso de entrenamiento 8000 y se distribuye en dos revisiones: `main` (checkpoint de entrenamiento, utilizable solo con la librería zip2zip-plus-plus) y `hf` (export autocontenido para inferencia con la librería zip2zip).

Su relevancia es fundamentalmente investigadora: permite experimentar con tokenización adaptativa sobre un modelo pequeño y de licencia permisiva, evaluar el impacto en eficiencia y calidad, y servir como base para reproducir o extender el trabajo de Zip2Zip++. No está pensado como modelo de producción generalista y su ecosistema de herramientas es específico (librería zip2zip, no Transformers estándar).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con tokenización adaptativa Zip2Zip++ |
| Parámetros totales | Aproximadamente 1.240 millones (heredados de Llama 3.2 1B Instruct) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 1B Instruct soporta 128K tokens, pero el checkpoint no lo declara explícitamente) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | No disponible explícitamente; el repositorio ocupa 12,1 GB y se carga mediante la librería zip2zip (revisión `hf`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only denso de aproximadamente 1.240 millones de parámetros con atención causal estándar. La innovación principal no reside en el bloque transformer sino en el mecanismo de tokenización adaptativa Zip2Zip++: el modelo puede fusionar secuencias de tokens en tokens comprimidos y descomprimir tokens en subunidades, de modo que la longitud efectiva de la secuencia y el vocabulario utilizado varían según el contexto. Esto se implementa mediante la librería zip2zip (versión >= 0.2.0), que expone Zip2ZipModel y Zip2ZipTokenizer como API de inferencia.

El checkpoint publicado corresponde al paso de entrenamiento 8000 del proyecto Zip2Zip++. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO adicionales sobre el modelo base. El repositorio mantiene dos revisiones: `main` contiene el checkpoint de entrenamiento original, utilizable únicamente con la herramienta zip2zip-plus-plus para reanudar entrenamiento o reproducir la exportación, y `hf` contiene la exportación autocontenida para inferencia con la librería zip2zip. La revisión `main` no es válida para inferencia con Transformers ni con zip2zip.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Llama 3.2 1B Instruct.
- Tokenización adaptativa: compresión y expansión dinámica de tokens mediante Zip2Zip++, orientada a reducir la longitud efectiva de secuencia.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1B parámetros del modelo base.
- Generación de código y matemáticas a nivel de modelo pequeño, con las limitaciones propias de la escala.
- Capacidades multilingües heredadas de Llama 3.2, aunque el checkpoint no declara idiomas soportados explícitamente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en tokenización adaptativa: el modelo permite medir el impacto de Zip2Zip++ en la longitud de secuencia, la perplejidad y la calidad de generación frente a la tokenización fija de Llama 3.2, usando la revisión `hf` con la librería zip2zip.
- Reproducción de experimentos: la revisión `main` junto con zip2zip-plus-plus permite reanudar el entrenamiento desde el paso 8000 y reproducir la exportación para inferencia.
- Prototipado de compresión de prompts: en escenarios con prompts largos y repetitivos, la tokenización adaptativa puede reducir el número de tokens procesados, lo que resulta útil para estudiar eficiencia en contextos limitados.
- Evaluación comparativa de eficiencia: sirve como baseline para comparar throughput y coste por token entre tokenización fija y adaptativa en tareas de generación de texto.
- Docencia y experimentación académica: al ser un modelo de 1B parámetros con licencia Llama 3.2, se puede ejecutar en hardware modesto para demostrar conceptos de tokenización dinámica en cursos de PLN.
- Base para fine-tuning específico de dominio: partiendo del checkpoint exportado, se puede adaptar a dominios con vocabulario repetitivo (logs, código, datos tabulares) donde la compresión de tokens aporte ventajas medibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base de 1B parámetros, en FP16 requiere aproximadamente 2,5 GB de pesos más memoria para activaciones y caché KV; en cuantización de 8 bits, alrededor de 1,3 GB, y en 4 bits, alrededor de 0,7 GB. Estas cifras son estimaciones del modelo base y no están confirmadas para este checkpoint.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como en A100 y H100 para experimentos a mayor escala.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 1B parámetros, aunque no está verificado para la exportación zip2zip.
- Opciones de despliegue: la model card solo documenta la librería zip2zip (>= 0.2.0) con Zip2ZipModel y Zip2ZipTokenizer. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokenización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zip2zip-pp-Llama-3.2-1B-Instruct | ~1.240 M | No disponible | Adaptativa (Zip2Zip++) | llama3.2 | Hugging Face (revisiones `main` y `hf`) |
| meta-llama/Llama-3.2-1B-Instruct | ~1.240 M | 128K tokens | Fija (BPE) | llama3.2 | Hugging Face, Transformers |
| meta-llama/Llama-3.2-3B-Instruct | ~3.210 M | 128K tokens | Fija (BPE) | llama3.2 | Hugging Face, Transformers |

La comparación con Llama 3.2 1B Instruct es directa porque es su modelo base; la diferencia principal es el mecanismo de tokenización y el ecosistema de inferencia. Frente a Llama 3.2 3B Instruct, el modelo Zip2Zip++ ofrece menor tamaño pero no hay datos públicos que permitan comparar rendimiento en tareas estándar.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción generalista.
- Ecosistema restringido: requiere la librería zip2zip (>= 0.2.0) y la revisión `hf`; la revisión `main` no es compatible con inferencia estándar ni con Transformers.
- Sin datos de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni otras evaluaciones, por lo que no se puede verificar su calidad frente al modelo base.
- Capacidad limitada por escala: con 1B parámetros, el razonamiento complejo, las matemáticas avanzadas y el código de producción son inferiores a modelos de mayor tamaño.
- Idiomas no declarados: la model card no especifica la cobertura lingüística del checkpoint.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; no se documentan mitigaciones específicas.
- Sesgos: no se documenta ningún análisis de sesgos; se heredan los del corpus de entrenamiento de Llama 3.2.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la Llama 3.2 Community License, incluidos los requisitos de atribución y las restricciones de la política de uso aceptable.
- Sin soporte documentado de tool calling, agentes, visión ni audio: no debe asumirse su disponibilidad.
- Fecha de creación del repositorio en 2026 y solo 9 descargas: ecosistema muy poco probado, con riesgo de errores no documentados en la exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epfl-dlab/zip2zip-pp-Llama-3.2-1B-Instruct
- Repositorio zip2zip-plus-plus: https://github.com/epfl-dlab/zip2zip-plus-plus
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
