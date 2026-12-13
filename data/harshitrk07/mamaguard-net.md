# harshitrk07/MAMAGuard-Net

## Resumen

MAMAGuard-Net es una colección de pesos de segmentación de tumores mamarios en resonancia magnética con contraste dinámico (DCE-MRI) multicéntrica. No es un modelo de lenguaje, sino un conjunto de 25 checkpoints finales de nnU-Net v2 con configuración ResEncL, organizados en cinco configuraciones de aumento de datos (A0 a A4) y cinco folds por configuración, con semilla 20261031. Lo desarrollan Harshit Ravindra Kulkarni, Harshit Aman y Malathi D, y acompaña al manuscrito "Testing Phase-Consistent Intensity Randomization for Multicentre Breast Tumour Segmentation in Dynamic Contrast-Enhanced MRI".

El problema que aborda es la variabilidad de intensidad entre fases en estudios DCE-MRI multicéntricos, que degrada la generalización de los segmentadores. La contribución metodológica es comparar cinco estrategias de aumento, incluida una restricción de orden de fase (A4) y una perturbación de intensidad independiente por fase (A2), frente al aumento estándar de nnU-Net (A1) y la ausencia de aumento (A0). El repositorio ocupa 28,3 GB y la revisión de pesos está marcada como inmutable, con verificación SHA-256 de los 25 checkpoints.

Es relevante ahora porque publica artefactos de validación cruzada reproducibles y con integridad verificable para un pipeline nnU-Net personalizado, algo poco habitual en investigación de imagen médica. La licencia CC BY-NC 4.0 restringe el uso comercial, y los propios autores advierten de que el uso clínico y la generalización a la cohorte independiente de Yunnan no están establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 con configuración ResEncL (CNN de segmentación 3D, encoder residual) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada volumétrica 3D) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints .pth en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | PyTorch (.pth, checkpoint_final.pth) con plans.json y dataset.json por experimento |

## Arquitectura y entrenamiento

La base es nnU-Net v2 en su configuración ResEncL, un pipeline de segmentación 3D que autoconfigura preprocesado, parches y arquitectura a partir del dataset descriptor. Sobre esa base, los autores registran entrenadores personalizados mediante un plugin (`scripts/install_nnunet_plugin.py`) que implementa las cinco variantes de aumento evaluadas: A0 sin aumento, A1 aumento estándar de nnU-Net, A2 perturbación de intensidad independiente por fase, A3 aumento afín compartido y A4 aumento restringido por el orden de fase (kinetics constrained). Cada variante se entrena con cinco folds bajo la misma semilla (20261031), lo que permite una validación cruzada interna comparable entre configuraciones.

Los datos de entrenamiento proceden del dataset MAMA-MIA, distribuido bajo sus propios términos de acceso, reutilización y cita. La entrada se organiza en el orden de canales original: precontraste, postcontraste temprano y postcontraste tardío. No se especifican en la información disponible el número de volúmenes, la composición exacta del dataset ni detalles de función de pérdida o esquema de optimización. Tampoco se documenta el uso de RLHF/DPO, algo no aplicable a este tipo de modelo.

## Capacidades

- Segmentación 3D de tumores mamarios en DCE-MRI multicéntrica, con salida de máscara por vóxel.
- Procesamiento de estudios con tres fases de contraste en orden fijo (precontraste, postcontraste temprano, postcontraste tardío).
- Validación cruzada interna de cinco folds por configuración, con asignación de fold preservada para cada caso.
- Cinco configuraciones de aumento comparables entre sí para análisis de ablación.
- Inferencia mediante `nnUNetv2_predict_from_modelfolder`, con metadatos de planes y dataset incluidos por experimento.
- Verificación de integridad de pesos mediante SHA-256 (archivo SHA256SUMS).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de visión médica especializado.
- No dispone de modo thinking ni de entrada de texto.

## Casos de uso

