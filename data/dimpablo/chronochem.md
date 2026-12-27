# dimpablo/chronochem

## Resumen

chronochem es un navegador de retrosíntesis offline desarrollado por el usuario dimpablo, construido sobre embeddings congelados de MoLFormer-XL. No es un modelo de lenguaje generativo al uso, sino un sistema de recuperación y navegación química que descompone cada molécula en una esfera base de scaffold (B en S^127) y una fibra de estequiometría y entorno (F en R^64), unidas mediante una conexión bilineal de Ehresmann.

Su innovación principal es el uso de un Interval Quasimetric Embedding (IQE) con asimetría controlada, cuyas propiedades matemáticas están verificadas formalmente en Lean 4 (lemas de cono de inclusión, coborde de Hodge, criterio de reversibilidad y telescopado de caminos). Esta asimetría permite distinguir direccionalmente rutas sintéticas hacia objetivos, algo que las métricas simétricas clásicas no capturan.

El proyecto incluye un monolito binario autocontenido de 65,6 MB (formato `.qcfb`) con 144.140 moléculas canónicas, 13.645 de ellas en stock, consultable mediante mmap sin PyTorch ni SQLite en tiempo de consulta. Está publicado con licencia MIT y soporta inglés, ruso y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema de navegación geométrica (fibrado causal quasimétrico QCFB) sobre encoder químico MoLFormer-XL congelado, espacio base B en S^127 y fibra F en R^64 |
| Parámetros totales | No disponible (el componente entrenable es el IQE y la conexión Γ/Φ; el encoder MoLFormer-XL está congelado) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje con ventana de contexto; opera sobre moléculas individuales y caminos de longitud variable) |
| Tipos de cuantización | No disponible; el monolito `.qcfb` se distribuye en binario autocontenido; los residuos Lean 4 se reportan en `float32` |
| Idiomas soportados | Inglés, ruso, chino (interfaz CLI y documentación) |
| Licencia | MIT |
| Formato de pesos | Monolito binario `.qcfb` (65,6 MB, mmap) y código Python instalable vía `pip install -e .` |

## Arquitectura y entrenamiento

El sistema se articula como un fibrado causal: cada molécula se proyecta a un punto en una esfera base B de dimensión 127 (scaffold) y a una fibra F de dimensión 64 (estequiometría y entorno químico). Una conexión bilineal de Ehresmann Γ(db, f) modela el transporte entre fibras a lo largo de caminos en la base. Sobre esta estructura se define una métrica cuasimétrica intervalar (IQE) cuya asimetría d_IQE(u,v) − d_IQE(v,u) = Φ(u) − Φ(v) está formalmente demostrada en Lean 4.

Los datos de entrenamiento no se detallan en la documentación disponible; se menciona que el corpus del monolito contiene 144.140 moléculas canónicas (13.645 en stock) y que los benchmarks se evalúan sobre 120 árboles PaRoutes n1 de dos pasos no vistos, con un pool de 1.650 candidatos. Se han verificado formalmente cuatro lemas en Lean 4 (`formal/iqe_asymmetry.lean`): cono de inclusión, coborde de Hodge, criterio de reversibilidad y telescopado de caminos, con residuos L2 de 2,38e-6 y deriva L4 de 1,91e-6 en float32. No se reporta uso de RLHF ni DPO.

## Capacidades

- Navegación de retrosíntesis: encuentra rutas sintéticas desde moléculas de partida (from) hasta objetivos (to) en un pool de 144k moléculas.
- Búsqueda direccional asimétrica: la métrica IQE distingue el sentido de una ruta sintética (forward vs. reverse), con penalización no lineal `hinge(x)` que evita los artefactos del telescopado lineal en caminos abiertos.
- Cálculo de descriptores de scaffold y estequiometría mediante el fibrado base/fibra.
- Filtrado en dos etapas opcional (prefilter) con `--prefilter 2048` para consultas sub-segundo, manteniendo el modo de escaneo completo exacto por defecto.
- Gestión de biblioteca de moléculas: añadir compuestos y marcarlos como stock (`--add`, `--stock`).
- Interfaz interactiva REPL (`--repl`) con comandos `/fast`, `/exact`, `/lang`, `/top`, `/help`, `/q`.
- Verificación formal: los lemas de asimetría están demostrados en Lean 4 puro.
- Multilingüe en la interfaz: inglés, ruso y chino.
- Operación completamente offline sin dependencias de PyTorch ni SQLite en tiempo de consulta.

## Casos de uso

