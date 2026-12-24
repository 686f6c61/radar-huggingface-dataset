# itz-mohana/apexgen-25m-stage5

## Resumen

ApexGen-25M (Stage-5) es un modelo fundacional de tipo encoder–decoder con 25.998.518 parámetros, orientado a la generación de SMILES de novo a partir de espectros de masas en tándem (MS/MS), sin necesidad de biblioteca de candidatos. Lo desarrolla Mohana Krishna Nannuru (itz-mohana) y está pensado para química analítica y metabolómica, donde normalmente se requiere comparar el espectro experimental contra una base de datos; aquí el modelo construye la estructura Molecular directamente desde los picos.

La innovación principal es el control estequiométrico en tiempo de decodificación: cada token de SMILES se modula mediante `AdaRMSNorm` con un vector de 16 dimensiones que representa el presupuesto restante de elementos y de equivalentes de doble enlace/ring (RDBE), lo que fuerza la conservación de la fórmula elemental a lo largo de la generación. Además, incluye un modo de edición condicional de moléculas y un mecanismo de atención con sesgos específicos de química (`MassDiffSheafAttention`).

El entrenamiento se realizó en una única TPU v5e-1 de Colab, con una fase de preentrenamiento en JAX (bf16) y una fase de alineación en PyTorch/XLA con SimPO, VICReg y V-REx. El checkpoint principal es el de fase 2 alineada, tras 6.000 pasos. Su relevancia reciente se apoya en la publicación de un preprint en ChemRxiv (22 de diciembre de 2026) y en una licencia Apache-2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder–decoder (6 capas encoder / 6 capas decoder), atención GQA 6:2 (`d_head = 64`), `QK-Norm`, RoPE en el decoder, FFN SwiGLU y modulación estequiométrica `AdaRMSNorm` |
| Parametros totales | 25.998.518 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (máximo de 64 picos de espectro y 192 tokens de SMILES) |
| Tipos de cuantizacion | no disponible (los checkpoints distribuidos están en PyTorch; el preentrenamiento usó bf16) |
| Idiomas soportados | inglés (etiquetas y documentación); la salida generativa son cadenas SMILES, no lenguaje natural |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), 104,12 MB por checkpoint; estado de optimizador/EMA en `.pkl` |

## Arquitectura y entrenamiento

El modelo se define en `ApexGen25MConfig` con `d_model = 384`, `d_ff = 1.024`, vocabulario de 64 tokens y máximo de 192 tokens de SMILES. El encoder procesa hasta 64 picos mediante `DoubleSingleMassEmbed`, que codifica en fp32 la masa exacta de cada pico y su pérdida neutra ($M_{\mathrm{prec}} - m/z$) separando parte entera (escalada por 500), defecto de masa centrado en $[-0.5, 0.5]$, $\log(1+m)/7$ y 16 frecuencias armónicas multiescala, además de intensidad normalizada por rangos, $\sqrt{I}$, $\log(1+10I)/2.5$, flags de isótopos, energía de colisión normalizada y embeddings de aducto (32d) y modo (16d). Las 6 capas del encoder usan `MassDiffSheafAttention` con GQA 3:1 y dos sesgos afines a la química: un MLP aprendido sobre la diferencia de masas y una compuerta de iones complementarios que detecta pares con $m/z_i + m/z_j \approx M_{\mathrm{prec}} + 1.007276$ Da (tolerancia 0,015 Da).

El puente `DualFoundationBridge` incorpora hasta cuatro ramas de destilación de profesores: CycleSheaf-MS v3 (dimensión 512, activa en los modos ZDO) y PhysSpec-ED v2.5 (dimensión 640 más huella de 4.263 bits proyectada en 16 tokens, desactivada en los entrenamientos ZDO por solapamiento del 99,26% con MassSpecGym). La primera rama (picos brutos) permanece siempre activa, de modo que la inferencia sin profesores funciona. El decoder de 6 capas aplica `AdaRMSNorm` con `(scale, shift)` inicializados a cero sobre un vector estequiométrico de 16 dimensiones, conservando elemento y RDBE en cada token generado.

