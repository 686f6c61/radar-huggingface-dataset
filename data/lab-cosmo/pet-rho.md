# lab-cosmo/pet-rho

## Resumen

PET-ρ es una familia de modelos de potencial atomístico (PET, Point Edge Transformer) desarrollada por lab-cosmo que predice densidades electrónicas —y, en algunas variantes, densidades de espín— de sistemas atomísticos expresadas como coeficientes sobre una base auxiliar. No es un modelo de lenguaje: es un modelo de machine learning para química cuántica computacional que aproxima la densidad electrónica obtenida normalmente mediante cálculos DFT, reduciendo el coste de forma drástica.

La familia se divide en dos ramas según el conjunto de entrenamiento: PET-ρ-OMol25, entrenada sobre OMol25 (nivel ωB97M-V/def2-TZVPD) para moléculas, con variantes con y sin espín y una variante con estimación de error (LLPR); y PET-ρ-SCFBench, entrenada sobre SCFBench (PBE/def2-SVP) para moléculas orgánicas con H, C, N, O, F, P y S, con dos bases auxiliares distintas (`def2-universal-jfit` y una base even-tempered). Los checkpoints se cargan con la librería `metatrain` (desde el commit 561e3dd) y se usan a través de `qpet`.

Su relevancia radica en que permite obtener densidades electrónicas de calidad DFT a coste de inferencia de red neuronal, lo que habilita flujos de trabajo de química cuántica a escala y el entrenamiento de modelos de potencial más precisos. El repositorio ocupa 5,7 GB y los pesos están bajo licencia BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PET (Point Edge Transformer), red de grafos atomísticos con atención por aristas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada es un sistema atomístico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints `.ckpt` (formato de metatrain) |

## Arquitectura y entrenamiento

PET-ρ se basa en la arquitectura PET (Point Edge Transformer), un transformer de grafos para sistemas atomísticos que opera sobre átomos como nodos y distancias/interacciones como aristas, con atención equivariante a rotaciones y traslaciones. La salida del modelo son los coeficientes de la densidad electrónica (y opcionalmente de la densidad de espín) expandidos en una base auxiliar gaussiana, lo que permite reconstruir la densidad en el espacio real y calcular observables derivados.

El entrenamiento se realizó sobre dos conjuntos de datos: OMol25, con referencias ωB97M-V/def2-TZVPD para moléculas (variantes `omol-l`, `omol-nospin-l` y `omol-gap-llpr-l`, esta última con estimación de incertidumbre mediante LLPR), y SCFBench, con referencias PBE/def2-SVP para moléculas orgánicas con H, C, N, O, F, P y S (variantes `scfbench-l` con base `def2-universal-jfit` y `scfbench-etb-l` con base even-tempered `etb:def2-svp:2.0`, β = 2.0). Los modelos de SCFBench se obtuvieron por fine-tuning de un PET-L entrenado en coeficientes, con una función de pérdida de densidad en la métrica de Coulomb ("J,J" en el paper). Los checkpoints contienen solo los pesos del mejor epoch, sin estado del optimizador, y sus predicciones coinciden con las evaluadas en el paper a una diferencia relativa de 1e-7.

## Capacidades

- Predicción de densidad electrónica total de sistemas atomísticos como coeficientes sobre una base auxiliar.
- Predicción de densidad de espín en las variantes `pet-rho-omol-l` y `pet-rho-omol-gap-llpr-l`.
- Estimación de error/incertidumbre en la predicción mediante LLPR en la variante `gap-llpr`.
- Predicción de la densidad en dos bases auxiliares distintas para SCFBench (`def2-universal-jfit` y even-tempered β = 2.0).
- Integración con el ecosistema `metatrain`/`qpet` para cargar checkpoints y ejecutar inferencia.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Cálculo de densidades electrónicas a coste de inferencia: sustituir una parte del cálculo DFT autoconsistente por la predicción de PET-ρ para obtener densidades de moléculas orgánicas en milisegundos frente a minutos u horas de SCF.
- Generación de datos de entrenamiento para potenciales de machine learning: usar las densidades predichas para construir datasets de densidades a gran escala que alimenten modelos de potencial o de energía.
- Cribado de moléculas en química computacional: evaluar propiedades derivadas de la densidad (momentos dipolares, distribuciones de carga, energías electrostáticas) en grandes librerías de moléculas orgánicas (H, C, N, O, F, P, S) con los modelos SCFBench.
- Cálculo de propiedades de espín: usar las variantes con espín de OMol25 para sistemas con electrones desapareados, como radicales o complejos de metales de transición.
- Estimación de incertidumbre en producción: emplear `pet-rho-omol-gap-llpr-l` para detectar predicciones fuera de dominio mediante las estimaciones LLPR antes de aceptar un resultado.
- Integración en flujos de química cuántica: combinar PET-ρ con cálculos DFT para inicializar la densidad y acelerar la convergencia SCF, o para precribar configuraciones antes de un cálculo de referencia.
- Reproducción de resultados de investigación: cargar los checkpoints con `qpet` y reproducir las predicciones de los papers asociados con una diferencia relativa de 1e-7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 5,7 GB, lo que da una cota superior del tamaño de los pesos (varios checkpoints).
- GPU recomendadas: no disponible; al ser un transformer de grafos de tamaño "l" (large), se espera que quepa en GPUs de consumo modernas, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: inferencia vía `qpet` sobre `metatrain` (commit 561e3dd o posterior); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, PET-ρ pertenece a la categoría de modelos de densidad electrónica basados en machine learning (junto con enfoques como DeepH, SchNet-based density models o modelos de densidad sobre bases auxiliares), pero no se aportan datos de comparación en la información disponible.

## Limitaciones y advertencias

- Los modelos SCFBench están ligados al funcional (PBE), a la base orbital (def2-SVP) y a la base auxiliar de sus datos de entrenamiento; no son transferibles a otros funcionales o bases sin reentrenamiento.
- Los modelos SCFBench solo predicen densidad total (no densidad de espín) y solo cubren moléculas orgánicas con H, C, N, O, F, P y S.
- Los modelos OMol25 están entrenados a nivel ωB97M-V/def2-TZVPD; su validez fuera de ese dominio químico no está garantizada.
- Riesgo de extrapolación fuera de dominio: al ser modelos de regresión sobre sistemas atomísticos, pueden producir predicciones poco fiables en geometrías o composiciones alejadas de los datos de entrenamiento; la variante LLPR mitiga parcialmente este riesgo con estimaciones de error.
- Los checkpoints contienen solo los pesos del mejor epoch, sin estado del optimizador, por lo que no son directamente reanudables para fine-tuning sin preparación adicional.
- Requieren `metatrain` desde el commit 561e3dd (versión que fija `qpet`); versiones anteriores pueden no cargar los checkpoints.
- Licencia BSD-3-Clause: permisiva para uso comercial, con obligación de conservar el aviso de copyright y la cláusula de no aval.
- No se han publicado datos de benchmarks ni de requisitos de hardware en la información disponible, lo que dificulta la evaluación previa a producción.

## Enlaces

- Hugging Face: https://huggingface.co/lab-cosmo/pet-rho
- Paper OMol25: https://arxiv.org/abs/2611.34732
- Paper SCFBench: https://arxiv.org/abs/2610.31183
- Dataset SCFBench: https://openreview.net/forum?id=JNuk3yGDKE
- Librería qpet: https://github.com/ppegolo/qpet
- Demo: https://atomistic-cookbook.org/examples/pet-rho-omol25/pet-rho-omol25.html
