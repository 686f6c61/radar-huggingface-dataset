# Autoprior/dna-eqtl-88m

## Resumen

Autoprior/dna-eqtl-88m es un conjunto controlado de modelos compactos de genómica reguladora de largo alcance desarrollado por la organización Autoprior. Los modelos, con paridad de parámetros en el tronco de entre 83M y 88M (aproximadamente 90,1M incluyendo la cabeza de predicción), se evalúan sobre el Long-Range Benchmark (LRB) en tres tareas: expresión de ARN bulk a 98kb, priorización causal de variantes eQTL a 32kb e inicio de transcripción CAGE a 98kb-131kb. La relevancia del trabajo radica en que demuestra que arquitecturas recurrentes compactas pueden superar a modelos mucho mayores como Nucleotide Transformer v2 (500M) en tareas reguladoras de largo alcance.

El modelo se distribuye como una suite con tres variantes de tronco: Unshared-88M (control no recurrente estándar), Loop-88M (pasadas de refinamiento recurrentes con pesos compartidos, ajustables en tiempo de test entre K=1 y K=6 sin parámetros adicionales) y Draft-Verify-88M (codificador rápido con cabeza de verificación de refinamiento). Todas las variantes mantienen una cuarentena estricta de cromosomas (chr8, chr9, chr10 y chr11 excluidos de preentrenamiento, ajuste fino y selección de modelo), lo que refuerza la validez de las métricas reportadas.

La propuesta encaja en la línea de investigación de modelos de ADN de contexto largo, donde el coste computacional y la interpretabilidad son críticos. Frente a aproximaciones de mayor tamaño, el modelo apuesta por escalado en tiempo de test mediante pasadas recurrentes, logrando ganancias de hasta +9,67 pp en R² sin añadir pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de contexto largo con tronco recurrente opcional (variantes Loop y Draft-Verify); control no recurrente (Unshared) |
| Parametros totales | ~83M-88M en el tronco; ~90,1M con cabeza de predicción |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32kb (eQTL), 98kb (ARN bulk y CAGE), 131kb (CAGE) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias genómicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La suite se basa en un tronco transformer de contexto largo con paridad de parámetros controlada (~88M en el tronco, ~90,1M con cabeza). La innovación principal es la incorporación de pasadas recurrentes de refinamiento con pesos compartidos (variante Loop), que pueden ajustarse en tiempo de test entre K=1 y K=6 sin añadir parámetros, y la variante Draft-Verify, que combina un codificador rápido con una cabeza de verificación de refinamiento. El control Unshared-88M es un tronco no recurrente estándar entrenado con los mismos presupuestos de tokens y tracks, lo que permite aislar el efecto de la recurrencia.

El preentrenamiento se realizó de forma progresiva y sistemática: desde cero (0 preentrenamiento), pasando por 3B pares de bases de conservación evolutiva, 3B bp más 12 tracks de cromatina, 12B bp más 32 tracks de cromatina (v3), hasta 18B bp con phyloP. La cuarentena de cromosomas chr8-11 se mantiene estrictamente en todas las fases, incluyendo el ajuste fino y la selección de modelo. No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Predicción de expresión de ARN bulk a partir de contexto genómico de 98kb.
- Priorización causal de variantes eQTL a 32kb (clasificación binaria mediante AUROC).
- Predicción de inicio de transcripción CAGE a 98kb-131kb.
- Escalado en tiempo de test mediante pasadas recurrentes (K ajustable) sin parámetros adicionales.
- Refinamiento iterativo con pesos compartidos (Loop) y verificación draft-verify.
- Integración de señales de conservación evolutiva (phyloP) y tracks de cromatina (12 y 32 tracks).
- No se reporta soporte de tool calling, agentes, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Priorización de variantes reguladoras en estudios de asociación: el modelo clasifica variantes eQTL causales a 32kb con AUROC de 0,7298, adecuado para filtrar candidatos en pipelines de GWAS antes de validación experimental.
- Predicción de expresión génica tejido-específica: con contexto de 98kb y 32 tracks de cromatina, permite estimar el efecto de variantes no codificantes sobre la expresión en distintos tejidos (R² ponderado por varianza de 0,5910).
- Anotación de regiones de inicio de transcripción: la tarea CAGE a 98kb-131kb permite identificar sitios de inicio de transcripción alternativos en regiones reguladoras distales.
- Análisis de impacto de variantes en regiones distales: la ventana de 98kb captura enhancers y promotores alejados del gen, útil en interpretación de variantes en regiones no codificantes.
- Modelado de efectos de conservación evolutiva: la variante entrenada con 18B bp phyloP (R² de 0,6270-0,6376) sirve para evaluar cómo la conservación modula la regulación.
- Investigación en arquitecturas eficientes: las variantes Loop y Draft-Verify permiten estudiar el escalado en tiempo de test como alternativa al escalado en parámetros, con ganancias medibles de +0,68 pp a +1,18 pp frente a controles emparejados.
- Filtrado previo en estudios de regulación: el bajo coste computacional de un tronco de ~88M facilita el despliegue en entornos con recursos limitados para cribar grandes conjuntos de variantes.