- Investigación en segmentación de cáncer de mama: permite reproducir la comparación entre cinco estrategias de aumento sobre el mismo split de validación cruzada, aislando el efecto de cada una sobre la calidad de segmentación.
- Estudio de robustez a variaciones de intensidad entre fases: la configuración A2 (perturbación independiente por fase) sirve para analizar cómo afecta la inconsistencia de intensidad entre centros a la segmentación.
- Análisis de consistencia cinética: la configuración A4 (restringida por orden de fase) es adecuada para experimentos que explotan la física del realce de contraste en DCE-MRI.
- Baseline para nuevos métodos de aumento: los checkpoints A0 y A1 proporcionan referencias sin aumento y con aumento estándar de nnU-Net para comparar propuestas metodológicas.
- Evaluación externa controlada: el pipeline permite agrupar predicciones por experimento preservando la asignación de fold original, lo que facilita protocolos de validación honestos.
- Docencia y formación en imagen médica computacional: el repositorio incluye planes, descriptores y pesos verificables, útiles para reproducir un flujo nnU-Net completo con entrenadores personalizados.
- Auditoría de reproducibilidad: los digests SHA-256 y la revisión inmutable permiten verificar que los pesos evaluados coinciden con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (Dice, HD95 u otras) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints ResEncL de nnU-Net v2 en 3D suelen requerir GPUs con al menos 24 GB para parches de tamaño completo, aunque conviene ajustar el tamaño de parche en `plans.json` según la GPU.
- GPU recomendadas: no especificadas por los autores; por el tipo de carga (nnU-Net ResEncL 3D) son razonables A100, H100 y RTX 4090/A6000 para inferencia y entrenamiento.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con parches reducidos, aunque no está confirmado en la información disponible.
- Opciones de despliegue: inferencia mediante `nnUNetv2_predict_from_modelfolder` del propio nnU-Net v2, con el plugin de entrenadores instalado desde el repositorio fuente.
- Latencia y throughput: no disponibles.
- Almacenamiento: el archivo completo ocupa 28,3 GB; conviene descargar solo la configuración necesaria con filtros `--include`.

## Comparativa con modelos similares

| Modelo | Tipo | Configuración | Folds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAMAGuard-Net | nnU-Net v2 ResEncL, 5 variantes de aumento | A0-A4 | 5 por variante | CC BY-NC 4.0 | Hugging Face, revisión inmutable |
| nnU-Net v2 estándar (referencia) | nnU-Net v2 | Aumento estándar | Configurable | Apache 2.0 (código) | GitHub oficial |
| Otros segmentadores de mama en DCE-MRI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre MAMAGuard-Net y alternativas, por lo que la comparación se limita a aspectos de configuración y licencia.

## Limitaciones y advertencias

- Uso clínico no establecido: los propios autores indican que estos pesos solo respaldan investigación con validación cruzada interna.
- Generalización no demostrada a la cohorte independiente de Yunnan.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial; revisar LICENSE y WEIGHTS_TERMS.md antes de cualquier despliegue.
- Dependencia de acceso al dataset MAMA-MIA bajo sus propios términos, que pueden restringir la reutilización.
- Requiere el plugin de entrenadores personalizados del repositorio fuente; sin él, los checkpoints no se cargan en un nnU-Net estándar.
- Orden de canales de entrada fijo (precontraste, postcontraste temprano, postcontraste tardío); alterarlo invalida las predicciones.
- Riesgo de sobreajuste a la distribución de los centros incluidos; no hay evidencia publicada de robustez fuera de esa distribución.
- No se documentan sesgos demográficos ni de adquisición, pero al ser un dataset multicéntrico limitado, pueden existir.
- No hay métricas publicadas en la model card, lo que impide evaluar la calidad objetiva sin ejecutar la inferencia.
- El tamaño del repositorio (28,3 GB) y la necesidad de verificar SHA-256 añaden fricción operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshitrk07/MAMAGuard-Net
- Revisión inmutable de pesos: https://huggingface.co/harshitrk07/MAMAGuard-Net/tree/4e8d231c3ad821be90be8b5c30b329a658c26d59
- Repositorio fuente (snapshot v0.1.0-paper): https://github.com/kulharshit21/MAMAGuard-Net/tree/v0.1.0-paper
- Dataset MAMA-MIA: https://doi.org/10.7303/syn60868042
- DOI del artefacto: https://doi.org/10.57967/hf/11881
