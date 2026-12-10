# Lucasgitguy-co/image3d-student

## Resumen

Image3D Student v0.1.0 es un prototipo de investigación publicado por el desarrollador independiente Lucasgitguy-co bajo licencia Apache-2.0. Se trata de un estudiante compacto de image-to-3D que aprende a generar Gaussian splats de grado cero a partir de salidas cacheadas de modelos profesor (Idol, InstantMesh e Hi3D), mediante destilación supervisada. El repositorio incluye el código de entrenamiento, validación, métricas y exportación a PLY, y está pensado para ejecutarse en Apple Metal o CPU.

Es importante subrayar que **no es un modelo preentrenado de propósito general**: el checkpoint de demostración incluido solo ha aprendido elipsoides procedurales sintéticos y no ha sido entrenado con datos reales de Idol, InstantMesh o Hi3D. El autor lo presenta explícitamente como código de investigación funcional, no como un producto listo para producción. Su relevancia actual es metodológica: demuestra un pipeline completo de destilación multi-profesor con importación de mallas auxiliares y exportación de Gaussian splats.

La arquitectura consiste en un codificador de imagen compacto más un decodificador de coordenadas que emite parámetros gaussianos (posición, escala anisotrópica, rotación, color y opacidad). El tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos no están publicados como artefactos independientes o son de muy pequeño tamaño. El idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen compacto + decodificador de coordenadas; salida de Gaussian splats de grado cero |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no lingüístico) |
| Tipos de cuantizacion | no disponible; el baseline usa FP32 (binario/1-bit no implementado) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoints PyTorch (.pt: best.pt, last.pt); exportación a PLY de Gaussian splats |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilación profesor-estudiante. El estudiante recibe una imagen de entrada (recorte centrado de un objeto, compuesto sobre fondo negro si es RGBA) y produce un conjunto de gaussianas de grado cero con posición, escala anisotrópica, rotación, color y opacidad. La supervisión proviene de tres profesores: Idol (PLY de Gaussian splats), InstantMesh (malla triangular gruesa alineada como objetivo auxiliar de ocupación de superficie) e Hi3D (malla refinada alineada como segundo objetivo auxiliar). Las mallas se alinean mediante matrices afines 4×4 en JSON que las mapean al marco de coordenadas del PLY exportado por Idol.

El entrenamiento se realiza sobre datos cacheados con `image3d cache`, agrupando vistas del mismo objeto mediante `--object-id` para evitar fugas entre train y validación. El split es determinista y con semilla. Se selecciona `best.pt` por menor pérdida de destilación en validación retenida, y `last.pt` guarda el último paso completado (sin reanudación del optimizador en esta versión). El baseline **no implementa** renderizado diferenciable ni pérdida fotométrica multivista, y no incluye un estudiante binario/1-bit. La interfaz de tres profesores está presente, pero la generación local de datos de los tres profesores sigue sin resolverse: en macOS, solo Idol tiene un adaptador por etapas experimental y no verificado de extremo a extremo; InstantMesh y Hi3D no están implementados en Mac.

## Capacidades

- Generación de Gaussian splats de grado cero a partir de una imagen recortada y centrada de un objeto.
- Exportación e importación de PLY gaussiano preservando posición, escala anisotrópica, rotación, color y opacidad.
- Entrenamiento en CPU y Apple Metal (MPS), con validación a nivel de objeto y métricas.
- Caché de supervisión de Idol (PLY) y adjunción opcional de mallas de InstantMesh e Hi3D como objetivos auxiliares de ocupación.
- Pipeline de datos sintéticos de demostración (`demo-data`) para pruebas de humo del flujo completo.
- Generación de previsualizaciones tipo turntable en PNG.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No realiza eliminación automática de fondo ni maneja imágenes con desorden o encuadres distintos al contrato de entrada.

## Casos de uso