- Planificación retrosintética asistida: dado un compuesto objetivo (por ejemplo, `BrCCCCCCOCCCCC#Cc1cnccn1`), el sistema recupera rutas candidatas de dos pasos hacia moléculas en stock, priorizando las que tienen menor penalización de asimetría.
- Diseño de librerías focalizadas: se pueden añadir moléculas propias con `--add` y marcarlas como stock para evaluar si un conjunto comercial cubre los objetivos de un proyecto de discovery.
- Integración en pipelines de quimioinformática offline: al funcionar con un monolito de 65,6 MB consultable por mmap, encaja en entornos air-gapped o de laboratorio sin acceso a red ni GPU dedicada.
- Exploración de rutas con restricciones de entorno: la fibra estequiométrica de 64 dimensiones permite filtrar candidatos por compatibilidad de condiciones y reactivos, útil para tamizar rutas por viabilidad práctica.
- Docencia e investigación en métricas químicas: los lemas Lean 4 y el código verificable sirven como base reproducible para estudiar métricas asimétricas en espacios moleculares.
- Evaluación comparativa de algoritmos de retrosíntesis: el benchmark PaRoutes n1 de 120 árboles y pool de 1.650 permite medir R@1, R@5, R@10 y MRR frente a otros métodos.

## Benchmarks y rendimiento

Resultados sobre 120 árboles PaRoutes n1 de dos pasos no vistos, pool=1.650:

| Modelo | USPTO `fwd<rev` | AUC | Φ(a > b > c) vs rev | R@1 | R@5 | R@10 | MRR (med) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| v2 (baseline) | 57,7% | 0,8851 | 28,3% (10,0%) | 45,0% | 75,0% | 81,7% | 0,5858 (2) |
| v3 (unfrozen B) | 76,0% | 0,9263 | 49,2% (5,0%) | 45,0% | 70,8% | 78,3% | 0,5735 (2) |
| v4 (frozen B + Γ/Φ) | 76,0% | 0,9196 | 55,8% (5,0%) | 48,3% | 76,7% | 81,7% | 0,6081 (2) |

Residuos Lean 4 en float32: L2-err = 2,38e-6, L4-drift = 1,91e-6.

## Requisitos de hardware

- Inferencia CPU-only: el monolito `.qcfb` opera por mmap sin GPU obligatoria; 65,6 MB de almacenamiento y memoria proporcional al mapeo.
- Escaneo completo exacto (`--prefilter 0`) sobre 144k moléculas: consulta en el orden de segundos según la documentación (medidos ~1,59 s para bridge y ~0,59 s para stock en su test).
- Prefiltro de dos etapas (`--prefilter 2048`): consultas sub-segundo manteniendo los mismos top-3 hits en las pruebas reportadas.
- GPU recomendadas: no disponibles ni necesarias; el sistema no requiere CUDA en tiempo de consulta.
- Despliegue: binario CLI `qcfb-nav` instalado con `pip install -e .`; no requiere vLLM, Ollama ni TGI.
- Compatibilidad con consumer GPU/CPU: sí, funciona en CPU estándar; no se reportan requisitos mínimos de RAM.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chronochem v4 | Fibrado causal quasimétrico + IQE | 65,6 MB (monolito) | No aplica (pool 144k) | R@1 48,3%, AUC 0,9196 en PaRoutes n1 | MIT | HF + GitHub Releases |
| chronochem v3 | Ídem, con B descongelado | No disponible | No aplica | R@1 45,0%, AUC 0,9263 | MIT | Mismo proyecto |
| chronochem v2 | Baseline sin Γ/Φ | No disponible | No aplica | R@1 45,0%, AUC 0,8851 | MIT | Mismo proyecto |
| Otros planificadores retrosintéticos (Retro* etc.) | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas externas publicadas en la información consultada más allá de las tres variantes internas del propio proyecto.

## Limitaciones y advertencias

- Es un sistema de recuperación/navegación sobre un pool cerrado de 144k moléculas; no genera moléculas ni rutas fuera de ese conjunto.
- El benchmark evalúa rutas de dos pasos (n1 trees) con pool de 1.650; no se reporta rendimiento en horizontes sintéticos más largos.
- Rendimiento en idiomas de interfaz limitado a en/ru/zh; no hay validación de calidad de la interfaz en castellano.
- El escaneo exacto por defecto tarda segundos; el prefilter rápido es una aproximación opcional cuyos top-K coincide en su test pero no está garantizado en todos los casos.
- Los lemas Lean 4 verifican propiedades matemáticas del IQE, no la calidad empírica de las rutas químicas devueltas.
- Licencia MIT permisiva; el modelo base MoLFormer-XL subyacente tiene atribuciones propias documentadas en `NOTICE`, que conviene revisar antes de uso comercial.
- Riesgo de sesgo derivado de la composición del corpus PaRoutes/USPTO subyacente no cuantificado en la documentación.
- No se publican parámetros totales del componente entrenable ni detalles de entrenamiento (tokens, composición del dataset), lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimpablo/chronochem
- Repositorio GitHub: https://github.com/pigeondoves/chronochem
- Release v0.1.0 (binario bundle): https://github.com/pigeondoves/chronochem/releases/tag/v0.1.0
- README en ruso: docs/README.ru.md (dentro del repositorio)
- README en chino simplificado: docs/README.zh-CN.md (dentro del repositorio)
- Formalización Lean 4: `formal/iqe_asymmetry.lean` (dentro del repositorio)
