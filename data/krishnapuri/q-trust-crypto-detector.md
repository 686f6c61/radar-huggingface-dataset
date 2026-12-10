# KRISHNAPURI/q-trust-crypto-detector

## Resumen

Q-Trust Crypto Detector (v4) es un clasificador binario de texto especializado en código fuente, desarrollado por el usuario KRISHNAPURI, que determina si un fichero de código contiene primitivas criptográficas o no. Se trata del componente de aprendizaje automático de la pipeline Q-Trust, orientada a la generación de CBOM (Cryptography Bill of Materials) para la migración a criptografía post-cuántica. El modelo parte de CodeBERTa-small-v1 y se ha ajustado para clasificación de secuencias con dos etiquetas: LABEL_1 (crypto presente) y LABEL_0 (sin crypto).

El modelo aborda un problema concreto de inventariado: identificar en bases de código heredadas qué ficheros usan RSA, ECC, AES, ChaCha20, SHA, BLAKE, X.509 o algoritmos post-cuánticos como ML-KEM/Kyber, ML-DSA/Dilithium, SLH-DSA/SPHINCS+, Falcon y HQC, para priorizar su migración. Cubre doce lenguajes (C, C++, Java, Go, Rust, Python, JavaScript/TypeScript, Solidity, C#, PHP, Zig y Swift) y trabaja con entradas truncadas a 256 tokens, con troceado de ficheros largos en inferencia.

Con 83,45 millones de parámetros, un repositorio de 0,8 GB y exportaciones ONNX en fp32 e int8 (~84 MB), el modelo está pensado para ejecutarse en CPU y en el navegador. Su relevancia actual radica en la presión regulatoria y de seguridad para inventariar criptografía antes de la llegada de la computación cuántica, y en que ofrece una alternativa entrenada y auditada frente a heurísticas basadas en expresiones regulares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa), clasificación de secuencias con 2 etiquetas |
| Parámetros totales | 83.452.418 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado; troceado de ficheros largos en inferencia) |
| Tipos de cuantización | fp32 (ONNX) e int8 (ONNX cuantizado, ~84 MB) |
| Idiomas soportados | código fuente (C, C++, Java, Go, Rust, Python, JavaScript/TypeScript, Solidity, C#, PHP, Zig, Swift) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Modelo base | huggingface/CodeBERTa-small-v1 |
| Pipeline | text-classification |
| Dataset de entrenamiento | KRISHNAPURI/q-trust-code-corpus-v4 |
| Descargas | 17 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa (CodeBERTa-small-v1) con una cabeza de clasificación de secuencias de dos clases. La entrada se trunca a 256 tokens y, para ficheros más largos, el detector aplica troceado en inferencia. La salida es una etiqueta binaria: LABEL_1 indica presencia de criptografía y LABEL_0 su ausencia.

El ajuste fino se realizó sobre el corpus Q-Trust code corpus v4, compuesto por 17.171 ficheros de 58 repositorios, de los cuales 8.814 están etiquetados como criptográficos. El split es disjunto por repositorio y con clave de digest (buckets SHA-256 del código fuente, semilla 42). Se entrenaron 3 épocas con AdamW, tasa de aprendizaje 2e-5, batch de 16 y longitud máxima de 256 tokens, en CPU. Las etiquetas se derivan de expresiones regulares (is_crypto = "contiene una palabra clave criptográfica"), lo que acota el techo alcanzable de F1 al error del propio etiquetador. El autor documenta que probó 5 épocas, un corpus v5 con 8 repositorios adicionales y dos políticas de deduplicación del corpus de entrenamiento, y que todas ellas empeoraron o igualaron el resultado; un control en GPU sobre el corpus sin modificar obtuvo 0,9169 en el split pinned y 0,9251 en el nativo. La calibración se ajustó con temperatura T = 1,8416 (Brier 0,0853 → 0,0845).

## Capacidades

- Clasificación binaria de ficheros de código fuente: determina si un fichero contiene o no primitivas criptográficas.
- Detección de criptografía clásica: RSA, ECC, AES, ChaCha20, SHA, BLAKE y X.509.
- Detección de criptografía post-cuántica: ML-KEM/Kyber, ML-DSA/Dilithium, SLH-DSA/SPHINCS+, Falcon y HQC.
- Cobertura de doce lenguajes: C, C++, Java, Go, Rust, Python, JavaScript/TypeScript, Solidity, C#, PHP, Zig y Swift.
- Procesamiento de ficheros largos mediante troceado en inferencia (entrada de 256 tokens por fragmento).
- Exportación ONNX fp32 e int8 para despliegue en CPU y en navegador sin envío de código a servidores.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al código fuente; no está orientado a lenguaje natural.

## Casos de uso

- Inventariado de criptografía en bases de código heredadas: recorrer un repositorio fichero a fichero y etiquetar los que contienen primitivas criptográficas para alimentar un CBOM en formato CycloneDX y priorizar la migración post-cuántica.
- Auditoría de cumplimiento normativo: generar evidencias de qué algoritmos criptográficos se usan y dónde, como paso previo a informes de cumplimiento y a la planificación de sustitución de RSA/ECC por ML-KEM o ML-DSA.
- Integración en CI/CD: ejecutar el detector como paso de pipeline sobre cada pull request para detectar la introducción de nuevas dependencias criptográficas y mantener actualizado el inventario de forma continua.
- Escaneo en el navegador sin exfiltración de código: gracias a la exportación ONNX int8 (~84 MB), el modelo puede cargarse en el cliente y analizar código sensible sin enviarlo a un servidor, como hace el Space q-trust-scanner.
- Análisis de dependencias de terceros: clasificar ficheros de librerías vendorizadas o submodulos para identificar criptografía oculta en código que no se mantiene internamente.
- Priorización de revisiones manuales: usar la puntuación calibrada del modelo para ordenar los ficheros por probabilidad de contener criptografía y dirigir el esfuerzo de revisión humana a los casos más relevantes.
- Detección de criptografía post-cuántica en migraciones: localizar qué partes del código ya usan ML-KEM, ML-DSA, SLH-DSA, Falcon o HQC y cuáles siguen con algoritmos clásicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. Ninguno está verificado de forma independiente (verified: false).

| Split | Umbral | Precision | Recall | F1 | n |
|---|---|---:|---:|---:|---:|
| Digest, deduplicado (principal) | 0,50 | 0,9264 | 0,9146 | 0,9205 | 1.779 |
| Digest, registros en bruto | 0,50 | 0,9201 | 0,9088 | 0,9144 | 2.238 |
| Digest, deduplicado (umbral legado) | 0,85 | 0,9492 | 0,8626 | 0,9039 | 1.779 |
| Digest, registros en bruto (umbral legado) | 0,85 | 0,9429 | 0,8546 | 0,8966 | 2.238 |
| Nativo, en bruto (10 repositorios) | 0,50 | 0,9232 | 0,9238 | 0,9235 | 2.566 |
| Nativo, deduplicado | 0,50 | 0,9287 | 0,9309 | 0,9298 | 2.107 |

Comparativas adicionales declaradas por el autor:

| Comparación | Resultado |
|---|---|
| Baseline TF-IDF + LogisticRegression (split nativo) | F1 0,6675 (el modelo mejora +0,24 F1) |
| Vista de contenido exacto estricto (n=2.224) | F1 0,9167 al mismo umbral |
| Política keep-first (una por ruta) | F1 0,9208 |
| Política keep-last (una por ruta) | F1 0,9223 |
| Control en GPU sobre corpus sin modificar | 0,9169 pinned / 0,9251 nativo |
| Rango limpio defendible | 0,9167–0,9223 |

## Requisitos de hardware

- VRAM estimada: el modelo fp32 de 83,45 millones de parámetros ocupa aproximadamente 334 MB en pesos; con overhead de activaciones y tokenizador, la inferencia cabe holgadamente en menos de 1 GB de memoria.
- La exportación int8 ONNX ocupa ~84 MB, por lo que puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede ejecutarlo con latencias muy bajas, pero el entrenamiento y la evaluación se realizaron en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, incluido el navegador mediante ONNX Runtime Web.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (fp32 o int8), Text Embeddings Inference (el modelo declara endpoints_compatible), y despliegue en Spaces de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un encoder de 83 millones de parámetros con entradas de 256 tokens, la latencia esperada es de milisegundos por fichero en CPU y menor en GPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-Trust Crypto Detector v4 | 83,45 M | 256 tokens | Clasificación binaria de presencia de criptografía en código | Apache 2.0 | Hugging Face, ONNX, Space |
| CodeBERTa-small-v1 (base) | ~84 M | 512 tokens (RoBERTa) | Representaciones de código, enmascarado | MIT (según el modelo original) | Hugging Face |
| Baseline TF-IDF + LogisticRegression | no aplica | no aplica | Clasificación de presencia de criptografía | no disponible | Referencia interna del autor |
| Escáneres SAST genéricos (p. ej. Semgrep, CodeQL) | no aplica | no aplica | Análisis estático de seguridad | variadas | Herramientas independientes |

No se dispone de comparativas publicadas frente a otros clasificadores específicos de detección criptográfica en la información proporcionada. La comparación más directa disponible es el baseline TF-IDF + LogisticRegression del propio autor (F1 0,6675 frente a 0,9205 del modelo).

## Limitaciones y advertencias

- Las etiquetas de entrenamiento se derivan de expresiones regulares, por lo que el F1 máximo alcanzable está acotado por el error del etiquetador, no por la capacidad del modelo.
- El modelo detecta uso de criptografía, no su uso incorrecto: no es un escáner de vulnerabilidades ni detecta malas prácticas criptográficas.
- No sustituye la revisión humana; el autor lo indica explícitamente.
- La precisión varía entre lenguajes y el conjunto de evaluación está dominado por C, por lo que el rendimiento en otros lenguajes puede ser inferior al reportado.
- La entrada se trunca a 256 tokens; los ficheros largos requieren troceado y la clasificación agregada puede perder contexto entre fragmentos.
- Riesgo de falsos positivos por palabras clave criptográficas en comentarios, cadenas o identificadores no relacionados.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente (verified: false).
- El conjunto de evaluación contiene rutas repetidas (197 rutas, 459 registros extra y 22 conflictos de etiqueta en bruto); el autor reporta varias vistas para mitigarlo, con un rango limpio de F1 entre 0,9167 y 0,9223.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base CodeBERTa-small-v1.
- Modelo con muy pocas descargas (17) y ningún like: ecosistema de validación externa muy limitado.
- No soporta lenguaje natural multilingüe ni tareas generativas; su ámbito es exclusivamente la clasificación de código fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRISHNAPURI/q-trust-crypto-detector
- Space de escaneo en el navegador: https://huggingface.co/spaces/KRISHNAPURI/q-trust-scanner
- Dataset de entrenamiento: https://huggingface.co/datasets/KRISHNAPURI/q-trust-code-corpus-v4
- Modelo base CodeBERTa-small-v1: https://huggingface.co/huggingface/CodeBERTa-small-v1
- Repositorio Q-Trust (código del Space en deploy/hf-space/): no disponible como URL directa en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
