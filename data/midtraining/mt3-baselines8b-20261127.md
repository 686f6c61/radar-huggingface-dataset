# midtraining/mt3-baselines8b-20261127

## Resumen

MT3 (baselines8b-20261127) es un repositorio de artefactos de investigación publicado por el usuario `midtraining` en Hugging Face. No contiene un modelo entrenado listo para inferencia, sino el paquete de implementación de referencia (`baselines8b_v2/`) que reproduce las cinco filas de la Tabla 1 de un artículo sobre *mid-training*: SAM, OPUS, Dispersion Loss, CDMA y MergeMix. Cada método se ejecuta sobre el mismo esqueleto experimental (el *ladder* `ScalingLadder`, un flujo fijo de 8B tokens, SFT estándar y el mismo paquete de benchmarks), de modo que las comparaciones sean atribuibles únicamente al método.

El modelo base sobre el que se ejecutan todos los brazos es Qwen3-1.7B-Base, según se deduce de los identificadores de trabajo (`L2_qwen3-1.7b_*_D8B_s2027`). El repositorio no incluye pesos del modelo base ni checkpoints finales; incluye código de entrenamiento, configuraciones, scripts de instalación (`setup_all.sh`), verificaciones de integridad (`SHA256.json`) y material de registro de reglas (`mergemix/REGISTRATION.md`).

Su relevancia es metodológica: estandariza cómo se comparan técnicas de selección y mezcla de datos durante la fase de *mid-training* (8B tokens sobre un modelo de 1.7B parámetros), con pruebas de humo en GPU obligatorias antes de encolar trabajos y con documentación explícita de cada desviación respecto a los artículos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no define una arquitectura propia; los trabajos se ejecutan sobre Qwen3-1.7B-Base) |
| Parametros totales | No disponible para el repositorio; el modelo base referenciado es de 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible a nivel de repositorio; componentes con licencias individuales: Dispersion Loss (Yale, no comercial), OPUS (MIT), LightGBM (MIT), funciones lm-eval 0.4.12 (MIT) |
| Formato de pesos | safetensors (etiqueta del repo); el contenido principal son scripts y configuraciones, no pesos |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: define cinco brazos experimentales de *mid-training* sobre Qwen3-1.7B-Base con un presupuesto fijo de 8B tokens y 8 GPUs. SAM aplica la actualización de dos pasadas oficial de OLMo (rho 0.05) alrededor de AdamW. OPUS usa el selector oficial (16 de 32 filas candidatas por rango, ventanas de 512 tokens, *greedy* estocástico con T 0.9, precondicionador AdamW y un proxy Tulu de 30M tokens), cargando el coste de todos los candidatos puntuados. Dispersion Loss combina entropía cruzada con 0.1 veces el término de dispersión angular (tau 1) sobre los estados ocultos de cada capa, muestreando 256 posiciones por fila empaquetada, usando la clase `DispersionLoss` oficial incluida sin modificar.

CDMA ordena las fuentes por calidad DCLM-fastText ascendente, las intercala por cuota de tokens, fija el LR final en 0.367 veces el pico y aplica EMA (alpha 0.2) sobre los seis últimos checkpoints. MergeMix entrena tres expertos de dominio (200M tokens, LR constante), puntúa 40 semillas mezcladas sobre un conjunto de desarrollo disjunto de los 18 benchmarks, ajusta un LightGBM y verifica el alpha óptimo antes de un *mid-training* de 8B tokens sobre la mezcla estática resultante.

La infraestructura exige una prueba de humo a tamaño completo en GPU por método (`logs/GPU_SMOKE.json`) antes de escribir los trabajos en la cola, y el paquete incluye `SHA256.json` con el hash de cada fichero para garantizar reproducibilidad.

## Capacidades

