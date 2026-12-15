# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo original, desarrollado por Liquid AI, es un modelo vision-lenguaje de aproximadamente 2.000 millones de parametros disenado para despliegue en el borde (edge) y tareas de image-text-to-text. Esta variante aplica una modificacion del comportamiento de rechazo (etiquetada como "Uncensored" y asociada a la tecnica abliteration, segun el tag "abliterix") y empaqueta los pesos en formato MLX de 8 bits para ejecucion en hardware Apple.

La relevancia de esta ficha radica en que combina dos factores poco frecuentes: un modelo multimodal compacto orientado a dispositivos con recursos limitados y una version con salvaguardas debilitadas, distribuida bajo la licencia LFM Open License v1.0. El repositorio ocupa 2,2 GB y contiene un unico archivo de pesos de aproximadamente 2,081 GiB, pensado para cargarse con MLX-VLM. No se han publicado resultados de benchmarks especificos para esta cuantizacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (lfm3_vl); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (el nombre indica 2B; el recuento no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX 8bit) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0; license: other) |
| Formato de pesos | MLX (safetensors), 8 bits; un unico archivo de pesos |
| Tamano del repositorio | 2,2 GB (~2,081 GiB en pesos) |
| Modelo base | LiquidAI/LFM3-VL-2B |
| Libreria | mlx (MLX-VLM) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-VL-2B, un modelo vision-lenguaje de la familia LFM3 de Liquid AI orientado a despliegue en el borde. La informacion disponible no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion, codificador visual ni numero de tokens de entrenamiento). El tag "lfm3_vl" identifica la familia arquitectonica y el pipeline "image-text-to-text" confirma que acepta imagenes y texto como entrada y genera texto.

Esta variante concreta no ha sido reentrenada desde cero: es una cuantizacion en 8 bits para MLX del checkpoint base, con una modificacion del comportamiento de rechazo (abliteration, segun el tag "abliterix"). La model card indica que la evaluacion de origen corresponde al checkpoint BF16 original, no a esta cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno.
- Comprension de imagenes y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas que combinan entrada visual y textual.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento de rechazo debilitado (variante "Uncensored") respecto al modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, vision adicional): no disponible; solo se confirma vision por el pipeline image-text-to-text.

## Casos de uso

- Clasificacion y etiquetado de imagenes en el dispositivo: el modelo puede recibir una imagen y texto y devolver una descripcion o etiqueta, ejecutandose localmente en hardware Apple mediante MLX sin enviar datos a la nube.
- Asistentes visuales en aplicaciones de escritorio para macOS: integracion en apps nativas que necesitan describir capturas de pantalla o documentos escaneados, aprovechando el formato MLX y el tamano compacto de 2,2 GB.
- Procesamiento de documentos con imagenes en flujos locales: extraccion de informacion de recibos, formularios o graficos combinando entrada visual y preguntas en texto, con la ventaja de mantener los datos en el dispositivo.
- Prototipado rapido de aplicaciones multimodal en Apple Silicon: el formato MLX y la libreria MLX-VLM permiten cargar el modelo con `config.json` y el procesador de imagenes en equipos con memoria unificada, agilizando iteraciones de desarrollo.
- Investigacion sobre comportamiento de rechazo y seguridad: al ser una variante con salvaguardas debilitadas, sirve para estudiar diferencias de comportamiento frente al modelo base en tareas de evaluacion de seguridad, siempre dentro de marcos legales y eticos.
- Generacion de descripciones y resumenes de contenido visual en ingles o chino: util en catalogos de producto, archivos multimedia o herramientas de accesibilidad que requieren texto alternativo generado localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala que la evaluacion de origen cubre el checkpoint BF16 original, no esta cuantizacion de 8 bits.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,2 GB y la model card advierte que el tamano en disco excluye la memoria de ejecucion.
- GPU recomendadas: hardware Apple Silicon (requisito del backend MLX); no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para cargar los pesos de 8 bits mas el estado de ejecucion; no se detalla el minimo exacto.
- Opciones de despliegue: MLX-VLM con soporte para LFM3-VL, conservando el procesador de imagenes; la model card advierte que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de esta variante ni de modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo base LiquidAI/LFM3-VL-2B comparte familia y licencia, pero no se ofrecen metricas comparativas.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-8bit | No verificado (nombre indica 2B) | No disponible | MLX 8bit | LFM Open License v1.0 | Hugging Face (GCSA-AiLab) |
| LiquidAI/LFM3-VL-2B | No disponible | No disponible | No disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas; la propia model card recomienda revisar la calidad y la seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una limitacion general de los modelos de 2B en tareas visuales y de texto.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con entradas largas.
- Restricciones de licencia: LFM Open License v1.0 (license: other); es necesario revisar los terminos upstream para uso comercial y conservar avisos de licencia, copyright y atribucion al redistribuir.
- Dependencia del backend: requiere MLX-VLM con soporte para LFM3-VL y el procesador de imagenes; la model card advierte que la descarga correcta no garantiza la ejecucion en oMLX u otros backends.
- La evaluacion de referencia corresponde al checkpoint BF16 original, por lo que el rendimiento de esta cuantizacion de 8 bits puede diferir.
- No se deben usar para causar dano ni infringir la ley, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Guia original (variante MLX sin cuantizar): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Archivos fuente de la guia original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/tree/4e9ff24fec22dcd884882448d968a234c673edb6
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit/blob/main/LICENSE
