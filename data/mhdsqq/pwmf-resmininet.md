# mhdsqq/PWMF-Resmininet

## Resumen

PWMF-Resmininet es una reproducción limpia y autocontenida de los experimentos GOTOV presentados en el artículo "PWMF-ResMiniNet: a novel lightweight deep learning and fusion framework combining precision-weighted integration of multiple CNNs for wearable sensor-based human activity recognition" (Sakka et al., IEEE Access, 2025). No es un modelo de lenguaje: es un modelo de clasificación de actividades humanas (HAR) a partir de series temporales de sensores vestibles, publicado por el autor mhdsqq en Hugging Face bajo licencia MIT.

El repositorio incluye los checkpoints de los seis modelos base `SimpleCNNResidual` (125.056 parámetros cada uno) y los dos checkpoints balanceados de `ResMiniNet` (30.416 parámetros por modalidad, época 75), junto con lógica, predicciones almacenadas y scripts de auditoría de FLOPs. La propuesta central es un esquema de fusión de múltiples CNN por integración ponderada por precisión (PWMF, precision-weighted model fusion) que combina clasificadores entrenados sobre tobillo, muñeca y pecho, reduciendo parámetros un 75,68 % y FLOPs un 60,89 % respecto a la línea base CNN residual.

Es relevante porque ofrece resultados verificables y reproducibles sobre el dataset GOTOV (20 participantes, 12 entrenamiento / 4 validación / 4 test), con coincidencia casi exacta con la F1 del artículo (90,11 % reproducido frente a 90,18 % publicado en la configuración PWMF-ResMiniNet-a-w-b) y documentación explícita de las discrepancias detectadas en el artículo original, como las cifras de FLOPs inconsistentes de las tablas 5, 6 y 12.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (SimpleCNNResidual) y CNN residual ligera (ResMiniNet) sobre mapas Gramian Angular Field; fusión PWMF/RWMF/FWMF |
| Parametros totales | 125.056 (SimpleCNNResidual), 30.416 (ResMiniNet por modalidad), 60.832 (PWMF-ResMiniNet-a-w-b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de series temporales); entrada de 8×64×64 y variantes 16×16 citadas en el artículo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | checkpoints de PyTorch (no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. Por un lado, `SimpleCNNResidual`, una CNN residual de 125.056 parámetros y 151,499 M de FLOPs exactos con entrada 8×64×64, que procesa series temporales de sensores transformadas en representaciones Gramian Angular Difference Fields (GADF). Por otro, `ResMiniNet`, una variante ligera de 30.416 parámetros y 59.247 M de FLOPs (reducción del 75,68 % en parámetros y del 60,89 % en FLOPs frente a SimpleCNNResidual), diseñada en la Fig. 20 del artículo y entrenada durante 75 épocas según la Tabla 10.

La fusión PWMF combina las salidas de los clasificadores por modalidad (tobillo, muñeca y pecho) con pesos derivados de la precisión de cada uno; se evalúan cuatro configuraciones (PWMF-all, PWMF-all-not-b, PWMF-all-b y PWMF-2a-2w) y variantes RWMF y FWMF. El preprocesamiento incluye normalización global estimada solo en entrenamiento, RobustScaler por participante sobre (x, y, z, SignalMag) y cálculo nativo en GPU de GADF con `sin(φ_i − φ_j)` para preservar la amplitud. El entrenamiento usa pesos de clase por sensor, `ReduceLROnPlateau` compatible con PyTorch 2.7 y semilla 42. No se aplica RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación de actividades humanas (HAR) a partir de acelerómetro y señales vestibles de tobillo, muñeca y pecho.
- Procesamiento de series temporales mediante representaciones de imagen GADF.
- Fusión de múltiples clasificadores CNN por ponderación de precisión (PWMF) y variantes RWMF y FWMF.
- Inferencia ligera en CPU/GPU con modelos de 30.416 a 125.056 parámetros.
- Auditoría de complejidad y FLOPs exactos con `FlopCounterMode` de PyTorch.
- Generación reproducible de tablas experimentales (tablas 1, 3, 5, 6, 7 y 8 del artículo).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Clasificación de actividades con sensores wearables en investigación académica: el modelo clasifica actividades físicas a partir de datos de tobillo, muñeca y pecho con F1 del 94,74 % en la configuración PWMF-2a-2w, siendo adecuado como línea base reproducible sobre GOTOV.
- Despliegue en dispositivos con recursos limitados: ResMiniNet con 30.416 parámetros y 59.247 M de FLOPs permite inferencia en microcontroladores o móviles para aplicaciones de salud y fitness.
- Monitorización de rehabilitación: el modelo puede integrarse en protocolos de seguimiento de pacientes con sensores portátiles para identificar actividades concretas y cuantificar adherencia.
- Evaluación de gasto energético: el repositorio proviene del dataset GOTOV (Human Physical Activity and Energy Expenditure), por lo que puede embeberse en pipelines de estimación del gasto energético a partir de la actividad reconocida.
- Benchmarking de nuevas arquitecturas HAR: los checkpoints y scripts permiten comparar variantes CNN, fusiones o representaciones temporales frente a una línea base con métricas verificadas.
- Investigación en fusión de modelos: PWMF, RWMF y FWMF resultan ilustrativos para estudiar ponderación por precisión de clasificadores con diferentes dominios de entrada (tobillo, muñeca, pecho).
- Educación y replicación de artículos: el notebook y los scripts permiten reproducir las tablas del artículo IEEE Access con salidas precalculadas, sin necesidad de GPU ni dataset bruto.

## Benchmarks y rendimiento

Resultados sobre GOTOV (20 participantes: 12 entrenamiento, 4 validación, 4 test, semilla 42):

| Tabla | Modelo / fusion | Parametros | FLOPs exactos @ 64x64 | F1 repro | F1 articulo | Delta F1 |
|---|---|---|---:|---:|---:|---:|
| Tabla 1 | Ankle | 125.056 | 151,499 M | 61,92 % | 65,55 % | -3,63 |
| Tabla 1 | Ankle-balanced | 125.056 | 151,499 M | 82,57 % | 77,13 % | +5,44 |
| Tabla 1 | Wrist | 125.056 | 151,499 M | 65,10 % | 62,99 % | +2,11 |
| Tabla 1 | Wrist-balanced | 125.056 | 151,499 M | 77,83 % | 73,51 % | +4,32 |
| Tabla 1 | Chest | 125.056 | 151,499 M | 45,91 % | 50,96 % | -5,05 |
| Tabla 1 | Chest-balanced | 125.056 | 151,499 M | 60,10 % | 54,59 % | +5,51 |
| Tabla 3 | PWMF-all | no disponible | no disponible | 86,75 % | 83,39 % | +3,36 |
| Tabla 3 | PWMF-all-not-b | no disponible | no disponible | 75,52 % | 76,00 % | -0,48 |
| Tabla 3 | PWMF-all-b | no disponible | no disponible | 87,51 % | 82,38 % | +5,13 |
| Tabla 3 / 7 | PWMF-2a-2w | no disponible | no disponible | 94,74 % | 93,08 % | +1,66 |
| Tabla 5 | Ankle-ResMiniNet-b | 30.416 | 59,247 M | 74,80 % | 75,85 % | -1,05 |
| Tabla 6 | Wrist-ResMiniNet-b | 30.416 | 59,247 M | 75,54 % | 71,28 % | +4,26 |
| Tabla 7 / 8 | PWMF-ResMiniNet-a-w-b | 60.832 | 118,493 M | 90,11 % | 90,18 % | -0,07 |
| Tabla 8 | RWMF-ResMiniNet-a-w-b | 60.832 | 118,493 M | 90,20 % | 89,53 % | +0,67 |
| Tabla 8 | FWMF-ResMiniNet-a-w-b | 60.832 | 118,493 M | 90,09 % | 89,46 % | +0,63 |

Nota del autor: las cifras de FLOPs impresas en las tablas 5, 6 y 12 del artículo (8,131 M y 3,769 M) son incompatibles con la entrada 64×64 declarada y encajan con una entrada 16×16; la auditoría con `FlopCounterMode` da 151,499 M y 59,247 M respectivamente.

## Requisitos de hardware

- VRAM para inferencia: mínima; los modelos tienen entre 30.416 y 125.056 parámetros (menos de 1 MB de pesos en fp32 por modelo) y la entrada es 8×64×64, por lo que el consumo se sitúa muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 20xx en adelante, A100, H100) es sobrada. El autor indica también ejecución en CPU sin problema para la verificación de tablas.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores o móviles; ResMiniNet de 30.416 parámetros resulta especialmente adecuado para edge.
- Opciones de despliegue: PyTorch nativo con los scripts `reproduce.py`, `reproduce_resmininet.py` y `build_paper_tables.py`; no se documenta exportación a ONNX, TorchScript ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la ficha del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | F1 en GOTOV | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SimpleCNNResidual (PWMF-all-b) | 125.056 | 8×64×64 | 87,51 % (repro) | MIT | Hugging Face (checkpoints) |
| ResMiniNet (Ankle-balanced) | 30.416 | 8×64×64 | 74,80 % (repro) | MIT | Hugging Face (checkpoints) |
| PWMF-ResMiniNet-a-w-b | 60.832 | 8×64×64 | 90,11 % (repro) | MIT | Hugging Face (checkpoints) |
| Otros modelos HAR sobre GOTOV | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos HAR alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre GOTOV (20 participantes, división 12/4/4); su generalización a otros usuarios, sensores o protocolos no está validada.
- El repositorio no incluye el dataset bruto; es necesario descargar el archivo GOTOV por separado para reentrenar.
- El artículo original impreso contiene cifras de FLOPs inconsistentes en las tablas 5, 6 y 12; no deben usarse como referencia sin consultar `REPORT.md`.
- La F1 de SimpleCNNResidual (Ankle sin balanceo, 61,92 % repro frente a 65,55 % artículo; Chest, 45,91 % frente a 50,96 %) presenta diferencias notables; los resultados no siempre coinciden exactamente con el artículo.
- Riesgo de sobreajuste a la semilla 42 y a la partición de participantes empleada.
- No apto para tareas fuera del reconocimiento de actividad con sensores inerciales (no es un modelo de lenguaje ni multimodal).
- Licencia MIT: permite uso comercial, pero requiere atribución y citación del artículo de Sakka et al. (2025).
- No se documentan sesgos demográficos ni análisis de subgrupos; el dataset es de 20 participantes y su composición no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhdsqq/PWMF-Resmininet
- DOI del artículo: https://doi.org/10.1109/ACCESS.2025.3642079
- DOI de la ficha del modelo: https://doi.org/10.57967/hf/12824
- Repositorio de archivos (notebook, scripts, checkpoints, salidas y `REPORT.md`): incluido en la página del modelo en Hugging Face
- Dataset GOTOV (referenciado en la model card): archivo `GOTOV_Human_Physical_Activity_and_Energy_Expenditure_Dataset_on.zip`, no incluido en el repositorio
