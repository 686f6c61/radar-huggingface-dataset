# jaxver/test-audit

## Resumen

`test-audit` v3.2.0 (bundle neuronal opcional publicado por el usuario `jaxver` en el repositorio `jaxver/test-audit`) es un conjunto de pesos y artefactos auxiliares para la herramienta de línea de comandos `test-audit`, una utilidad en Rust enfocada a auditar la calidad estática de pruebas unitarias. El bundle no contiene un modelo de lenguaje generativo: combina un codificador cruzado (cross-encoder) `NomicBert` (`CodeRankEmbed`, 137M parámetros en fp16) con un GBDT de fusión de 52 características y cabezales auxiliares para puntuar pares de test/código bajo prueba (SUT).

El problema que resuelve es el de priorizar y clasificar defectos de calidad en tests estáticos (boilerplate, aserciones débiles, acoplamiento a implementación, etc.) sin ejecutarlos, en proyectos Python, C#, TypeScript/TSX y Rust. Su relevancia ahora radica en que la herramienta `test-audit` v3.2.0 introduce modos `cascade` y `deep` que delegan en estos pesos neuronales solo cuando el modo rápido (`--model-tier fast`) no basta, manteniendo una ruta por defecto sin descarga de modelo.

El repositorio de pesos ocupa 0,3 GB y está publicado con licencia MIT, lo que permite redistribución y uso comercial, siempre que el usuario respete los términos de la licencia MIT del backbone `CodeRankEmbed`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder `NomicBert` (`CodeRankEmbed`) en fp16, 12 capas, `n_embd=768`, `vocab_size=30528`, 114 tensores; acompañado de GBDT de 52 características y cabezal auxiliar `span_head` |
| Parametros totales | 137M (backbone `student.safetensors`); el GBDT y metadatos son adicionales (tamaño de fichero `fusion_compact.json` ≈ 1,67 MB) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible en la ficha publicada; `pair_order=v32_pruned_anchored_768` sugiere pares con posiciones ancladas de 768 tokens, sin confirmación explícita |
| Tipos de cuantizacion | No disponible (solo se publican pesos fp16 en safetensors) |
| Idiomas soportados | No disponibles a nivel de modelo; la herramienta soporta análisis de código en Python, C#, TypeScript/TSX y Rust |
| Licencia | MIT |
| Formato de pesos | `safetensors` (fp16) + JSON (`fusion_compact.json`, `config.json`, `v32_cascade_config.json`, `manifest.json`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El componente principal es un cross-encoder `NomicBert` denominado `CodeRankEmbed`, con 12 capas transformer, dimensión de embedding 768 y vocabulario de 30.528 tokens. El par (test, código bajo prueba) se formatea con etiquetas explícitas `[LANG=...] [TEST] ... [SUT] ...` tras aplicar un recorte de boilerplate y se codifica con `anchored_768` RoPE (`pair_order=v32_pruned_anchored_768`). Sobre la salida del cross-encoder se construye una fusión de 52 características mediante un GBDT entrenado con validación cruzada de 5 folds y calibración Platt por fold, más offsets empírico-bayesianos por lenguaje (`prior_strength=30.0`) para el control aleatorio. El bundle se destila 5-a-1 desde logits de profesor out-of-fold en un único fichero fp16 de safetensors.

La validación se realizó sobre dos conjuntos sellados y disjuntos del conjunto de entrenamiento de la versión `v3.2`: `holdout_v2` (n=748) y `v1_holdout` (n=614), con resultados publicados en `docs/benchmarks_v32.md` del repositorio de GitHub. El enrutamiento en cascada emplea umbrales precalculados: `tau_route_block=0.40` enruta el 28,33% de las filas con retención del 100,0% del block-TP, y `tau_route_audit=0.20` enruta el 57,08% con retención del 98,68% del audit-TP. Para C# y Rust se usan valores centinela `tau_block=1.01` que derivan a `model-audit` o `--verify` en lugar de bloquear.

## Capacidades

- Puntuación de calidad estática de tests unitarios sobre pares test/SUT en Python, C#, TypeScript/TSX y Rust.
- Enrutamiento jerárquico por umbrales (`--model-tier cascade` y `--model-tier deep`) para limitar el coste de inferencia.
- Cabezal auxiliar opcional `span_head` para localizar fragmentos del test responsables de un defecto.
- Salida con etiquetas de razón mediante `--explain`, orientada a la revisión humana.
- Integración como CLI en Rust con la feature `neural` activada en tiempo de compilación.
- Detección y priorización de defectos sin ejecución de tests, lo que permite su uso en entornos sin runtime de pruebas.
- Soporte multi-lenguaje a nivel de herramienta (Python, C#, TypeScript/TSX, Rust).
- No es un modelo de chat, no genera texto libre, no soporta tool calling ni agentes conversacionales.

## Casos de uso

- Puerta de calidad en CI/CD: ejecutar `test-audit --model-tier cascade --check` antes de fusionar un pull request para bloquear tests con defectos estructurales en Python y TypeScript, donde los umbrales por lenguaje están calibrados.
- Auditoría de repositorios heredados: pasar `--model-tier deep` sobre un monorepo para obtener un ranking de tests frágiles y priorizar su refactor antes de introducir cobertura adicional.
- Revisión de pruebas generadas por IA: dado el volumen de tests sintéticos, usar el cross-encoder para filtrar aserciones triviales o acopladas a la implementación antes de aceptar el parche.
- Formación de equipos: emplear `--explain` sobre los avisos del modo `deep` para que desarrolladores junior entiendan, mediante las etiquetas de razón y el `span_head` auxiliar, por qué un test se considera defectuoso.
- Selección de casos para revisión humana: usar el modo `cascade` con `tau_route_audit` para enrutar solo el subconjunto de tests con mayor probabilidad de defecto, reduciendo el coste de revisión manual.
- Análisis de lenguajes sin runtime en el entorno de análisis: en C# y Rust, donde los umbrales centinela impiden bloqueo automático, usar el bundle para generar candidatos que luego se validan con `--verify` o `model-audit`.

## Benchmarks y rendimiento

En la información disponible solo se publican métricas operativas derivadas del reparto del dataset de validación cruzada (`climb_cv`, 5-fold OOF): retención de TP por umbral de enrutado en cascada (`tau_route_block=0.40` → 28,33% de filas enrutadas con 100,0% de retención del block-TP; `tau_route_audit=0.20` → 57,08% con 98,68% de retención del audit-TP) y umbrales por lenguaje para `tau_block` y `tau_audit`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las tablas completas referidas viven en `docs/benchmarks_v32.md` del repositorio de GitHub.

| Metrica | Valor |
|---|---|
| Enrutado `tau_route_block=0.40` | 28,33% de filas, 100,0% retención block-TP |
| Enrutado `tau_route_audit=0.20` | 57,08% de filas, 98,68% retención audit-TP |
| `tau_block` por lenguaje | Python 0.7832, TypeScript 0.7730, C# 1.01 (centinela), Rust 1.01 (centinela) |
| `tau_audit` por lenguaje | Python 0.3419, TypeScript 0.3227, C# 0.4634, Rust 0.2962 |

## Requisitos de hardware

- VRAM estimada: el backbone fp16 (137M parámetros) supone en torno a 0,27 GB de pesos; con activaciones y batching, la inferencia cabe holgadamente por debajo de 1 GB en GPU, y el bundle completo (0,3 GB en disco) es apto para ejecución en CPU si se usa `candle`.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A10, L4). A100/H100 solo tienen sentido si el pipeline procesa lotes muy grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con más de 2 GB de VRAM, y también en CPU dado el tamaño del cross-encoder y del GBDT.
- Opciones de despliegue: el bundle se ha diseñado para `candle` (Rust), embebido en la herramienta `test-audit` con la feature `neural`. No se anuncia compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de generación de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay en la información proporcionada números para comparar empíricamente; la tabla siguiente compara solo atributos estructurales frente a cross-encoders de código de tamaño comparable.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jaxver/test-audit` (v3.2.0) | 137M (backbone) + GBDT | No disponible (pares `anchored_768`) | Ranking de defectos de calidad en tests sin ejecución | MIT | HF y GitHub (`jaxver/test-audit`) |
| `nomic-ai/CodeRankEmbed` (base del backbone) | 137M | No disponible en esta ficha | Recuperación de código con cross-encoder | MIT | HF |
| Cross-encoders genéricos de código de tamaño similar (~110-150M) | ~110-150M | Variable | Ranking de relevancia código/query | Variable | HF |

No se ha identificado un competidor directo publicado para la tarea concreta de auditar calidad de tests estáticos; la comparativa queda como referencia estructural.

## Limitaciones y advertencias

- El modelo no ejecuta los tests: la señal refleja calidad estática y puede fallar en defectos que solo afloran en tiempo de ejecución (flakiness, dependencias de red, timing).
- Los umbrales para C# y Rust son centinelas (`1.01`), por lo que el bundle no bloqueará por sí solo en esos lenguajes y derivará a `model-audit` o `--verify`.
- Las predicciones son apoyo a la decisión y no verdad de referencia; el propio autor recomienda consultar las etiquetas de `--explain` antes de actuar.
- Los umbrales y el calibrado Platt se ajustaron sobre `climb_cv` (5-fold OOF) con conjuntos de validación sellados (`holdout_v2` n=748, `v1_holdout` n=614) disjuntos del pool de entrenamiento; el rendimiento en dominios muy distintos (por ejemplo, código generado o proyectos con estilos muy alejados) no está verificado en la información disponible.
- La licencia del bundle es MIT, pero el backbone `CodeRankEmbed` también es MIT; aun así, es responsabilidad del usuario verificar la compatibilidad con su uso comercial y con licencias de datos de entrenamiento subyacentes.
- No se declaran sesgos demográficos; el riesgo de sesgo relevante es hacia estilos de test representados en el pool de entrenamiento, lo que puede penalizar patrones legítimos poco frecuentes.
- Se publican hashes SHA-256 por fichero y `manifest.json` embebido en el repositorio; conviene verificarlos antes de desplegar los pesos en pipelines críticos.
- El repositorio registra 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no existe evidencia pública de adopción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaxver/test-audit
- Repositorio de la herramienta: https://github.com/jaxver/test-audit
- Tablas de benchmarks v3.2: https://github.com/jaxver/test-audit/blob/main/docs/benchmarks_v32.md
- Licencia MIT del proyecto: https://github.com/jaxver/test-audit/blob/main/LICENSE
- Backbone `CodeRankEmbed` en Hugging Face: https://huggingface.co/nomic-ai/CodeRankEmbed
- Backbone `CodeRankEmbed` en GitHub: https://github.com/nomic-ai/CodeRankEmbed
