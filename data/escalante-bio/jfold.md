# escalante-bio/jfold

## Resumen

jfold es un repositorio de conversión de modelos de predicción de estructura de proteínas al ecosistema jfold, una implementación en JAX y Equinox mantenida por escalante-bio. No se trata de un modelo único, sino de una colección de 34 checkpoints que reproducen arquitecturas upstream (Boltz-2, Protenix, OpenFold3, ESMFold2, Mol-1, OpenDDE, ProMERA, BioEmu2, AtlasFold y ESMC) con los pesos re-laid out en safetensors y metadatos de procedencia verificables.

El objetivo es ofrecer una vía de inferencia en JAX para modelos que en origen se distribuyen en PyTorch, manteniendo los valores numéricos sin alteración y adjuntando la configuración del sampler de cada modelo upstream. Cada conversión se valida contra el modelo PyTorch original mediante los tests de checkpoints de jfold.

La relevancia actual radica en la fragmentación del ecosistema de predicción estructural: jfold unifica en un único punto de carga (mediante `pretrained.load`) variantes de distinto tamaño (desde 0,4 GB de Protenix Tiny hasta 25,4 GB de ESMC-6B) y licencias (MIT y Apache-2.0), facilitando la evaluación comparativa y el despliegue en stacks JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de modelos de predicción de estructura de proteínas (transformers y variantes específicas por modelo upstream); implementación en JAX/Equinox |
| Parametros totales | No disponible de forma agregada; varía por checkpoint (desde ~0,4 GB de pesos en Protenix Tiny hasta 25,4 GB en ESMC-6B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 o bfloat16 según el modelo (ESMC-300M y ESMC-600M en bfloat16; ESMC-6B en float32; AtlasLM-3B en float32 con valores bfloat16) |
| Idiomas soportados | No disponible (modelos biológicos, no lingüísticos) |
| Licencia | other a nivel de repo; cada checkpoint conserva su licencia upstream (MIT o Apache-2.0 según la tabla de la model card) |
| Formato de pesos | safetensors (weights.safetensors) + model.json con estructura y procedencia |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: convierte checkpoints upstream al formato jfold. Cada modelo conserva la arquitectura de su origen, que abarca desde predicción de estructura de monómeros (ESMFold2, AtlasFold) hasta complejos proteína-ligando (Boltz-2, Protenix, OpenFold3), anticuerpo-antígeno (OpenDDE-ABAG), generación conformacional (BioEmu2) y modelos de lenguaje de proteínas (ESMC-300M/600M/6B, AtlasLM-3B).

La conversión reordena los arrays y los vuelve a serializar sin modificar sus valores, adjuntando en `model.json` el SHA-256 del checkpoint convertido, la versión del paquete upstream y la fecha de conversión. Los modelos ESMFold2 comparten sus language models (esmc_6b, esmc_300m, esmc_600m) almacenados una sola vez y enlazados por `pretrained.load`; la variante experimental los usa redondeados a bfloat16 tal como corre upstream. Los checkpoints del scaling sweep corresponden al paso final (1500k). AtlasFold y AtlasFold-M comparten AtlasLM-3B de la misma forma.

## Capacidades

- Predicción de estructura de proteínas para monómeros (AtlasFold, ESMFold2, OpenFold3).
- Predicción de complejos proteína-proteína y proteína-ligando (Boltz-2, Protenix en sus variantes tiny, mini, base, base_20250630 y v2, Mol-1).
- Predicción de estructura de complejos anticuerpo-antígeno (opendde_abag).
- Generación de ensembles conformacionales (BioEmu2).
- Modelos de lenguaje de proteínas con cabeza masked-LM (esmc_300m_mlm, esmc_600m_mlm, esmc_6b_mlm).
- Checkpoints de ablación de escala con ESMC-300M, ESMC-600M y ESMC-6B (esmfold2_experimental_fast_base*).
- Variantes con cabeza de confianza añadida (esmfold2_experimental_fast_base300m_confidence y base600m_confidence, con la cabeza de FastPLMs).
- Carga programática mediante `pretrained.load("<nombre>")` con descarga automática del directorio correspondiente.
- Verificación de pesos legibles con numpy sin dependencia de JAX para el formato safetensors.

## Casos de uso

- Predicción de estructura de monómeros en pipelines de biología estructural: cargar `atlasfold` o `esmfold2` con `pretrained.load` y obtener coordenadas atómicas para validación experimental.
- Modelado de complejos proteína-ligando en drug discovery: usar `boltz2` o `protenix_base` para predecir poses de unión antes de simulaciones de dinámica molecular.
- Diseño de anticuerpos: emplear `opendde_abag` para predecir la interfaz anticuerpo-antígeno y priorizar candidatos en campañas de screening.
- Estudios de flexibilidad conformacional: ejecutar `bioemu2` para generar ensembles que capturen estados alternativos de una proteína.
- Embeddings de proteínas para modelos downstream: usar `esmc_300m_mlm`, `esmc_600m_mlm` o `esmc_6b_mlm` como extractores de representaciones en tareas de anotación funcional.
- Análisis de escalado: comparar `esmfold2_experimental_fast_base300m`, `base600m` y `base6b` para estudiar el efecto del tamaño del language model en la calidad de la estructura predicha.
- Reproducibilidad de resultados publicados: al conservar los pesos upstream sin modificar y adjuntar el SHA-256, permite auditar predicciones frente a las versiones PyTorch originales.
- Despliegue en stacks JAX: integrar la inferencia en infraestructura JAX/Equinox existente sin mantener dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dependiente del checkpoint. Los modelos pequeños (protenix_tiny 0,4 GB, protenix_mini 0,5 GB, esmfold2_fast 0,8 GB, atlasfold 0,9 GB) pueden caber en GPUs consumer de 8-16 GB. Los modelos medianos (boltz2 2,0 GB, mol1_base 2,3 GB, opendde_v1 2,6 GB) requieren al menos 16-24 GB. ESMC-6B (25,4 GB) y AtlasLM-3B (12,2 GB) exigen GPUs de 40-80 GB.
- GPU recomendadas: RTX 4090 (24 GB) para la mayoría de checkpoints; A100 40/80 GB o H100 para ESMC-6B y AtlasLM-3B.
- Cabe en consumer GPU: sí para los checkpoints de menos de ~2,5 GB con cuantización o en float32 según el caso; no para ESMC-6B ni AtlasLM-3B.
- Opciones de despliegue: jfold (JAX/Equinox) es el runtime nativo; también es posible cargar los safetensors con numpy y reimplementar la inferencia en otro framework.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Runtime |
|---|---|---|---|---|
| jfold (boltz2) | Predicción de complejos | 2,0 GB | MIT | JAX/Equinox |
| Boltz-2 (upstream) | Predicción de complejos | 2,0 GB | MIT | PyTorch |
| jfold (protenix_base) | Predicción de complejos | 1,5 GB | Apache-2.0 | JAX/Equinox |
| Protenix (upstream) | Predicción de complejos | 1,5 GB | Apache-2.0 | PyTorch |
| jfold (esmfold2) | Predicción de monómeros | 0,9 GB | MIT | JAX/Equinox |
| ESMFold2 (upstream) | Predicción de monómeros | 0,9 GB | MIT | PyTorch |

La comparativa relevante es frente a los modelos upstream: jfold ofrece los mismos pesos con valores idénticos y verificación criptográfica, pero en un runtime JAX en lugar de PyTorch. No se dispone de datos de rendimiento comparativo entre ambos runtimes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una conversión, no un modelo entrenado: la calidad de las predicciones depende enteramente de los checkpoints upstream.
- La licencia a nivel de repo es "other"; cada checkpoint conserva su licencia MIT o Apache-2.0, por lo que el uso comercial debe verificarse modelo a modelo.
- El tamaño total del repo (108,9 GB) implica descargas pesadas; `pretrained.load` descarga solo el directorio del modelo solicitado, pero ESMC-6B y AtlasLM-3B siguen siendo muy voluminosos.
- Los modelos experimentales de ESMFold2 y los checkpoints del scaling sweep pueden presentar comportamiento distinto al de las versiones estables.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas al no ser modelos lingüísticos.
- La ausencia de benchmarks publicados en la información disponible impide validar el rendimiento frente a alternativas.
- El runtime jfold (JAX/Equinox) puede no cubrir todas las optimizaciones de los runtimes PyTorch upstream; no se dispone de datos de latencia comparativa.
- La fecha de creación del repo (2026-11-06) y las referencias a checkpoints con fechas futuras (20250630, 2606, 260703) deben tratarse con cautela en un contexto de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/escalante-bio/jfold
- Repositorio jfold en GitHub: https://github.com/escalante-bio/jfold
- Mol-1 en GitHub: https://github.com/molence/Mol-1
