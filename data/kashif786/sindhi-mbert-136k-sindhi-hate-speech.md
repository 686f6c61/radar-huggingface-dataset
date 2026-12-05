# Kashif786/Sindhi-mBERT-136K-Sindhi-Hate-Speech

## Resumen

Sindhi-mBERT-136K-Sindhi-Hate-Speech es un clasificador jerárquico multi-tarea para la detección de discurso de odio en sindi escrito en escritura perso-árabe, desarrollado por el usuario Kashif786 y publicado en Hugging Face. El modelo se basa en un encoder BERT de 12 capas adaptado al sindi (backbone `Kashif786/sindhi-mbert-base-136k-cpt`, con preentrenamiento adicional continuado, o CPT, y un vocabulario extendido a 136.521 tokens de WordPiece) y está afinado sobre el dataset SiHSOLD-5K, compuesto por 5.000 muestras equilibradas de redes sociales y comentarios en sindi perso-árabe.

Resuelve un problema real y poco atendido: la moderación de contenido tóxico en sindi, un idioma de baja recursos para el que apenas existen herramientas de NLP. Su arquitectura jerárquica enmascarada combina dos cabezas: una detección binaria de toxicidad y una resolución condicional de seis clases que identifica la diana del ataque (individuo, institución, figura política, creador público, región u origen, o sin diana). Según los resultados publicados por el autor, alcanza un Macro-F1 de detección del 95,42 % (media de tres semillas) y de identificación de diana del 90,06 %, superando a mBERT base, DistilmBERT y a una variante destilada de 6 capas del propio autor, y compitiendo de cerca con XLM-RoBERTa base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT encoder de 12 capas con doble cabeza multi-tarea jerárquica (768 oculto, 12 cabezas de atención) |
| Parámetros totales | 190.895.624 (~191,5 M según model card) |
| Parámetros activos | no disponible (no es MoE; todos los parámetros están activos) |
| Longitud de contexto | 128 tokens (max_length usado en el entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Sindi (escritura perso-árabe) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), con módulo auxiliar modeling_sihsold.py |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas con dimensión oculta de 768 y 12 cabezas de atención, cuyo backbone (`Kashif786/sindhi-mbert-base-136k-cpt`) fue adaptado al sindi mediante preentrenamiento continuado (CPT) con un vocabulario extendido de 136.521 tokens de WordPiece, del cual 16.974 tokens son específicos del sindi perso-árabe. Esta extensión elimina los tokens UNK en los datos de test y reduce la fertilidad de tokens a 1,2504 tokens por palabra (frente a 1,77 del mBERT original), lo que mejora notablemente la granularidad de las representaciones.

Sobre ese backbone se entrena una arquitectura jerárquica enmascarada multi-tarea: un encoder compartido produce una representación mediante mean-pooling enmascarado, que alimenta dos cabezas. La cabeza 1 (`det_head`) realiza clasificación binaria (0: normal, 1: tóxico/odio); la cabeza 2 (`tgt_head`) resuelve condicionalmente la categoría de la diana entre seis clases, entrenada con `ignore_index=-100` cuando la etiqueta binaria es 0, de modo que solo aprende de las filas tóxicas. En inferencia, si la cabeza 1 predice "normal", la salida de diana se fija determinísticamente en "NONE". Los hiperparámetros publicados son: max_length=128, batch_size=16, lr=2e-5, optimizador AdamW, 5 épocas, lambda_tgt=0,7 y semilla 42. El entrenamiento se realizó sobre SiHSOLD-5K (3.500 train / 750 validación / 750 test). No se menciona el uso de RLHF ni DPO, lo cual es coherente al tratarse de un clasificador encoder.

## Capacidades