El entrenamiento se dividió en dos fases sobre una TPU v5e-1: fase 1 en JAX `bf16` durante 25.000 pasos (media móvil SWA con `swa_count = 101`, 1,713 pasos/s; telemetría final `ce = 0,649`, `form = 0,525`, `fp = 0,214`, `nce = 0,0058`) y fase 2 en PyTorch/XLA con SimPO, VICReg y V-REx de 6.000 pasos, con una mezcla de 70% generación y 30% edición (telemetría final `ce = 0,506`, `form = 0,289`, `r1 = 0,213`, `r1_win = 0,9922`). El corpus primario de entrenamiento es `itz-mohana/perturbms-25m` (partición `cv_fold != 4`).

## Capacidades

- Generación de novo de SMILES condicionada a un espectro MS/MS, sin biblioteca de candidatos.
- Conservación en vivo de la estequiometría elemental y del RDBE durante la decodificación mediante `AdaRMSNorm`.
- Edición molecular condicional: el modelo admite un modo de edición con vector delta ($\Delta m$ y $\Delta$fórmula) para proponer estructuras relacionadas con una molécula de partida.
- Puntuación dual-encoder de MS/MS: es decir, evaluación de la coherencia entre espectro y estructura candidata.
- Codificación robusta a diferentes instrumentos mediante normalización por rangos de las intensidades y uso de energía de colisión y aducto como contexto.
- Compatibilidad con inferencia sin profesores externos (rama de picos brutos siempre activa).
- Métricas declaradas por el autor: Tanimoto, MCES, validez de SMILES, coincidencia exacta de fórmula y hit@1 / hit@20.
- Soporte multilingüe: no disponible (idioma declarado: inglés, con salida en notación SMILES).

## Casos de uso

- Identificación de metabolitos desconocidos en metabolómica no dirigida: dado un espectro MS/MS experimental, el modelo propone directamente estructuras candidatas ordenadas por hit@1/hit@20, eliminando la dependencia de una biblioteca curada y acelerando el triaje de muestras.
- Anotación de compuestos en lipidómica y química natural: el control estequiométrico en decodificación evita fórmulas moleculares imposibles, algo crítico cuando la masa del precursor ya restringe la fórmula.
- Verificación cruzada de candidatos: el modo de puntuación de doble encoder permite reordenar bibliotecas existentes (por ejemplo, resultados de búsquedas espectrales) con Tanimoto y MCES como criterios.
- Edición molecular asistida en descubrimiento de fármacos: dado un espectro de un derivado y la estructura parental, el modo de edición propone modificaciones (por ejemplo, cambios de $\Delta m$ coherentes con oxidaciones o metilaciones) manteniendo la fórmula resultante plausible.
- Automatización en pipelines de control de calidad: integrado en flujos de CI o de validación de datos, puede marcar espectros cuya mejor generación obtiene validez o Tanimoto por debajo de un umbral, señalando ruido experimental o aductos mal anotados.
- Filtrado de candidatos en cribado de compuestos ambientales: para contaminantes desconocidos en aguas o suelos, el modelo reduce el espacio de búsqueda a un conjunto pequeño de estructuras antes de la confirmación con patrones analíticos.
- Herramienta docente o de anotación en laboratorio: los kernels de reproducción publicados en Kaggle permiten ejecutar la evaluación sobre el conjunto de 2.990 espectros de MassSpecGym y servir de punto de partida reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona métricas de entrenamiento (`ce = 0,506`, `form = 0,289`, `r1 = 0,213`, `r1_win = 0,9922` en fase 2; `ce = 0,649`, `form = 0,525`, `fp = 0,214`, `nce = 0,0058` en fase 1) y enlaza kernels de reproducción en Kaggle (`massspecgym-official-2990-benchmark` y `massspecgym-v1-5-de-novo-2990-top10`), pero la información proporcionada no incluye cifras finales de MMLU, HumanEval, GSM8K ni equivalentes de química como top-1 o top-10 en MassSpecGym.

## Requisitos de hardware

