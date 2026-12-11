# asemqaffaf/AsemLLM-runs

## Resumen

AsemLLM-runs es un repositorio de artefactos de investigación que recoge los checkpoints, registros de entrenamiento, sondas y resultados de evaluación de todos los experimentos de la familia AsemLLM. AsemLLM es un conjunto de transformers pequeños escritos desde cero en Common Lisp (SBCL), sin framework de deep learning, y entrenados en la CPU de un único portátil Apple M1 Pro. El repositorio lo mantiene el autor asemqaffaf y no está pensado como modelo para ejecutar en producción, sino como archivo reproducible: cada cifra publicada puede contrastarse contra los datos en bruto.

El repositorio contiene múltiples modelos de distintas etapas, desde un modelo de 1,16 millones de parámetros (dim 64, 2 capas, 4 cabezas) hasta modelos de 97,64 millones de parámetros (dim 768, 12 capas, 12 cabezas, MLP 3.072). El modelo base de 27.584.641 parámetros (dim 384, 12 capas, 8 cabezas, MLP 1.536) es el que se publica como AsemLLM-27M, y el de 97.636.225 parámetros como AsemLLM-97M. Los pesos de este repositorio usan el formato propio del entrenador (una línea de cabecera JSON seguida de tensores FP32 little-endian) y deben convertirse a safetensors con las herramientas del repositorio principal.

Su relevancia es fundamentalmente metodológica y de investigación: documenta el entrenamiento desde cero de transformers en un lenguaje no convencional (Common Lisp) sobre CPU, con registros de experimentos congelados, hashes SHA-256 y protocolos fijados. No es un modelo competitivo en benchmarks generales, sino un artefacto de estudio sobre olvido catastrófico, cabezas de inducción, ajuste fino y parsers de forma lógica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación propia en Common Lisp) |
| Parametros totales | 27.584.641 (modelo base de la Etapa 3 publicado como AsemLLM-27M); el repositorio incluye modelos de 1.155.392, 2.901.120, 10.522.880 y 97.636.225 parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en FP32; pesos en safetensors en el repo principal) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `.ckpt` propio del entrenador (cabecera JSON + tensores FP32 little-endian); safetensors en el repositorio principal asemqaffaf/AsemLLM |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only implementado desde cero en Common Lisp sobre SBCL, sin PyTorch ni ningún otro framework de deep learning. Las configuraciones documentadas varían por etapa: el modelo de 27,58 M usa dim 384, 12 capas, 8 cabezas de atención y MLP de 1.536; el de 97,64 M usa dim 768, 12 capas, 12 cabezas y MLP de 3.072. El entrenamiento se realizó íntegramente en la CPU de un Apple M1 Pro.

