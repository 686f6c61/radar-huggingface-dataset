# calvinsiringo/colorectal-convnextv2-dg

## Resumen
`colorectal-convnextv2-dg` es un clasificador de parches histopatológicos de cáncer colorrectal (7 clases) desarrollado por Calvin Immanuel Siringoringo (Universidad Airlangga) como trabajo de fin de grado. Se basa en ConvNeXt V2-Tiny (~28 millones de parámetros) y aplica una estrategia de generalización de dominio (MoCoV2 + RandStainNA + pérdida de consistencia de características normalizadas) para mantener el rendimiento ante variaciones de tinción H&E entre instituciones sin necesidad de normalización de tinciones en inferencia.

El modelo resuelve un problema clásico en patología digital: el desplazamiento de dominio (*domain shift*) causado por protocolos de tinción distintos entre hospitales. Se preentrenó de forma auto-supervisada sobre 402.205 parches sin etiquetar de 50 WSI de TCGA-COAD y TCGA-READ, y se afinó sobre 100.000 imágenes de NCT-CRC-HE-100K-NONORM con validación cruzada estratificada de 5 folds.

Es relevante porque demuestra que una arquitectura CNN moderna con preentrenamiento auto-supervisado y aumento de tinción realista (RandStainNA, en espacio LAB) puede acercarse al rendimiento en dominio externo (89,05% en Kather-16) manteniendo 95,91% en dominio interno (CRC-VAL-HE-7K), sin requerir un paso de normalización de color en el pipeline de producción. La licencia es MIT, pero el modelo es de investigación y no está destinado a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2-Tiny (familia ConvNeXt V2, `timm`) |
| Parametros totales | 27.871.879 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 224×224 px (parche histopatológico, 20×) |
| Tipos de cuantizacion | no disponible (pesos suministrados en safetensors y ONNX; cuantizaciones específicas no documentadas) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
Backbone ConvNeXt V2-Tiny con 28 M de parámetros, exportado a safetensors y ONNX y cargable vía `timm`. El entrenamiento se estructura en dos fases:

1. **Preentrenamiento auto-supervisado (MoCoV2)**: 402.205 parches sin etiquetar (224×224 px, 20×) extraídos de 50 WSI de TCGA-COAD y TCGA-READ, con pérdida InfoNCE y aumento de tinción RandStainNA (p = 0,5) en espacio LAB para simular variabilidad H&E entre instituciones.
2. **Afinamiento supervisado en dos etapas siamesas** (*linear probing* seguido de *full fine-tuning*) sobre 100.000 parches de `NCT-CRC-HE-100K-NONORM`, con validación cruzada estratificada de 5 folds y una pérdida multi-objetivo `L_total = L_CE + λ · L_cons`, donde `L_cons` penaliza la inconsistencia entre representaciones de las dos ramas siamesas y el λ óptimo reportado es 1,5.

La innovación principal es precisamente esta regularización de consistencia junto con el aumento de tinción, orientada a robustez cross-domain sin normalización en inferencia. El preprocesado esperado es resize bicúbico a 224×224 y normalización estándar de ImageNet (media 0.485/0.456/0.406, std 0.229/0.224/0.225).

## Capacidades
- Clasificación de parches histopatológicos (224×224, 20×) en 7 clases: TUM (epitelio tumoral), STR (estroma y músculo liso), LYM (linfocitos), DEB (debris y moco), ADI (adiposo), BACK (fondo/vacío), NORM (mucosa colónica normal).
- Generalización de dominio a tinciones H&E de instituciones distintas sin normalización de color en test.
- Salida como logits/clases compatibles con `image-classification` de `timm` y exportación ONNX para despliegue sin dependencia de PyTorch.
- Preentrenamiento auto-supervisado (MoCoV2) con aumento de tinción (RandStainNA) como base de representaciones robustas.
- No soporta texto, tool calling, agentes, ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso
- **Preclasificación de parches de WSI en pipelines de patología digital**: segmentar diapositivas completas en parches de 224×224, clasificarlos con el modelo y agregar predicciones por región para priorizar zonas de tumor; la robustez cross-domain (89% en Kather-16) reduce la necesidad de normalización de tinciones previa.
- **Selección de parches informativos para revisión patológica**: filtrar parches de fondo (`BACK`) y debris (`DEB`) mediante el modelo para concentrar el cómputo y la atención del patólogo en parches de TUM/STR/NORM.
- **Módulo de control de calidad de datasets**: clasificar parches de colecciones existentes (TCGA-COAD/READ u otras) para etiquetar o depurar lotes antes de entrenar modelos de downstream tasks.
- **Investigación en generalización de dominio**: el modelo sirve como referencia reproducible (con código y tesis publicados) para comparar estrategias de aumentación de tinción y regularización de consistencia en histopatología, con benchmark explícito en Kather-16.
- **Extracción de características para tareas aguas abajo**: usar la salida interna del backbone como embedder congelado para clasificación de tejido, detección de regiones tumorales o agrupamiento no supervisado, gracias al preentrenamiento MoCoV2 sobre 402.205 parches.
- **Triaje asistido en entornos de investigación hospitalaria**: integrado como componente de un sistema de *decision support* no clínico que resalte parches sospechosos en estudios retrospectivos de cáncer colorrectal.

