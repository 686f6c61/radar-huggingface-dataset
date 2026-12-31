# 0atxl/inkling-selfspec-v2-p1

## Resumen

inkling-selfspec-v2-p1 es un adaptador LoRA de decodificación especulativa (self-speculative decoding) desarrollado por el usuario 0atxl sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo independiente: los pesos base permanecen congelados y el adaptador se emplea exclusivamente como "draft model" para proponer tokens que el modelo base verifica, acelerando así la generación. El adaptador se ha entrenado con self-distillation por forward-KL sobre un conjunto de trazas verificadas por un "grader", partiendo de un adaptador previo público.

La pieza técnica central es un LoRA de rango 64 ("one-loop") que reduce la divergencia KL en held-out de 0,3546 a 0,1360 tras 2.460 pasos de entrenamiento. En la evaluación bloqueada sobre 200 items (`exact_graph_2`), el sistema obtiene 66/200 aciertos con una aceleración de 3,849x y una identidad de secuencia del 91,00%, con un delta de +0,50 puntos porcentuales frente a la referencia.

Su relevancia es acotada pero concreta: demuestra que un adaptador ligero (0,2 GB en el repositorio, licencia Apache 2.0) puede recortar la brecha distribucional entre un borrador y el modelo objetivo, mejorando el rendimiento práctico de la decodificación especulativa sobre hardware H200 sin modificar los pesos del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer base `thinkingmachines/Inkling-2-Mini`; uso como draft en decodificación especulativa |
| Parametros totales | No disponible (adaptador LoRA con rango 64; tamano de repo 0,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft); repo de 0,2 GB |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA de una sola pasada ("one-loop") con rango `r=64` acoplado al modelo congelado `thinkingmachines/Inkling-2-Mini`. El adaptador se entrena para funcionar como borrador en un esquema de self-speculative decoding: genera secuencias candidatas que el modelo base valida, de modo que el coste añadido del borrador sea mínimo en comparación con el ahorro de pasos de verificación.

El entrenamiento parte del adaptador público previo y continúa mediante self-distillation por forward-KL sobre un conjunto escalado de trazas verificadas por un grader. El proceso consta de 2.460 pasos y reduce la KL en held-out de 0,3546 a 0,1360 (reducción del 61,6%). La revisión de pesos indicada en la model card es `c47e5b44c7c6ee426377b3288a88aceb659393ea`. Como innovación destacable, el autor reporta concordancia exacta del primer token frente a la versión stock en `cal_50`: 50/50 (100,00%) tanto en `exact_graph_2` como en `exact_graph_3`.

## Capacidades

- Generación de secuencias candidatas como modelo borrador en decodificación especulativa, verificadas posteriormente por el modelo base.
- Reducción de la divergencia distribucional frente al modelo objetivo (KL held-out 0,1360), mejorando la tasa de aceptación de tokens propuestos.
- Concordancia exacta del primer token con la versión stock en el conjunto `cal_50` (100% en las dos configuraciones evaluadas).
- Integración como adaptador PEFT (peft/safetensors) sobre `thinkingmachines/Inkling-2-Mini`; pesos base congelados.
- No soporta tool calling, agentes, visión, audio ni thinking mode por sí solo: hereda únicamente lo que ofrezca el modelo base, no documentado en la información disponible.
- Capacidades multilingües no disponibles.

## Casos de uso