- Reproducción de cinco métodos de selección y mezcla de datos de *mid-training* bajo un protocolo común.
- Ejecución de trabajos parametrizados por brazo (`L2_qwen3-1.7b_<metodo>_D8B_s2027`) sobre un mismo flujo de tokens.
- Instalación automatizada mediante `baselines8b_v2/setup_all.sh` con validación de GPU.
- Verificación de integridad de ficheros mediante `SHA256.json`.
- Registro formal de reglas de MergeMix en `mergemix/REGISTRATION.md`.
- Evaluación sobre 18 benchmarks mediante funciones de lm-eval 0.4.12 adaptadas en `dev_tasks.py`.
- No es un modelo de inferencia: no genera texto, no soporta *tool calling* ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Reproducción de resultados de la Tabla 1: descargar `baselines8b_v2/`, colocarlo en la raíz de un *bundle* inicializado y lanzar `setup_all.sh` para regenerar las cinco filas con el mismo flujo de 8B tokens.
- Comparación controlada de métodos de selección de datos: útil para investigadores que necesitan aislar el efecto de SAM, OPUS, Dispersion Loss, CDMA o MergeMix sin confundirlo con cambios en el dataset o el optimizador.
- Auditoría de implementaciones: el repositorio documenta en `README_CN.md` cada diferencia respecto a los artículos originales y su justificación, lo que permite validar réplicas.
- Punto de partida para *mid-training* sobre Qwen3-1.7B-Base: los scripts sirven como plantilla para aplicar estas técnicas a otros modelos del mismo tamaño con 8 GPUs.
- Estudio de mezcla de dominios con MergeMix: el pipeline de expertos de dominio, puntuación de semillas y ajuste LightGBM es reutilizable para diseñar mezclas estáticas en otros corpus.
- Verificación de infraestructura: la prueba de humo GPU obligatoria y el manifiesto SHA256 facilitan la integración en clústeres con requisitos de reproducibilidad.
- Docencia y formación: el paquete ilustra de forma completa un experimento de investigación con control estricto de variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona 18 benchmarks y un conjunto de desarrollo con ítems de GSM8K, MATH, MBPP, MMLU, ARC, HellaSwag, WinoGrande, BoolQ y CommonsenseQA, pero no incluye cifras de rendimiento de ninguno de los brazos.

## Requisitos de hardware

- GPU: los trabajos están diseñados para 8 GPUs por ejecución (indicado explícitamente en el título de la model card).
- Prueba de humo: requiere una GPU libre (`SMOKE_GPU=<una tarjeta libre>`) antes de encolar trabajos.
- VRAM estimada: no disponible. El modelo base es de 1.7B parámetros, pero el repositorio no publica requisitos de memoria por método (OPUS y MergeMix añaden coste adicional: 32 candidatos por rango y 40 semillas puntuadas, respectivamente).
- Viabilidad en GPU de consumo: no disponible; el diseño asume 8 GPUs, aunque el modelo base de 1.7B podría entrenarse en configuraciones menores con ajustes no documentados.
- Opciones de despliegue: no aplica (no hay pesos de inferencia). El repositorio se usa con `huggingface-cli download` y un entorno Python propio del *ladder*.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo desplegable y no se han publicado comparaciones con otros paquetes de reproducción o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: no contiene pesos entrenados ni pipeline definido.
- La licencia del repositorio no está especificada; el uso comercial requiere revisar cada componente por separado.
- El código de Dispersion Loss está bajo licencia no comercial de Yale, lo que restringe su uso a investigación no comercial.
- El conjunto de desarrollo de MergeMix incorpora ítems de datasets públicos (GSM8K, MATH, MBPP, MMLU, ARC, HellaSwag, WinoGrande, BoolQ, CommonsenseQA) sujetos a sus propias licencias.
- Los resultados solo son válidos bajo el protocolo exacto (mismo flujo de 8B tokens, mismo SFT, mismo paquete de benchmarks); cualquier desviación invalida la comparación.
- La primera versión del repositorio (commit `3dd78735`) incluía Chameleon, ICPT y Rho-1, retirados por dejar de ser métodos de la Tabla 1; los trabajos de SAM y OPUS iniciados desde esa versión siguen siendo válidos según el autor.
- No hay información sobre sesgos, alucinación o cobertura idiomática, al no tratarse de un modelo de lenguaje desplegado.
- Riesgo de reproducibilidad dependiente del entorno: el autor exige que la prueba de humo pase en la máquina concreta antes de encolar, lo que sugiere sensibilidad a la configuración de hardware y drivers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/midtraining/mt3-baselines8b-20261127
- SAM: Watts et al., ICML 2026, OpenReview CHvRfubYke ("Sharpness-Aware Pretraining Mitigates Catastrophic Forgetting")
- OPUS: Wang et al., ICML 2026, OpenReview lcLxGrk5N9
- Dispersion Loss: Liu et al., ICML 2026, arXiv 2602.00217
- CDMA: Luo et al., ICLR 2026 (Oral), arXiv 2511.18903
- MergeMix: Wang, Tian et al., ICML 2026, arXiv 2601.17858
- Ficheros internos relevantes: `baselines8b_v2/README_CN.md`, `baselines8b_v2/mergemix/REGISTRATION.md`, `SHA256.json`, `logs/GPU_SMOKE.json`
