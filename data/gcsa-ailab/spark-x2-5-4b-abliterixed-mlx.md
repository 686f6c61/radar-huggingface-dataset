# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX

## Resumen
Spark-X2.5-4B-Abliterixed-MLX es un derivado comunitario del modelo XHToken/Spark-X2.5-4B, publicado por GCSA-AiLab en formato MLX y distribuido como archivo publico con tres niveles de cuantizacion (4, 6 y 8 bits). El modelo original es un transformer denso de unos 4,11 mil millones de parametros en BF16, con 36 capas (27 de atencion con ventana deslizante y 9 de atencion global completa) y una ventana de contexto nativa de hasta 1.048.576 tokens, disenado para uso local en mas de 200 idiomas.

El upstream se entreno con aproximadamente 20 billones de tokens y se refino mediante aprendizaje por refuerzo y destilacion de multiples profesores para mejorar razonamiento, programacion, seguimiento de instrucciones y uso de herramientas. La variante "Abliterixed" aplica una modificacion experimental del comportamiento de rechazo, derivada de la familia Abliterix v24 trial 3, con el objetivo de reducir las negativas del modelo.

Es relevante para desarrolladores en ecosistema Apple porque ofrece una alternativa cuantizada en MLX que se ejecuta en hardware con memoria unificada, aunque el repositorio es un archivo de 22,4 GB que agrupa las tres variantes y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida: 27 capas de ventana deslizante y 9 capas de atencion global (patron 3:1) |
| Parametros totales | Aproximadamente 4,11 mil millones (en BF16 segun el upstream) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativa en el upstream) |
| Tipos de cuantizacion | 4 bits, 6 bits y 8 bits (formato MLX) |
| Idiomas soportados | Mas de 200 idiomas segun el modelo original |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (carpetas 4bit, 6bit, 8bit) |

## Arquitectura y entrenamiento
El modelo upstream es un transformer denso de 36 capas con un esquema hibrido de atencion: cada tres capas de ventana deslizante se intercala una capa de atencion global completa. Este patron reduce el coste computacional en documentos largos y permite sostener una ventana de contexto de 1.048.576 tokens sin que el coste cuadratico de la atencion global se aplique a todas las capas.

El preentrenamiento se realizo sobre aproximadamente 20 billones de tokens en mas de 200 idiomas. Encima se aplicaron aprendizaje por refuerzo y destilacion desde multiples modelos profesores, orientados especificamente a razonamiento, generacion de codigo, seguimiento de instrucciones y uso de herramientas. La variante publicada por GCSA-AiLab hereda esa base y aplica un proceso de abliteracion experimental (Abliterix v24 trial 3) que modifica el comportamiento de rechazo del modelo; la model card no detalla la tecnica exacta ni los datos empleados en ese paso.

## Capacidades
- Generacion de texto en mas de 200 idiomas segun las especificaciones del modelo base.
- Razonamiento y resolucion de problemas, reforzado mediante RL y destilacion de profesores.
- Generacion de codigo y asistencia de programacion.
- Seguimiento de instrucciones en conversaciones multi-turno.
- Uso de herramientas y llamada a funciones (tool calling), segun el entrenamiento del upstream.
- Procesamiento de documentos largos gracias a la ventana nativa de hasta 1.048.576 tokens.
- Modo de razonamiento con etiquetas think segun la familia de modelos, no verificable en los metadatos proporcionados.
- Modificacion experimental del comportamiento de rechazo (abliteracion), que altera las respuestas ante peticiones que el modelo original rechazaria.
- Entrada y salida exclusivamente de texto (sin vision ni audio en las especificaciones disponibles).

