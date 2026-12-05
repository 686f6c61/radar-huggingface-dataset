# jomasego/recmas-repro-2604.25917

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado, sino un informe de falsificación (falsification report) del artículo "Recursive Multi-Agent Systems" (arXiv 2604.25917), generado en el marco de la tarea de reproducción NeurIPS-2026-MLIntern-Repro. El autor, jomasego, reproduce a pequeña escala el experimento principal del artículo y concluye que su afirmación central no se sostiene: en lugar de una ventaja de +4 puntos en precisión para el pipeline latente frente al pipeline en texto, observa una inversión de −17 puntos.

El experimento emplea el trío de agentes "Light" del artículo (planificador Qwen3-1.7B, crítico Llama-3.2-1B-Instruct y solucionador Qwen2.5-Math-1.5B), enlaces latentes entrenados con 300 muestras de s1K-1.1 y evaluación sobre los primeros 100 problemas de MATH500 con ronda de recursión r=3. El repositorio incluye los JSON de resultados con predicciones por problema, lo que permite rederivar cada cifra.

El interés del artefacto es metodológico: documenta un mecanismo concreto (amplificación de norma en los enlaces entrenados, hasta ~20×, con normas de condicionamiento de 1.792 frente a ~1,4 de los embeddings reales) que explica la divergencia entre una pérdida de entrenamiento que desciende y una generación en bucle abierto que colapsa. No es un modelo desplegable, sino evidencia reproducible sobre un fallo de arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline multiagente con enlaces latentes (RecursiveLink, MLP residual y `outer_ln_res_adapter`); agentes transformer subyacentes: Qwen3-1.7B, Llama-3.2-1B-Instruct, Qwen2.5-Math-1.5B |
| Parámetros totales | No disponible como modelo único; los agentes suman aproximadamente 4,2B parámetros (1,7B + 1,2B + 1,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (el repositorio de 3,0 GB contiene resultados y artefactos de reproducción, no pesos publicados como modelo) |

## Arquitectura y entrenamiento

El sistema reproduce un bucle Planner→Critic→Solver con cierre `solver→planner` y m=16 pasos latentes por agente y ronda, en rondas r∈{1,3}. Los módulos RecursiveLink se entrenan con 300 muestras de s1K-1.1 mediante un bucle interno (similitud coseno contra embeddings objetivo) y un bucle externo (entropía cruzada con teacher forcing sobre respuestas correctas, acumulación de gradiente 4, AdamW con lr 5e-4 y scheduler coseno). La evaluación usa los primeros 100 problemas de MATH500 con semilla 0, muestreo del protocolo del artículo (T=0,6, top-p 0,95) y un límite de 2.000 tokens en la generación final, sobre una GPU A10G por trabajo.

La innovación del informe es el diagnóstico del fallo: una auditoría de magnitudes (`smoke_iso.py`) detecta que los enlaces entrenados entran en un régimen de amplificación de ~20×, con normas de condicionamiento de hasta 1.792 (critic→solver) y 932 (planner→critic), frente a ~60–150 en enlaces inicializados aleatoriamente y ~1,4 en embeddings reales. Aplicar una penalización hinge que fija ‖cond‖/‖H_src‖ ≤ 2 devuelve las normas a un rango saludable (máximo 344/290) sin recuperar la precisión, lo que los tests de celda (`smoke_agents.py`, cruce {random, trained} × {sampling, greedy}) atribuyen a un daño direccional: las proyecciones aleatorias de rango completo decodifican texto coherente, mientras que cualquier proyección entrenada atrapa al agente en estados atractores degenerados.

## Capacidades

- Reproducción verificable de un experimento de investigación con predicciones por problema en `results_*.json`.
- Comparación controlada entre comunicación latente y comunicación en texto bajo el mismo bucle de agentes.
- Auditoría de magnitudes de activaciones y de condicionamiento en módulos de enlace.
- Tests de celda para aislar efectos de magnitud frente a efectos direccionales.
- Evaluación con dos variantes de arquitectura de enlace: MLP residual del texto del artículo y `outer_ln_res_adapter` del código de los autores.
- Ejecución de referencia del protocolo de muestreo del artículo (T=0,6, top-p 0,95, semilla 0).
- No incluye pesos de modelo publicados ni pipeline de inferencia listo para uso.

## Casos de uso

- Verificación de resultados publicados: reejecutar el bucle con los JSON de resultados del repositorio para contrastar cada cifra del informe antes de citarlo.
- Diseño de experimentos de ablación: reutilizar el esquema de celda {random, trained} × {sampling, greedy} para aislar si un fallo proviene de la magnitud o de la dirección de una proyección aprendida.
- Auditoría de módulos de enlace en arquitecturas multiagente: aplicar el script de auditoría de normas a cualquier implementación de enlaces latentes antes de dar por bueno un resultado de precisión.
- Diagnóstico de disociación pérdida/generación: usar el caso documentado (CE de 1,42 a 1,20 con precisión de 0,0) como referencia al depurar pipelines con teacher forcing.
- Reproducción a bajo coste: el diseño con 300 muestras de entrenamiento y 100 problemas de evaluación cabe en una sola A10G, lo que sirve como plantilla para validaciones rápidas de artículos.
- Formación y revisión metodológica: material de estudio sobre falsificación de afirmaciones y sobre la diferencia entre reproducir la dirección de un efecto (los tokens) y reproducir su magnitud (la precisión).

## Benchmarks y rendimiento

Resultados del informe sobre los primeros 100 problemas de MATH500 (precisión, tokens de texto por problema y tiempo de pared):

| Sistema | r | Precisión | Tokens/problema | Tiempo (s) |
|---|---|---|---|---|
| Recursive-TextMAS (baseline) | 1 | 0,550 | 1.302 | 625 |
| Recursive-TextMAS (baseline) | 3 | 0,510 | 3.765 | 1.821 |
| RecursiveMAS, enlaces entrenados (MLP del texto) | 1 | 0,000 | 1.856 | 581 |
| RecursiveMAS, enlaces entrenados (MLP del texto) | 3 | 0,000 | 1.799 | 617 |
| RecursiveMAS, enlaces entrenados + regularización hinge de norma | 3 | 0,000 | 1.799 | 617 |
| RecursiveMAS, enlaces `outer_ln_res_adapter` del código de los autores | 1 | 0,000 | 1.871 | 609 |
| RecursiveMAS, enlaces `outer_ln_res_adapter` del código de los autores | 3 | 0,000 | 1.979 | 648 |
| RecursiveMAS, enlaces con inicialización aleatoria (control) | 1 | 0,360 | 773 | 595 |
| RecursiveMAS, enlaces con inicialización aleatoria (control) | 3 | 0,340 | 874 | 636 |

Frente al criterio de falsificación en r=3: la mejor celda latente (34,0 %) queda 17 puntos por debajo de TextMAS (51,0 %), no 4 por encima, mientras que la eficiencia de tokens se reproduce en dirección (874 frente a 3.765 tokens por problema, 4,3× menos, comparable al 5,9× del artículo).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con tres agentes de clase 1–1,7B en precisión de entrenamiento, el informe indica una GPU A10G por trabajo (24 GB), suficiente para el trío y los módulos de enlace.
- GPU recomendadas: A10G (la usada en todos los experimentos); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se reporta; por tamaño de los agentes, es plausible en tarjetas de 24 GB, pero no está verificado en el informe.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; la ejecución se realiza mediante los scripts del repositorio.
- Latencia y throughput: tiempos de pared por ejecución de 581–1.821 s para 100 problemas según configuración, con decodificación por lotes.

## Comparativa con modelos similares

| Sistema | Enfoque | Precisión (r=3, MATH500-100) | Tokens/problema | Licencia |
|---|---|---|---|---|
| Recursive-TextMAS (baseline del informe) | Comunicación en texto entre agentes | 0,510 | 3.765 | apache-2.0 (artefacto) |
| RecursiveMAS, enlaces entrenados | Comunicación latente | 0,000 | 1.799–1.979 | apache-2.0 (artefacto) |
| RecursiveMAS, enlaces aleatorios (control) | Comunicación latente sin entrenar | 0,340 | 874 | apache-2.0 (artefacto) |
| RecursiveMAS del artículo original | Comunicación latente | 0,778 (reportado) | 519 (reportado) | no disponible |

No se dispone de comparación con modelos de lenguaje convencionales de la misma categoría, ya que el artefacto no es un modelo sino un informe de reproducción.

## Limitaciones y advertencias

- No es un modelo desplegable: no se publican pesos ni pipeline de inferencia; el repositorio contiene resultados y artefactos de reproducción.
- La escala es deliberadamente reducida (agentes de clase 1B, 300 muestras de entrenamiento, 100 problemas), por lo que la falsificación se establece "a esta escala" y no necesariamente en la escala del artículo.
- La conclusión de falsificación es del autor del repositorio y no ha pasado por revisión por pares en la información disponible.
- Los resultados con enlaces entrenados son de precisión 0,000, lo que impide extraer conclusiones graduadas sobre la calidad del pipeline latente.
- El idioma y la cobertura multilingüe no están documentados.
- Riesgo de alucinación no evaluado; el informe se centra en precisión sobre MATH500.
- La licencia apache-2.0 se aplica al artefacto de reproducción; el uso comercial de los modelos subyacentes depende de sus propias licencias (Llama-3.2 requiere aceptar la licencia de Meta, aunque se use el espejo `unsloth/Llama-3.2-1B-Instruct`).
- Cualquier reutilización de las cifras debe hacerse contra los JSON de resultados incluidos, dado que el informe no ha sido replicado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jomasego/recmas-repro-2604.25917
- Artículo reproducido (arXiv 2604.25917v2): https://arxiv.org/abs/2604.25917v2
- Tarjeta de la tarea del reto: https://huggingface.co/Neurips-2026-MLIntern-Repro/papers
- Ejecución del experimento en ML Intern: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20r%3D3%20MATH500%20comparison%20of%20RecursiveMAS%20vs%20Recursive-TextMAS%20on%20jomasego%2Frecmas-repro-2604.25917
- Modelo crítico (espejo sin gating): https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
