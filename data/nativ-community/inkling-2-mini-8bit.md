# nativ-community/Inkling-2-Mini-8bit

## Resumen

Inkling-2-Mini-8bit es una exportación en formato MLX del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines Lab, publicada por la comunidad nativ-community. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad de entrada de imagen y texto y salida de texto, cuantizado en 8 bits con modo affine y tamaño de grupo 64, pensado para su ejecución en hardware Apple Silicon mediante la librería MLX y el stack MLX-VLM. El modelo base emplea un diseño poco habitual con 24 capas físicas de decodificador que ejecutan 48 visitas a través de un bucle intermedio ("middle loop"), lo que da lugar a la etiqueta `inkling2_loop`.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de aproximadamente 26.400 millones de parámetros en equipos Mac con memoria unificada, algo imposible con los pesos originales en BF16. El autor valida la exportación en un Apple M5 Max con MLX 0.32.4 y MLX-VLM 0.8.1, e incluye un borrador especulativo (DSpark) de 0,636 GB para acelerar la decodificación. La licencia es Apache 2.0, lo que facilita su uso comercial.

Es importante subrayar que esta no es una cuantización realizada desde un checkpoint BF16 original, sino una reconstrucción intermedia a partir de los pesos NVFP4/MXFP8 nativos publicados por Thinking Machines. Por tanto, la precisión perdida en el origen no se recupera, y la recuantización puede añadir error adicional. El repositorio ocupa 29,0 GB y las descargas son todavía muy bajas (61), lo que indica una adopción incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle intermedio (inkling2_loop); 24 capas físicas de decodificador, 48 visitas |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8 bits, group size 64 (250 módulos cuantizados: 72 proyecciones de expertos, atención, embedding y cabeza de salida); torre de visión, routers, controladores de bucle y parámetros de normalización en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 6 shards; pesos objetivo 28,372 GB; borrador DSpark 0,636 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una estructura de bucle: 24 capas físicas de decodificador que se recorren 48 veces mediante un bucle intermedio, lo que multiplica efectivamente la profundidad computacional sin aumentar el número de capas almacenadas. Incorpora además una torre de visión para procesar imágenes junto con el texto, y un cabezal de salida cuantizado. La arquitectura concreta de enrutamiento MoE (número de expertos, top-k) no se detalla en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del exportador no incluye información sobre el entrenamiento original; únicamente remite a la model card de Thinking Machines. Sí se documenta el proceso de conversión: los pesos nativos NVFP4/MXFP8 de los expertos se desquantizaron a una reconstrucción intermedia en BF16, y desde ahí se generó la cuantización affine de 8 bits con grupo 64. La validación confirma que 889 tensores sin cambios coinciden byte a byte con la referencia, incluidos los parámetros FP32 protegidos, y que el SHA-256 del borrador original coincide con el de origen. Se incluye un borrador especulativo DSpark para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento configurable mediante el parámetro `reasoning_effort` (por ejemplo, `"none"`), con etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento aritmético básico verificado en las pruebas de validación (17 × 19 = 323).
- Descripción e identificación de contenido visual (detección de un círculo rojo en las pruebas).
- Decodificación especulativa mediante el borrador DSpark incluido, con soporte para generación solo de texto y multimodal.
- Soporte de plantilla de chat mediante `apply_chat_template` de MLX-VLM.
- No soporta entrada de audio según la model card.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener diálogos multi-turno en un Apple Silicon con memoria unificada suficiente, usando MLX-VLM y el borrador DSpark para reducir la latencia de decodificación en respuestas cortas.
- Descripción de imágenes en flujos de accesibilidad: dado que acepta entrada de imagen y texto, puede emplearse para generar descripciones textuales de capturas o fotografías en herramientas de escritorio, con la ventaja de ejecutarse íntegramente en local.
- Prototipado de agentes multimodales: la plantilla de chat y el control de `reasoning_effort` permiten construir pipelines de razonamiento multi-paso sobre imágenes y texto sin depender de APIs externas.
- Verificación aritmética y extracción de datos de documentos escaneados: el modelo resuelve operaciones básicas y puede leer contenido visual, útil para tareas de preprocesado en local.
- Evaluación e investigación de arquitecturas con bucle: al ser una exportación reproducible con scripts de conversión y validación, sirve para estudiar el comportamiento de modelos MoE con bucle intermedio en hardware Apple.
- Desarrollo de aplicaciones de escritorio privadas: al no requerir conexión, encaja en escenarios donde la confidencialidad de las imágenes o el texto es crítica, siempre que el equipo tenga memoria suficiente para los 28,4 GB de pesos más cachés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comprobaciones de integridad de conversión y funcionalidad básica (respuesta correcta a 17 × 19, identificación de un círculo rojo y aritmética con el borrador), no una evaluación de precisión ni una prueba de contexto completo.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos cuantizados ocupan 28,372 GB, más 0,636 GB del borrador DSpark; se necesita memoria adicional para cachés de inferencia y activaciones.
- Hardware validado: Apple M5 Max con MLX 0.32.4, MLX-VLM 0.8.1 (revisión fijada) y Transformers 5.16.1.
- No está pensado para GPU NVIDIA ni CUDA: el formato es MLX y requiere hardware Apple Silicon con memoria unificada.
- En consumer GPU de NVIDIA no es desplegable directamente con este formato; habría que recurrir a la exportación nativa NVFP4 o a otro runtime.
- Opciones de despliegue: MLX-VLM (validado), con soporte de decodificación especulativa mediante `load_drafter`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card no proporciona cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-8bit (este) | 26.388.641.280 | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 61 descargas |
| Inkling-2-Mini (base) | no disponible | no disponible | nativo NVFP4/MXFP8 | Apache 2.0 | Hugging Face (Thinking Machines) |
| Inkling-2-Mini-nvfp4 | no disponible | no disponible | NVFP4 | Apache 2.0 | Hugging Face (nativ-community) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización se realizó desde una reconstrucción BF16 intermedia de pesos ya cuantizados en origen (NVFP4/MXFP8), no desde un checkpoint BF16 original; la precisión perdida en el origen no se recupera y la recuantización puede añadir error.
- El razonamiento puede aparecer incluso con `reasoning_effort="none"`; es necesario conservar los tokens de mensaje para distinguir el razonamiento de la respuesta final.
- No soporta entrada de audio.
- No se han publicado evaluaciones de precisión, pruebas de contexto completo ni paridad numérica con el runtime original; las validaciones son de integridad de conversión y funcionalidad básica.
- MLX-VLM usa activaciones en coma flotante en lugar de la cuantización de activaciones de referencia, lo que puede introducir diferencias numéricas.
- Requiere hardware Apple Silicon con memoria unificada suficiente (más de 29 GB solo para pesos); no es desplegable en GPU NVIDIA con este formato.
- Idiomas soportados no documentados; riesgo de alucinación y sesgos no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card upstream de Thinking Machines por condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-8bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Exportación nativa en precisión original: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Implementación MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Script de conversión: convert_from_native.py (incluido en el repositorio)
- Validación: validation.json, conversion.json, checksums.json (incluidos en el repositorio)
- Licencia: LICENSE (incluida en el repositorio)
- Model card upstream: UPSTREAM_README.md (incluida en el repositorio)
