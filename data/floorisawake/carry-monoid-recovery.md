# FloorIsAwake/carry-monoid-recovery

## Resumen

`carry-monoid-recovery` es un repositorio de checkpoints de investigación publicado por el usuario FloorIsAwake que acompaña al paper "Sum-Bit Supervised Recovery and Finite Homomorphism Certification of the Carry-Transfer Monoid in Parallel-Prefix Neural Adders". No es un modelo de lenguaje generativo, sino una colección de redes neuronales pequeñas (`KStatePrefixScanAdder`) entrenadas para resolver suma binaria exacta mediante un esquema de prefix-scan paralelo de Kogge-Stone con K estados.

El objetivo del trabajo es demostrar que una red neuronal puede recuperar, solo a partir de la supervisión de los bits de suma finales (sin etiquetas intermedias de carry), la estructura algebraica del monoide de transferencia de carry `M_carry = ({K, P, G}, o)`, y que dicha estructura puede certificarse formalmente mediante un homomorfismo finito verificable sin PyTorch. El repositorio incluye 6 checkpoints representativos (K = 2 a 5), tablas extraídas de encoder/compose/decoder, y código de verificación simbólica.

Su relevancia es académica: proporciona evidencia empírica y certificación formal de que los modelos neuronales de prefix-scan pueden aprender representaciones exactas y verificables de operaciones aritméticas, algo relevante para verificación formal de redes y razonamiento algorítmico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de prefix-scan paralelo tipo Kogge-Stone con K estados (`KStatePrefixScanAdder`) |
| Parametros totales | No disponible (los checkpoints son Float32 en safetensors; el tamaño del repo es 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre cadenas binarias de W bits; W = 256 en inferencia de ejemplo, con pruebas hasta W = 1024) |
| Tipos de cuantizacion | No disponible (pesos en Float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors (Float32) |

## Arquitectura y entrenamiento

La arquitectura es un adder neuronal de prefix-scan paralelo con K estados, inspirado en el esquema Kogge-Stone. Cada celda de composición (`compose`) combina estados de carry según una tabla de transferencia aprendida, y el modelo produce los W + 1 bits de suma final. El entrenamiento se realizó desde inicialización aleatoria sobre enteros cortos (W <= 12 bits) usando únicamente binary cross-entropy sobre los bits de suma finales, sin etiquetas intermedias de carry ni pérdida de teacher en las celdas de composición. Se empleó softmax con annealing determinista de temperatura (tau: 1.2 -> 0.12) y una mezcla sintética del 30 % orientada a estrés de carry.

El estudio primario predeclarado usó N = 30 semillas independientes por cada K en {2, 3, 4, 5}, con checkpoint fijo a 1.600 pasos y sin selección sobre el conjunto de test W = 256. Las tasas de certificación fueron: K = 2 con 0/30 (imposibilidad estructural, teorema 1), K = 3 con 16/30, K = 4 con 18/30 y K = 5 con 25/30. Los checkpoints certificados lograron 0 errores en W exhaustivo en {1, 2, 3}, W aleatorio en {12, 32, 256, 1024} y estrés de carry en {256, 1024}. La innovación técnica principal es la certificación de un homomorfismo finito desde la red hacia el monoide `M_carry`, verificable simbólicamente sin ejecutar PyTorch.

## Capacidades

- Suma binaria exacta de enteros de W bits mediante prefix-scan paralelo, con W de ejemplo igual a 256 y pruebas hasta 1024.
- Recuperación de la tabla de transferencia de carry (monoide `M_carry = ({K, P, G}, o)`) a partir de supervisión solo en bits de suma.
- Certificación formal de homomorfismo finito mediante tablas extraídas de encoder, compose, decoder y boundary.
- Verificación simbólica sin PyTorch mediante `verifier.py`, que actúa como adder de tabla de búsqueda.
- Comportamiento de colapso de estados redundantes: checkpoints con |R| > 3 que colapsan al monoide de 3 estados.
- No soporta tool calling, agentes, razonamiento multi-paso general ni capacidades multilingües.

## Casos de uso

- Verificación formal de redes neuronales aritméticas: usar `verifier.py` sobre `certificate.json` para comprobar que la red implementa exactamente la suma binaria sin depender de PyTorch, útil en pipelines de auditoría de modelos.
- Investigación en razonamiento algorítmico: emplear los checkpoints como banco de pruebas para estudiar cómo redes pequeñas aprenden estructuras algebraicas (monoides, homomorfismos) con supervisión débil.
- Enseñanza de teoría de autómatas y semigrupos: los checkpoints K = 3, 4, 5 certificados sirven como ejemplo empírico del monoide de carry y del teorema de imposibilidad para K <= 2.
- Benchmark de métodos de extracción de tablas finitas: los certificados con márgenes de logit y fingerprints SHA-256 permiten comparar técnicas de destilación simbólica de redes.
- Estudio de colapso de estados redundantes: los checkpoints `certified_redundant_quotient` (K = 4 y K = 5 con |R| = 4 y 5) permiten analizar cómo estados redundantes se cuotientan al monoide de 3 estados.
- Control negativo en experimentos de certificación: `k2_seed44000_negative_control` sirve como caso de fallo estructural (`encoder_collision`) para validar que el verificador detecta imposibilidades.

## Benchmarks y rendimiento

| Run ID | K | Seed | Rol | Cert finito | Estados alcanzables | W=256 aleatorio | W=256 estrés |
|---|---:|---:|---|---|---:|---:|---:|
| `k3_seed45002_certified` | 3 | 45002 | certified_primary | Pass | 3 | 256/256 | 128/128 |
| `k4_seed46000_certified` | 4 | 46000 | certified_primary | Pass | 3 | 256/256 | 128/128 |
| `k5_seed47001_certified` | 5 | 47001 | certified_primary | Pass | 5 | 256/256 | 128/128 |
| `k4_seed46002_certified_redundant_reach` | 4 | 46002 | certified_redundant_quotient | Pass | 4 | 256/256 | 128/128 |
| `k5_seed47004_certified_redundant_reach` | 5 | 47004 | certified_redundant_quotient | Pass | 5 | 256/256 | 128/128 |
| `k2_seed44000_negative_control` | 2 | 44000 | negative_control_k2_impossibility | Fail (`encoder_collision`) | 2 | 0/256 | 32/128 |

Tasas de certificación del estudio primario (N = 30 semillas por K, IC 95 % exactos de Clopper-Pearson):

| K | Certificados | IC 95 % |
|---:|---:|---|
| 2 | 0/30 | [0.0, 0.1157] |
| 3 | 16/30 | [0.3433, 0.7166] |
| 4 | 18/30 | [0.406, 0.7734] |
| 5 | 25/30 | [0.6528, 0.9436] |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los checkpoints son de tamaño reducido (repo de 0.0 GB, pesos Float32) y la inferencia de ejemplo opera sobre W = 256 bits.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeño para ejecutarse en CPU o en cualquier GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño del repositorio.
- Opciones de despliegue: PyTorch (>= 2.4) con safetensors (>= 0.4) mediante `inference_example.py`; verificación simbólica sin PyTorch mediante `verifier.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Se trata de un artefacto de investigación específico sobre adder neuronal de prefix-scan con certificación de homomorfismo, sin alternativas directas documentadas en la ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües.
- El alcance es exclusivamente suma binaria; no se ha demostrado generalización a otras operaciones aritméticas.
- Los checkpoints se entrenaron sobre W <= 12 bits; la generalización a W = 256 y 1024 se apoya en la certificación formal, no en entrenamiento directo a esas longitudes.
- K = 2 es estructuralmente imposible (teorema 1); el checkpoint K = 2 incluido es un control negativo y falla la certificación.
- La licencia es "other": no se detallan los términos de uso comercial en la información disponible; es necesario consultar el repositorio antes de cualquier uso en producción.
- El repositorio no incluye checkpoints de referencia con supervisión de estados intermedios (Track 3A), lo que limita comparaciones internas.
- El tamaño del repo aparece como 0.0 GB en Hugging Face, lo que puede indicar metadatos incompletos o pesos muy pequeños; conviene verificar el contenido real antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/FloorIsAwake/carry-monoid-recovery
- Paper PDF: https://github.com/FloorIsGround/research-papers/blob/main/papers/carry-monoid-recovery/paper/main.pdf
- Código y suite de verificación: https://github.com/FloorIsGround/research-papers/tree/main/papers/carry-monoid-recovery
- Colección de papers: https://github.com/FloorIsGround/research-papers
