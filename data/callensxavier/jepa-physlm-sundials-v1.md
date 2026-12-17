# callensxavier/jepa-physlm-sundials-v1

## Resumen

JEPA-PhysLM v2 (checkpoint `jepa_phys_v2_7b_p0.pt`) es un ajuste fino especializado en fisica computacional y ecuaciones diferenciales ordinarias (ODE) construido sobre `Qwen/Qwen2.5-Coder-7B-Instruct` por el autor `callensxavier`. Su objetivo es resolver tareas de simulacion fisica con leyes de conservacion (Lotka-Volterra, van der Pol, pendulo, Euler-Lagrange, Schrodinger, Wien-Stefan, integracion RK4) manteniendo intactas las capacidades de prosa del modelo base.

La innovacion principal es el uso de LoRA proyectado en el espacio nulo ortogonal (`Delta W = B A P_0`, con `P_0 = I - V_0^T V_0`), lo que restringe las actualizaciones a `ker(V_0)` y evita el olvido catastrófico de las direcciones de prosa de referencia. El autor reporta verificacion formal en Lean 4 (teoremas T1-T24, `0 sorry`) y una medicion de `||BAV_0^T|| = 3.80e-07`.

El modelo se distribuye como adaptador P_0 y artefacto GGUF (tamano del repo: 0.1 GB) bajo licencia AGPL-3.0. Es relevante para quienes necesitan un modelo pequeno (7B) de dominio cientifico que pueda desplegarse en GPU de consumo (entrenado en una Tesla T4) y combinarse con otros especialistas mediante fusion federada HiveMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado en espacio nulo ortogonal (`ThinProjectedLoRALinear`, `Delta W = B A P_0`) |
| Parametros totales | 7B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se menciona artefacto GGUF sin detallar niveles) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador P_0 (`jepa_phys_v2_7b_p0.pt`) y artefacto GGUF; manifiesto con SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-7B-Instruct` y aplica un ajuste fino con LoRA cuya matriz de actualizacion se proyecta sobre el complemento ortogonal del subespacio de direcciones de referencia de prosa (`ker(V_0)`). Segun el autor, esta construccion garantiza que `||B A V_0^T||_F < 1e-5`, de modo que las direcciones de prosa del modelo base permanecen algebraicamente invariantes y los especialistas de dominio pueden componerse de forma lineal (teorema T23 de fusion HiveMind). La propiedad se verifica formalmente en Lean 4 (`lean4/JepaLeanMMLeCunSpec.lean`, teoremas T1-T24, `0 sorry`).

El entrenamiento combina datos de `SciCode1/SciCode`, `DualScaleSimulator` y `K3-DarkMatter`, con un corpus minado local de 557 pares (`rusty-SUNDIALS`, `DualScale`, `K3-DarkMatter`, CMT y generacion parametrica). Se emplea GRPO con verificacion simbólica/numérica (oraculos de conservacion) y una vista de simetria tipo JEPA. El autor indica que el entrenamiento se realizo en una NVIDIA Tesla T4 local con un minimo de 4.300 MiB de VRAM libre, y que existe un embedder CPU sin VRAM compatible con el puerto `:8096`.

## Capacidades

- Generacion de codigo cientifico en Rust y Python para integradores numericos (SUNDIALS, RK4, Verlet).
- Resolucion de problemas de fisica con leyes de conservacion: Lotka-Volterra, van der Pol, pendulo, Euler-Lagrange, Schrodinger, Wien-Stefan.
- Razonamiento simbolico y formal: pruebas en Lean 4 (`FuzzyDarkMatter.lean`, `HubbleTension.lean`, `PotentialSuperposition.lean`).
- Verificacion de invariantes de conservacion en codigo (`physics_conservation_invariants.rs`, con error medido de Robertson de 2.89e-15).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (heredado potencialmente del base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito en el flujo de verificacion con oraculos; no se documenta explicitamente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: modo de verificacion con oraculos de conservacion, adaptador proyectado sin olvido de prosa, compatibilidad con fusion federada HiveMind.

## Casos de uso

- Generacion de codigo de integracion numerica en Rust: el modelo puede producir implementaciones de integradores SUNDIALS con invariantes de conservacion verificables, como demuestra el PR #94 a `rusty-SUNDIALS` con 4/4 tests de conservacion en verde.
- Pruebas formales en Lean 4 para fisica: el modelo ha generado `FuzzyDarkMatter.lean` y `HubbleTension.lean` (PR #106) verificados con Lean v4.34.0, adecuado para proyectos que requieren demostraciones con `0 sorry`.
- Simulacion de sistemas dinamicos clasicos: resolucion de Lotka-Volterra, van der Pol y pendulo con oraculos numericos, util para prototipado rapido de modelos fisicos en investigacion.
- Astrofisica y cosmologia computacional: generacion de codigo para modelos de materia oscura difusa y tension de Hubble, con verificacion mediante pytest y comprobaciones Verlet/Friedmann.
- Asistencia en bioinformatica matematica: el autor reporta aplicacion a `SocrateAI-Scientific-Genetic` (PR #4) con 25/25 pytest en verde, aplicable a pipelines de analisis genetico con verificacion formal.
- Despliegue en GPU de consumo para entornos cientificos: al entrenarse en una Tesla T4 y ofrecer artefacto GGUF, es viable ejecutarlo en estaciones de trabajo modestas para asistencia offline en calculo cientifico.
- Composicion multi-dominio en HiveMind: mediante la fusion federada del teorema T23, el adaptador puede combinarse con especialistas de biologia, seguridad o Lean sin degradar la prosa del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Composite Score v2 | 90.55 / 100 (objetivo >= 89.0 alcanzado) |
| Held-out Turn2 Pass@8 | 87.5% (7/8; v1: 50.0%) |
| RankMe | 102.17 |
| Sym R@5 | 95.31% |
| WikiDelta | +0.00090 |
| Zero-Forgetting Wiki Lambda P0 | +0.00044 |
| `||BAV_0^T||` | 3.80e-07 |
| Pares de corpus local minados | 557 |
| T4 GPU check `physlm_15B` | `lotka_volterra_oracle_passed=True` |

Tareas resueltas en held-out (7/8): Lotka-Volterra, van der Pol, pendulo, Euler-Lagrange, Schrodinger, Wien-Stefan y RK4. La tarea `phys_test_kepler_conservation` permanece sin resolver.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 7B, por lo que en FP16 rondaria 14-16 GB y en cuantizacion 4-bit unos 4-5 GB (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: el autor entreno en una NVIDIA Tesla T4 con minimo de 4.300 MiB de VRAM libre; se reporta verificacion multi-dominio con >= 6.675 MiB libres.
- Cabe en GPU de consumo: si, segun el rango de VRAM reportado (T4 es una GPU de gama profesional de consumo moderado); no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: artefacto GGUF (compatible con llama.cpp y Ollama de forma estandar, aunque no se documenta explicitamente); embedder CPU sin VRAM en el puerto `:8096`; despliegue HiveMind.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-PhysLM v2 | 7B (base Qwen2.5-Coder-7B) | no disponible | Composite 90.55/100, Pass@8 87.5% en tareas fisicas | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | Modelo base generalista de codigo | Apache 2.0 (segun el modelo base; no confirmado en la informacion) | Hugging Face |
| JEPA-BioLM v1 (mismo autor) | no disponible | no disponible | 100.0% Pass@8, 94.84/100 composite en biologia | AGPL-3.0 (inferido del ecosistema) | Hugging Face |
| JEPA-RustLM-Verus v1 (mismo autor) | no disponible | no disponible | 97.60/100 composite en Rust/Verus | AGPL-3.0 (inferido) | Hugging Face |

La comparativa con modelos de dominio fisico de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La tarea `phys_test_kepler_conservation` no se resuelve en la evaluacion held-out (7/8), lo que indica cobertura incompleta de problemas de conservacion.
- El modelo es un adaptador especializado: fuera del dominio fisico/ODE su comportamiento depende del base Qwen2.5-Coder-7B-Instruct y no se han medido benchmarks generales.
- Riesgo de alucinacion en generacion de codigo cientifico: las metricas reportadas dependen de oraculos de conservacion; sin verificacion numerica el codigo generado puede ser incorrecto.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en productos propietarios requiere revision legal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Los datos de benchmarks son autoinformados por el autor; no hay evaluaciones de terceros.
- Idiomas soportados no documentados; el soporte multilingue no esta garantizado.
- El contexto maximo no se especifica; no se debe asumir la ventana del modelo base sin verificacion.
- La verificacion formal en Lean 4 cubre propiedades del adaptador (invarianza de prosa, fusion), no la correccion fisica de las salidas del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-physlm-sundials-v1
- Repositorio de benchmark: `callensxavier/jepa-physlm-sundials-benchmark-v1` (Hugging Face)
- GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- PR #94 rusty-SUNDIALS: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- PR #106 SocrateAI-Scientific-Agora-K3-DarkMatter: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/pull/106
- PR #5 triangular-universal-optimality-lean: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- PR #1149 HiveMind: https://github.com/xaviercallens/HiveMind/pull/1149
- PR #4 SocrateAI-Scientific-Genetic: https://github.com/xaviercallens/SocrateAI-Scientific-Genetic/pull/4
- Datasets citados: `SciCode1/SciCode`, `DualScaleSimulator`, `K3-DarkMatter` (Hugging Face)
