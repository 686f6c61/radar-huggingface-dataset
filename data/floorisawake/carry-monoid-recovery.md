# FloorIsAwake/carry-monoid-recovery

## Resumen

Carry Monoid Recovery es un repositorio de checkpoints de investigación publicado por FloorIsAwake que acompaña al artículo "Sum-Bit Supervised Recovery and Finite Homomorphism Certification of the Carry-Transfer Monoid in Parallel-Prefix Neural Adders". No es un modelo de lenguaje: es un conjunto de redes neuronales pequeñas (`KStatePrefixScanAdder`) entrenadas para realizar suma binaria exacta sobre enteros de hasta 12 bits mediante un esquema de prefix-scan paralelo tipo Kogge-Stone, y cuyo comportamiento ha sido certificado como homomorfo al monoide finito de transferencia de acarreo ({K, P, G}, o).

El interés técnico reside en que los checkpoints se entrenaron únicamente con supervisión en los bits de suma finales, sin etiquetas intermedias de acarreo, y aun así recuperan una estructura algebraica discreta verificable de forma simbólica. El repositorio incluye las tablas finitas extraídas (encoder, compose, decoder, boundary), certificados con huellas SHA-256 y un verificador independiente que no requiere PyTorch.

El modelo es relevante para investigadores en razonamiento algorítmico, autómatas finitos y verificación formal de redes neuronales, no para aplicaciones de NLP, visión o generación. El tamaño del repositorio es de 0.0 GB según Hugging Face, lo que sugiere checkpoints de muy pocos parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Prefix-scan paralelo Kogge-Stone con estado de acarreo discreto (`KStatePrefixScanAdder`) |
| Parámetros totales | no disponible (repo de 0.0 GB; checkpoints pequeños) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; opera sobre enteros de W bits (W ≤ 12 en entrenamiento, evaluado hasta W = 1024) |
| Tipos de cuantización | no disponible; pesos en Float32 |
| Idiomas soportados | no aplica (modelo algorítmico, no lingüístico) |
| Licencia | other |
| Formato de pesos | safetensors (Float32), con `config.json` y `certificate.json` por checkpoint |

## Arquitectura y entrenamiento

La arquitectura es un sumador neural de prefix-scan paralelo con K estados de acarreo (K ∈ {2, 3, 4, 5}), inspirado en el esquema Kogge-Stone. Cada checkpoint se entrena desde inicialización aleatoria sobre enteros de W ≤ 12 bits usando exclusivamente entropía cruzada binaria sobre los W + 1 bits de suma finales, sin ninguna etiqueta intermedia de acarreo ni pérdida de profesor en las celdas de composición. Se emplea un softmax determinista con annealing de temperatura (τ: 1.2 → 0.12) y una mezcla de entrenamiento con un 30% de casos sintéticos de estrés de acarreo.

El estudio primario predeclarado cubre N = 30 semillas independientes por cada K, con checkpoint fijo a 1600 pasos y sin selección sobre el conjunto de test W = 256. Los resultados de certificación son: K = 2, 0/30 (imposibilidad estructural, Teorema 1); K = 3, 16/30; K = 4, 18/30; K = 5, 25/30. Todos los checkpoints certificados logran 0 errores en W ∈ {1, 2, 3} exhaustivo, W aleatorio en {12, 32, 256, 1024} y estrés de acarreo dirigido en W ∈ {256, 1024}. La innovación principal es la extracción de tablas finitas (encoder, compose, decoder, boundary) y la demostración de que inducen un homomorfismo al monoide de acarreo de 3 estados, verificable simbólicamente sin ejecutar la red.

## Capacidades

- Suma binaria exacta de enteros de W bits con 0 errores en los rangos evaluados (W hasta 1024 en los checkpoints certificados).
- Recuperación de estructura algebraica discreta: el modelo colapsa a un monoide de transferencia de acarreo de 3 estados ({K, P, G}, o) incluso cuando retiene estados redundantes (K = 4 o 5).
- Certificación formal: cada checkpoint incluye un `certificate.json` con tablas finitas, márgenes de logits, homomorfismo φ derivado y huellas SHA-256.
- Verificación sin PyTorch: `verifier.py` permite comprobar el certificado y ejecutar un sumador simbólico por tabla de búsqueda.
- Control negativo estructural: el checkpoint K = 2 demuestra empíricamente la imposibilidad de suma exacta con ≤ 2 estados (fallo por `encoder_collision`).
- No soporta tool calling, agentes, multilingüismo, visión ni generación de texto: es un modelo algorítmico especializado.

## Casos de uso

