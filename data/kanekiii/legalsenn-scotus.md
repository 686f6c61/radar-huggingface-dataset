# kanekiii/legalsenn-scotus

## Resumen

LegalSENN es un modelo de clasificación de documentos legales desarrollado por Nikolaos Roufas, Matteo Marinacci, Andreas Kanavos y Massimo Mecella, publicado en la revista *Discover Artificial Intelligence* (2026). Se construye sobre el encoder `nlpaueb/legal-bert-base-uncased` y añade una cabeza inspirada en las Self-Explaining Neural Networks (SENN) que descompone la predicción en contribuciones aditivas por concepto. Clasifica opiniones del Tribunal Supremo de EE. UU. en las 13 áreas temáticas del conjunto LexGLUE-SCOTUS.

El modelo tiene 110,1 millones de parámetros (0,62 M en la cabeza) y una ventana de 512 tokens WordPiece. Su interés radica en que la decisión final se descompone de forma exacta en efectos por concepto (`logit_y = Σ_i effect_i(x, y) + b_y`), lo que permite inspeccionar qué coordenadas latentes contribuyen a cada predicción. No obstante, el propio autor advierte que los 16 conceptos son coordenadas latentes aprendidas sin significado humano asignado, y que el paper no demuestra superioridad de fidelidad frente a métodos post-hoc como LIME o KernelSHAP.

