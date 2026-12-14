# crvscience/crvscience-neurospace-lab

## Resumen

NeuroSpace Lab (`neurospace-lab` v1.6.0) es una estación de trabajo nativa escrita en Rust seguro (`#![forbid(unsafe_code)]`) para la simulación, visualización y evaluación de topologías de redes neuronales en 3D, plasticidad estructural y modelos de materia gris cortical. No es un modelo de lenguaje: es una aplicación de escritorio construida con `eframe`/`egui` 0.31, `glam` 0.29, `rusqlite` 0.32 y `clap` 4.5, acompañada de un observatorio web sincronizado en Three.js r128. La desarrolla crvscience y se publica bajo licencia GPL-3.0-or-later.

El proyecto implementa 15 arquitecturas (`M0`–`M14`) organizadas en cinco niveles evolutivos, evaluadas sobre 7 benchmarks sintéticos deterministas (`D1`–`D7`) que cubren clasificación, regresión, control cinemático y QSAR multi-propiedad. Incluye plasticidad estructural en tiempo real (poda, brotación axonal, neurogénesis, bypass peri-infarto compensatorio), clampeo optogenético causal (`ChR2`/`NpHR`), tractotomía y evaluación de robustez FGSM/PGD con norma `L∞`.

Su relevancia actual radica en que integra en una sola herramienta la simulación de dinámicas biológicas (LIF, STDP, LTC, reservoirs caóticos) con arquitecturas modernas (transformers con atención dispersa, LLM autorregresivo con MoE disperso Top-2), permitiendo comparar empíricamente paradigmas dispares bajo un mismo motor de evaluación. El repositorio de Hugging Face no contiene pesos de modelo, sino el proyecto de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de escritorio en Rust con motor de simulación de 15 arquitecturas neuronales (`M0`–`M14`) |
| Parametros totales | no disponible (no es un modelo con pesos publicados; el número depende de la arquitectura seleccionada) |
| Parametros activos | no disponible (la arquitectura `M14` usa MoE disperso Top-2 sobre 4 expertos SwiGLU, sin recuento publicado) |
| Longitud de contexto | no disponible (no aplica; `M14` incluye KV-Cache sin dimensión publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible (el repositorio distribuye código fuente Rust; snapshots en `.neuroworkset.json` con SHA-256 y SQLite WAL) |

## Arquitectura y entrenamiento

El proyecto no es un modelo entrenado único, sino un motor de simulación que instancia 15 arquitecturas en cinco niveles. El nivel I incluye perceptrón simple (`M0`), MLP profundo (`M1`), CNN volumétrica 3D (`M2`) y transformer con atención dispersa multi-cabeza (`M3`). El nivel II incorpora un LLM autorregresivo frontera (`M14`) con atención causal GQA, KV-Cache y MoE disperso Top-2 sobre 4 expertos SwiGLU por cuadrante, junto a GAN minimax (`M4`), red robusta adversarial con PGD-AT (`M5`) y GANN/NEAT (`M6`). El nivel III cubre modelos de spiking LIF (`M7`) con STDP asimétrico y ley de Dale, ODE de constante de tiempo líquida (`M8`) y reservoir caótico echo-state (`M9`). El nivel IV alberga algoritmos biológicos y corticales (`M10`–`M13`), incluido `M13` con integración apical/basal de `Ca²⁺` en dos compartimentos.

El entrenamiento se realiza mediante retropropagación síncrona por frente de onda (`1 - a²`), fuga LIF exponencial (`exp(-dt / τ)`) y STDP asimétrico (`A+ x_pre s_post - A- x_post s_pre`). Los benchmarks `D1`–`D7` son cohortes sintéticas deterministas con 240 muestras de entrenamiento más partición de validación. La evaluación de robustez emplea ataques FGSM y PGD con norma `L∞`. No se documentan volúmenes de tokens, composición de dataset real ni fases de RLHF/DPO, ya que el entrenamiento es sobre datos sintéticos generados internamente.

## Capacidades

- Simulación de 15 arquitecturas neuronales dispares bajo un mismo motor y taxonomía (`ModelTier` I–V).
- Plasticidad estructural en tiempo real: poda, brotación axonal, neurogénesis y bypass peri-infarto compensatorio.
- Clampeo optogenético causal con `ChR2` (excitación) y `NpHR` (silenciamiento) sobre somas seleccionados.
- Tractotomía y ablación focal de lesiones mediante `Shift + Click` sobre somas.
- Evaluación de robustez adversarial con FGSM y PGD (`L∞`).
- Benchmarks deterministas `D1`–`D7` de clasificación, regresión, control cinemático y QSAR multi-propiedad.
- Renderizado 3D en Rust seguro con recorte de frustum, clipping de plano cercano homogéneo 4D, wisps Bézier cúbicos y niebla de profundidad.
- Persistencia con SQLite WAL (ranuras `save_slots` y `comparison_runs`) y snapshots `.neuroworkset.json` verificados con SHA-256.
- CLI sin interfaz para barridos de benchmarks (`bench-dataset`, `bench-model`) y capturas PNG offscreen vía `wgpu`.
- Observatorio web sincronizado en Three.js r128.
- No dispone de tool calling, capacidades multilingües ni generación de texto en el sentido de un LLM desplegable.

## Casos de uso

- Investigación en neurociencia computacional: el motor permite comparar 15 arquitecturas sobre los mismos 7 benchmarks deterministas, facilitando estudios de ablación controlados sin variabilidad de datos.
- Estudio de plasticidad estructural: los investigadores pueden inducir lesiones focales y observar mecanismos compensatorios (brotación axonal, neurogénesis, bypass peri-infarto) en tiempo real sobre la topología 3D.
- Docencia en dinámica neuronal: las arquitecturas LIF (`M7`), LTC (`M8`) y reservoir (`M9`) permiten demostrar STDP, ley de Dale y dinámicas caóticas con visualización interactiva y control paso a paso (`N` o `.`).
- Evaluación de robustez adversarial: `M5` con PGD-AT y la infraestructura FGSM/PGD permiten medir la resistencia de arquitecturas bajo perturbaciones `L∞` de forma reproducible.
- Optogenética simulada: el clampeo `ChR2`/`NpHR` sobre somas concretos sirve para modelar experimentos de excitación y silenciamiento neuronal sin coste de laboratorio.
- Automatización de barridos experimentales: los subcomandos `bench-dataset` y `bench-model` permiten lanzar barridos completos (15 arquitecturas o 7 datasets) en modo headless, aptos para pipelines de CI o clústeres.
- Generación de material gráfico científico: la captura offscreen a 1600x1000 vía `wgpu` con presets (`M13`, `M11`, `M14`) produce figuras listas para publicación.
- Reproducibilidad de experimentos: los snapshots `.neuroworkset.json` con verificación SHA-256 y las ranuras SQLite WAL permiten guardar y restaurar estados exactos de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la infraestructura de evaluación (`bench-dataset`, `bench-model`) y los 7 datasets sintéticos, pero no incluye cifras de precisión, pérdida ni comparativas numéricas entre arquitecturas.

## Requisitos de hardware

- No aplica VRAM de inferencia de un LLM: es una aplicación de escritorio con renderizado 3D vía `wgpu`.
- GPU: requiere un adaptador compatible con `wgpu` (Vulkan, Metal o DirectX 12). No se especifican modelos concretos recomendados.
- La captura offscreen a 1600x1000 se realiza por GPU; sin GPU compatible, el renderizado puede degradarse o no estar disponible.
- Para compilación y tests: la model card sugiere `CARGO_BUILD_JOBS=4 cargo test --all-targets` en hosts con RAM modesta, lo que indica que el proyecto compila en máquinas de gama media.
- Despliegue: binario nativo compilado con `cargo run --release`; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Arquitecturas | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuroSpace Lab | Estación de trabajo de simulación neuronal en Rust | 15 (`M0`–`M14`) | GPL-3.0-or-later | Hugging Face (código) |
| Brian2 | Simulador de redes de spiking en Python | Modelos de spiking configurables | CeCILL (GPL-compatible) | PyPI |
| NEST | Simulador de redes neuronales de spiking | Modelos de spiking configurables | GPL-2.0 | Distribuciones Linux |
| NEURON | Simulador de neuronas compartimentales | Modelos biofísicos multi-compartimento | BSD-3-Clause | neuron.yale.edu |

NeuroSpace Lab se diferencia por combinar simulación biológica con arquitecturas de aprendizaje profundo modernas (transformer, MoE, GAN) y por su interfaz 3D interactiva; Brian2, NEST y NEURON están más centrados en fidelidad biofísica y carecen de la taxonomía mixta y del renderizado 3D nativo. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- No es un modelo de lenguaje desplegable: no genera texto, no soporta tool calling ni dispone de pesos publicados para inferencia.
- Los benchmarks `D1`–`D7` son sintéticos y deterministas; los resultados no son extrapolables a datos reales sin validación adicional.
- La model card está truncada en la descripción del nivel IV (`M10`–`M13`), por lo que faltan detalles de las arquitecturas corticales.
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios fuera de los sintéticos.
- Licencia GPL-3.0-or-later: cualquier uso comercial o integración en producto propietario obliga a liberar el código derivado bajo la misma licencia.
- Dependencia de un adaptador `wgpu` funcional; entornos sin GPU compatible pueden no ejecutar el renderizado 3D ni las capturas offscreen.
- El proyecto está en versión 1.6.0 con 0 descargas y 0 likes en Hugging Face, sin comunidad ni validación externa documentada.
- La fecha de creación (2026-11-20) y actualización (2026-11-23) indican un proyecto muy reciente y sin historial de mantenimiento prolongado.

## Enlaces

- Hugging Face: https://huggingface.co/crvscience/crvscience-neurospace-lab
- Sitio web: https://crvscience.com
- Aplicaciones públicas: https://crvscience.com/apps
- Guía de usuario: docs/USER_GUIDE.md (en el repositorio)
- Métodos científicos: docs/SCIENTIFIC_METHODS.md (en el repositorio)
- Licencia: LICENSE (GPL-3.0-or-later, en el repositorio)
