# dimpablo/chronochem

## Resumen

chronochem es un navegador de retrosíntesis offline denominado Quasimetric Causal Fiber Bundle Retrosynthesis Navigator (QCFB), desarrollado por el usuario dimpablo. No es un modelo de lenguaje generativo al uso: combina embeddings congelados de MoLFormer-XL con una esfera de andamiaje base compacta B en S^127, una fibra estoicométrica y de entorno F en R^64, una conexión bilineal de Ehresmann Γ(db, f) y un Interval Quasimetric Embedding (IQE) cuyas lemas de asimetría están verificados formalmente en Lean 4 puro.

El sistema resuelve la búsqueda de rutas sintéticas plausibles entre moléculas (por ejemplo, de un compuesto de partida disponible en stock a un producto objetivo) sobre un monolito binario autocontenido `.qcfb` de 65,6 MB que indexa 144.140 moléculas canónicas, 13.645 de ellas en stock. La relevancia actual radica en que permite consultas interactivas de retrosíntesis sin SQLite ni PyTorch en tiempo de consulta, usando `mmap`, y con garantías matemáticas verificadas en Lean 4 sobre la asimetría de la cuasimetría utilizada para puntuar rutas.

El proyecto está en versión temprana (repositorio v0.1.0, creado el 27 de diciembre de 2026), con 0 descargas y 0 likes en Hugging Face en la información disponible, y se distribuye bajo Business Source License 1.1 en lugar de una licencia de código abierto estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings congelados de MoLFormer-XL + esfera de andamiaje B en S^127 + fibra F en R^64 (conexión bilineal de Ehresmann Γ) + Interval Quasimetric Embedding (IQE) |
| Parametros totales | No disponible (no se reportan parámetros del modelo; sí el tamaño del monolito binario: 65,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; opera sobre búsqueda en el índice de 144.140 moléculas) |
| Tipos de cuantizacion | No disponible (el monolito `.qcfb` es un binario autocontenido; la demo usa `float32` en los residuos Lean 4) |
| Idiomas soportados | En, ru, zh (interfaz CLI y documentación en inglés, ruso y chino simplificado) |
| Licencia | BSL-1.1 (Business Source License 1.1) |
| Formato de pesos | Monolito binario propio `.qcfb` (con `mmap`), verificado con `SHA256SUMS` |

## Arquitectura y entrenamiento

chronochem construye un espacio de representación jerárquico en el que cada molécula se descompone en una coordenada base b en una esfera de andamiaje B de dimensión 127 (S^127) y una coordenada de fibra f en R^64 que codifica información estoicométrica y de entorno. Sobre ese fibrado se define una conexión bilineal de Ehresmann Γ(db, f) que permite paralelizar el transporte entre fibras a lo largo de una ruta sintética. La puntuación de rutas utiliza un Interval Quasimetric Embedding (IQE) que introduce asimetría direccional: la distancia de A a B no tiene por qué coincidir con la de B a A, lo que encaja con la naturaleza direccional de una retrosíntesis.

La parte formal del proyecto reside en cuatro lemas verificados en Lean 4 (`formal/iqe_asymmetry.lean`): la inclusion cone (d_k(u, v) = 0 si y solo si I_k(u) ⊆ I_k(v)), el Hodge coboundary (la diferencia de distancias IQE en ambos sentidos es igual a Φ(u) − Φ(v)), el criterio de reversibilidad (d_IQE(u, v) = d_IQE(v, u) si y solo si Φ(u) = Φ(v)) y el path telescoping (los ciclos cerrados tienen asimetría total nula; en caminos abiertos c → x → a, la penalización no lineal de cono hinge(x) = ReLU(Φ(c) − Φ(x)) + ReLU(Φ(x) − Φ(a)) es la que guía la navegación). Los residuos en `float32` de la verificación Lean 4 son L2-err = 2,38 × 10^-6 y L4-drift = 1,91 × 10^-6.