- Investigación en razonamiento algorítmico: sirve como banco de pruebas para estudiar si redes neuronales entrenadas de extremo a extremo recuperan estructuras algebraicas discretas, usando el protocolo de N = 30 semillas y los certificados como métrica objetiva.
- Verificación formal de redes: el par `certificate.json` + `verifier.py` permite auditar simbólicamente el comportamiento de un sumador neural sin depender de PyTorch, útil en pipelines de certificación de hardware o software crítico.
- Estudio de interpretabilidad mecanicista: las tablas encoder/compose/decoder extraídas permiten analizar qué estados internos aprende la red y cómo se relacionan con el acarreo binario clásico.
- Enseñanza de arquitecturas prefix-scan: los checkpoints y el código de modelado (`modeling_carry_monoid.py`) sirven como material didáctico reproducible para cursos de computación paralela y redes neuronales.
- Referencia para diseño de sumadores neuronales: los resultados de certificación por K (0/30, 16/30, 18/30, 25/30) informan decisiones de diseño sobre cuántos estados de acarreo neural se necesitan para garantizar exactitud.
- Control negativo en experimentos de recuperación de estructura: el checkpoint K = 2 documenta un caso de imposibilidad estructural, útil como baseline en estudios comparativos de homomorfismos neuronales.

## Benchmarks y rendimiento

Los datos disponibles son de certificación y exactitud, no benchmarks de NLP.

| Run ID | K | Semilla | Rol | Certificado | Estados alcanzables | W=256 aleatorio | W=256 estrés |
|---|---:|---:|---|---|---:|---:|---:|
| `k3_seed45002_certified` | 3 | 45002 | certified_primary | Pass | 3 | 256/256 | 128/128 |
| `k4_seed46000_certified` | 4 | 46000 | certified_primary | Pass | 3 | 256/256 | 128/128 |
| `k5_seed47001_certified` | 5 | 47001 | certified_primary | Pass | 5 | 256/256 | 128/128 |
| `k4_seed46002_certified_redundant_reach` | 4 | 46002 | certified_redundant_quotient | Pass | 4 | 256/256 | 128/128 |
| `k5_seed47004_certified_redundant_reach` | 5 | 47004 | certified_redundant_quotient | Pass | 5 | 256/256 | 128/128 |
| `k2_seed44000_negative_control` | 2 | 44000 | negative_control_k2_impossibility | Fail (`encoder_collision`) | 2 | 0/256 | 32/128 |

Tasas de certificación del estudio primario (N = 30 por K): K = 2, 0/30 (IC 95% exacto [0.0, 0.1157]); K = 3, 16/30 ([0.3433, 0.7166]); K = 4, 18/30 ([0.406, 0.7734]); K = 5, 25/30 ([0.6528, 0.9436]).

## Requisitos de hardware

- VRAM estimada: mínima; los checkpoints son Float32 y el repositorio completo ocupa 0.0 GB, por lo que caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU con soporte PyTorch ≥ 2.4 es suficiente. Una RTX 4090 o A100 está sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos cientos de MB de VRAM; también en CPU.
- Opciones de despliegue: PyTorch ≥ 2.4 con `safetensors` ≥ 0.4 para inferencia neural; `verifier.py` para ejecución simbólica sin PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de sumadores de W bits con redes pequeñas, la latencia esperada es de microsegundos a milisegundos, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (sumadores neuronales con certificación formal de monoide de acarreo). Las alternativas conceptuales serían sumadores simbólicos clásicos (Kogge-Stone, Brent-Kung) o redes neuronales para aritmética (p. ej. Neural Arithmetic Logic Units), pero no se dispone de datos de comparación en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo: no procesa texto, imágenes ni audio, y no soporta tool calling ni agentes.
- La exactitud está garantizada formalmente solo para las tablas discretas extraídas en `certificate.json`; la implementación en coma flotante puede diferir y no está cubierta por la prueba formal.
- El entrenamiento se limita a W ≤ 12 bits; la generalización a W = 256 y W = 1024 se evalúa empíricamente, no se demuestra para todos los anchos.
- Los checkpoints K = 4 y K = 5 con estados redundantes colapsan al monoide de 3 estados, pero retienen estados alcanzables adicionales que pueden complicar la interpretación.
- La licencia es "other": no se especifican términos de uso comercial; debe consultarse el repositorio antes de cualquier uso en producción.
- El checkpoint K = 2 es un control negativo deliberado y falla estructuralmente; no debe usarse como sumador.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este dominio.

## Enlaces

- Hugging Face: https://huggingface.co/FloorIsAwake/carry-monoid-recovery
- Paper PDF: https://github.com/FloorIsGround/research-papers/blob/main/papers/carry-monoid-recovery/paper/main.pdf
- Código y suite de verificación: https://github.com/FloorIsGround/research-papers/tree/main/papers/carry-monoid-recovery
- Colección de papers: https://github.com/FloorIsGround/research-papers
