# kanekiii/legalsenn-scotus

## Resumen

LegalSENN es un modelo de clasificación de documentos jurídicos desarrollado por Nikolaos Roufas, Matteo Marinacci, Andreas Kanavos y Massimo Mecella, y publicado en *Discover Artificial Intelligence* (2026). Se construye sobre `nlpaueb/legal-bert-base-uncased` y añade una cabeza inspirada en las Self-Explaining Neural Networks (SENN) que descompone cada predicción en efectos aditivos por concepto. Clasifica opiniones del Tribunal Supremo de EE. UU. en las 13 áreas temáticas del conjunto LexGLUE-SCOTUS.

El interés del modelo es la explicabilidad estructural: la capa de decisión es lineal sobre 16 activaciones de concepto multiplicadas por 16 puntuaciones de relevancia, de modo que cada logit se reconstruye exactamente como suma de contribuciones por concepto más un sesgo. El propio autor advierte que estos conceptos son coordenadas latentes aprendidas sin significado humano asignado y que no se observó mejora de fidelidad a nivel de entrada frente a métodos post-hoc como LIME o KernelSHAP.

Con 110,1 millones de parámetros (0,62 M en la cabeza), ventana de 512 tokens y licencia CC BY-SA 4.0, es un modelo de investigación pequeño, monolingüe en inglés y orientado a un único conjunto de datos. No está pensado como asistente jurídico general ni como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Legal-BERT base) con cabeza SENN de concepto × relevancia |
| Parametros totales | 110.097.661 (cabeza: 0,62 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens WordPiece ([CLS] + 510 tokens + [SEP]) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en float32/bf16) |
| Idiomas soportados | Inglés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (checkpoint PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de la representación `[CLS]` de Legal-BERT (con dropout 0,1) y aplica dos ramas lineales: una capa de conceptos que produce K = 16 activaciones latentes y una red de relevancia de una capa oculta con activación ReLU que genera 16 puntuaciones. Las contribuciones se obtienen multiplicando ambas (concepto × relevancia) y los logits finales son una transformación lineal de esas contribuciones, lo que garantiza la descomposición aditiva exacta `logit_y = Σ_i effect_i(x, y) + b_y`. Sigue la forma aditiva de SENN (Alvarez-Melis y Jaakkola, 2018) pero sin sus regularizadores de robustez ni de reconstrucción de conceptos.

El encoder se ajusta de extremo a extremo con AdamW (lr 2e-5, weight decay 0,01, batch 16, hasta 10 épocas, early stopping con paciencia 3 sobre Macro-F1 de validación, autocast bf16) en una NVIDIA RTX 5000 Ada. K = 16 y L = 512 se seleccionaron únicamente sobre Macro-F1 de validación. El checkpoint publicado corresponde a la semilla 13, la primera de las semillas preespecificadas (13, 21, 42, 87, 100), no elegida por su puntuación en test. Los pesos son el checkpoint original convertido a safetensors sin reentrenamiento.

## Capacidades

- Clasificación de textos jurídicos largos (hasta 512 tokens) en 13 áreas temáticas de SCOTUS.
- Explicabilidad estructural: cada predicción se descompone exactamente en 16 efectos por concepto más un sesgo.
- Identificación de concentración de efectos: en el conjunto de test, los 6 conceptos principales acumulan el 82,4 % ± 5,6 % de la masa de efecto absoluta.
- Reproducibilidad verificada: logits y contribuciones idénticos en float32 entre el paquete publicado y el código original del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Clasificación automática de jurisprudencia del Tribunal Supremo: etiquetar opiniones en una de las 13 áreas temáticas para alimentar índices y sistemas de búsqueda jurídica, aprovechando la ventana de 512 tokens y el ajuste específico sobre SCOTUS.
- Investigación en explicabilidad: estudiar la descomposición aditiva por concepto como línea base frente a LIME o KernelSHAP en tareas de clasificación legal, dado que el modelo expone efectos por concepto de forma nativa.
- Auditoría de modelos jurídicos: analizar qué conceptos latentes concentran la masa de efecto en cada predicción para detectar dependencias espurias antes de desplegar un clasificador en producción.
- Enrutamiento documental en despachos y juzgados: derivar escritos y resoluciones a la unidad especializada correspondiente según el área temática predicha, con revisión humana posterior.
- Construcción de conjuntos de datos etiquetados: usar el modelo como preetiquetador en corpus de jurisprudencia estadounidense y validar manualmente las clases con mayor F1 (Criminal Procedure 0,869, First Amendment 0,844, Federal Taxation 0,829).
- Docencia e investigación en NLP jurídico: reproducir el experimento completo del artículo con el checkpoint publicado, comparando la variante con y sin red de relevancia sobre Macro-F1.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de LexGLUE-SCOTUS (no verificados de forma independiente):

| Modelo (512 tokens) | Accuracy | Macro-F1 |
|---|---|---|
| Legal-BERT (cabeza lineal) | 0,7336 ± 0,0071 | 0,6192 ± 0,0197 |
| Capa de conceptos sin red de relevancia (K=16) | 0,7387 ± 0,0066 | 0,6196 ± 0,0107 |
| LegalSENN (K=16) | 0,7354 ± 0,0037 | 0,6025 ± 0,0121 |
| Legal-BERT jerárquico (referencia de documento largo) | n/a | 0,6722 ± 0,0133 |

Este checkpoint concreto (semilla 13) obtiene accuracy 0,7357 y Macro-F1 0,6122 en test (inferencia bf16 en entrenamiento; float32 da Macro-F1 0,6133). Las diferencias pareadas de Macro-F1 entre los tres modelos planos no son estadísticamente significativas.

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

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en float32 (110 M de parámetros) y menos de 0,5 GB en bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se hizo en una NVIDIA RTX 5000 Ada con bf16.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers>=4.40` y safetensors mediante el módulo `modeling_legalsenn.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (SCOTUS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LegalSENN (este checkpoint) | 110,1 M | 512 | 0,6122 | CC BY-SA 4.0 | Hugging Face |
| Legal-BERT (cabeza lineal) | ~110 M | 512 | 0,6192 ± 0,0197 | CC BY-SA 4.0 | Hugging Face |
| Legal-BERT jerárquico | no disponible | documento largo | 0,6722 ± 0,0133 | no disponible | no disponible |

Las tres variantes planas no presentan diferencias significativas de Macro-F1; el valor diferencial de LegalSENN es la descomposición exacta por concepto, no la precisión.

## Limitaciones y advertencias

- Los 16 conceptos son coordenadas latentes aprendidas sin significado humano asignado; el artículo no demuestra que sean semánticamente interpretables.
- El artículo no encuentra beneficio de fidelidad a nivel de entrada por la red de relevancia; LIME y KernelSHAP obtienen mejor comprehensiveness y sufficiency que las justificaciones basadas en conceptos.
- Los efectos por concepto describen cómo combinó sus características internas el modelo, no constituyen razones jurídicas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: clases con soporte bajo (Miscellaneous 0,000; Interstate Relations 0,381; Federalism 0,467) son poco fiables.
- Solo inglés y solo dominio SCOTUS; no se ha evaluado en otras jurisdicciones ni en textos jurídicos de otros países.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir igual, lo que puede obligar a licenciar obras derivadas bajo la misma licencia.
- Requiere cargar código personalizado (`modeling_legalsenn.py`) fuera de `transformers`, lo que complica el despliegue estándar y la integración con servidores de inferencia convencionales.
- El checkpoint es una única semilla de cinco; la variabilidad entre semillas de Macro-F1 es de ± 0,0121, superior a la diferencia con Legal-BERT.
- Resultados no verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanekiii/legalsenn-scotus
- Código: https://github.com/NikolasRoufas/LegalSENN
- Artículo: https://doi.org/10.1007/s44163-026-02932-3
- Modelo base: https://huggingface.co/nlpaueb/legal-bert-base-uncased
- Dataset: https://huggingface.co/datasets/coastalcph/lex_glue