- Detección binaria de discurso de odio y contenido tóxico en sindi perso-árabe (clases 0: normal, 1: tóxico/abusivo/odio).
- Identificación de la diana del ataque entre seis categorías: INDIVIDUAL, ORGANIZATION_INSTITUTION, POLITICAL_FIGURE_PARTY, PUBLIC_CREATOR_ATHLETE, REGION_ORIGIN y UNTARGETED.
- Clasificación jerárquica con gating en inferencia: la resolución de diana solo se activa cuando la detección es positiva.
- Robustez frente a casos difíciles según los diagnósticos del autor: tasa de falsos positivos del 2,17 % en crítica dura (Hard_Negative_Critique) y del 0 % en respuestas benignas cortas y elogios sinceros.
- Manejo eficiente del sindi gracias al vocabulario extendido (0 % de tokens UNK y fertilidad de 1,2504 tokens/palabra).
- No es un modelo generativo: su pipeline en Hugging Face es fill-mask por la naturaleza BERT del backbone, pero su uso previsto es la clasificación mediante el módulo custom incluido.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Moderación automática de comentarios en medios digitales sindíes: el modelo puede filtrar en tiempo real comentarios tóxicos en portales de noticias, clasificando tanto la toxicidad como la diana del ataque gracias a su doble cabeza jerárquica.
- Vigilancia de redes sociales en sindi: permite monitorizar plataformas como Facebook o X para detectar hostilidad política (recall del 95,08 % en Political_Hostility) o burlas regionales (98,33 %), útil para equipos de confianza y seguridad.
- Protección de figuras públicas y deportistas: la clase PUBLIC_CREATOR_ATHLETE (F1 de 87,80 %) permite enrutar ataques contra creadores de contenido o atletas a equipos de moderación específicos.
- Detección de acoso y bullying en plataformas educativas: el subtipo Demotivation_Bullying alcanza un recall del 90 %, útil para sistemas de alerta temprana en entornos de aprendizaje en línea en sindi.
- Investigación académica sobre discurso de odio en idiomas de baja recursos: el modelo, junto con el dataset SiHSOLD-5K y el código de entrenamiento en GitHub, sirve como línea base reproducible para estudios comparativos.
- Clasificación de la diana para informes de moderación: la identificación de REGION_ORIGIN con F1 de 99,16 % permite generar estadísticas detalladas sobre patrones de hostilidad regional o étnica.
- Filtrado con bajo costo computacional: al ser un encoder de ~191 M de parámetros con contexto de 128 tokens, es adecuado para despliegues de inferencia por lotes a gran escala sin necesidad de GPUs de gama alta.

## Benchmarks y rendimiento

Resultados en el conjunto de test gold de SiHSOLD-5K (750 muestras), publicados por el autor del modelo:

| Modelo | Det Macro-F1 | Target Macro-F1 | Joint Exact-Match | Fertility |
|---|:---:|:---:|:---:|:---:|
| mBERT Base (12L, 119K) | 87,15 ± 0,60 % | 70,57 ± 3,07 % | 74,89 ± 1,59 % | 1,77 |
| DistilmBERT Base (6L, 119K) | 87,20 % | 68,58 % | 72,93 % | 1,77 |
| XLM-RoBERTa Base (12L, 250K) | 96,14 ± 0,38 % | 88,37 ± 0,04 % | 90,76 ± 0,52 % | 1,49 |
| Mdistillbert-Sindhi-Hate-Speech (6L, 136K CPT) | 95,47 ± 0,57 % | 87,81 ± 1,23 % | 89,69 ± 0,60 % | 1,25 |
| **Sindhi-mBERT-136K-Sindhi-Hate-Speech (12L, 136K CPT)** | 95,42 ± 0,27 % | 90,06 ± 0,26 % | 90,71 ± 0,23 % | 1,25 |

Puntuaciones destacadas (semilla 42): detección accuracy 95,07 %, detección Macro-F1 95,07 %, diana Macro-F1 90,36 %, exact-match conjunto (etiqueta + diana) 90,80 %. Resumen multi-semilla: detección 95,42 ± 0,27 %, diana 90,06 ± 0,26 %, conjunto 90,71 ± 0,23 %.

Rendimiento por categoría de diana (semilla 42, 375 filas tóxicas):

| Categoría de diana | Precisión | Recall | F1 | Soporte |
|---|:---:|:---:|:---:|:---:|
| INDIVIDUAL | 87,01 % | 85,90 % | 86,45 % | 78 |
| ORGANIZATION_INSTITUTION | 90,00 % | 90,00 % | 90,00 % | 60 |
| POLITICAL_FIGURE_PARTY | 84,75 % | 83,33 % | 84,03 % | 60 |
| PUBLIC_CREATOR_ATHLETE | 85,71 % | 90,00 % | 87,80 % | 60 |
| REGION_ORIGIN | 100,00 % | 98,33 % | 99,16 % | 60 |
| UNTARGETED | 94,74 % | 94,74 % | 94,74 % | 57 |

## Requisitos de hardware

