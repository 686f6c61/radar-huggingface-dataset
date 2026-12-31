# BurnyCoder/collider-ml-t1-c2-top-pfn-s42

## Resumen

C2 (prior, adapted here) es un modelo de clasificación de jets de colisiones de alta energía desarrollado por Libor "Burny" Burian (Hypercurious Lab) como línea base dentro de un estudio de simulación de aprendizaje automático para física de partículas. Adapta la Particle Flow Network (PFN) de Komiske, Metodiev y Thaler para la tarea de jet tagging sobre el Top Tagging Reference Dataset (Zenodo), distinguiendo jets de QCD (clase 0) de jets de top hadrónico (clase 1) a partir de hasta 128 constituyentes por jet.

La arquitectura sigue el esquema de red por partícula, suma enmascarada y red a nivel de jet, con anchuras por partícula [100, 100, 128] y lectura [100, 100, 100], totalizando 57.130 parámetros entrenables. Se entrenó en FP32 con entropía cruzada, AdamW a 0,001 con decay 0,0001, semilla 42, warmup lineal de 1.000 pasos y planificación coseno hasta 30.000 pasos, alcanzando un AUC de 0,970768 en validación completa. Es relevante como referencia reproducible y de bajo coste computacional (0,193 h de entrenamiento, pico de memoria de 0,099 GiB) para comparar frente a modelos más complejos como L-GATr-slim o variantes propias del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Particle Flow Network (red por partícula con suma enmascarada + red a nivel de jet) |
| Parámetros totales | 57.130 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (máximo 128 partículas por jet) |
| Tipos de cuantizacion | No disponible (pesos FP32) |
| Idiomas soportados | No disponible (modelo numérico, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (estado guardado); tamaño del repo 0,0 GB según Hugging Face |

## Arquitectura y entrenamiento

El modelo adapta la Particle Flow Network de Komiske, Metodiev y Thaler (arXiv:1810.05165), un esquema con invariancia de orden para conjuntos de partículas: cada constituyente pasa por una red per-particle de anchuras [100, 100, 128], sus representaciones se combinan mediante una suma con máscara y el resultado se procesa en una red de lectura de anchuras [100, 100, 100] para emitir una puntuación a nivel de jet. Los inputs derivan de los cuadrimomentos de los constituyentes del Top Tagging Reference Dataset, con un máximo de 128 partículas por jet.

El entrenamiento se realizó con entropía cruzada en FP32, semilla 42, AdamW con tasa 0,001 y decay 0,0001, microbatch 256 × 1 lotes acumulados, warmup lineal sobre 1.000 actualizaciones y planificación coseno prevista para 30.000 pasos. La validación se ejecutó cada 3.000 pasos sobre los primeros 102.400 jets de validación y se seleccionó el paso 30.000 (último guardado). Tiempo de entrenamiento registrado: 695,44 s; pico de asignación PyTorch: 0,099 GiB. No se emplearon RLHF ni DPO (no aplica a un clasificador supervisado).

## Capacidades

- Clasificación binaria de jets: QCD (0) frente a top hadrónico (1).
- Procesamiento de conjuntos de hasta 128 partículas por jet con invariancia de orden.
- Operación sobre características derivadas de cuadrimomentos de los constituyentes.
- Inferencia de muy bajo coste computacional (modelo de 57.130 parámetros, FP32).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en física experimental: servir como línea base reproducible (semilla fija, pesos y registros públicos) para comparar arquitecturas de jet tagging en estudios de ablación.
- Docencia y reproducibilidad: ejemplo didáctico de PFN con 57.130 parámetros que se entrena en menos de 700 s y 0,1 GiB de pico de memoria, adecuado para demostrar invariancia de orden en conjuntos de partículas.
- Pipeline de selección de eventos en prototipos: el modelo puede ejecutarse en CPU o GPU consumer para filtrar jets de top en análisis de bajo presupuesto computacional, dada su latencia mínima y su tamaño de 0,0 GB.
- Control de calidad de datasets: emplear sus métricas (AUC 0,970768 en validación completa) como referencia para detectar fugas de datos entre particiones, tal como documenta el propio autor con la superposición train/test.
- Estudio de calibración probabilística: sus valores de ECE y ECE(T) (0,001463 y 0,001336 en test) permiten comparar técnicas de calibración frente a modelos de mayor capacidad.
- Integración en marcos de entrenamiento PyTorch personalizados: los pesos en formato nativo permiten reutilizar el backbone como extractor inicial en tareas relacionadas de clasificación de jets.

## Benchmarks y rendimiento

Resultados comparativos en el conjunto de test completo de Top Tagging. Negrita indica el mejor valor observado; las diferencias restan el modelo de la derecha al de la izquierda (pp = puntos porcentuales).

| Métrica | M2v3 (del autor) | C2 (este modelo) | Izquierda − derecha | Rango emparejado 95% | Favorece a |
|---|---:|---:|---:|---:|---:|
| Accuracy ↑ | **94,295 %** | 91,698 % | +2,597 pp | [+2,526, +2,672] pp | M2v3 |
| AUC ↑ | **0,987298** | 0,971725 | +0,015573 | [+0,015255, +0,015904] | M2v3 |
| NLL ↓ | **0,142859** | 0,204104 | −0,061244 | [−0,062341, −0,060123] | M2v3 |
| NLL(T) ↓ | **0,141886** | 0,204073 | −0,062187 | [−0,063213, −0,061135] | M2v3 |
| R50 ↑ | **573,62** | 94,80 | +478,82 | [+421,60, +543,73] | M2v3 |
| R30 ↑ | **2347,84** | 302,72 | +2045,12 | [+1640,82, +2671,96] | M2v3 |
| Brier ↓ | **0,042175** | 0,061356 | −0,019180 | [−0,019527, −0,018816] | M2v3 |
| ECE ↓ | 0,007588 | **0,001463** | +0,006125 | [+0,005205, +0,006512] | Descriptivo |
| ECE(T) ↓ | 0,001435 | **0,001336** | +0,000099 | [−0,000828, +0,000887] | Descriptivo |
| Tiempo de entrenamiento ↓ | 6,573 h | **0,193 h** | +6,380 h | — | Descriptivo |

La model card menciona también una evaluación filtrada por superposición con entrenamiento (396.909 jets de 404.000 tras excluir coincidencias), pero los valores numéricos de esa tabla no aparecen completos en la información disponible. El autor indica que C2 obtiene menor accuracy y AUC y mayor log loss que B1 (prior) y B2 (prior, widened here); no se dispone de las cifras desglosadas de esas comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (57.130 parámetros × 4 bytes ≈ 0,23 MB), según el tamaño del modelo.
- Pico de memoria registrado durante entrenamiento: 0,099 GiB asignados por PyTorch.
- GPU recomendadas: cualquiera con soporte PyTorch; resulta trivial en CPU. No se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer (y en CPU) por su tamaño reducido.
- Opciones de despliegue: PyTorch nativo (formato del repositorio). No se documentan conversiones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador no generativo.
- Latencia y throughput: no disponibles de forma explícita; el autor registra 695,44 s de entrenamiento completo y 0,193 h de tiempo de entrenamiento en la comparativa, sin cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento en test | Licencia |
|---|---|---|---|---|---|
| C2 (este modelo, PFN adaptada) | PFN local (adaptación) | 57.130 | Hasta 128 partículas por jet | Accuracy 91,698 %; AUC 0,971725; NLL 0,204104 | MIT |
| M2v3 (del mismo autor) | Modelo extendido con acoplamiento escalar–vector y sesgo de pares en reposo | No disponible | Hasta 128 partículas por jet | Accuracy 94,295 %; AUC 0,987298; NLL 0,142859 | No disponible |
| L-GATr-slim (Petitjean et al., arXiv:2512.17011) | Modelo de atención gauge | No disponible | No disponible | No disponible en la información proporcionada | No disponible |
| B1 / B2 (prior, del mismo autor) | Backbone previo y versión ensanchada | No disponible | Hasta 128 partículas por jet | C2 obtiene menor accuracy y AUC y mayor log loss que B1 y B2 (cifras no desglosadas) | No disponible |

La comparativa directa con L-GATr-slim no incluye valores numéricos en la información disponible; el autor únicamente cita el trabajo como referencia y aclara que su implementación no es una reproducción exacta del PFN original.

## Limitaciones y advertencias

- Rendimiento inferior a las alternativas del propio autor: menor accuracy y AUC y mayor log loss que B1 y B2, así como frente a M2v3, con diferencias que en M2v3 son estadísticamente significativas según los rangos emparejados.
- No es una reproducción exacta del PFN publicado ni una cota inferior: arquitectura, representación de datos, optimizador y presupuesto de actualizaciones difieren del trabajo original.
- Los resultados proceden de un único checkpoint seleccionado y de un único estudio exploratorio; el autor declara explícitamente que no se deduce ningún efecto arquitectónico confirmado ni sensibilidad a detectores reales, ni generalización a otras semillas de entrenamiento.
- Superposición de datos: de 404.000 jets de test, 4.727 coinciden con inputs de entrenamiento; el filtrado adicional deja 396.909 jets. El filtrado no puede revertir el entrenamiento ni la selección del checkpoint realizados originalmente.
- El estudio original encontró inputs repetidos entre particiones de Top y falló un control de etiquetas barajadas, lo que afecta a la validez de los resultados absolutos.
- Solo entrenado y evaluado en el Top Tagging Reference Dataset con 128 partículas por jet; aplicabilidad a otros conjuntos o detectores no está demostrada.
- No hay datos sobre sesgos, idiomas ni alucinaciones porque el modelo no es de lenguaje; su salida es una puntuación binaria.
- Licencia MIT: permite uso comercial y modificación siempre que se conserve el aviso de copyright y permiso, sin garantía.
- En la model card se indica que C2 tiene mayor tiempo de entrenamiento (0,193 h) que M2v3 (6,573 h), aunque el autor señala que M2v2 y M2v3 reiniciaron a mitad de pasada y que B1 y B2 corrieron de forma continua, por lo que presupuestos iguales no implican la misma distribución de visitas a filas.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-c2-top-pfn-s42
- Repositorio del proyecto (Track 1): https://github.com/BurnyCoder/collider-physics-machine-learning
- Paper del estudio: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/paper.pdf
- Colección del proyecto en Hugging Face: https://huggingface.co/collections/BurnyCoder/collider-physics-ml-hillclimbing-6b25bf1f4b1e9e2b626037fb
- Resultados interactivos: https://burnycoder.github.io/collider-physics-machine-learning/
- Top Tagging Reference Dataset: https://zenodo.org/records/2603256
- Definiciones de entradas y particiones: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/datasets.md
- Detalles de arquitectura: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/docs/architecture.md
- Registro de entrenamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/t1_c2_top_pfn_s42.json
- Logs y checkpoint identifiers: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/results/_provenance.json
- Revisión independiente: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/independent-review.md
- Registros de entrenamiento (revisión): https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/training-records.md
- Comparaciones emparejadas: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/direct-comparisons.md
- Exclusión estricta por solapamiento: https://github.com/BurnyCoder/collider-physics-machine-learning/blob/main/reports/reviews/top-source-overlap.md
- Paper L-GATr (Petitjean et al.): https://arxiv.org/abs/2512.17011
- Paper Particle Flow Network (Komiske, Metodiev y Thaler): https://arxiv.org/abs/1810.05165
