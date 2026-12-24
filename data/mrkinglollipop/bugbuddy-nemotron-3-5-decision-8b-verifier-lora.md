# MrKingLollipop/BugBuddy-Nemotron-3.5-Decision-8B-Verifier-LoRA

## Resumen
BugBuddy-Nemotron-3.5-Decision-8B-Verifier-LoRA (BugBuddy v2) es un adaptador LoRA de 120 MB desarrollado por MrKingLollipop que se aplica sobre el modelo MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit (8.000 millones de parametros) para convertir un modelo de decision de 8B en un verificador de hallazgos de revision de codigo. Su proposito es filtrar falsos positivos y confirmar bugs candidatos en pipelines locales de revision automatica de codigo sobre Apple Silicon sin recurrir a generacion autoregresiva.

En lugar de invertir entre 15 y 40 segundos de generacion autoregresiva por cada comentario candidato, el modelo evalua el par {diff, candidate_finding} en una sola pasada forward bidireccional y devuelve una probabilidad calibrada p_true de que el bug descrito este realmente presente. Está entrenado con LoRA de rango 16 en las 24 capas superiores del transformer, con supervisión binaria calibrada (BCE) y margen pairwise Bradley-Terry sobre 10 lenguajes.

Su relevancia actual reside en que reduce el coste de filtrado de comentarios anomalos en revisiones automaticas de codigo en produccion, con una mejora de +13,39 puntos de exactitud pairwise frente al modelo base en el benchmark contrafactual de PR mantenido fuera del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA rango 16 sobre las 24 capas superiores del modelo base Nemotron-3.5-Decision-8B) |
| Parametros totales | 120 MB de adaptador LoRA (modelo base de 8B parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (variante MLX-8bit del modelo base) |
| Idiomas soportados | no disponibles declarados; entrenado con codigo en Python, TypeScript, Swift, Go, Kotlin, Rust, C++, JavaScript y Java (10 lenguajes) |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX (biblioteca mlx / mlx-lm) |

## Arquitectura y entrenamiento
El adaptador se inyecta como LoRA de rango 16 en las 24 capas superiores del transformer Nemotron-3.5-Decision-8B en su variante cuantizada a 8 bits para MLX. La tarea es clasificacion binaria: dado un estado que contiene el diff y un candidate_finding, el modelo responde a una pregunta de tipo noul (si/no) sobre bug_present mediante una pasada forward bidireccional con attention_layout="state_sees_own_question".

El entrenamiento usa supervisión binaria estricta (cross-entropy de 1 bit sobre los tokens [A=false, B=true]) sobre pares contrafactuales de PR (buggy_diff vs fixed_diff) y negativos duros de hallazgos miscasados, combinado con BCE calibrada y un margen pairwise Bradley-Terry. El entrenamiento se hizo sobre repositorios en Python, TypeScript y Swift, sin objetivo de generacion de codigo fuente. El adaptador v1 tenia 80 MB; v2 aumenta a 120 MB y mejora la exactitud pairwise y la precision, a costa de una ligera perdida de recall y calibracion respecto a v1.

## Capacidades
- Verificacion binaria de si un hallazgo de bug descrito en un candidate_finding esta presente en el diff bajo revision.
- Filtrado de falsos positivos y de hallazgos ya corregidos en revisiones automaticas de codigo.
- Evaluacion en una sola pasada forward con latencia de ~1 segundo en Apple M5 Max (frente a 15-40 segundos de generacion autoregresiva).
- Salida calibrada (p_true) apta para umbrales de gating en pipelines multi-etapa.
- Soporte de evaluacion multi-lenguaje (10 lenguajes: Go, Python, Swift, Kotlin, Rust, C++, TypeScript, JavaScript, Java y el/los presentes en entrenamiento).
- Integracion con pipelines locales de revision de codigo sobre Apple Silicon via MLX.
- No dispone de soporte declarado de tool calling, agentes multi-paso ni vision.

## Casos de uso
- Filtrado rapido de falsos positivos en revision automatica de PRs: usar p_true < 0.25 como umbral de refutacion instantanea, descartando comentarios anomalos o ya corregidos en ~1 segundo sin gastar una vuelta de critico generativo.
- Segunda etapa selectiva: los hallazgos con 0.25 <= p_true < 0.60 se escalan a un revisor generativo con contexto adicional de fichero y llamadores, reduciendo el coste total del pipeline.
- Revision de seguridad en diffs de autenticacion y control de acceso: el modelo detecta cambios como el paso de and a or en comprobaciones de permisos y confirma si el candidate_finding corresponde al bug real.
- CI/CD en local sobre Apple Silicon: integrar el verificador en un pre-commit o pipeline de PRs para bloquear bugs de alta severidad con precision 84,13% y recall 94,64% (t=0.50) en pares contrafactuales.
- Auditoria de cambios en repositorios multilingues: evaluar diffs en Go, Python, Swift, Kotlin, Rust, C++, TypeScript, JavaScript y Java en la misma pasada, con 80% de exactitud pairwise en el benchmark externo de 9 lenguajes.
- Reduccion de ruido en herramientas de analisis estatico: confirmar hallazgos de linters y SAST antes de notificar a los desarrolladores, evitando alert fatigue.
- Generacion de conjuntos etiquetados de bugs: usar p_true como etiqueta blanda para depurar el dataset de entrenamiento de un clasificador de bugs mas grande.

## Benchmarks y rendimiento

Benchmark contrafactual de PR mantenido fuera del entrenamiento (56 pares, 112 diffs, sin solapamiento con entrenamiento):

| Metrica | Base Nemotron-3.5-Decision-8B | BugBuddy v1 (80 MB) | BugBuddy v2 (120 MB) | Mejora vs base |
|---|---:|---:|---:|---:|
| Pairwise Ranking Acc (buggy > fixed) | 83,93% | 93,75% | 97,32% | +13,39 pts |
| ROC-AUC | 0,8106 | 0,9562 | 0,9456 | +13,50 pts |
| Precision (t=0,50) | 68,25% | 83,08% | 84,13% | +15,88 pts |
| Recall (t=0,50) | 76,79% | 96,43% | 94,64% | +17,85 pts |
| F1 Score (t=0,50) | 70,10% | 89,26% | 89,08% | +18,98 pts |
| Calibracion (Brier, menor es mejor) | 0,2067 | 0,0862 | 0,1065 | -48,5% de error |
| Latencia mediana (Apple M5 Max) | 998 ms | 1.047 ms | 1.183 ms | pasada unica |

Benchmark externo de 100 pares en 9 lenguajes OSS (200 vistas de codigo, cabeceras neutrales identicas):

| Metrica | Base | v1 | v2 | Mejora vs base |
|---|---:|---:|---:|---:|
| Pairwise Ranking Acc | 63,00% | 74,50% | 80,00% | +17,00 pts |
| ROC-AUC | 0,6561 | 0,7507 | 0,8012 | +14,51 pts |
| Best F1 | 67,69% | 73,56% | 74,71% | +7,02 pts |
| Latencia mediana (Apple M5 Max) | 311 ms | 342 ms | 357 ms | pasada unica |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el modelo base esta en MLX-8bit, por lo que se requiere memoria unificada para cargar los 8B en 8 bits (~8 GB aproximados) mas el adaptador de 120 MB.
- GPU recomendadas: el adaptador esta orientado a Apple Silicon (biblioteca mlx); no se declara soporte para GPU NVIDIA/AMD.
- Compatibilidad con GPU consumer: orientado a Apple Silicon; no se declara soporte en RTX 4090 ni otras GPUs consumer NVIDIA.
- Opciones de despliegue: MLX / mlx-lm con from_pretrained y adapter_path; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: ~1,18 s mediana en Apple M5 Max para el benchmark contrafactual de PR y ~357 ms en el benchmark de 9 lenguajes. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| BugBuddy v2 (este modelo) | LoRA 120 MB sobre base 8B | no disponible | 97,32% pairwise acc (counterfactual PR); 80,00% (9-lang) | openmdw-1.1 | Hugging Face (MLX) |
| BugBuddy v1 | LoRA 80 MB sobre base 8B | no disponible | 93,75% pairwise acc (counterfactual PR); 74,50% (9-lang) | no disponible en la informacion | Hugging Face |
| Base Nemotron-3.5-Decision-8B MLX-8bit | 8B | no disponible | 83,93% pairwise acc (counterfactual PR); 63,00% (9-lang) | no disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de verificacion de hallazgos de revision de codigo en el material proporcionado.

## Limitaciones y advertencias
- El benchmark contrafactual de PR es pequeno (56 pares, 112 diffs); la estimacion de rendimiento tiene alta varianza y puede no generalizar a repositorios fuera de la distribucion de entrenamiento.
- La exactitud pairwise en el benchmark externo de 9 lenguajes baja al 80,00%, y F1 al 74,71%, sustancialmente por debajo del benchmark principal; el rendimiento en lenguaje y dominio no vigilados es inferior.
- v2 pierde recall (94,64% frente a 96,43% de v1) y calibracion (Brier 0,1065 frente a 0,0862 de v1); si la prioridad es maximizar recall o calibracion, evaluar v1.
- El modelo solo evalua diffs; no genera codigo ni parches, y no debe usarse como unico mecanismo de decision sin verificar falsos negativos, ya que un p_true bajo puede refutar un bug real.
- Solo hay soporte declarado para MLX/Apple Silicon; su uso en otros entornos (GPUs NVIDIA, servidores Linux sin MLX) no esta respaldado por la informacion disponible.
- Licencia openmdw-1.1: revisar las condiciones concretas antes de uso comercial en produccion.
- Dependencia fuerte del modelo base MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit; el comportamiento del adaptador fuera de esa base puede degradarse.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, con creacion el 2026-12-15; se trata de un artefacto muy reciente y poco validado por la comunidad.
- Los umbrales de gating (0,25 y 0,60) estan calibrados sobre los benchmarks declarados; recalibrar sobre el corpus objetivo antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/MrKingLollipop/BugBuddy-Nemotron-3.5-Decision-8B-Verifier-LoRA
- Modelo base: https://huggingface.co/MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit
