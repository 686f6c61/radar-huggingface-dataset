# kurbanintelligencelab/Tau-Anchor

## Resumen

Tau-Anchor es un detector de vídeo generado por IA desarrollado por Kurban Intelligence Lab, presentado en el paper de CivicBench. Su rasgo diferencial es la robustez adversarial: está diseñado para mantener su veredicto cuando un atacante modifica cada píxel en unos pocos niveles de gris, tanto en dirección de evasión (ocultar un vídeo falso) como de framing (hacer pasar vídeo real por generado).

El modelo no es un transformer generativo, sino un clasificador binario de clips de vídeo construido sobre Delta-CLIP ViT-H/14 a 336 px, un codificador de imagen preentrenado específicamente sobre imágenes atacadas. Cada clip se representa mediante la media normalizada de los embeddings de sus 11 fotogramas, y un clasificador lineal produce una única puntuación diferenciable desde los píxeles de 8 bits hasta la salida, lo que permite aplicar ataques PGD, APGD y Square directamente sobre él.

Su relevancia radica en que la mayoría de detectores de deepfakes pierden eficacia ante perturbaciones de 1 a 4 niveles de gris, mientras que Tau-Anchor mantiene TPR de 0,585 incluso con presupuesto de ataque de 4 niveles en CivicBench. El repositorio contiene únicamente los pesos (unos 320 MB); el código de inferencia y la receta de entrenamiento están en el repositorio de GitHub de CivicBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal sobre embeddings de Delta-CLIP ViT-H/14 a 336 px (últimos 4 de 32 bloques ajustados) |
| Parametros totales | No disponible (pesos publicados de ~320 MB; el codificador base Delta-CLIP ocupa ~4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 11 fotogramas RGB de 512 x 512 a ~8 fps |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (.pt), checkpoint `tau_anchor_aigvd_fold0.pt` |

## Arquitectura y entrenamiento

Tau-Anchor procesa un clip de 11 fotogramas mediante redimensionado bilineal con antialiasing a 336 px, normalización con media y desviación estándar de ImageNet y paso por Delta-CLIP ViT-H/14. Cada embedding de fotograma se normaliza a longitud unitaria, se promedian los 11 vectores y se vuelve a normalizar; un clasificador lineal `w · e(x) + b` produce la puntuación final. El promedio sobre fotogramas diluye perturbaciones confinadas a pocos fotogramas. La puntuación es diferenciable de extremo a extremo, lo que permite ataques de gradiente exacto.

El entrenamiento aplica ataques adversariales en cada paso: inicio aleatorio dentro de 4 niveles de gris y un paso de signo de 2 niveles, empujando los clips generados hacia "real" y los reales hacia "generado". La función de pérdida combina entropía cruzada sobre datos limpios y atacados, un término de margen `softplus((kappa - rho) / kappa)` sobre los falsos más cercanos al umbral desplegado (rho mide la distancia del falso atacado a la frontera de decisión en unidades de embedding) y una penalización `lambda · |e(x) - e0(x)|^2` que preserva la representación. El modelo publicado se entrenó con los folds 1 a 4 de AIGVDBench y se evalúa en CivicBench.

## Capacidades

- Clasificación binaria de clips de vídeo: puntuación única por clip, donde valores más altos indican vídeo generado.
- Detección de vídeo generado por IA y deepfakes.
- Robustez adversarial frente a ataques de evasión (ocultar un falso) y de framing (señalar un real como generado), con presupuestos de 1, 2 y 4 niveles de gris.
- Gradientes exactos: la puntuación es diferenciable desde los píxeles de 8 bits, lo que permite integrarlo en pipelines de ataque PGD, APGD y Square con conocimiento completo del detector.
- Umbrales calibrados: `tau` = 1,0977 (5 % de falsas alarmas en 2.000 clips reales de test de AIGVDBench fold 0) y `tau_civicbench` = 1,7751 (5 % de falsas alarmas en los clips reales de CivicBench).
- Entrada oficial de 11 fotogramas RGB de 512 x 512 a ~8 fps; el toolkit CivicBench acepta tensores float32 `[T, 3, H, W]` en [0, 1].
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Moderación de plataformas de vídeo: puntuar clips subidos antes de su publicación para marcar contenido sintético. La diferenciabilidad y el bajo coste (menos de un segundo por clip en GPU) permiten integrarlo en colas de moderación con umbral ajustable según la tasa de falsas alarmas tolerada.
- Verificación de material periodístico y forense: analizar vídeos de fuentes no verificadas con el umbral `tau_civicbench`, teniendo en cuenta que el modelo mantiene TPR de 0,585 frente a ataques de 4 niveles de gris, algo relevante cuando el contenido ha pasado por recomprasión o edición.
- Auditoría de robustez de otros detectores: usar Tau-Anchor como referencia en el leaderboard de CivicBench para comparar diez detectores adicionales bajo los mismos ataques PGD, APGD y Square.
- Investigación en seguridad adversarial de visión: al ser diferenciable de extremo a extremo, sirve como banco de pruebas para desarrollar nuevos ataques de evasión y framing sobre clasificadores de vídeo.
- Detección en pipelines de archivo y preservación digital: clasificar grandes volúmenes de clips históricos para señalar posible contenido sintetizado, con el codificador base cargado una sola vez y evaluación por lotes.
- Evaluación de proveedores de generación de vídeo: medir la detectabilidad de los clips producidos por un generador concreto frente a un detector endurecido, como métrica complementaria de calidad y trazabilidad.

## Benchmarks y rendimiento

Resultados en CivicBench con el umbral que marca el 5 % de clips reales. Evasión es el TPR bajo ataque (más alto mejor); framing es la tasa de falsas alarmas sobre clips reales atacados (más bajo mejor). Presupuestos en niveles de gris sobre escala 0-255. Ataques: PGD (100 pasos), APGD (100 pasos, 5 reinicios) y Square (1.000 consultas), con conocimiento completo del detector.

| Modelo | AUC | TPR | Evasion 1 | Evasion 2 | Evasion 4 | Framing 1 | Framing 2 | Framing 4 |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Tau-Anchor | 0,941 | 0,779 | 0,731 | 0,668 | 0,585 | 0,124 | 0,141 | 0,222 |
| IC 95 % | [0,936, 0,946] | [0,761, 0,801] | [0,705, 0,755] | [0,631, 0,703] | [0,540, 0,627] | [0,081, 0,170] | [0,092, 0,191] | [0,163, 0,283] |

Benchmarks generales (medias de cinco folds; solo se publica el modelo de AIGVDBench fold 0):

| Benchmark | AUC | TPR | Evasion 2 | Evasion 4 |
|:---|:---:|:---:|:---:|:---:|
| AIGVDBench | 0,988 | 0,935 | 0,931 | 0,883 |
| GenVidBench | 0,999 | 0,998 | 0,993 | 0,993 |

En el umbral desplegado, Tau-Anchor marca el 6,4 % de los clips reales de CivicBench antes de cualquier ataque.

## Requisitos de hardware

- Pesos de Tau-Anchor: ~320 MB. Checkpoint base Delta-CLIP ViT-H/14: ~4 GB, leído en CPU en la primera llamada.
- VRAM estimada para inferencia: no disponible de forma explícita; con un ViT-H/14 a 336 px y 11 fotogramas por clip, el uso es moderado y cabe en GPUs de consumo con 8-12 GB si se procesan fotogramas en lotes pequeños.
- GPU recomendadas: cualquier GPU con CUDA; el autor indica que en GPU puntuar un clip lleva menos de un segundo. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación disponible.
- Despliegue: el paquete `civicbench` con extra `tau-anchor` (torch >= 2.0, huggingface_hub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia: menos de un segundo por clip en GPU según la model card. Throughput no disponible.

## Comparativa con modelos similares

La model card referencia un leaderboard en GitHub que compara Tau-Anchor con diez detectores adicionales bajo los mismos ataques, pero no se incluyen en la información disponible los nombres ni las cifras de esos modelos.

| Modelo | Parametros | Contexto / entrada | AUC CivicBench | Licencia | Disponibilidad |
|:---|:---|:---|:---:|:---|:---|
| Tau-Anchor | No disponible (~320 MB pesos) | 11 fotogramas 512x512 | 0,941 | CC-BY-4.0 | Hugging Face + GitHub |
| Otros detectores del leaderboard | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La evaluación de CivicBench se realiza con el modelo entrenado en los folds 1 a 4 de AIGVDBench; solo se publica el modelo de fold 0, por lo que no hay pesos específicos para CivicBench.
- En el umbral desplegado (`tau` = 1,0977) el modelo marca el 6,4 % de los clips reales de CivicBench, por encima del 5 % nominal; para CivicBench debe usarse `tau_civicbench` = 1,7751.
- La robustez decae con el presupuesto de ataque: el TPR baja de 0,779 sin ataque a 0,585 con 4 niveles de gris, y la tasa de framing sube de 5 % a 22,2 % en el mismo escenario.
- Los ataques evaluados (PGD, APGD, Square) asumen conocimiento completo del detector; el comportamiento frente a ataques de caja negra o transferencia no está documentado en la información disponible.
- La entrada está fijada a 11 fotogramas a ~8 fps; clips más largos requieren muestreo y clips con otra cadencia pueden degradar la puntuación.
- No se documentan sesgos demográficos ni de contenido, ni el comportamiento del modelo ante vídeos con personas de distintos grupos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se indican restricciones adicionales de uso responsable.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos (framing) que pueden afectar a contenido real, especialmente tras recomprasión o edición agresiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurbanintelligencelab/Tau-Anchor
- Repositorio GitHub de CivicBench (código de inferencia y receta de entrenamiento): https://github.com/KurbanIntelligenceLab/CivicBench
- Directorio `tau_anchor/` en GitHub: https://github.com/KurbanIntelligenceLab/CivicBench/tree/main/tau_anchor
- Leaderboard de CivicBench: https://github.com/KurbanIntelligenceLab/CivicBench#leaderboard
- Paper de CivicBench: https://arxiv.org/abs/2611.29766
- Paper adicional referenciado (arXiv:2501.09446): https://arxiv.org/abs/2501.09446
- Dataset CivicBench: https://huggingface.co/datasets/kurbanintelligencelab/CivicBench
- Modelo base Delta-CLIP: https://huggingface.co/zw123/delta_clip_h14_336