## Casos de uso
- Asistente local en macOS: el formato MLX y las cuantizaciones de 4, 6 y 8 bits permiten ejecutar el modelo en Macs con memoria unificada mediante mlx-lm, sin depender de la nube ni de GPUs dedicadas.
- Procesamiento de documentos extensos: con una ventana nativa de 1.048.576 tokens, el modelo puede analizar contratos, informes o repositorios completos en una sola pasada, siempre que la memoria disponible permita sostener la cache de atencion.
- Atencion al cliente multilingue: la cobertura de mas de 200 idiomas y el seguimiento de instrucciones permiten desplegar conversaciones multi-turno en un unico modelo para distintos mercados.
- Generacion de codigo en desarrollo: el entrenamiento orientado a programacion y tool calling facilita integrarlo en flujos de edicion asistida, revision de cambios y generacion de pruebas.
- Agentes con uso de herramientas: la capacidad de llamada a funciones permite construir agentes que consulten APIs, ejecuten busquedas o encadenen pasos intermedios.
- Clasificacion y extraccion de informacion a escala: el bajo coste de ejecucion local y la ventana amplia lo hacen util para extraer entidades, resumir lotes de documentos o etiquetar contenido de forma por lotes en un equipo de sobremesa.
- Experimentacion en investigacion sobre seguridad: la modificacion de abliteracion lo convierte en un objeto de estudio para medir como cambia el comportamiento de rechazo tras intervenir los pesos, con fines de evaluacion controlada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: en BF16 el modelo de 4,11B parametros ronda los 8-9 GB solo de pesos; en cuantizacion de 8 bits aproximadamente 4,5-5 GB, en 6 bits alrededor de 3,5-4 GB y en 4 bits cerca de 2,5-3 GB, sin contar la cache de atencion ni el overhead del runtime.
- La cache de atencion crece con la longitud de contexto: usar los 1.048.576 tokens completos exige mucha mas memoria que las cifras anteriores y no es viable en equipos consumer.
- Plataforma objetivo: MLX esta disenado para ordenadores Mac con Apple Silicon (series M1, M2, M3 y M4), por lo que el runtime natural es macOS con memoria unificada.
- GPU recomendadas: el formato MLX no se ejecuta en GPUs NVIDIA; para el modelo upstream en BF16 se recomendarian GPUs de 16 GB o mas (RTX 4090, A100, H100), pero esta variante concreta esta pensada para Apple Silicon.
- Opciones de despliegue: mlx-lm y MLX Swift para el formato publicado; para el modelo upstream en safetensors BF16 se podria usar vLLM, TGI o llama.cpp tras convertir a GGUF, aunque la cuantizacion MLX no es portable directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX | ~4,11B | 1.048.576 tokens (nativo upstream) | Apache-2.0 | MLX safetensors (4/6/8 bits) | Repositorio comunitario, 0 descargas registradas |
| XHToken/Spark-X2.5-4B (upstream) | ~4,11B | 1.048.576 tokens | Apache-2.0 | Safetensors BF16 | Modelo oficial de referencia |
| Qwen3-4B (referencia de tamano) | ~4B | No disponible en esta ficha | No disponible en esta ficha | Safetensors, GGUF | Amplia distribucion comunitaria |
| Llama 3.2 3B (referencia de tamano) | ~3,2B | No disponible en esta ficha | Licencia comunitaria Llama | Safetensors, GGUF | Estandar de facto en local |

La comparativa con Qwen3-4B y Llama 3.2 3B se ofrece solo como referencia de clase de tamano; los datos de contexto y licencia de esos modelos no provienen de la informacion proporcionada y deben verificarse en sus fichas oficiales antes de usarse.

## Limitaciones y advertencias
- La abliteracion modifica el comportamiento de rechazo de forma experimental: el modelo puede responder a peticiones que el original rechazaria, por lo que hay que validar filtros y politicas de seguridad antes de cualquier despliegue en produccion.
- El repositorio es un archivo de 22,4 GB que contiene tres variantes; descargar el conjunto completo consume mas espacio del necesario y la propia model card recomienda elegir una carpeta concreta.
- El formato MLX restringe el despliegue a Apple Silicon; en servidores Linux con GPUs NVIDIA habria que recurrir al modelo upstream y a otro formato de pesos.
- La ventana de 1.048.576 tokens es una especificacion nativa del upstream; el contexto realmente util dependera de la memoria disponible y de la precision del modelo en posiciones muy lejanas, que no esta cuantificada aqui.
- Aunque se declaran mas de 200 idiomas, no hay datos de rendimiento por idioma; el castellano o idiomas minoritarios pueden degradarse frente al ingles.
- No hay benchmarks publicados para esta variante ni para la abliteracion, por lo que no se puede cuantificar el impacto en calidad que introduce el proceso.
- Riesgo de alucinacion habitual en modelos de 4B; conviene validar salidas en tareas factuales y de calculo.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de cumplir las leyes aplicables y los terminos del upstream; el modelo base pertenece a XHToken y el derivado es no oficial.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion comunitaria del funcionamiento de los pesos publicados.

## Enlaces
- Repositorio del derivado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX
- Variante 4 bits: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit
- Variante 6 bits: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit
- Variante 8 bits: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit
- Carpeta de pesos 4bit en el archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/main/4bit
- Carpeta de pesos 6bit en el archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/main/6bit
- Carpeta de pesos 8bit en el archivo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/tree/main/8bit
- Guia en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/en.md
- Guia en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/zh-CN.md
- Guia en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/zh-TW.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/pt.md
- Detalles tecnicos en ingles: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/technical-en.md
- Detalles tecnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuracion oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
