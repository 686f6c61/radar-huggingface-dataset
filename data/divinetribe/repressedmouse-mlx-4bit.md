# divinetribe/RepressedMouse-MLX-4bit

## Resumen

RepressedMouse-MLX-4bit es una conversion a formato MLX del modelo multimodal `Eas00000n/RepressedMouse`, publicada por el usuario `divinetribe` (Matt Macosko). Se trata de una version cuantizada a 4 bits (group size 64) pensada para ejecutarse en Macs con Apple Silicon mediante la libreria `mlx-vlm`, manteniendo la torre de vision intacta para conservar las capacidades de comprension de imagen.

El modelo base emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (identificador `gemma4_unified`), con 12.000 millones de parametros y pipeline `image-text-to-text`. El repositorio ocupa 6,8 GB repartidos en 2 shards y 1335 tensores, lo que lo situa en el rango de modelos que pueden cargarse en equipos con 16 GB o mas de memoria unificada.

Su relevancia practica radica en ofrecer una alternativa ejecutable localmente en Apple Silicon para tareas de vision-lenguaje, con metricas verificadas por el autor en un M5 de 128 GB (91,4 tokens/s en texto, 69,6 tokens/s con imagen y pico de 7,6 GB de memoria). La licencia Apache 2.0 y la disponibilidad de una build GGUF paralela lo hacen interesante para evaluaciones en desarrollo e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), multimodal vision-lenguaje |
| Parametros totales | 12.000 millones (segun model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (esta build); build GGUF separada en `divinetribe/RepressedMouse-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (1335 tensores, 6,8 GB en 2 shards) |
| Libreria de inferencia | mlx-vlm (mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26, transformers 5.24.1) |
| Pipeline | image-text-to-text |
| Modelo base | `Eas00000n/RepressedMouse` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `gemma4_unified` bajo la clase `Gemma4UnifiedForConditionalGeneration`, con una torre de vision acoplada a un modelo de lenguaje de tipo transformer. En esta conversion a MLX, la torre de vision se mantiene sin cuantizar, mientras que el resto de pesos se comprime a 4 bits con group size 64. El resultado son 1335 tensores distribuidos en 2 shards de 6,8 GB totales, lo que reduce la huella de memoria del modelo base de 12.000 millones de parametros sin sacrificar las representaciones visuales.

La model card no ofrece informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF, DPO o similares. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, MoE, etc.). La conversion se realizo con `mlx 0.33.0`, `mlx-vlm 0.8.6`, `mlx-lm 0.32.3.dev26+g3c5fda5c2` y `transformers 5.24.1`.

## Capacidades

- Generacion de texto conversacional y de razonamiento aritmetico basico (verificado: responde correctamente a "17 x 23" con "391").
- Comprension de imagen (image-text-to-text): describir objetos, colores y texto presente en una imagen.
- Capacidad multimodal con soporte de entrada simultanea de texto e imagen en la misma conversacion.
- Uso en modo solo texto pasando `num_images=0` y sin argumento `image=`.
- Compatible con plantillas de chat mediante `apply_chat_template` de `mlx-vlm`.
- No se documenta en la informacion disponible soporte de tool calling, function calling, modo razonamiento explicito, audio ni video.

## Casos de uso

- Descripcion y catalogacion de imagenes en local: el modelo puede generar descripciones cortas y precisas de contenido visual (formas, colores, texto incrustado) sin salir del Mac, adecuado para prototipos de gestion de activos visuales hacia desarrolladores.
- Prototipado de asistentes conversacionales multimodales: con `apply_chat_template` y la API de `mlx-vlm`, se puede montar un chat de escritorio que acepte imagenes adjuntas y texto, ejecutandose en equipos de 16 GB o mas.
- Evaluacion en investigacion sobre Apple Silicon: permite experimentar con un modelo de 12B cuantizado a 4 bits a 91,4 tokens/s en texto y 69,6 tokens/s con imagen, util para comparar tecnicas de cuantizacion MLX frente a GGUF.
- Extraccion de texto de imagenes (OCR ligero): el caso de prueba con "MLX 42" demuestra capacidad basica de lectura de texto en imagenes, aplicable a capturas, carteles y diagramas simples.
- Educacion y demostraciones locales: al caber en memoria unificada de 16 GB con pico de 7,6 GB, sirve para talleres o demos donde no hay conectividad externa.
- Generacion de respuestas a partir de preguntas sobre una imagen en pipelines de accesibilidad: descripciones verbales de contenido visual para prototipar asistentes de lectura de pantalla en aplicaciones Mac.
- Comparacion de cuantizaciones: junto a la build GGUF (`divinetribe/RepressedMouse-GGUF`), permite contrastar calidad y latencia en dos formatos de empaquetado distintos en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

El autor reporta pruebas manuales ejecutadas en un MacBook Pro M5 con 128 GB de memoria unificada, decodificacion greedy y respuestas sin editar:

| Prueba | Resultado |
|---|---|
| Aritmetica ("17 x 23", solo numero) | 391 (correcto) |
| Vision (imagen con circulo rojo, cuadrado azul y texto "MLX 42") | Descripcion correcta de formas, colores y texto |
| Velocidad en modo texto | 91,4 tokens/s |
| Velocidad con imagen | 69,6 tokens/s |
| Memoria pico | 7,6 GB |

## Requisitos de hardware

- Memoria unificada: dispositivo Apple Silicon (M1 o posterior) con 16 GB o mas; el propio autor especifica este minimo en la model card.
- Memoria pico medida: 7,6 GB en un M5 de 128 GB (entorno de prueba de referencia).
- Tamano del repositorio: 6,8 GB en 2 shards safetensors.
- Compatibilidad con GPU de consumo: si, en equipos Mac con Apple Silicon de 16 GB o mas; no aplica a GPUs Nvidia, AMD ni entornos Linux/Windows en esta build (se recomienda la build GGUF en su lugar).
- Opciones de despliegue: `mlx-vlm` (Python) y LM Studio en Mac con motor MLX.
- Latencia/throughput: 91,4 tokens/s en texto y 69,6 tokens/s con imagen, medidos en M5 con 128 GB y decodificacion greedy.
- Instalacion: `pip install -U mlx-vlm`; carga con `load("divinetribe/RepressedMouse-MLX-4bit")`.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada (ni resultados de benchmarks, ni longitud de contexto, ni numero de descargas de alternativas). La unica comparacion documentada es frente a la build GGUF del mismo modelo:

| Modelo | Formato | Plataformas | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| RepressedMouse-MLX-4bit | safetensors MLX, 4-bit group size 64 | Apple Silicon (macOS) | 6,8 GB en 2 shards | Apache 2.0 | Convertido (0 descargas, 0 likes) |
| RepressedMouse-GGUF (`divinetribe/RepressedMouse-GGUF`) | GGUF | Windows, Linux, Nvidia, AMD | no disponible | Apache 2.0 | Referenciado en la model card |
| `Eas00000n/RepressedMouse` (base) | safetensors (formato original) | Segun infraestructura del autor | no disponible | Apache 2.0 | Modelo base referenciado |

Otros modelos similares de la misma categoria (vision-lenguaje de tamano medio) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Avales limitados: el modelo no tiene descargas ni likes registrados en el momento de la ficha; la unica validacion es la prueba manual del autor en dos prompts.
- Sin benchmarks formales: no hay resultados publicados en MMLU, HumanEval, GSM8K ni en suites de vision (MMMU, DocVQA, etc.), por lo que la calidad real es incierta.
- Tomas multilingues: no se especifican idiomas soportados en la informacion disponible; no se puede asumir buen rendimiento fuera del ingles.
- Longitud de contexto desconocida: no se documenta la ventana de contexto, lo que impide garantizar conversaciones largas.
- Sin documentacion de tool calling ni agentes: no se debe asumir soporte de function calling en produccion sin validacion propia.
- Limitacion de plataforma: esta build MLX solo funciona en Apple Silicon; en entornos Windows/Linux/Nvidia/AMD hay que recurrir a la build GGUF.
- Riesgo de alucinacion: no hay evaluaciones de factualidad ni de fidelidad a la imagen; en tareas de OCR o descripcion detallada conviene validar las salidas.
- Sesgos: no se documentan sesgos ni evaluaciones de seguridad en la model card; los sesgos del modelo base `Eas00000n/RepressedMouse` no son verificables aqui.
- Recuento de parametros sin verificar: la propia plataforma advierte que los parametros no estan verificados y no deben inferirse tamano de pesos ni VRAM a partir de ellos; los 12.000 millones proceden de la model card del autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar que la cadena de derivacion desde el modelo base mantenga las condiciones compatibles.
- Repositorio con 0 descargas: puede indicar recien publicacion o baja adopcion; el soporte comunitario es previsiblemente minimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/RepressedMouse-MLX-4bit
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Build GGUF alternativa: https://huggingface.co/divinetribe/RepressedMouse-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Libreria `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
- Repositorio GitHub del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