No hay información disponible sobre el número de tokens, la composición del dataset ni el uso de RLHF/DPO. Sí se indica que las variantes `v2`, `v3` y `v4` se evalúan sobre 120 árboles n1 de PaRoutes en dos pasos no vistos, con un pool de 1650 moléculas, y que `v4` congela B y añade Gamma/Phi.

## Capacidades

- Búsqueda de rutas de retrosíntesis entre moléculas sobre un índice de 144.140 compuestos (13.645 en stock).
- Búsqueda de puentes (bridge search) entre un compuesto de partida y un objetivo, con parámetros de penalización `--sb`, `--sg` y `--sh`.
- Añadido de moléculas al stock desde la CLI (`--add ... --stock`).
- Scan exacto completo por defecto (`--prefilter 0`) y prefiltrado opcional de dos etapas (`--prefilter 2048`) para consultas interactivas.
- Modo demostración (`--demo`) y modo REPL interactivo (`--repl`) con comandos `/fast`, `/exact`, `/lang`, `/top` y `/help`.
- Interfaz multilingüe en inglés, ruso y chino simplificado.
- Navegación offline con `mmap` sin SQLite ni PyTorch en tiempo de consulta.
- No dispone de generación de texto, tool calling, visión, audio ni razonamiento general: es un buscador especializado en química.

## Casos de uso

- Planificación de rutas sintéticas en laboratorio: dado un producto objetivo, el sistema devuelve las mejores rutas de dos pasos hacia compuestos de partida disponibles en stock, con puntuación IQE y penalización de cono para filtrar intermediarios con Φ fuera del intervalo c → a.
- Búsqueda de puentes entre compuestos: para dos moléculas dadas (`--from` y `--to`), chronochem identifica intermediarios plausibles que conecten ambas, algo útil para diseñar síntesis convergentes o para explorar análogos estructurales.
- Filtrado de intermediarios en pipelines de química computacional: la penalización hinge(x) = ReLU(Φ(c) − Φ(x)) + ReLU(Φ(x) − Φ(a)) descarta intermedios con asimetría fuera del cono esperado, reduciendo falsos positivos antes de enviar candidatos a métodos DFT o a síntesis real.
- Verificación offline en entornos aislados: el monolito `.qcfb` de 65,6 MB se puede distribuir con `SHA256SUMS` y ejecutarse sin red ni dependencias pesadas, adecuado para laboratorios con acceso restringido a internet.
- Exploración interactiva con REPL: los comandos `/fast`, `/exact` y `/top` permiten consultar el índice de 144k moléculas con tiempos de ~0,59 s en búsqueda de stock y ~1,59 s en búsqueda de puente con prefiltro de 2048 (datos del autor).
- Integración en proyectos que requieran verificación formal: las lemas de IQE en Lean 4 permiten auditar las garantías de asimetría en pipelines que exijan propiedades matemáticamente demostradas, más allá de heurísticas de ML.
- Añadir compuestos propios al catálogo: `chronochem --add 'CC(=O)Oc1ccccc1C(=O)O' --stock` incorpora nuevas moléculas al stock para considerarlas en búsquedas posteriores.

## Benchmarks y rendimiento

Resultados del autor sobre 120 árboles n1 de PaRoutes de dos pasos no vistos, con pool = 1650:

| Modelo | USPTO `fwd<rev` | AUC | Φ(a > b > c) (vs rev) | R@1 | R@5 | R@10 | MRR (med) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `v2` (baseline) | 57.7% | 0.8851 | 28.3% (10.0%) | 45.0% | 75.0% | 81.7% | 0.5858 (2) |
| `v3` (B sin congelar) | 76.0% | **0.9263** | 49.2% (5.0%) | 45.0% | 70.8% | 78.3% | 0.5735 (2) |
| **`v4` (B congelado + Gamma/Phi)** | **76.0%** | 0.9196 | **55.8%** (5.0%) | **48.3%** | **76.7%** | **81.7%** | **0.6081 (2)** |