El checkpoint publicado corresponde a la semilla 13 (la primera de las semillas preespecificadas 13, 21, 42, 87 y 100), convertido a `safetensors` sin reentrenamiento. En el split de test de LexGLUE-SCOTUS obtiene una precisión de 0,7357 y un Macro-F1 de 0,6122.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder Legal-BERT con cabeza SENN (capa de conceptos + red de relevancia) |
| Parametros totales | 110.097.661 (cabeza: 0,62 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens WordPiece |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo incluye tambien ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, ONNX (libreria PyTorch) |

## Arquitectura y entrenamiento

LegalSENN parte del encoder `nlpaueb/legal-bert-base-uncased` (commit `15b570cb`), afinado de extremo a extremo. Sobre la representación `[CLS]` con dropout 0,1 se aplican dos ramas: una capa de conceptos que proyecta a K = 16 activaciones latentes (`h(x) = W_c z(x) + b_c`) y una red de relevancia de dos capas con activación ReLU que produce K puntuaciones (`a(x) = W_2 ReLU(W_1 z(x) + b_1) + b_2`). Las contribuciones se calculan como el producto elemento a elemento `c(x) = h(x) ⊙ a(x)` y los logits como `W c(x) + b`. La arquitectura sigue la forma aditiva concepto × relevancia de las SENN de Alvarez-Melis y Jaakkola (2018), pero sin sus regularizadores de robustez ni de reconstrucción de conceptos.

El entrenamiento usó AdamW con tasa de aprendizaje 2e-5, weight decay 0,01, tamaño de lote 16, hasta 10 épocas con parada temprana (paciencia 3) sobre Macro-F1 de validación, autocast en bf16 y una única NVIDIA RTX 5000 Ada. Los hiperparámetros K = 16 y L = 512 se seleccionaron únicamente por Macro-F1 de validación. La validación de la release confirma que el modelo empaquetado y el código original producen logits idénticos en float32 (máx. |Δ| = 0,0), que la truncación reproduce la regla `[CLS]` + primeros 510 tokens + `[SEP]` en los 1.400 documentos de test, y que 1.398 de 1.400 predicciones en float32 coinciden con las de bf16 en entrenamiento (Macro-F1 0,6133, precisión 0,7357 en float32).

## Capacidades

- Clasificación de documentos legales en 13 áreas temáticas del Tribunal Supremo de EE. UU. (LexGLUE-SCOTUS).
- Descomposición exacta de la predicción en efectos aditivos por concepto: `logit_y = Σ_i effect_i(x, y) + b_y`.
- Explicabilidad basada en conceptos latentes (16 dimensiones) con puntuaciones de relevancia aprendidas.
- Procesamiento de textos en inglés de hasta 512 tokens WordPiece.
- Inferencia en float32 y bf16; pesos disponibles en safetensors y ONNX.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación automática de sentencias del Tribunal Supremo de EE. UU. por área temática: el modelo asigna una de las 13 categorías de LexGLUE-SCOTUS a cada opinión, con precisión de 0,7357 en test, adecuado para triaje documental en repositorios jurídicos.
- Análisis exploratorio de decisiones judiciales: la descomposición aditiva permite inspeccionar qué conceptos latentes empujan cada logit, útil para investigación académica sobre patrones de clasificación (con la cautela de que los conceptos no tienen significado humano asignado).
- Sistemas de recuperación y filtrado en bases de datos jurídicas: etiquetar automáticamente documentos por área temática para facilitar búsquedas facetadas, aprovechando la ventana de 512 tokens para fragmentos de opiniones.
- Auditoría de modelos de clasificación legal: comparar las contribuciones por concepto frente a métodos post-hoc (LIME, KernelSHAP) en estudios de fidelidad explicativa, ya que el paper reporta que estos últimos obtienen mayor comprehensiveness y sufficiency.
- Pipeline de enriquecimiento de metadatos en plataformas de jurisprudencia: integrar el modelo vía ONNX o PyTorch para añadir etiquetas temáticas a documentos nuevos de forma batch.
- Investigación en explicabilidad (XAI): servir como referencia reproducible de una arquitectura SENN aplicada a dominio legal, con checkpoint, código y demo interactiva publicados.
- Docencia y prototipado: el demo en navegador (Hugging Face Spaces) permite probar la descomposición de predicciones sin infraestructura local, adecuado para cursos de NLP jurídico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de LexGLUE-SCOTUS (config `scotus`, revisión `c23fdff1`). La tabla del paper reporta media ± desviación estándar muestral sobre cinco semillas:

| Modelo (512 tokens) | Accuracy | Macro-F1 |
|---|---|---|
| Legal-BERT (cabeza lineal) | 0,7336 ± 0,0071 | 0,6192 ± 0,0197 |
| Capa de conceptos sin red de relevancia (K=16) | 0,7387 ± 0,0066 | 0,6196 ± 0,0107 |
| LegalSENN (K=16) | 0,7354 ± 0,0037 | 0,6025 ± 0,0121 |
| Legal-BERT jerárquico (referencia de documentos largos) | n/a | 0,6722 ± 0,0133 |

Este checkpoint concreto (semilla 13) obtiene, según el model-index: Accuracy 0,7357 y Macro-F1 0,6122 (no verificados). Las diferencias pareadas de Macro-F1 entre los tres modelos planos no son estadísticamente significativas. En float32 sobre el test completo: Macro-F1 0,6133 y Accuracy 0,7357.

F1 por clase de este checkpoint:

| Área temática | F1 | Soporte | Área temática | F1 | Soporte |
|---|---|---|---|---|---|
| Criminal Procedure | 0,869 | 372 | Economic Activity | 0,744 | 260 |
| Civil Rights | 0,736 | 222 | Judicial Power | 0,574 | 200 |
| First Amendment | 0,844 | 88 | Federalism | 0,467 | 83 |
| Due Process | 0,560 | 51 | Interstate Relations | 0,381 | 15 |
| Privacy | 0,465 | 28 | Federal Taxation | 0,829 | 37 |
| Attorneys | 0,714 | 17 | Miscellaneous | 0,000 | 3 |
| Unions | 0,776 | 24 | | | |

Concentración de efectos: los 6 conceptos principales de los 16 concentran el 82,4 % ± 5,6 % de la masa absoluta de efectos en el test.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en float32 (110 M de parámetros, ~440 MB de pesos) y ~0,25-0,5 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna con ≥2 GB de VRAM (RTX 3060, RTX 4090) es suficiente; el entrenamiento se realizó en una NVIDIA RTX 5000 Ada.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers>=4.40` y `safetensors`, ONNX Runtime (el repo incluye pesos ONNX), Hugging Face Spaces (demo interactiva disponible). No se indica compatibilidad con vLLM, llama.cpp ni Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (SCOTUS, 512 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LegalSENN (este checkpoint) | 110,1 M | 512 | 0,6122 (0,6025 ± 0,0121 en 5 semillas) | CC-BY-SA-4.0 | Hugging Face, ONNX, demo |
| Legal-BERT (cabeza lineal) | ~110 M | 512 | 0,6192 ± 0,0197 | Apache-2.0 (modelo base) | Hugging Face |
| Legal-BERT con capa de conceptos sin red de relevancia | ~110 M | 512 | 0,6196 ± 0,0107 | CC-BY-SA-4.0 (variante del paper) | Código en GitHub del autor |
| Legal-BERT jerárquico (referencia de documentos largos) | no disponible | documentos largos | 0,6722 ± 0,0133 | no disponible | Código en GitHub del autor |

Las diferencias de Macro-F1 entre los tres modelos planos no son estadísticamente significativas según el paper; el modelo jerárquico para documentos largos sí obtiene un Macro-F1 superior.

## Limitaciones y advertencias

- Los 16 conceptos son coordenadas latentes aprendidas sin significado humano asignado; el paper no establece que sean semánticamente interpretables. No deben leerse los efectos por concepto como razones jurídicas.
- El paper no encuentra beneficio de fidelidad a nivel de entrada por parte de la red de relevancia; LIME y KernelSHAP obtienen mayor comprehensiveness y sufficiency que las justificaciones basadas en conceptos.
- La arquitectura omite los regularizadores de robustez y reconstrucción de conceptos de las SENN originales.
- Rendimiento bajo en clases con poco soporte: Federalism (F1 0,467, 83 ejemplos), Interstate Relations (0,381, 15), Privacy (0,465, 28) y Miscellaneous (0,000, 3).
- Ventana limitada a 512 tokens: los documentos más largos se truncan a `[CLS]` + primeros 510 tokens + `[SEP]`, perdiendo información; el modelo jerárquico del paper obtiene mejor Macro-F1 en documentos largos.
- Solo inglés; no hay soporte multilingüe.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir derivados bajo la misma licencia (copyleft).
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí hay riesgo de clasificaciones erróneas en clases minoritarias.
- Sesgos potenciales derivados del corpus de entrenamiento (opiniones del Tribunal Supremo de EE. UU.) y del modelo base Legal-BERT; no se documentan análisis de sesgo en la información disponible.
- El checkpoint publicado es una única semilla (13) de las cinco preespecificadas; la varianza entre semillas del Macro-F1 es de ±0,0121.
- Solo se publican métricas en el conjunto SCOTUS de LexGLUE; no hay evaluación en otros dominios legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanekiii/legalsenn-scotus
- Paper (open access): https://link.springer.com/article/10.1007/s44163-026-02932-3
- Código: https://github.com/NikolasRoufas/LegalSENN
- Demo interactiva: https://huggingface.co/spaces/kanekiii/legalsenn-explainer
- Modelo base: https://huggingface.co/nlpaueb/legal-bert-base-uncased
- Dataset: https://huggingface.co/datasets/coastalcph/lex_glue
