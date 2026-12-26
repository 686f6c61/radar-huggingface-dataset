# abiesssssss/PhysicalSDC-run1

## Resumen

PhysicalSDC-run1 es un modelo de recuperación de retrodifusión atmosférica desarrollado por abiesssssss (Tianchi Xu y coautores, según la model card) que estima la retrodifusión no atenuada a partir de un solo perfil lidar (curtain) de 355 o 532 nm. Está asociado al artículo *The Floor Is Not the Limit: Representing Physics-Aligned Weak LiDAR Returns* (KDD 2027, arXiv:2507.11085) y forma parte de los tres runs emparejados de PhysicalSDC reportados en la Tabla 1 del paper.

El modelo resuelve la tarea de invertir la atenuación en señales lidar débiles: incorpora un canal de entrada libre de parámetros que preserva retornos positivos débiles por debajo del umbral nominal ("floor"). El backbone de recuperación está adaptado de AdaIR y se entrenó desde cero sobre el conjunto AtmosBench, con una entrada de 200×200 celdas de retrodifusión total atenuada (m⁻¹ sr⁻¹) y una salida con la misma rejilla y unidades.

Su relevancia es acotada: se trata de un modelo de investigación entrenado con perfiles simulados, publicado bajo licencia CC BY 4.0, cuyo uso principal es la experimentación reproducible en ciencias atmosféricas y teledetección, no la inferencia de texto ni tareas generativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de recuperación adaptado de AdaIR (red de traducción de imágenes), entrenado desde cero sobre AtmosBench |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 200 × 200 celdas por perfil lidar |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo numérico, no textual) |
| Licencia | cc-by-4.0 |
| Formato de pesos | checkpoint PyTorch (`physicalsdc_run1.pt`, librería pytorch) |

## Arquitectura y entrenamiento

El modelo emplea un backbone de recuperación adaptado de AdaIR (componente de terceros con licencia propia) y entrenado desde cero sobre el dataset AtmosBench. La entrada es un único curtain lidar de 200×200 con retrodifusión total atenuada en unidades m⁻¹ sr⁻¹, orientado de abajo arriba; la salida es el coeficiente de retrodifusión en la misma rejilla y unidades. Un canal de entrada libre de parámetros preserva los retornos positivos débiles que caen por debajo del umbral nominal, lo que constituye la principal innovación física del método.

Los detalles concretos de entrenamiento disponibles son: semilla 20260710, época 9 seleccionada sobre validación, y entrenamiento sobre perfiles simulados. El conjunto de test completo contiene 3.024 pares procedentes de cuatro eventos de simulación reservados, y el paper reporta media y desviación estándar muestral sobre tres semillas emparejadas. No se informa del número de tokens, composición del dataset ni de si hubo RLHF/DPO (no aplica a un modelo de regresión numérica). Los pesos corresponden a la release original PhysicalSDC v1.1.3.

## Capacidades

- Estimación de retrodifusión no atenuada a partir de un perfil lidar de 355 nm o 532 nm.
- Preservación de retornos débiles positivos por debajo del umbral nominal mediante un canal de entrada libre de parámetros.
- Procesamiento de rejillas de 200×200 celdas con orientación bottom-up.
- Inferencia sobre CPU (el repositorio incluye un flujo de evaluación “smoke” en CPU sobre ocho pares de ejemplo).
- No soporta generación de texto, razonamiento, código, matemáticas, visión genérica, tool calling, agentes ni capacidades multilingües, al ser un modelo numérico específico de teledetección.
- Resultado de referencia en los ocho pares de ejemplo: log MAE aproximado de 0,01836 dex.

## Casos de uso

- Evaluación reproducible de algoritmos de inversión lidar: el modelo sirve como baseline para comparar métodos de recuperación de retrodifusión sobre el split de test de AtmosBench (3.024 pares de cuatro eventos simulados).
- Investigación en ciencias atmosféricas: estimación de coeficientes de retrodifusión a partir de señales atenuadas en estudios de aerosoles y nubes con lidar de 355/532 nm.
- Validación de pipelines de teledetección: el flujo de evaluación incluido permite comprobar la integración de checkpoints y normalizaciones antes de escalar a datos completos.
- Desarrollo de métodos físicamente alineados: uso del canal de entrada sin parámetros como referencia para diseñar variantes que retengan retornos débiles.
- Reproducción de resultados de paper: ejecución de los tres runs emparejados (PhysicalSDC-run1 es uno de ellos) para verificar las cifras de la Tabla 1.
- Experimentación en CPU con recursos limitados: el modo “smoke” sobre ocho pares permite pruebas rápidas sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. El único dato numérico aportado es el log MAE aproximado de 0,01836 dex sobre los ocho pares de ejemplo del split de test (modo smoke en CPU). El paper reporta media y desviación estándar sobre tres semillas emparejadas para el split de test completo (3.024 pares), pero esas cifras no están incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere un checkpoint pequeño, pero no se detalla el consumo de memoria.
- GPU recomendadas: no disponible; el flujo documentado funciona en CPU.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del checkpoint (0,1 GB) y la entrada de 200×200, aunque no hay confirmación explícita.
- Opciones de despliegue: PyTorch con el script `code/scripts/evaluate.py` del repositorio AtmosBench; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhysicalSDC-run1 | Recuperación de retrodifusión lidar (backbone AdaIR) | 200×200, 355/532 nm | CC BY 4.0 | Hugging Face + repo AtmosBench v1.1.3 |
| PhysicalSDC-run2 y run3 | Mismos tres runs emparejados del paper | Igual | CC BY 4.0 (según release) | No confirmada en la información disponible |
| AdaIR | Backbone de restauración de imágenes (origen de la arquitectura) | Imágenes genéricas | Licencia propia del upstream | Repositorio de terceros (THIRD_PARTY.md) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con perfiles simulados: las comparaciones sobre datos lidar medidos requieren registro y máscaras de validez específicas del producto.
- Modelo de investigación, no un producto listo para producción.
- No es un modelo de lenguaje: no tiene capacidades textuales, multilingües ni de razonamiento; las filas de idiomas y contexto no aplican.
- Restricciones de licencia: los pesos se publican bajo CC BY 4.0 con obligación de atribución (citar a Tianchi Xu y coautores, enlazar el paper e identificar el checkpoint); el código de inferencia y los componentes upstream conservan sus propias licencias.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones poco fiables fuera de la distribución de los datos simulados de entrenamiento.
- Sesgos conocidos: no disponibles.
- Cifras de rendimiento limitadas a un smoke test de ocho pares en la documentación disponible; no debe extrapolarse el log MAE de 0,01836 dex al conjunto completo sin consultar el paper.

## Enlaces

- Hugging Face: https://huggingface.co/abiesssssss/PhysicalSDC-run1
- Paper (arXiv): https://arxiv.org/abs/2507.11085
- Repositorio de código (AtmosBench): https://github.com/TianchiXu1/AtmosBench
- Guía de reproducibilidad: https://github.com/TianchiXu1/AtmosBench/blob/main/code/REPRODUCIBILITY.md
- Componentes de terceros: https://github.com/TianchiXu1/AtmosBench/blob/main/code/THIRD_PARTY.md
- Release de pesos v1.1.3: https://github.com/TianchiXu1/AtmosBench/releases/tag/v1.1.3
- Licencia de datos: https://github.com/TianchiXu1/AtmosBench/blob/main/atmosbench/LICENSE-DATA.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset AtmosBench: https://huggingface.co/datasets/abiesssssss/AtmosBench
