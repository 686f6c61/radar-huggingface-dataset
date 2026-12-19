# CarmeloAnthony/TBClassifier

## Resumen

TBClassifier es un modelo de clasificación de imágenes de patología digital (whole slide images, WSI) desarrollado por el usuario CarmeloAnthony. Se trata de un clasificador a nivel de núcleo/parche basado en un backbone Swin Transformer-Large (variante v21) preentrenado en ImageNet-22k y ajustado específicamente sobre datos de tuberculosis (TB). El modelo se distribuye como un repositorio PyTorch de 2,5 GB bajo licencia MIT.

La ficha corresponde a la versión v21/v21_b, que sustituye el backbone Swin-B de la versión anterior (v15_d) por Swin-L, manteniendo el resto del pipeline: resolución nativa de 128 píxeles, entrada de 4 canales, cabeza SupCon, pérdida BCE con peso positivo 10, entrenamiento de 3 épocas y regularización por consistencia espacial. El autor reporta mejoras marginales en AUROC a nivel de núcleo (0,811 → 0,826 en validación) y en hit@1 a nivel de región (0,638 → 0,651).

El modelo es relevante para el ámbito de la patología computacional aplicada a tuberculosis, donde los clasificadores a nivel de parche se usan habitualmente como componente base de pipelines de detección asistida por ordenador. No obstante, la información pública disponible es muy limitada: no se detallan el dataset de entrenamiento, los idiomas, la pipeline de inferencia ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer-Large (swin_large_patch4_window7_224), backbone de visión |
| Parametros totales | Aproximadamente 195 M (según model card: "195M") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 128 px nativos, 4 canales) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch (repositorio de 2,5 GB); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea como backbone un Swin Transformer-Large con patch size 4 y ventana de atención de 7 sobre imágenes de 224 px (configuración estándar `swin_large_patch4_window7_224`), preentrenado en ImageNet-22k. Sobre este backbone se añade una cabeza de proyección SupCon (supervised contrastive) y se entrena con pérdida BCE con peso positivo de 10 durante 3 épocas, incorporando una regularización de consistencia espacial. La entrada es de 128 píxeles nativos con 4 canales (probablemente RGB + un canal adicional, aunque el canal extra no se detalla en la información disponible).

Un detalle relevante que el autor señala explícitamente es que **no se utilizó preentrenamiento de clasificación binaria tumor/tejido**: se partió directamente de los pesos ImageNet-22k y se ajustó sobre datos de TB. El pipeline de reproducción se describe como `train-swin → eval-swin → viz-swin`, con una variante `_region_eval_core` para la evaluación a nivel de región. La versión v21_b es una copia independiente de v21 (contenido idéntico en el momento de la publicación), pensada para derivar variantes posteriores (pesos 1k, microajuste más largo, reducción de falsos positivos).

No se dispone de información sobre el número de tokens/imágenes de entrenamiento, la composición del dataset, ni si se aplicó RLHF/DPO (no aplica en un modelo de visión supervisado).

## Capacidades

- Clasificación binaria a nivel de núcleo/parche sobre imágenes de patología (TB vs. no TB, según el contexto de la model card).
- Extracción de características mediante backbone Swin-L preentrenado en ImageNet-22k.
- Cabeza de representación contrastiva supervisada (SupCon) para embeddings de parche.
- Evaluación agregada a nivel de slide (Spearman) y a nivel de región (hit@1, precisión y recall).
- Regularización por consistencia espacial entre parches vecinos.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).
- No se menciona modo "thinking", visión generativa, audio ni otras modalidades.

## Casos de uso

