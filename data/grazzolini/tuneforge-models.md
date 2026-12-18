# grazzolini/tuneforge-models

## Resumen

TuneForge model catalog es un repositorio de Hugging Face que distribuye versiones convertidas y verificadas de modelos de recuperación de información musical (MIR, por sus siglas en inglés) para su uso en la aplicación TuneForge. No es un modelo entrenado por el autor: se trata de un catálogo de artefactos de terceros empaquetados con manifiestos, licencias y sumas de comprobación SHA256, orientados a tareas de análisis de audio como el reconocimiento de acordes y el seguimiento de pulso y compás.

El catálogo incluye dos familias en el momento de la última actualización: Crema 0.2.0, para reconocimiento de acordes, exportado a ONNX (opset 18) para ONNX Runtime 1.29.0 en CPU bajo licencia BSD 2-Clause; y Beat This 1.1.0 en la variante `small0`, para seguimiento de pulso y compás, exportado a ExecuTorch PTE en FP32 para ExecuTorch 1.4.0 con backend XNNPACK bajo licencia MIT. El repositorio ocupa aproximadamente 0,1 GB y presenta un pipeline de publicación reproducible con credenciales OIDC de corta duración y atestaciones de procedencia.

Su relevancia radica en que ofrece artefactos de MIR listos para integrar en aplicaciones de escritorio y móviles con runtimes ligeros (ONNX Runtime, ExecuTorch), evitando la dependencia de frameworks de aprendizaje profundo pesados. No obstante, al tratarse de un catálogo de modelos de terceros, la información técnica detallada de cada arquitectura reside en las tarjetas de cada familia y no en la tarjeta raíz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de terceros empaquetados; Crema y Beat This) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | FP32 (Beat This PTE); cuantizacion de Crema no disponible |
| Idiomas soportados | no disponible (entrada de audio, no texto) |
| Licencia | BSD 2-Clause (Crema); MIT (Beat This); runtime BSD 3-Clause |
| Formato de pesos | ONNX opset 18 (Crema); ExecuTorch PTE (Beat This) |

## Arquitectura y entrenamiento

La tarjeta raíz no describe la arquitectura interna de los modelos, ya que TuneForge no los entrena ni los modifica en su topología: únicamente realiza conversiones reproducibles a formatos de despliegue ligeros. Crema 0.2.0 se exporta a ONNX opset 18 para ejecutarse sobre ONNX Runtime 1.29.0 en CPU, e incluye su estado de runtime fijo. Beat This 1.1.0 `small0` se exporta a ExecuTorch PTE en precisión FP32 para ExecuTorch 1.4.0 con backend XNNPACK; en este caso, la distribución de la aplicación debe aportar el runtime.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones técnicas de los modelos subyacentes en la información proporcionada. El proceso de publicación del catálogo sí está documentado: flujos de trabajo aprobados por mantenedores, credenciales OIDC de corta duración, verificación anónima de bytes y atestaciones de procedencia de artefactos, con sumas SHA256 en la raíz de cada familia.

## Capacidades

- Reconocimiento de acordes musicales (familia Crema).
- Seguimiento de pulso y compás, incluyendo downbeats (familia Beat This).
- Procesamiento de audio como modalidad de entrada, no de texto.
- Ejecución en CPU mediante ONNX Runtime (Crema) y en dispositivos con XNNPACK (Beat This).
- Verificación de integridad de artefactos mediante sumas SHA256 y manifiestos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no es un modelo de lenguaje).
- Modo thinking, visión o audio generativo: no disponible.

## Casos de uso

