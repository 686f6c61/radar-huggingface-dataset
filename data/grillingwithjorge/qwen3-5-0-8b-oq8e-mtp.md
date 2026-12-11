# GrillingWithJorge/Qwen3.5-0.8B-oQ8e-mtp

## Resumen

Qwen3.5-0.8B-oQ8e-mtp es una cuantizacion en 8 bits del modelo Qwen3.5-0.8B, publicada por el usuario GrillingWithJorge en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos orientada al ecosistema MLX de Apple, realizada con la herramienta oQ (oMLX v0.7.0rc1) mediante cuantizacion de precision mixta. El repositorio contiene 873.438.784 parametros en formato safetensors MLX y ocupa aproximadamente 1 GB.

El modelo base pertenece a la familia Qwen3.5, desarrollada por Alibaba Qwen, y por su tamano sub-gigaparametro esta pensado para inferencia en dispositivos con recursos limitados: Macs con Apple Silicon, portatiles y entornos de borde. La cuantizacion a 8 bits con group size 64 busca reducir el peso en memoria manteniendo una calidad cercana al modelo original.

La relevancia de esta ficha es practica: permite evaluar si esta variante cuantizada es adecuada para despliegues locales en MLX. Conviene advertir desde el inicio que la model card es minima y no documenta licencia, idiomas, contexto ni resultados de evaluacion, por lo que muchos campos de esta ficha quedan como "no disponible" y deben verificarse contra el repositorio del modelo base antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; tipo declarado en la model card: qwen3_5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, precision mixta (oQ), group size 64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card solo declara el tipo de modelo como qwen3_5 y describe el proceso de cuantizacion: 8 bits, group size 64, formato MLX safetensors, generado con oQ (oMLX v0.7.0rc1) en modo de precision mixta. No se aporta informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, tipo de normalizacion ni sobre si el modelo base emplea atencion lineal, decodificacion especulativa o alguna variante hibrida.

Tampoco hay datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica innovacion documentada es la propia cuantizacion de precision mixta de oQ, que asigna distintos niveles de precision a distintas partes del modelo para equilibrar tamano y calidad. Cualquier afirmacion adicional sobre arquitectura o entrenamiento requeriria consultar la model card oficial de Qwen3.5-0.8B, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto: el modelo base es un modelo de lenguaje causal, por lo que la capacidad principal es la generacion de texto autoregresiva.
- Razonamiento y codigo: no disponible en la informacion proporcionada; no se documentan capacidades especificas de razonamiento, matematicas o programacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo thinking: no disponible; no se mencionan etiquetas think ni modos de razonamiento extendido.
- Vision o audio: no disponible; no se declaran modalidades adicionales.
- Inferencia local en Apple Silicon: capacidad implicita del formato MLX safetensors, que permite ejecutar el modelo con la libreria MLX en hardware de Apple.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con MLX en un Mac con Apple Silicon para experimentar con generacion de texto sin depender de servicios en la nube, aprovechando el formato safetensors MLX y el tamano reducido del repositorio (1 GB).
- Aplicaciones de escritorio con IA integrada: integrar el modelo en una app nativa de macOS que necesite completado de texto o respuestas cortas sin conexion, dado que el modelo cabe en memoria unificada de equipos de gama media.
- Clasificacion y etiquetado de texto por lotes: usar el modelo para tareas de extraccion o categorizacion sobre volumenes moderados de documentos en un pipeline local, siempre que se valide la calidad con datos propios.
- Generacion de texto auxiliar en herramientas de desarrollo: autocompletar comentarios, descripciones o mensajes de commit en un entorno de desarrollo local, con la ventaja de no enviar codigo a terceros.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la perdida de calidad de la cuantizacion 8 bits de oQ frente al modelo Qwen3.5-0.8B original en tareas concretas del usuario.
- Educacion e investigacion: estudiar el comportamiento de modelos sub-gigaparametro cuantizados en entornos academicos con hardware Apple, sin necesidad de GPUs dedicadas.
- Filtrado y preprocesado en el borde: desplegar el modelo en un dispositivo Apple para tareas de resumen corto o reescritura de texto antes de enviar datos a un modelo mayor, reduciendo coste y latencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto, y tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 1,0 GB en 8 bits, por lo que la inferencia requiere del orden de 1 a 1,5 GB de memoria, incluyendo overhead de runtime y cache KV (el valor exacto depende del contexto, que no esta documentado).
- GPU recomendadas: al ser un formato MLX, el hardware objetivo es Apple Silicon (series M1, M2, M3, M4 y posteriores). No se documenta soporte para GPUs NVIDIA o AMD en esta variante.
- GPU de consumo: si, cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior; tambien cabria en GPUs de consumo con 4 GB o mas si se convirtiera a otro formato, aunque esa conversion no esta documentada.
- Opciones de despliegue: libreria MLX (mlx-lm) para Apple Silicon. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; para esos runtimes seria necesario disponer de pesos en GGUF u otros formatos, que este repositorio no ofrece.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ8e-mtp | 873 M | no disponible | 8 bits, group size 64 | no disponible | MLX safetensors |
| Qwen3.5-0.8B (modelo base) | ~0,8 B (segun nombre) | no disponible | sin cuantizar | no disponible | no disponible |
| Alternativas sub-1B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Qwen2.5-0.5B, Llama 3.2 1B o Gemma 3 1B. Cualquier comparacion requeriria consultar las model cards oficiales de esos modelos y ejecutar evaluaciones propias sobre esta variante cuantizada.

## Limitaciones y advertencias

- La model card es minima: no declara licencia, idiomas, contexto ni pipeline, lo que impide confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base Qwen3.5-0.8B antes de cualquier despliegue.
- Al ser una cuantizacion de 8 bits, puede existir una degradacion de calidad respecto al modelo original, especialmente en tareas de razonamiento o generacion larga; no se aportan mediciones de esa perdida.
- La cuantizacion de precision mixta de oQ no esta validada de forma independiente en este repositorio; conviene reproducir evaluaciones propias.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, agravado por la ausencia de datos de alineacion en la informacion disponible.
- Sesgos conocidos: no documentados; los modelos de esta familia pueden reflejar sesgos de sus datos de entrenamiento, que no se describen.
- Limitaciones de contexto e idioma: desconocidas; no se puede planificar un caso de uso con ventanas largas o idiomas distintos del ingles sin verificacion previa.
- Compatibilidad restringida: el formato MLX safetensors limita el despliegue a Apple Silicon con la libreria MLX; no hay pesos GGUF ni soporte declarado para vLLM, TGI o llama.cpp.
- Repositorio con muy poca traccion (11 descargas, 0 likes) y autor individual: no hay garantia de mantenimiento, actualizaciones ni soporte.
- Fechas del repositorio (creado en 2026-09-27) posteriores a la fecha habitual de publicacion de modelos Qwen: conviene confirmar la procedencia y el modelo base exacto antes de confiar en la nomenclatura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen3.5-0.8B-oQ8e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen3.5-0.8B: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