Los datos de preentrenamiento provienen de FineWeb-Edu (HuggingFaceFW/fineweb-edu), con shards tokenizados por etapa (`stage1/`, `stage2/`, `stage3-exp5/`). La etapa 3 experimento 5 usó cuatro nuevas partes de texto FineWeb-Edu `sample/100BT`, con registro de hashes SHA-256 de los ficheros descomprimidos. El repositorio documenta experimentos de ajuste fino para QA de pasajes (modelo R7), parsers de frase a forma lógica (etapas 4, experimentos 11 y 12), estudios de olvido catastrófico y sondas de cabezas de inducción. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés (pipeline text-generation declarado).
- Modelo base de 27,58 M y 97,64 M parámetros para experimentación en investigación.
- Ajuste fino para QA de pasajes (checkpoint R7 sobre el modelo de 10,52 M).
- Parser de frase a forma lógica (etapa 4, experimentos 11 y 12) con solver en Lisp; resultados de test3 149/500 y test4 120/500 (brazo B) y 130/500 (brazo A).
- Estudios de olvido catastrófico y cabezas de inducción documentados con sondas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (los "agentes" del repositorio son componentes del flujo de experimentación, no capacidades del modelo).
- Capacidades multilingües: solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el repositorio permite reproducir y auditar cada experimento con protocolos congelados, hashes SHA-256 y registros de puertas de validación, útil para estudiar metodología de entrenamiento de transformers sin framework.
- Estudio de olvido catastrófico: los informes de olvido de las etapas 3 y 4 (expresados como recuentos) permiten analizar cómo el ajuste fino degrada capacidades previas, un fenómeno relevante para quienes ajustan modelos pequeños.
- Análisis de cabezas de inducción: las sondas y logs de hooks documentan el comportamiento de mecanismos de atención internos, útiles para interpretabilidad en modelos pequeños.
- Experimentación con lenguajes no convencionales: el motor en Common Lisp (SBCL) sirve como referencia para quienes quieran implementar transformers en lenguajes sin ecosistema de deep learning.
- Prototipado de parsers de lenguaje natural a forma lógica: el modelo de 97,64 M ajustado (etapa 4) más el solver en Lisp puede usarse como base para experimentos de semántica composicional, con resultados medidos en test3 y test4.
- Reproducibilidad de resultados publicados: al conservar checkpoints intermedios (`step-*.ckpt`), slots de reanudación con momentos de Adam y estado del run, se puede continuar el entrenamiento de forma exacta y verificar cada cifra.
- Docencia y divulgación: modelos de 1,16 M a 97,64 M entrenados en CPU de portátil son adecuados para explicar el ciclo completo de entrenamiento sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos resultados numéricos documentados son de tareas internas:

| Experimento | Tarea | Resultado |
|---|---|---|
| Etapa 3, Exp 6 (97,64 M copia + QA) | Dev QA | 297/500 |
| Etapa 4, Exp 11 (parser) | test3 con solver Lisp | 149/500 |
| Etapa 4, Exp 12 brazo A | test4 con solver Lisp | 130/500 |
| Etapa 4, Exp 12 brazo B | test4 con solver Lisp | 120/500 |

## Requisitos de hardware

- VRAM estimada: el modelo base de 27,58 M parámetros en FP32 ocupa aproximadamente 110 MB de pesos; el de 97,64 M, unos 390 MB. La inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: el repositorio principal asemqaffaf/AsemLLM incluye un cargador en NumPy (`asemllm.py`) y una herramienta de exportación a safetensors (`tools/export_safetensors.py`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en CPU de Apple M1 Pro; no se publican cifras de inferencia.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (transformers pequeños escritos desde cero en un lenguaje no convencional y entrenados en CPU). Los modelos de referencia habituales de tamaño similar (por ejemplo, GPT-2 small de 124 M o TinyLlama) no aparecen mencionados en la documentación del repositorio.

## Limitaciones y advertencias

- El repositorio es un archivo de artefactos de investigación, no un modelo listo para producción; el propio autor remite a asemqaffaf/AsemLLM para ejecutar el modelo.
- Los pesos están en formato `.ckpt` propio (cabecera JSON + FP32 little-endian) y requieren conversión a safetensors con las herramientas del repositorio principal.
- Solo soporta inglés.
- El modelo de 97,64 M del experimento 6 (copia + QA) "no puede modelar texto ordinario" según la model card; está especializado en QA.
- Los resultados de los parsers de la etapa 4 son limitados (149/500, 130/500 y 120/500), lo que refleja baja precisión en la tarea.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad; al ser modelos pequeños entrenados en FineWeb-Edu, es previsible que reproduzcan sesgos del corpus, pero no hay análisis publicado.
- No se especifica la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia apache-2.0: permite uso comercial, pero el estado experimental y la ausencia de benchmarks desaconsejan su uso en producción.
- El tamaño del repositorio (88,9 GB) incluye datos de entrenamiento y logs; descargar todo el repositorio es costoso y conviene usar descargas de ficheros individuales.

## Enlaces

- Repositorio de artefactos: https://huggingface.co/asemqaffaf/AsemLLM-runs
- Modelo principal para ejecución: https://huggingface.co/asemqaffaf/AsemLLM
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
