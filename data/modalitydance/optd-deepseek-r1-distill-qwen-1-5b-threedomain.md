# ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-1.5B-ThreeDomain

## Resumen

OPTD-DeepSeek-R1-Distill-Qwen-1.5B-ThreeDomain es un ajuste fino del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por ModalityDance. Se trata de un checkpoint resultante de aplicar una tecnica de destilacion denominada On-Policy Transition Distillation (OPTD), descrita en el articulo arXiv:2610.28048 de Runyang You, Yongqi Li, Tiezheng Yu y Wenjie Li. El modelo mantiene la arquitectura Qwen2 del modelo base, con 1.777.088.000 parametros totales y pesos en BF16 safetensors.

La innovacion de OPTD consiste en que el estudiante no solo aprende la prediccion final del profesor, sino tambien como cambian sus predicciones a traves de las capas intermedias, usando respuestas generadas por el propio estudiante (on-policy). En esta variante "ThreeDomain" se combinan especialistas en matematicas, programacion y seguimiento de instrucciones, lo que busca mejorar el razonamiento sin sacrificar la adherencia a las instrucciones.

El modelo es relevante por su tamano compacto (1.5B), que lo hace desplegable en hardware de consumo, y por aplicar una tecnica de destilacion centrada en la dinamica interna de las capas, un enfoque distinto de la destilacion clasica de logits. El modelo esta orientado a generacion de texto con razonamiento nativo y plantilla de chat propia que debe usarse tal cual se entrega con el tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible; se remite a las licencias upstream del modelo base y de los especialistas |
| Formato de pesos | safetensors (BF16), tokenizer y configuracion de generacion incluidos |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, inicializado desde deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. El entrenamiento OPTD actualiza tanto la prediccion final del profesor como la evolucion de las predicciones a traves de capas intermedias concretas (capas 11, 15 y 19 en indexacion desde cero), usando respuestas generadas por el propio estudiante. El proceso consta de 150 actualizaciones de entrenamiento y combina tres dominios: matematicas, programacion y seguimiento de instrucciones.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. El repositorio incluye `training_metadata.json` con la configuracion de entrenamiento y `checksums.json` con hashes SHA256 del checkpoint y del tokenizer; no se incluye el estado del optimizador. Para inferencia no se requieren los modelos profesores ni el framework de entrenamiento OPTD.

## Capacidades

- Generacion de texto con razonamiento nativo, orientado a problemas de matematicas y programacion.
- Seguimiento de instrucciones reforzado mediante el especialista de instruction following del entrenamiento ThreeDomain.
- Razonamiento multi-paso en formato de chat con plantilla nativa de razonamiento (etiquetas think gestionadas por la plantilla del tokenizer).
- Generacion de codigo, con advertencia explicita del autor de ejecutar el codigo generado solo en sandbox aislado.
- Resolucion de problemas matematicos, incluyendo ecuaciones y calculo simbolico basico.
- Conversacion multi-turno mediante `apply_chat_template`.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Tutoria matematica automatizada: el modelo resuelve ecuaciones paso a paso (por ejemplo, 2x + 5 = 17) usando su plantilla de razonamiento, adecuado para asistentes educativos donde se requiere traza intermedia y no solo la respuesta final.
- Generacion de codigo en entornos de desarrollo: puede producir fragmentos de codigo para tareas acotadas; debe integrarse con ejecucion en sandbox aislado y revision humana antes de llevarlo a produccion.
- Asistente de depuracion y explicacion de codigo: al estar entrenado con un especialista en programacion, puede explicar errores y proponer correcciones en conversaciones multi-turno.
- Prototipado rapido en hardware de consumo: con 1.5B parametros en BF16 cabe en GPUs consumer de gama alta, lo que permite desplegar un asistente local para pruebas de concepto sin infraestructura dedicada.
- Evaluacion de tecnicas de destilacion: util como referencia reproducible para investigadores que comparan OPTD frente a destilacion clasica de logits sobre el mismo modelo base.
- Filtrado y clasificacion con instrucciones: su especialista en instruction following permite tareas de extraccion, reformateo y respuesta a instrucciones estructuradas en ingles.
- Backend de agentes simples: combinado con un orquestador externo, puede usarse como generador de pasos intermedios en pipelines de razonamiento, siempre con validacion de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion debe hacerse con el modo de prompt, revisiones de dataset, numero de muestras y graders del articulo, y que el ejemplo de inferencia no reproduce las puntuaciones.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque los tipos de cuantizacion no estan documentados por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues con concurrencia.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en BF16 y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers con accelerate (soporte oficial), text-generation-inference segun los tags; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OPTD-DeepSeek-R1-Distill-Qwen-1.5B-ThreeDomain | 1.777 M | no disponible | no disponible (upstream) | Hugging Face, 26 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M aprox. | no disponible | licencia del modelo base DeepSeek | Hugging Face, ampliamente usado |
| Qwen2-1.5B (base de la familia) | 1.500 M aprox. | no disponible | Apache 2.0 (segun familia Qwen2) | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada. La diferencia principal de este checkpoint frente al modelo base es el ajuste OPTD con especialistas en tres dominios; el resto de especificaciones hereda del modelo DeepSeek-R1-Distill-Qwen-1.5B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo en ingles, el comportamiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: el autor advierte explicitamente de que las respuestas generadas pueden ser incorrectas.
- Codigo generado: debe ejecutarse unicamente en un sandbox aislado; no hay garantia de seguridad ni de correccion.
- Contexto e idioma: la longitud de contexto no esta documentada y el unico idioma declarado es el ingles.
- Licencia: no se concede una licencia nueva sobre los pesos; se mantienen los terminos upstream del modelo base y de los especialistas, lo que exige revisar la licencia de DeepSeek-R1-Distill-Qwen-1.5B antes de uso comercial o redistribucion.
- Plantilla de chat: es obligatorio usar la plantilla nativa de razonamiento suministrada con el tokenizer; usar otras plantillas puede degradar el rendimiento.
- Reproducibilidad de benchmarks: las puntuaciones dependen del modo de prompt, revisiones de dataset, numero de muestras y graders del articulo; el ejemplo de la model card no las reproduce.
- Madurez: el modelo tiene pocas descargas (26) y ningun like, por lo que la validacion comunitaria es practicamente inexistente.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento desde este checkpoint tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ModalityDance/OPTD-DeepSeek-R1-Distill-Qwen-1.5B-ThreeDomain
- Articulo arXiv: https://arxiv.org/abs/2610.28048
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2610.28048
- Coleccion de modelos OPTD: https://huggingface.co/collections/ModalityDance/optd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