- VRAM estimada para inferencia: baja; con ~191 M de parámetros en FP32 (~0,8 GB de pesos en el repositorio) basta una GPU de 4 GB o incluso CPU para inferencia de un solo texto.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, T4, A100); no requiere A100 ni H100. También es plenamente viable la inferencia en CPU dada la naturaleza encoder y el contexto corto (128 tokens).
- Consumer GPUs: cabe con holgura en cualquier GPU de consumo con 4 GB de VRAM o más; el entrenamiento con batch_size=16 y max_length=128 también es alcanzable en GPUs de consumo (por ejemplo RTX 3090/4090).
- Opciones de despliegue: Hugging Face Transformers con el módulo custom `modeling_sihsold.py` incluido en el repositorio (carga vía `hf_hub_download` e `importlib`); al usar cabezas personalizadas, no funciona directamente con `AutoModel`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (son pipelines orientados a modelos generativos, no a este clasificador).
- Latencia y throughput: no disponibles; al ser un encoder BERT con contexto de 128 tokens, se esperan latencias de milisegundos por muestra en GPU y alto throughput en inferencia por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Vocabulario | Det Macro-F1 | Target Macro-F1 | Licencia |
|---|:---:|:---:|:---:|:---:|:---:|---|
| Sindhi-mBERT-136K-Sindhi-Hate-Speech | ~191 M | 12 | 136.521 | 95,42 ± 0,27 % | 90,06 ± 0,26 % | Apache 2.0 |
| Mdistillbert-Sindhi-Hate-Speech | no disponible | 6 | 136K (CPT) | 95,47 ± 0,57 % | 87,81 ± 1,23 % | no disponible |
| XLM-RoBERTa Base | ~278 M (250K vocab) | 12 | 250.000 | 96,14 ± 0,38 % | 88,37 ± 0,04 % | MIT (pesos originales) |
| mBERT Base | ~178 M | 12 | 119.000 | 87,15 ± 0,60 % | 70,57 ± 3,07 % | Apache 2.0 |

El modelo de 12 capas del propio autor ofrece el mejor Target Macro-F1 de la comparativa publicada (90,06 %), mientras que XLM-RoBERTa base lo supera ligeramente en detección (96,14 % frente a 95,42 %) a costa de un vocabulario mayor y menor fertilidad de tokens. La variante destilada de 6 capas logra detección casi idéntica con presumiblemente la mitad del costo computacional, pero pierde ~2,25 puntos en identificación de diana.

## Limitaciones y advertencias

- Contexto muy limitado: la longitud máxima de 128 tokens restringe su uso a comentarios cortos de redes sociales; no es adecuado para documentos largos.
- Dataset de entrenamiento pequeño: 5.000 muestras (3.500 de entrenamiento) limitan la generalización a dominios distintos del comentario de redes sociales en sindi perso-árabe.
- Cobertura de escritura: está especializado en sindi en escritura perso-árabe; no está claro su rendimiento en sindi en escritura devanagari ni en otras variantes dialectales.
- Métricas reportadas por el autor del modelo sobre su propio test set; no hay validación independiente de terceros, y los resultados podrían no replicarse en datos externos.
- Los subtipos con muy pocas muestras de test (por ejemplo, Implicit_Sarcasm con 8 casos, recall de 87,50 %) tienen estimaciones de alta varianza; el sarcasmo y la ironía siguen siendo los puntos débiles (Sarcasm_Mockery: 81,25 % de recall).
- Confusión posible entre crítica legítima y odio: aunque la tasa de falsos positivos en Hard_Negative_Critique es baja (2,17 %), sigue existiendo riesgo de censurar crítica válida en escenarios de moderación automática.
- Carga del modelo no estándar: requiere el módulo custom `modeling_sihsold.py`; la integración con bibliotecas de inferencia estándar (ONNX, TensorRT, despliegues serverless) puede requerir trabajo adicional de exportación.
- Sesgos: el dataset proviene de redes sociales y comentarios; puede heredar sesgos de representación demográfica, regional y temática de esas fuentes. No hay documentación específica de auditoría de sesgos.
- Licencia Apache 2.0: permite uso comercial, modificación y distribución con aviso de licencia y notice file; sin restricciones relevantes para producción.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Kashif786/Sindhi-mBERT-136K-Sindhi-Hate-Speech
- Modelo base (backbone con CPT): https://huggingface.co/Kashif786/sindhi-mbert-base-136k-cpt
- Repositorio de GitHub (dataset, pipeline y código de entrenamiento): https://github.com/kashifaliturk/SiHSOLD-3K-Sindhi-Hate-Speech
