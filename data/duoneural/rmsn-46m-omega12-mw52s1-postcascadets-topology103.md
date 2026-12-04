# DuoNeural/RMSN-46M-Omega12-mw52s1-PostCascadeTS-Topology103

## Resumen

RMSN-46M-Omega12-mw52s1-PostCascadeTS-Topology103 es un modelo de lenguaje de 46,3 millones de parámetros desarrollado por DuoNeural Research dentro de su programa de investigación en redes sheaf metriplécticas resonantes (RMSN, Resonant Metriplectic Sheaf Network). No se trata de un transformer convencional: la arquitectura se define por un mapa topológico de fases (Topology #103) que combina condiciones de resonancia de lengua de Arnold (Ω=1/2), detuning de Farey con primo p=13 y una estructura de haces de fibra compleja con cuatro componentes efectivos. El checkpoint corresponde a la Wave-164 del estudio de detuning de Farey y se publica como parte de una comparativa de multistabilidad post-cascada (Wave-165).

El modelo reporta una perplejidad de validación de 110,57 y un exponente de Lyapunov de aproximadamente -0,001, etiquetado por el autor como "Post-Cascade True Silent". La relevancia de esta publicación es fundamentalmente de investigación: explora cómo la elección de parámetros topológicos (ancho de slot 52 = 2²×13, profundidad 16, dimensión 416) afecta a la dinámica del modelo y a su régimen de estabilidad. No hay evidencia de que sea un modelo destinado a producción ni de que se haya evaluado en tareas estándar de NLP.

La información pública disponible es muy limitada: el repositorio ocupa 0,6 GB, no tiene descargas ni likes, no declara idiomas soportados y la model card no incluye resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K). Cualquier evaluación de capacidades debe tratarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), Topology #103 |
| Parametros totales | 46,3 M |
| Parametros activos | no disponible (no es MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`rmsn_best.pt`, pesos en `ckpt['model']`) |
| Dimension (D) | 416 |
| Profundidad (L) | 16 |
| Ancho de slot (M_w) | 52 |
| Omega (Arnold Tongue) | 1/2 |
| M_eff (haces de fibra) | 4 |
| Capas soliton | [L0,L1,L3,L6,L7,L8,L15] |
| Detuning (delta) | 1/(2x13) = 0,038 |
| val_ppl | 110,57 |
| val_lyap | ~-0,001 |

## Arquitectura y entrenamiento

La arquitectura es una RMSN, una red sheaf metripléctica resonante que organiza la computación en capas solitón distribuidas en posiciones específicas del stack: un par inicial {L0,L1}, un singleton en L3, un triplete central {L6,L7,L8} y un singleton terminal en L15. La estructura de haces de fibra tiene M_eff=4 componentes, y el número de solitones es M*=7. El modelo se encuadra en una condición de resonancia de lengua de Arnold con Ω=1/2, con un detuning de Farey δ=0,038 derivado del primo p=13 (el más cercano a Ω=1/2 entre los primos impares probados, según el autor).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card no documenta el procedimiento de entrenamiento más allá de la caracterización topológica y los valores de validación. La innovación técnica declarada es la propia parametrización topológica: el estudio de detuning de Farey y la multistabilidad post-cascada, con la predicción (Wave-165) de que el conteo de cascadas puede dar lugar a distintos M_eff según la semilla. No hay mención a decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto: no hay evidencia documentada de calidad o fluidez en tareas estándar; la val_ppl de 110,57 es alta en términos absolutos y sugiere un modelado de lenguaje limitado.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales: el modelo se describe como "True Silent" en régimen post-cascada, un concepto propio del marco de investigación del autor, no una capacidad funcional verificable.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en dinámica de modelos: el checkpoint sirve para reproducir el análisis de detuning de Farey y comparar la topología #103 con las variantes s1 y s2 del estudio de multistabilidad post-cascada. Es su uso principal y el único respaldado por la documentación.
- Estudio de estabilidad y caos: el valor de Lyapunov (~-0,001) permite analizar regímenes de convergencia en arquitecturas sheaf metriplécticas, comparando con otras topologías del mapa de fases de DuoNeural.
- Reproducción de experimentos: cargar el checkpoint en PyTorch (`ckpt['model']`) para verificar val_ppl y val_lyap en el mismo protocolo de validación del autor.
- Docencia e investigación en arquitecturas no convencionales: útil como ejemplo de red sheaf con capas solitón frente a transformers estándar en cursos o seminarios de arquitecturas alternativas.
- Análisis de escalado topológico: con 46,3 M de parámetros y D=416, L=16, permite estudiar cómo varían las métricas de validación al modificar M_w, Ω o la posición de las capas solitón.
- Benchmarking de marcos de investigación: serviría para evaluar herramientas de perfilado y visualización sobre arquitecturas RMSN, no para tareas de NLP de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados son internos del estudio topológico:

| Metrica | Valor |
|---|---|
| val_ppl | 110,57 |
| val_lyap | ~-0,001 (Post-Cascade True Silent) |
| Cascadas | 1 (ley de Farey confirmada) |
| Solitones (M*) | 7 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 46,3 M de parámetros en fp32, el checkpoint ocupa aproximadamente 185 MB; en fp16, unos 93 MB. El repositorio completo pesa 0,6 GB, probablemente por incluir estados del optimizador u otros artefactos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060 o superior cubre el modelo con holgura.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: la model card solo documenta carga directa con `torch.load`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estándar es improbable que funcionen sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay modelos comparables directos: la RMSN es una arquitectura propietaria del marco de investigación de DuoNeural y no existen alternativas públicas con la misma parametrización topológica. Como referencia de tamaño, se puede comparar con modelos de ~46 M de parámetros, pero la comparación no es significativa por la diferencia de arquitectura y la ausencia de benchmarks comunes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMSN-46M Topology103 | 46,3 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~50 M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay evidencia de calidad en tareas de NLP: la val_ppl de 110,57 es alta y no se reportan métricas de generación, razonamiento o código.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni siquiera en inglés.
- Riesgo de alucinación: no evaluado; sin benchmarks no hay base para estimarlo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para producción y su arquitectura no estándar complica el despliegue.
- Formato de pesos no estándar: requiere PyTorch y código propio de la arquitectura; no hay integración con ecosistemas de inferencia habituales.
- Documentación orientada a investigación: la model card describe hallazgos topológicos (Farey, Arnold, solitones) sin guía de uso práctica ni límites de contexto.
- Sin mantenimiento ni comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de soporte.
- Fecha de creación futura (2026-11-28): conviene verificar la autenticidad y vigencia del repositorio antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-46M-Omega12-mw52s1-PostCascadeTS-Topology103
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
