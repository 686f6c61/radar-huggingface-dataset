# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive

## Resumen

Inkling-2-Mini-Uncensored-MLX-Archive es un archivo publico de pesos derivados del modelo vision-lenguaje Inkling 2 Mini, desarrollado originalmente por Thinking Machines y publicado por la comunidad GCSA-AiLab. Se trata de una variante "uncensored" (con el filtrado de seguridad reducido mediante tecnicas de abliteration, segun la etiqueta `abliterix`) optimizada para ejecutarse con MLX-VLM, el framework de Apple Silicon, y que acepta entradas de texto e imagen para generar texto.

El modelo subyacente es un MoE disperso de 26,4B parametros totales que activa 3,4B por token (5,4B equivalentes al contar los pases repetidos), con una ventana de contexto de hasta 1.048.576 tokens. El repositorio es un paquete de archivo de 71,0 GB que agrupa tres variantes cuantizadas (4bit, 6bit y fp8-mxfp8); el autor recomienda descargar unicamente la variante deseada en lugar del repositorio completo.

Su relevancia es limitada pero concreta: ofrece un modelo multimodal de contexto extremadamente largo (1M tokens) ejecutable en hardware Apple Silicon via MLX, con restricciones de seguridad relajadas que lo orientan a investigacion, red-teaming y entornos controlados mas que a despliegue comercial abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE disperso con atencion local y global; 24 capas decoder, las 12 centrales se ejecutan 3 veces con pesos compartidos (48 aplicaciones de capa por token); componente vision-lenguaje multimodal |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B (8 de 128 expertos por capa); 5,4B equivalentes contando los pases repetidos |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en el modelo original; el contexto usable depende de los archivos, el runtime y la memoria |
| Tipos de cuantizacion | 4bit, 6bit y fp8-mxfp8 (variantes MLX-VLM) |
| Idiomas soportados | No disponible (la model card no lista idiomas; el modelo original se describe como multilingue) |
| Licencia | Apache-2.0 (con Acceptable Use Policy de Thinking Machines para el modelo original) |
| Formato de pesos | Safetensors (layout MLX-VLM) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo MoE disperso de 26,4B parametros con enrutamiento a 8 de 128 expertos por capa, lo que resulta en 3,4B parametros activos por token. La innovacion estructural clave es el mecanismo de pesos compartidos en las 12 capas centrales de las 24 del decoder: esas capas se aplican tres veces por token, de modo que la profundidad efectiva es de 48 aplicaciones de capa y el coste computacional equivale a 5,4B parametros activos. Ademas, el modelo combina atencion local y global, lo que permite escalar la ventana de contexto hasta 1M tokens sin un coste cuadratico completo. El componente de vision permite procesar imagenes junto con texto en un unico flujo de entrada.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion posteriores. La variante publicada aplica una modificacion de tipo abliteration (etiqueta `abliterix`) que reduce el filtrado de seguridad del modelo base, pero no se documenta la metodologia concreta.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Comprension de imagenes combinada con instrucciones textuales (descripcion, extraccion de informacion, VQA).
- Asistencia en programacion e integracion de generacion de codigo.
- Respuestas basadas en recuperacion (RAG) gracias a la ventana de contexto extendida.
- Uso de herramientas (tool calling), con salidas que pueden incluir codigo o invocaciones a herramientas segun la descripcion del modelo original.
- Conversacion multilingue, segun la descripcion del modelo upstream (los idiomas concretos no se detallan).
- Contexto de hasta 1M tokens en el modelo original, adecuado para documentos extensos o historiales largos.
- Filtrado de seguridad reducido respecto al modelo base, orientado a escenarios de investigacion y red-teaming.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar informes o contratos de cientos de paginas junto con graficos o capturas, aprovechando la ventana de 1M tokens del modelo original para mantener coherencia a lo largo de todo el documento.
- Investigacion en seguridad y red-teaming de IA: al tener el filtrado de seguridad reducido, es util para estudiar comportamientos de modelos, evaluar deficits de robustez y generar conjuntos de datos adversarios en entornos controlados.
- Asistente de programacion sobre capturas de pantalla: acepta imagenes de interfaces, trazas de error o diagramas y genera codigo o explicaciones tecnicas combinando modalidad visual y textual.
- Prototipado en Apple Silicon: al estar empaquetado para MLX-VLM en 4bit, 6bit y fp8-mxfp8, permite ejecutar el modelo localmente en equipos Mac con memoria unificada, ideal para prototipos y pruebas de concepto sin GPU dedicada.
- Extraccion estructurada de informacion de formularios o facturas escaneadas: el modelo puede tomar una imagen de documento y devolver campos en texto estructurado, apoyandose en su capacidad multimodal.
- Evaluacion de cadenas de razonamiento y salidas de agentes: con la reduccion de filtros, sirve para comparar la calidad de respuestas en tareas que un modelo alineado rechazaria, siempre en contexto de investigacion.
- Generacion de respuestas en RAG interno sobre corpus mixto (texto e imagenes): la combinacion de contexto largo y capacidad visual permite responder preguntas sobre manuales tecnicos con figuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio completo ocupa 71,0 GB; conviene descargar solo una variante (4bit, 6bit o fp8-mxfp8). La variante 4bit sera la mas ligera, aunque la model card no detalla el tamano exacto de cada subdirectorio.
- GPU recomendadas: dado que el empaquetado es MLX-VLM, esta orientado a Apple Silicon (Mac con chip M-series). No se documentan soportes para GPU NVIDIA/AMD en esta variante.
- Cabe en consumer GPU: no aplica directamente; el destino es hardware Apple Silicon con suficiente memoria unificada. Para un MoE de 26,4B con contexto muy largo, se requiere memoria unificada alta en variantes 6bit/fp8 y contextos grandes.
- Opciones de despliegue: MLX-VLM (framework principal de esta publicacion). No se menciona vLLM, llama.cpp ni Ollama para esta variante concreta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-Archive (este) | 26,4B totales / 3,4B activos | 1M (upstream) | Apache-2.0 | Hugging Face, MLX-VLM | Derivado "uncensored" del modelo de Thinking Machines, orientado a Apple Silicon |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,4B totales / 3,4B activos | 1M | Apache-2.0 + Acceptable Use Policy | Hugging Face | Version original con filtrado de seguridad intacto |
| Variantes 4bit / 6bit / fp8-mxfp8 de este archivo | 26,4B totales | Depende del runtime | Apache-2.0 | Hugging Face | Mismo modelo, distintos formatos cuantizados |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan evaluaciones de sesgo en la model card).
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta; la model card recomienda revision humana en contextos sensibles.
- Filtrado de seguridad reducido: la variante "uncensored" puede generar contenido sensible, controvertido o inapropiado. No es apta para audiencias menores ni para aplicaciones publicas o con requisitos altos de seguridad.
- Limitaciones de idioma y contexto: la model card no enumera idiomas; el contexto usable depende del runtime, los archivos y la memoria disponible, por lo que la ventana de 1M puede no ser alcanzable en la practica.
- Licencia y restricciones: el codigo esta bajo Apache-2.0, pero el modelo original tiene una Acceptable Use Policy de Thinking Machines que conviene revisar. La model card desaconseja su uso directo en produccion o aplicaciones comerciales de cara al publico.
- Caveats de produccion: el autor recomienda uso en investigacion, pruebas o entornos controlados, con monitorizacion y revision manual de salidas. GCSA-AiLab declina responsabilidad por el uso.
- Repositorio unico muy grande (71,0 GB): es necesario descargar unicamente la variante deseada para evitar transferencias masivas.
- Empaquetado especificamente para MLX-VLM: no es directamente portable a otros servidores de inferencia sin conversion adicional.

## Enlaces

- Repositorio del modelo: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion del modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Variante 4bit: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-4bit
- Variante 6bit: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit
- Variante fp8-mxfp8: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/tree/main
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- README en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/main/README.en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/main/README.zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/main/README.zh-Hant.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/main/docs/pt.md