## Benchmarks y rendimiento

| Tarea | Modelo | Params | Metrica | Resultado |
|---|---|---|---|---|
| ARN bulk 98kb (chr8, n=990) | Loop-88M (K=2) | ~88M | var-w R² | 0,5910 |
| ARN bulk 98kb | Draft-Verify-88M (K=3) | ~88M | var-w R² | 0,5887 |
| ARN bulk 98kb | Unshared-88M (control) | ~88M | var-w R² | 0,5792 |
| ARN bulk 98kb | NT-v2 | 500M | var-w R² | 0,56-0,57 |
| ARN bulk 98kb (18B bp phyloP) | Loop-88M | ~88M | var-w R² | 0,6270-0,6376 |
| eQTL causal 32kb (chr9+10) | Draft-Verify-88M | ~88M | AUROC | 0,7298 |
| eQTL causal 32kb | Loop-88M (K=2) | ~88M | AUROC | 0,7273 |
| eQTL causal 32kb | Unshared-88M (control) | ~88M | AUROC | 0,7254 |
| eQTL causal 32kb | HyenaDNA | no disponible | AUROC | 0,72 |
| eQTL causal 32kb | Caduceus-PS | no disponible | AUROC | 0,70-0,72 |
| CAGE 98kb-131kb (chr8, n=1.922) | Loop-88M | ~88M | var-w | 0,2410 |
| CAGE 98kb-131kb | HyenaDNA | no disponible | var-w | 0,22 |
| ARN bulk 98kb (escalado test-time) | Loop K=1 | ~88M | var-w R² | 0,5303 |
| ARN bulk 98kb (escalado test-time) | Loop K=3 | ~88M | var-w R² | 0,6270 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un tronco de ~88M en precisión FP16 se estima en torno a 0,2 GB de pesos, aunque no se confirma.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no se confirma ni se especifican modelos concretos.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | ARN bulk 98kb (var-w R²) | eQTL 32kb (AUROC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Autoprior Loop-88M | ~88M | 98kb | 0,5910 | 0,7273 | Apache 2.0 | Hugging Face |
| Autoprior Draft-Verify-88M | ~88M | 98kb | 0,5887 | 0,7298 | Apache 2.0 | Hugging Face |
| Nucleotide Transformer v2 | 500M | no disponible | 0,56-0,57 | no disponible | no disponible | no disponible |
| HyenaDNA | no disponible | no disponible | no disponible | 0,72 | no disponible | no disponible |
| Caduceus-PS | no disponible | no disponible | no disponible | 0,70-0,72 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en genómica reguladora; no es un modelo de lenguaje natural y no soporta tareas de texto general.
- Las métricas se reportan sobre cromosomas en cuarentena (chr8-11), pero la generalización a otros genomas o especies no se documenta.
- No se especifican sesgos de composición del dataset de preentrenamiento ni posibles sesgos por especie o población.
- Riesgo de alucinación no aplica en el sentido habitual, pero las predicciones son estimaciones estadísticas que requieren validación experimental.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre datos de entrenamiento.
- No se proporcionan detalles sobre cuantización, formatos de pesos ni herramientas de despliegue, lo que dificulta la integración en producción.
- El tamaño del repositorio es de 0,0 GB y no hay descargas ni likes, lo que sugiere que los pesos podrían no estar disponibles o ser de acceso reciente.
- La fecha de creación (2026-12-09) es futura respecto a la información habitual, lo que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/Autoprior/dna-eqtl-88m
- Organización Autoprior: https://huggingface.co/Autoprior
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