## Benchmarks y rendimiento

| Escenario | Dataset | Parches | Accuracy (%) | Macro F1 (%) |
|---|---|---:|---:|---:|
| In-domain | CRC-VAL-HE-7K | 7.180 | 95,91 ± 0,06 | 95,98 ± 0,08 |
| Cross-domain | Kather-16 (7 clases) | 4.375 | 89,05 ± 0,12 | 89,01 ± 0,13 |

Resultados de media de 5-fold CV con λ = 1,5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque no aplica a un modelo de visión histopatológica; no se han documentado comparativas numéricas frente a modelos similares en la información disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia en fp32**: ~0,11 GB para los pesos de 27,87 M de parámetros, más activaciones de imagen 224×224 (~0,3–0,6 GB con batch 1), total aproximado < 1 GB en fp32.
- **GPU recomendadas**: cualquier GPU moderna con ≥ 2 GB de VRAM; funciona en RTX 3060/4060/4090, A100, H100 sin problemas por tamaño de modelo. Para despliegue en producción de alto throughput, A100 o H100 permiten procesar lotes grandes de parches.
- **Cabe en GPU de consumo**: sí, en todas las GPU de consumo actuales (RTX 20/30/40, incluso GTX 16 o integradas recientes). El repo pesa 0,2 GB, por lo que incluso cabría en CPU para inferencia offline sobre lotes pequeños.
- **Opciones de despliegue**: `timm` (carga directa desde Hugging Face Hub), PyTorch, ONNX Runtime (pesos ONNX incluidos), y servidores HTTP basados en TorchServe, Triton o FastAPI. No hay GGUF, por lo que llama.cpp/Ollama no son aplicables (modelo de visión tipo CNN, no pensado para ese ecosistema).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; dado el tamaño, se esperan tiempos de inferencia del orden de milisegundos por parche en GPU de consumo y lotes eficientes con soporte batched.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colorectal-convnextv2-dg | ~27,9 M | 224×224 px (parche) | 95,91% in-domain; 89,05% cross-domain | MIT | Hugging Face Hub (timm, ONNX) |
| ConvNeXt V2-Tiny base (ImageNet) | ~28 M | 224×224 px | no disponible en la información | MIT (código) / varios | Hugging Face / timm |
| ResNet-50 ImageNet | ~25,6 M | 224×224 px | no disponible en la información | BSD-3 / varios | Hugging Face / timm |
| ViT-B/16 ImageNet | ~86 M | 224×224 px | no disponible en la información | varios | Hugging Face / timm |

La comparativa numérica con alternativas específicas de histopatología (p. ej. CTransPath, HIPT) no está disponible en la información proporcionada; el autor solo reporta los resultados propios en CRC-VAL-HE-7K y Kather-16.

## Limitaciones y advertencias
- **No es un dispositivo médico**: el autor indica explícitamente que es para investigación académica y educación, no para diagnóstico clínico.
- **Clasificación a nivel de parche**: no segmenta WSI ni produce diagnóstico; requiere un pipeline externo de extracción de parches y agregación.
- **Desplazamiento de dominio residual**: aunque se reporta 89,05% en Kather-16, la caída respecto al dominio interno (95,91%) implica riesgo en instituciones con protocolos de tinción muy distintos o escáneres no representados.
- **Sesgos potenciales**: entrenado sobre TCGA-COAD/READ y NCT-CRC-HE-100K, de poblaciones y centros concretos; no hay análisis de sesgo por edad, sexo, raza ni por tipo de escáner documentado.
- **Riesgo de alucinación/falsos positivos**: como todo clasificador, puede asignar `TUM` con alta confianza a parches ambiguos o artefactos; no se han documentado calibraciones o umbrales de rechazo.
- **Licencia MIT**: permite uso comercial, pero las limitaciones metodológicas (no validado clínicamente, sin certificación) recomiendan no desplegarlo en flujos clínicos reales sin validación adicional.
- **Idiomas**: no aplica (modelo de visión).
- **Reproducibilidad**: el modelo procede de una tesis individual con 0 descargas y 0 likes en el Hub en el momento de la ficha; conviene validar el pipeline en los propios datos antes de integrarlo.

## Enlaces
- Hugging Face: https://huggingface.co/calvinsiringo/colorectal-convnextv2-dg
- Repositorio GitHub (código fuente y tesis): https://github.com/calvinsiringo03/skripsi-s-1-calvin-082111633037
- Datasets citados: NCT-CRC-HE-100K, CRC-VAL-HE-7K, Kather-16, TCGA-COAD, TCGA-READ (referenciados en la model card)
- Paper/tesis: Siringoringo, C. I. (2026), *Klasifikasi Jaringan Kanker Kolorektal Lintas-Domain Menggunakan ConvNeXt Berbasis Self-Supervised Learning dan Regularisasi Konsistensi Representasi*, Universidad Airlangga (citado en la model card)