- Un checkpoint de inferencia ocupa 104,12 MB (25,998 M de parámetros en fp32), de modo que cabe con holgura en cualquier GPU consumer: una RTX 3060 de 12 GB o una RTX 4090 de 24 GB lo ejecutan sin cuantización y con margen amplio para lotes.
- GPU recomendadas: cualquier acelerador con más de 1 GB de VRAM resulta suficiente; para entrenamiento o reproducción de las fases completas, el autor usó una TPU v5e-1 de Colab. No hay indicios de despliegue sobre A100 u H100 porque el modelo no los necesita.
- El tamaño de 64 picos y 192 tokens de SMILES limita la memoria de activaciones, por lo que el cuello de botella es más el preprocesado del espectro que la propia inferencia.
- Opciones de despliegue: los checkpoints son archivos PyTorch (`.pt`) con implementación en `models/apexgen_25m_torch.py`; la fase de preentrenamiento se definió en JAX (`training/apexgen_25m_jax.py`). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. Solo se conoce el rendimiento del preentrenamiento en TPU (1,713 pasos/s durante 25.000 pasos) y el tamaño del estado de optimización (507,22 MB en fase 1 y 433,92 MB en fase 2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ApexGen-25M Stage-5 | 25,998 M | 64 picos MS/MS, 192 tokens SMILES | Generación de novo de SMILES y puntuación dual-encoder | Apache-2.0 | Hugging Face (0 descargas y 0 likes a 22 de diciembre de 2026) |
| PhysSpec-ED v2.5 (profesor citado) | no disponible | no disponible | Embeddings de espectro y huella (640d + 4.263 bits) | no disponible | no disponible |
| CycleSheaf-MS v3 (profesor citado) | no disponible | no disponible | Embeddings de espectro (512d) | no disponible | no disponible |
| MassSpecGym (conjunto de referencia) | no aplica | 2.990 espectros evaluados | Benchmark de identificación MS/MS | no disponible | Kaggle |

La información proporcionada no incluye comparativas con modelos externos de generación de novo (por ejemplo, enfoques basados en transformer o modelos de lenguaje químico), por lo que no es posible establecer una tabla de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta y liberado como v1.0; no hay evidencia pública de validación independiente más allá de los kernels de reproducción del propio autor.
- El modelo se entrenó con una sola TPU v5e-1 y una única partición de datos (`cv_fold != 4`), lo que aumenta el riesgo de sobreajuste al corpus `perturbms-25m` y de sesgo hacia la distribución de instrumentos y aductos presentes.
- La información sobre cuantización y exportación es inexistente; el despliegue en producción exige escribir el bucle de inferencia y el preprocesado del espectro, ya que no hay pipeline declarado en Hugging Face.
- El modelo es específico de espectrometría de masas y no es un modelo de lenguaje generalista: no debe usarse para generación de texto, código o razonamiento fuera de ese dominio, pese a su arquitectura transformer.
- El uso de profesores de destilación crea dependencia de artefactos externos si se quiere reproducir el entrenamiento; en particular, PhysSpec-ED v2.5 se desactivó por un solapamiento del 99,26% (IK14) con MassSpecGym, lo que indica que sus embeddings pueden filtrar información del benchmark y sesgar la evaluación.
- Riesgo de alucinación en el sentido químico: pese a la conservación estequiométrica, el modelo puede producir SMILES válidos y con fórmula correcta pero estructuralmente incorrectos, como refleja la métrica `form = 0,289` frente al error de entropía cruzada y al margen de ranking.
- La licencia Apache-2.0 permite uso comercial, pero el autor no declara términos adicionales sobre responsabilidad en aplicaciones reguladas (farmacéutica, clínica o ambiental), por lo que conviene validar cualquier salida con métodos experimentales antes de decisiones críticas.
- El entrenamiento usa `language: en` y un vocabulario de 64 tokens, sin soporte multilingüe; la documentación y las etiquetas están solo en inglés.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/itz-mohana/apexgen-25m-stage5
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/itz-mohana/perturbms-25m
- Preprint ChemRxiv: https://doi.org/10.26434/chemrxiv.15014760/v1
- Archivo Zenodo (DOI v1.0): https://zenodo.org/badge/DOI/10.5281/zenodo.25419865.svg — página: https://doi.org/10.5281/zenodo.25419865
- PDF del informe técnico v1.0 (23 pp.): https://github.com/mkrishna793/cycle-sheaf/blob/v1.0/CycleSheaf_MS_v3_ApexGen_25M_v1.0.pdf
- Código fuente (release v1.0): https://github.com/mkrishna793/cycle-sheaf/releases/tag/v1.0
- Kernel de reproducción (MassSpecGym 2.990): https://www.kaggle.com/code/nagabhanuja/massspecgym-official-2990-benchmark
- Kernel de reproducción (de novo top-10): https://www.kaggle.com/code/nagabhanuja/massspecgym-v1-5-de-novo-2990-top10
- Contacto del autor: mohanakrishnanannuru@gmail.com
