# matterstate/flexure-1.0-18k

## Resumen

Flexure 1.0 18K es un modelo de red neuronal sobre grafo (GNN) desarrollado por matterstate para simulación física de telas y cuerpos blandos. A diferencia de los modelos de lenguaje, su función es predecir correcciones de vértices en cada iteración del solver de Euler implícito, sustituyendo o acelerando el cálculo numérico tradicional en CPU. El modelo principal tiene tan solo 18.102 parámetros (76,9 KB en FP32) y se acompaña de un segundo modelo, Fractal, de 4.771 parámetros (19,9 KB), que refina la superficie tras el paso físico.

La propuesta es relevante porque permite simulación de telas y sólidos deformables en CPU sin GPU ni descargas adicionales: la rueda de Python incluye el solver en Rust y los pesos en safetensors. El modelo se entrenó y evaluó sobre el conjunto `nedo_bench_v1` con cinco escenas, y se distribuye bajo licencia dual MIT/Apache 2.0. Su contexto no es textual: opera sobre mallas de vértices y triángulos o tetraedros en coordenadas XYZ (metros, eje Y hacia arriba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network con V-cycle de tres niveles, gated delta memory y actualizaciones O(3)-equivariantes |
| Parametros totales | 18.102 (modelo Flexure); 4.771 (modelo Fractal de refinamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre mallas, no sobre texto) |
| Tipos de cuantizacion | No disponible; pesos en FP32 (76,9 KB Flexure, 19,9 KB Fractal) |
| Idiomas soportados | No disponible (modelo de simulación física, no de lenguaje) |
| Licencia | MIT o Apache 2.0, a elección |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Flexure predice correcciones de vértices en cada iteración del solver de Euler implícito mediante una red neuronal sobre grafo con un V-cycle de tres niveles, memoria delta con compuertas (gated delta memory) y actualizaciones O(3)-equivariantes, lo que preserva la invariancia rotacional en el espacio 3D. El solver completo está implementado en Rust y se distribuye como rueda de Python para Linux x86-64 (glibc 2.35+, CPython 3.10+). Cada paso avanza 1/60 de segundo con cinco iteraciones del solver.

El checkpoint se seleccionó evaluando cinco escenas de `nedo_bench_v1`, con rollouts en CPU de 20 fotogramas, cinco iteraciones por fotograma, warm starts e historial arrastrado. No se detalla en la información disponible el número de tokens ni la composición del dataset de entrenamiento, ni si hubo RLHF o DPO (no aplica a un modelo de simulación). Fractal actúa como modelo auxiliar de refinamiento de superficie: cada nivel subdivide cada triángulo en cuatro sin alterar la simulación.

## Capacidades

- Simulación de telas y cuerpos blandos en CPU mediante solver de Euler implícito con cinco iteraciones por paso.
- Predicción de correcciones de vértices con red GNN de tres niveles y actualizaciones O(3)-equivariantes.
- Soporte de contacto con suelo y esfera en el solver de CPU.
- Refinamiento de superficie mediante el modelo Fractal (subdivisión de triángulos en cuatro por nivel).
- Exportación de mallas a OBJ (con `levels=0` para la malla de simulación o mayor para detalle superficial).
- Carga de mallas propias: `Simulation.cloth(vertices, triangles, pinned)` y `Simulation.solid(vertices, tetrahedra)`.
- Ejecución en Rust mediante ejemplos incluidos (`cargo run --locked --release --example flexure`).
- No soporta resolución de autocolisión de tela.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento textual.

## Casos de uso

- Simulación de telas en tiempo real para videojuegos o prototipado: el solver avanza a 1/60 s por paso con cinco iteraciones, lo que permite integrarlo en bucles de render a 60 FPS en CPU sin depender de GPU.
- Animación de ropa en pipelines de producción: exportando a OBJ con `levels=1` o superiores mediante Fractal, se obtienen mallas con detalle superficial listas para Blender.
- Simulación de cuerpos blandos para robótica blanda o investigación de materiales: `Simulation.solid` acepta tetraedros y pinning de vértices para estudiar deformaciones bajo contacto con suelo o esfera.
- Validación de solvers físicos: las cinco escenas de `nedo_bench_v1` (viga con ratio de masa, viga con ratio de rigidez, cuerpo blando inclinado, tela sobre esfera, tela torsionada) sirven como banco de pruebas reproducible con RMSE en milímetros.
- Educación y demos interactivas: el script `scenes.py` genera `results/replay.html` con reproducción y scrubbing de tres simulaciones, útil para explicar métodos numéricos.
- Prototipado de simulaciones en entornos sin GPU: al ejecutarse en CPU con una rueda de Python y pesos de 76,9 KB, es viable en portátiles y contenedores CI.
- Integración en herramientas de modelado 3D: la API de Python (`flexure.grid(24)`, `sheet.step()`, `flexure.export_obj`) facilita scripting de simulaciones parametrizadas.

## Benchmarks y rendimiento

Evaluación sobre cinco escenas de `nedo_bench_v1`: rollout en CPU de 20 fotogramas, cinco iteraciones por fotograma, warm starts e historial arrastrado. Error de coordenadas en el fotograma final frente a la referencia, sobre vértices no fijados.

| Escena | RMSE (mm) |
|---|---:|
| Beam, mass ratio | 0,027 |
| Beam, stiffness ratio | 4,719 |
| Tilted soft body | 0,443 |
| Cloth on sphere | 19,571 |
| Twisted cloth | 0,679 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. No se especifican GPU compatibles porque el solver es de CPU.
- Cabe en cualquier CPU con Linux x86-64, glibc 2.35+ y CPython 3.10+.
- Opciones de despliegue: rueda de Python incluida en el release (`python -m pip install --no-index wheels/*.whl`) o compilación desde fuente con Rust estable (`python -m pip install .`). Ejemplos en Rust con `cargo run --locked --release --example flexure`.
- Latencia y throughput: no disponibles en la información proporcionada; el solver avanza 1/60 s por paso con cinco iteraciones, pero no se publican tiempos por fotograma.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Flexure es un modelo de simulación física basado en GNN, no un modelo de lenguaje, por lo que las comparativas habituales de LLM (parámetros, contexto, licencia) no son directamente aplicables. Los datos disponibles no incluyen alternativas de la misma categoría para comparar.

## Limitaciones y advertencias

- El solver de CPU no resuelve autocolisión de tela, lo que limita escenas con pliegues complejos.
- El contacto se limita a suelo y esfera; no se mencionan otros colisionadores.
- El error en la escena "Cloth on sphere" es notablemente alto (19,571 mm RMSE) frente al resto (0,027 a 4,719 mm), lo que indica menor precisión en ese caso.
- No se detallan sesgos del modelo (no es un modelo de lenguaje) ni riesgos de alucinación en el sentido habitual; el riesgo principal es error numérico en la predicción de vértices.
- Licencia dual MIT/Apache 2.0: permisiva para uso comercial, sin restricciones conocidas más allá de las condiciones estándar de ambas licencias.
- Plataforma soportada: Linux x86-64 con glibc 2.35+ y CPython 3.10+; no se mencionan builds para Windows, macOS ni ARM.
- El repositorio ocupa 0,0 GB según metadatos del Hub, coherente con pesos de 76,9 KB y 19,9 KB.
- No se especifican idiomas ni contexto textual porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/matterstate/flexure-1.0-18k
- Comparativas y stress tests: https://matterstateresearch.com/flexure
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Ejemplo en Rust (referenciado en la model card): `./examples/flexure.rs` dentro del repositorio
- Pesos: `./model.safetensors` (Flexure) y `./fractal/model.safetensors` (Fractal) dentro del repositorio
- Licencias: `./LICENSE-MIT` y `./LICENSE-APACHE` dentro del repositorio