- **Detección asistida de tuberculosis en WSI**: el clasificador puntúa parches de 128 px y agrega las puntuaciones a nivel de slide (Spearman 0,800 en validación), lo que permite priorizar láminas sospechosas para revisión por patólogos.
- **Triaje de biopsias en laboratorio**: integrado en un pipeline de digitalización, el modelo puede ordenar las slides por probabilidad de TB y reducir el tiempo de revisión manual en entornos con alta carga.
- **Generación de mapas de calor regionales**: la evaluación a nivel de región (hit@1 0,651 en validación) permite localizar las zonas del tejido con mayor probabilidad de lesión tuberculosa para inspección dirigida.
- **Control de calidad de datasets de patología**: los embeddings SupCon pueden usarse para detectar duplicados, outliers o parches mal etiquetados antes de entrenar otros modelos.
- **Investigación en patología computacional**: como baseline reproducible (pipeline `train-swin → eval-swin → viz-swin`) para comparar variantes de backbone (Swin-B vs. Swin-L) en tareas de TB.
- **Precribado en programas de salud pública**: en entornos con recursos limitados, un clasificador binario a nivel de parche puede servir como primera etapa de filtrado antes de la lectura por especialistas.
- **Aprendizaje por transferencia**: el backbone Swin-L ajustado sobre TB puede reutilizarse como inicialización para tareas relacionadas (otras patologías granulomatosas, clasificación de tejido).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (validación / test):

| Metrica | Val | Test |
|---|---|---|
| AUROC a nivel de nucleo | 0,826 | 0,809 |
| AP a nivel de nucleo | 0,385 | 0,310 |
| Precision @F1 | 0,414 | 0,415 |
| Recall @F1 | 0,360 | 0,344 |
| F1 @F1 | 0,415 | 0,352 |
| Spearman a nivel de slide | 0,800 | No disponible |
| Kappa de Bd | 0,694 | No disponible |
| Precision a nivel de region | 0,251 | 0,209 |
| Recall a nivel de region | 0,665 | 0,654 |
| hit@1 a nivel de region | 0,651 | 0,574 |

Comparación con la versión anterior v15_d (Swin-B), según el autor: AUROC de validación 0,811 → 0,826, AP 0,389 → 0,385, hit@1 de región 0,638 → 0,651. El autor concluye que Swin-L "pequeña ventaja" sobre Swin-B. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible explícitamente. Con un backbone Swin-L de ~195 M de parámetros en FP32, la inferencia por parche requiere del orden de 1-2 GB de VRAM; en FP16/BF16, aproximadamente 0,5-1 GB. El repositorio ocupa 2,5 GB, lo que sugiere pesos en FP32 junto con checkpoints adicionales.
- **GPU recomendadas**: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia por lotes pequeños. Para entrenamiento o evaluación a gran escala sobre WSI completas, se recomienda A100, H100 o RTX 4090.
- **Cabe en GPU de consumo**: sí, en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, siempre que se procesen parches por lotes y no la slide completa de una vez.
- **Opciones de despliegue**: al ser un modelo PyTorch puro sin formato GGUF ni integración con vLLM/TGI, el despliegue se realiza mediante scripts de PyTorch propios (`eval-swin`, `viz-swin`). No se menciona soporte para llama.cpp, Ollama ni ONNX.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con modelos públicos de clasificación de TB en patología (por ejemplo, clasificadores basados en ResNet, EfficientNet o ViT publicados en la literatura). La única comparación disponible es interna al propio autor:

| Modelo | Backbone | Parametros backbone | AUROC val (nucleo) | hit@1 val (region) | Licencia |
|---|---|---|---|---|---|
| v21 / v21_b | Swin-L (ImageNet-22k) | ~195 M | 0,826 | 0,651 | MIT |
| v15_d | Swin-B | No disponible | 0,811 | 0,638 | MIT |

No se identifican alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- **Dataset de entrenamiento no documentado**: no se especifica el número de slides, pacientes, centro de origen ni composición del dataset de TB, lo que impide evaluar sesgos demográficos o de dominio.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la clasificación; la precisión a nivel de región es baja (0,251 en validación, 0,209 en test), lo que limita su uso como localizador.
- **Desbalance de clases**: el uso de BCE con peso positivo 10 sugiere un fuerte desbalance; el recall a nivel de región (0,665/0,654) es muy superior a la precisión, lo que implica una tasa alta de falsos positivos.
- **Idiomas**: no aplica (modelo de visión).
- **Licencia MIT**: permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de copyright. No obstante, el uso clínico real requiere validación regulatoria adicional que el modelo no aporta.
- **Caveats para producción**: el modelo no está validado clínicamente, no se han publicado métricas de calibración, no hay información sobre el canal extra de 4 canales (posible máscara o canal adicional no documentado) y la reproducibilidad depende de scripts no incluidos en el repositorio de Hugging Face.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta; el modelo parece ser un experimento de investigación más que un artefacto listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/CarmeloAnthony/TBClassifier
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