- Análisis armónico de canciones en aplicaciones de escritorio: integrar Crema 0.2.0 vía ONNX Runtime en CPU para extraer la progresión de acordes de un archivo de audio sin requerir GPU ni frameworks pesados.
- Detección de tempo y compás en herramientas de DJ o edición musical: usar Beat This `small0` en formato PTE para obtener pulsos y downbeats en tiempo real sobre dispositivos con XNNPACK.
- Sincronización de letras o partituras con audio: combinar la salida de acordes de Crema con los pulsos de Beat This para alinear eventos musicales en una línea temporal.
- Aplicaciones móviles de práctica musical: el formato ExecuTorch PTE permite desplegar el seguimiento de pulso en Android o iOS con un runtime ligero, aportado por la distribución de la aplicación.
- Herramientas de etiquetado y anotación de datasets MIR: ejecutar ambos modelos en lote sobre corpus de audio para generar anotaciones preliminares de acordes y compás.
- Verificación de cadena de suministro en pipelines de publicación: emplear los manifiestos y `SHA256SUMS` del catálogo para auditar la integridad de los artefactos antes de empaquetarlos en una release.
- Reproducción de conversiones: utilizar el repositorio Git de TuneForge models para regenerar los artefactos con el tooling de conversión y los flujos de publicación documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; ambos artefactos están orientados a ejecución en CPU (ONNX Runtime) y en dispositivos con XNNPACK (ExecuTorch), no a GPU.
- GPU recomendadas: no aplica según la información disponible; el catálogo declara runtimes de CPU y XNNPACK.
- Cabe en consumer GPU: no disponible; el diseño apunta a CPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime 1.29.0 (Crema, CPU) y ExecuTorch 1.4.0 con XNNPACK (Beat This, PTE FP32). El runtime de Beat This debe ser aportado por la distribución de la aplicación.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: aproximadamente 0,1 GB en total.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| TuneForge catalog (Crema 0.2.0) | Reconocimiento de acordes | ONNX opset 18 | BSD 2-Clause | Hugging Face, 23 descargas |
| TuneForge catalog (Beat This 1.1.0 `small0`) | Pulso y compás | ExecuTorch PTE FP32 | MIT | Hugging Face, 23 descargas |
| Beat This 1.1.0 `final0` | Pulso y compás (benchmarks de timing) | no disponible en la tarjeta raíz | no disponible | Mirror en el mismo catálogo |
| LV Chordia ensemble | Reconocimiento de acordes | no disponible en la tarjeta raíz | no disponible | Mirror en el mismo catálogo |

No se dispone de información sobre modelos comparables externos al catálogo en la información proporcionada.

## Limitaciones y advertencias

- TuneForge no entrena estos modelos; la responsabilidad sobre la precisión y el comportamiento recae en los modelos upstream (Crema y Beat This).
- La tarjeta raíz no documenta sesgos, tasas de alucinación ni limitaciones de dominio de cada modelo; deben consultarse las tarjetas de cada familia.
- Las licencias difieren por familia (BSD 2-Clause para Crema, MIT para Beat This, BSD 3-Clause para el runtime de ExecuTorch); es necesario verificar el cumplimiento en uso comercial caso por caso.
- El PTE de Beat This no incluye el runtime: la distribución de la aplicación debe aportar ExecuTorch 1.4.0 con XNNPACK, lo que añade una dependencia de despliegue.
- El repositorio tiene un volumen de descargas muy bajo (23) y ningún like, lo que sugiere una adopción limitada y poca validación comunitaria.
- La información de arquitectura, parámetros y entrenamiento no está disponible en la tarjeta raíz, lo que dificulta evaluar el rendimiento esperado sin acudir a las fuentes upstream.
- Los modelos están orientados a audio y no ofrecen capacidades de texto, tool calling ni agentes; no son adecuados para tareas de lenguaje natural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grazzolini/tuneforge-models
- Repositorio Git de TuneForge models: https://github.com/grazzolini/tuneforge-models
- Proyecto TuneForge: https://github.com/grazzolini/tuneforge
- Tarjeta de Crema: https://huggingface.co/grazzolini/tuneforge-models/blob/main/crema/README.md
- Tarjeta de Beat This: https://huggingface.co/grazzolini/tuneforge-models/blob/main/beat-this/README.md
- Mirror de Beat This `small0` para escritorio: https://huggingface.co/grazzolini/tuneforge-models/blob/main/beat-this/metadata/small0/README.md
- Mirror de Beat This `final0` para benchmarks de timing: https://huggingface.co/grazzolini/tuneforge-models/blob/main/beat-this/metadata/final0/README.md
- Mirror del ensemble LV Chordia: https://huggingface.co/grazzolini/tuneforge-models/blob/main/lv-chordia/metadata/ensemble/README.md