Residuos en `float32` de la verificación Lean 4: L2-err = 2,38 × 10^-6, L4-drift = 1,91 × 10^-6. El framework de evaluación son los árboles n1 de PaRoutes de dos pasos con 120 árboles y pool de 1650 moléculas.

No se han publicado resultados de benchmarks con estándares generales (MMLU, HumanEval, GSM8K y similares), ya que no es un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada: no disponible. El monolito `.qcfb` es de 65,6 MB y la demo se ejecuta en `float32`, por lo que la memoria de trabajo debería ser del orden de cientos de MB tanto en CPU como en GPU; el autor no publica cifras.
- GPU recomendadas: no disponible. El sistema está diseñado para ejecutarse offline con `mmap` y sin PyTorch en tiempo de consulta, por lo que no requiere GPU dedicada.
- ¿Cabe en GPU de consumo? No aplica en el sentido de inferencia de LLM, aunque sí cabría en cualquier GPU por el tamaño del monolito; se puede ejecutar en CPU.
- Opciones de despliegue: CLI propia (`chronochem`) instalada con `pip install -e .`, modo `--demo`, modo REPL con `--repl`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta ~1,59 s en búsqueda de puente y ~0,59 s en búsqueda de stock con prefiltro de 2048 y los mismos top-3 que el scan exacto; el scan exacto completo (`--prefilter 0`) es el comportamiento por defecto.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible. chronochem es una herramienta especializada de navegación retrosintética combinada con verificación formal en Lean 4, y no se ofrecen datos frente a alternativas como herramientas de retrosíntesis clásicas o modelos de lenguaje químicos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chronochem (v4) | No disponible (monolito 65,6 MB) | No aplica (índice de 144.140 moléculas) | R@1 48,3%, R@5 76,7%, R@10 81,7%, AUC 0,9196 | BSL-1.1 | Hugging Face y GitHub Releases v0.1.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El proyecto está en versión v0.1.0, con 0 descargas y 0 likes en Hugging Face en la información disponible; se trata de un artefacto muy reciente sin evaluación externa.
- No es un modelo de lenguaje: no genera texto ni realiza razonamiento general, por lo que no debe evaluarse con benchmarks estándar de LLM.
- Licencia BSL-1.1: restringe el uso comercial salvo licencia adicional; el autor pide contactar para licenciamiento comercial. No es una licencia de código abierto aprobada por OSI en sentido estricto.
- El autor admite que el scan exacto completo (`--prefilter 0`) es lo predeterminado, y que el prefiltro (`--prefilter 2048`) es una opción explícita que en su prueba dio los mismos top-3 pero podría alterar resultados en otros casos.
- Los benchmarks se reportan sobre un conjunto pequeño y específico (120 árboles n1 de PaRoutes de dos pasos, pool 1650), por lo que la generalización a otras rutas o catálogos no está demostrada.
- Depende de los embeddings congelados de MoLFormer-XL para la parte química; no se documentan limitaciones de cobertura de espacio químico ni sesgos del dataset.
- Idiomas de interfaz limitados a en, ru y zh; las etiquetas `lean4`, `quasimetric` y `fiber-bundle` indican que el público esperado es técnico y matemático.
- No se han publicado cifras de sesgo, alucinación ni robustez fuera de las métricas de recuperación reportadas.
- La API, los formatos de fichero y los parámetros de penalización pueden cambiar sin aviso al tratarse de una versión 0.1.0.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/chronochem
- GitHub: https://github.com/pigeondoves/chronochem
- GitHub Releases v0.1.0: https://github.com/pigeondoves/chronochem/releases/tag/v0.1.0
- Documentación en ruso: docs/README.ru.md
- Documentación en chino simplificado: docs/README.zh-CN.md
- Lemas Lean 4: formal/iqe_asymmetry.lean
- Licencia: LICENSE
- Atribuciones de datasets y modelo: NOTICE
- Contacto del autor: Telegram @pigeondoves, email dimpablo@yandex.ru