- **Investigación en destilación de modelos 3D**: usar el pipeline para reproducir experimentos de destilación profesor-estudiante con salidas cacheadas de Idol, InstantMesh e Hi3D, evaluando cómo afecta cada profesor auxiliar a la calidad del splat generado.
- **Prototipado de pipelines image-to-3D en Mac**: entrenar y generar splats en Apple Silicon con Metal, sin necesidad de GPU NVIDIA, para validar ideas antes de escalar a infraestructura con CUDA.
- **Generación de datos sintéticos de prueba**: emplear `demo-data` para crear manifiestos y objetos procedurales que permitan testear infraestructura de entrenamiento, validación y exportación PLY sin depender de datos reales.
- **Integración en herramientas de previsualización 3D**: exportar PLY gaussiano y renderizar turntables para inspección visual rápida de reconstrucciones en visores compatibles con Gaussian splatting.
- **Banco de pruebas de formatos de intercambio**: validar la importación/exportación de PLY gaussiano y la alineación de mallas mediante transformaciones afines 4×4, útil para desarrollar conversores y validadores de formato.
- **Docencia y formación**: como ejemplo didáctico de un proyecto de investigación reproducible con separación train/validación por objeto, métricas retenidas y checkpoints `best.pt`/`last.pt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el checkpoint de demostración solo aprendió elipsoides procedurales y que no debe usarse como evidencia de calidad sobre imágenes reales.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el baseline usa FP32 y un codificador compacto, por lo que la huella debería ser reducida, pero no se publican cifras.
- **GPU recomendadas**: Apple Silicon con Metal (MPS) es el entorno probado; también se ha validado entrenamiento en CPU. No hay datos de ejecución en A100, H100 ni RTX 4090.
- **GPU de consumo**: probablemente cabe en GPUs de consumo por el tamaño reducido del estudiante, pero no se confirma en la documentación.
- **Opciones de despliegue**: CLI propia `image3d` (comandos `doctor`, `demo-data`, `train`, `generate`, `preview`, `cache`), con `bash run-local.sh` para reutilizar el entorno del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles.
- **Requisitos de entorno**: Python 3.11–3.13; `setup.sh` instala solo dependencias del estudiante, no descarga pesos de profesores. En terminales en sandbox, Metal puede reportarse como no disponible aunque una Terminal normal de macOS sí lo use.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Image3D Student v0.1.0 | Estudiante de destilación image-to-Gaussian-splat | no disponible | no aplica | Apache-2.0 | Pesos de demostración en el repo; código de entrenamiento incluido |
| Idol | Profesor image-to-3D (Gaussian splats) | no disponible | no aplica | no disponible en la información | Usado como fuente de supervisión; ejecución en Mac solo experimental |
| InstantMesh | Profesor image-to-3D (malla gruesa) | no disponible | no aplica | no disponible en la información | Usado como objetivo auxiliar; no implementado en Mac |
| Hi3D | Profesor image-to-3D (malla refinada) | no disponible | no aplica | no disponible en la información | Usado como objetivo auxiliar; no implementado en Mac |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo preentrenado de propósito general**: el checkpoint incluido solo aprendió elipsoides procedurales; no ha sido entrenado con datos reales de Idol, InstantMesh o Hi3D.
- **Contrato de entrada estricto**: requiere recortes de un único objeto centrado, con escala y orientación coincidentes con los datos de entrenamiento; no hace eliminación automática de fondo y falla con fotos con desorden o encuadres distintos.
- **Sin renderizado diferenciable ni pérdida fotométrica multivista** en este baseline, lo que limita la calidad potencial de los splats generados.
- **Sin estudiante binario/1-bit**: el baseline es FP32; la compresión extrema no está implementada.
- **Generación local de datos de profesores incompleta**: la interfaz de tres profesores existe, pero no hay una vía local completa para generar los datos de los tres; en Mac solo Idol tiene un adaptador experimental no verificado de extremo a extremo, e InstantMesh/Hi3D no están implementados.
- **Sin reanudación del optimizador**: `last.pt` guarda el último paso completado pero no se puede reanudar el entrenamiento desde él.
- **Riesgo de alucinación geométrica**: al ser un modelo generativo de geometría, puede producir splats plausibles pero incorrectos en objetos fuera de la distribución de entrenamiento.
- **Idioma**: la documentación y los datos declarados están en inglés; no hay soporte multilingüe.
- **Licencia Apache-2.0**: permite uso comercial, pero el autor advierte que es código de investigación y no un producto listo para producción; revisar `THIRD_PARTY.md` para el alcance de dependencias de terceros.
- **Madurez**: v0.1.0, primer prototipo público, con 11 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/image3d-student
- Colección de modelos 3D: https://huggingface.co/collections/Lucasgitguy-co/3d-models-6aec32e4523500e7a7a8cabd
- Informe técnico (paper): docs/paper.md
- PDF del informe: docs/paper.pdf
- BibTeX: docs/citation.bib
- Índice de modelos: docs/MODEL_INDEX.md
- Instrucciones de uso (Windows, Linux, macOS): docs/USAGE.md
- Guías de todos los modelos del autor: docs/ALL_MODELS.md
- Notas de versión: CHANGELOG.md
- Licencia: LICENSE
- Alcance de terceros: THIRD_PARTY.md
