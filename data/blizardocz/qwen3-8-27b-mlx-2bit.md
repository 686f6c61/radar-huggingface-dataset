# blizardocz/Qwen3.8-27B-mlx-2Bit

## Resumen

blizardocz/Qwen3.8-27B-mlx-2Bit es una cuantizacion a 2 bits en formato MLX del modelo Qwen/Qwen3.8-27B, orientada a la ejecucion de inferencia en hardware de Apple Silicon. La publica el usuario blizardocz y la conversion se ha realizado con mlx-lm en su version 0.31.2, manteniendo el pipeline image-text-to-text del modelo base.

Se trata de un modelo multimodal de 27.000 millones de parametros (segun el identificador, si bien el recuento de parametros no esta verificado por la plataforma) que habla y entiende imagenes y texto, con licencia Apache 2.0 y pesos en safetensors. Su relevancia es practica: permite desplegar localmente un modelo de esa escala en equipos con memoria unificada moderada, algo imposible con los pesos en precision completa o en 8 bits.

La ficha del repositorio es muy escueta: no publica detalles de entrenamiento, idiomas, benchmarks ni condiciones de uso, por lo que la evaluacion se limita a los datos del propio repositorio y a las etiquetas de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del tipo qwen3_5 (según etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27B en el nombre del modelo y del base model; recuento no verificado, tamaño real no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (formato MLX); no se publican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; tamaño del repositorio 8,4 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer multimodal con pipeline image-text-to-text, lo que implica capacidad de aceptar imagenes y texto como entrada y producir texto como salida. La etiqueta qwen3_5 indica la familia arquitectonica interna, pero el repositorio no detalla la configuracion de capas, cabezas de atencion ni ningun mecanismo de mezcla de expertos.

El unico proceso documentado es la cuantizacion a 2 bits en MLX mediante mlx-lm 0.31.2, herramienta de Apple para ejecutar modelos en chips M. No se indica si hubo entrenamiento adicional, destilacion o calibracion de la cuantizacion, ni cual fue el método (por ejemplo, cuantizacion con escalas por grupo), ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto a partir de entradas de texto y de imagenes, segun el pipeline image-text-to-text.
- Conversacion multi-turno, con etiqueta `conversational` y uso de plantilla de chat del tokenizador.
- Uso con la libreria transformers y con mlx-lm en macOS.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de razonamiento, codigo, matematicas, tool calling o agentes: no disponible en la informacion proporcionada.
- Soporte de idiomas: no disponible; la etiqueta de idiomas no aparece informada.

## Casos de uso

- Inferencia local en Mac: el modelo se carga con mlx-lm sobre chips Apple M y permite generar texto sin salida a la nube, util para entornos con requisitos estrictos de privacidad de datos.
- Prototipado de aplicaciones multimodal: permite probar preguntas sobre imagenes en local antes de decidir si el modelo base cuantizado es suficiente para el caso de uso.
- Automatizacion de documentos con imagenes: transcripcion o descripcion de capturas y paginas escaneadas dentro de un flujo local, dado el pipeline image-text-to-text.
- Evaluacion de la perdida de calidad de la cuantizacion 2 bits: sirve para medir en tareas propias cuanto rendimiento se pierde frente al Qwen/Qwen3.8-27B original y decidir la cuantizacion adecuada.
- Uso como componente de un asistente conversacional local: la etiqueta conversational y el tamaño reducido del repositorio (8,4 GB) permiten mantener el modelo en memoria unificada de un equipo de sobremesa.
- Validacion de compatibilidad con la cadena transformers: el repositorio esta en la libreria transformers, por lo que se puede integrar en pruebas automatizadas de pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ningun dato de MMLU, HumanEval, GSM8K ni comparativas con otros modelos, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,4 GB en disco, por lo que con pesos en 2 bits se necesita del orden de ese espacio en memoria unificada mas la memoria temporal de activaciones; cifra exacta no disponible.
- Hardware objetivo: chips Apple Silicon con memoria unificada; no se especifica un modelo concreto (M1, M2, M3 o M4).
- GPU NVIDIA o AMD: el formato MLX no se ejecuta en ellas; habria que usar otra cuantizacion del modelo base.
- Opciones de despliegue: mlx-lm (documentado en la model card), libreria transformers y etiqueta endpoints_compatible. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| blizardocz/Qwen3.8-27B-mlx-2Bit | 27B (sin verificar) | no disponible | Apache 2.0 | MLX 2 bits, safetensors | Hugging Face |
| Qwen/Qwen3.8-27B (base model) | 27B (sin verificar) | no disponible | Apache 2.0 | precision original | Hugging Face |
| Otras cuantizaciones del mismo base | 27B (sin verificar) | no disponible | segun autor | GGUF, AWQ, etc. | no disponible |

No se dispone de datos de terceros modelos de la misma categoria para comparar contextos ni rendimiento. La unica comparativa fiable es frente al modelo base, del que este repositorio es una conversion a 2 bits.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la calidad de generacion de forma apreciable frente al modelo base; no hay datos publicados que cuantifiquen esa perdida.
- El repositorio se ha publicado el 2026-12-26, con 0 descargas y 0 likes, y la ficha no contiene informacion sobre validacion de la conversion.
- El recuento de parametros no esta verificado por la plataforma; no conviene inferir tamaño real ni memoria a partir del nombre.
- No se informan los idiomas soportados; no se puede asumir soporte de castellano.
- No hay datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B debe revisarse tambien por si impone condiciones adicionales.
- Formato exclusivo para Apple Silicon: el despliegue en servidores x86 con GPU requiere otra conversion.
- La model card no documenta plantillas de prompt especificas ni ajustes recomendados de generacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blizardocz/Qwen3.8-27B-mlx-2Bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria mlx-lm: no se enlaza una URL en la model card; el uso indicado es instalar `mlx-lm` mediante pip.
- Paper, blog, repositorio de codigo y demo: no disponibles.