- Aceleración de inferencia en producción: el adaptador se carga sobre el modelo base como borrador para decodificación especulativa, reduciendo pasos de verificación con una aceleración medida de 3,849x en `exact_graph_2`.
- Servido con hardware de alto rendimiento: las mediciones emparejadas con H200 documentadas en RESULTS.md permiten estimar el beneficio real de throughput en despliegues de datacenter.
- Experimentación en self-speculative decoding: sirve como punto de partida reproducible para investigadores que quieran comparar políticas de borrador y tasas de aceptación con `exact_graph_2` y `exact_graph_3` como referencias.
- Benchmarking de adaptadores PEFT: el repositorio (0,2 GB) permite probar la carga de LoRA r=64 sobre Inkling-2-Mini en pipelines PEFT sin tocar los pesos principales.
- Auditoría de divergencias: el autor publica análisis de forenses de divergencia; el adaptador puede reutilizarse para reproducir y extender esos estudios de concordancia de tokens.
- Base para refinamiento con nuevos conjuntos de trazas: al ser Apache 2.0 y de tamaño reducido, es adecuado como adaptador inicial para nuevos ciclos de distillation por forward-KL sobre otros dominios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL en held-out (antes → despues) | 0,3546 → 0,1360 (2.460 pasos) |
| Concordancia exacta primer token vs stock, `exact_graph_2` (`cal_50`) | 50/50 (100,00%) |
| Concordancia exacta primer token vs stock, `exact_graph_3` (`cal_50`) | 50/50 (100,00%) |
| Resultado bloqueado `exact_graph_2` (200 items) | 66/200 correctos, 3,849x de aceleración, delta +0,50 pp, identidad de secuencia 91,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aclara que las cifras son mediciones y no una garantía de exactitud de secuencia. Además, advierte que una traza de train2 (`py2-mbpp_val-14`) duplicaba el item de test `python-51`; se reportan tanto la replicación original de 200 items como la sensibilidad emparejada limpia con n=199, y se indica que no fue un refit limpio ni un holdout independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB, pero la memoria total depende del modelo base `Inkling-2-Mini`, cuyas dimensiones no se indican.
- GPU recomendadas: el autor publica mediciones emparejadas en H200; no constan recomendaciones para A100, H100 u otras.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga como adaptador PEFT (librería `peft`, formato safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: aceleración reportada de 3,849x en `exact_graph_2`; no se dan valores absolutos de latencia ni tokens/segundo.

## Comparativa con modelos similares

| Modelo | Adaptador | Base | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| inkling-selfspec-v2-p1 | LoRA r=64 | Inkling-2-Mini | No disponible | Aceleración 3,849x, 66/200 correctos en `exact_graph_2` | Apache 2.0 |
| Adaptador previo público de 0atxl | LoRA (rango no indicado) | Inkling-2-Mini | No disponible | KL held-out 0,3546 (punto de partida) | No disponible |
| Modelo stock Inkling-2-Mini | N/A | Inkling-2-Mini | No disponible | Referencia de concordancia (50/50 en `cal_50`) | No disponible |

No hay comparativas con adaptadores de terceros por la ausencia de modelos equivalentes en la información disponible.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: su rendimiento depende del modelo base `Inkling-2-Mini` y del esquema de verificación especulativa; sin ese pipeline no tiene utilidad directa.
- Sesgos conocidos: no documentados; al heredar los datos y pesos del modelo base, arrastra sus sesgos.
- Riesgo de alucinación: el borrador puede proponer tokens incorrectos; la calidad final la determina el verificador, y el autor no garantiza exactitud de secuencia (identidad reportada del 91,00%).
- Integridad del conjunto de evaluación: una traza de train2 (`py2-mbpp_val-14`) duplicaba el item de test `python-51`; los resultados no provienen de un refit limpio ni de un holdout independiente.
- Ausencia de benchmarks estándar: no hay resultados en MMLU, HumanEval ni GSM8K que permitan comparar la calidad intrínseca del modelo base.
- Los idiomas soportados, la longitud de contexto y los tipos de cuantización son datos no disponibles, lo que limita la evaluación para producción.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0), lo que reduce la señal de validación comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las restricciones del modelo base y de las trazas de entrenamiento, no documentadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/0atxl/inkling-selfspec-v2-p1
- Resultados y forenses de divergencia: https://huggingface.co/datasets/0atxl/inkling-selfspec-v2-evals/blob/main/RESULTS.md
- Modelo base: `thinkingmachines/Inkling-2-Mini` (referencia indicada en los tags y la model card; no se proporciona URL directa en la información disponible)
