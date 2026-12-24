# GCSA-AiLab/Hy4-Flash-Uncensored-MLX

## Resumen
Hy4-Flash-Uncensored-MLX es una conversion a formato MLX (Apple Silicon) de un modelo de lenguaje de tipo mixture-of-experts derivado de Tencent Hy4 Flash, un modelo multimodal de texto e imagen a texto orientado a documentos largos y razonamiento visual. El autor de la publicacion es GCSA-AiLab, que parte de su propio derivado Hy4-Flash-Uncensored-Archive y le aplica una fusion del adaptador LoRA denominado Trial 22 ARA, con el objetivo de eliminar las restricciones de rechazo del modelo base (abliteration).

La relevancia de esta publicacion es acotada y muy especifica: no es un modelo nuevo, sino un empaquetado en dos cuantizaciones afines de 4 y 8 bits optimizado para el runtime propietario hy4_mlx sobre macOS. El modelo upstream tiene aproximadamente 220B parametros totales (63.5B en el componente Engram), unos 12B parametros activos por token, 42 capas y una ventana de contexto declarada de hasta 1,048,576 tokens.

Conviene tratarlo como un archivo experimental y no como un despliegue de produccion: el propio autor indica que la ejecucion completa del modelo en Apple Silicon no ha sido verificada y que las capacidades de contexto largo, razonamiento, herramientas y multimodalidad no han sido validadas en estas conversiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con atencion dispersa alterna y ventanas deslizantes; componente adicional Engram |
| Parametros totales | Aproximadamente 220B (63.5B en Engram) |
| Parametros activos | Aproximadamente 12B por token; cada capa MoE activa 16 de 512 expertos enrutados mas un experto compartido |
| Longitud de contexto | Hasta 1,048,576 tokens (especificacion upstream; la longitud util depende de runtime y memoria) |
| Tipos de cuantizacion | Afin 4 bits y afin 8 bits en pesos lineares y expertos seleccionados; sidecars Engram FP8 E4M3 con escalado por fila; el resto de tensores en mayor precision |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other |
| Formato de pesos | MLX (safetensors) con runtime hy4_mlx incluido; sidecars .bin (engram-*.bin) y ficheros adicionales dfly.safetensors, dfly_head.safetensors, vision.safetensors |
| Capas | 42 |
| Entrada y salida | Texto e imagen -> texto |
| Modelo base | GCSA-AiLab/Hy4-Flash-Uncensored-Archive; origen tencent/Hy4-flash-FP8 |
| Tamano del repositorio | 325.6 GB total; variante 4bit: 147.627 GiB (81 ficheros); variante 8bit: 219.562 GiB (109 ficheros) |
| Revision de ficheros indicada | ba2390fc134e5c3d27f66c75af131675b20afafd |

## Arquitectura y entrenamiento
El modelo subyacente, Tencent Hy4 Flash, es una arquitectura mixture-of-experts de 42 capas en la que cada capa MoE activa 16 de 512 expertos enrutados junto con un experto compartido, lo que da unos 12B parametros activos sobre un total de alrededor de 220B. Combina atencion dispersa con ventanas deslizantes para conectar indicios distantes sin perder detalle local, y anade un componente Engram que aprende representaciones de secuencias de tokens; ese componente concentra 63.5B parametros. La ventana de contexto declarada es de 1,048,576 tokens y el modelo acepta texto e imagenes como entrada.

Sobre ese base, GCSA-AiLab aplica un proceso de abliteration mediante la fusion del adaptador LoRA Trial 22 ARA. Segun la model card, el adaptador fusionado modifica las capas 8 a 39 (indexacion desde cero) en los modulos self_attn.o_proj, mlp.shared_experts.down_proj y mlp.routed_expert_up_proj. Las conversiones MLX se generan a partir de Tencent Hy4-flash-FP8 con el adaptador ya fusionado. En esta publicacion concreta, los pesos se cuantizan de forma afin a 4 o 8 bits en tensores lineares y expertos seleccionados, mientras que los sidecars de Engram se mantienen en FP8 E4M3 con escalado por fila y el resto de tensores en mayor precision. No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO en el modelo upstream.

## Capacidades
- Generacion de texto en ingles y chino.
- Razonamiento visual: el modelo upstream acepta imagenes y produce texto, aunque el soporte multimodal no esta verificado en esta conversion MLX (los ficheros vision.safetensors se incluyen).
- Documentos largos: la especificacion upstream declara 1M tokens de contexto, pensado para tareas de comparacion y extraccion sobre documentos extensos.
- Modo de razonamiento: el modelo de instrucciones puede responder directamente o razonar primero; el runtime hy4_mlx expone una opcion --no-think para desactivar el razonamiento, lo que implica etiquetas think en la plantilla.
- Decodificacion especulativa/MTP: el runtime admite el parametro --mtp-k.
- Compresion o elision de capas inferida por los ficheros dfly.safetensors y dfly_head.safetensors presentes en el paquete (funcion no documentada en la informacion disponible).
- Tool calling, function calling y comportamiento de agente: no disponible (el autor indica que no estan verificados en esta conversion).
- Capacidades de audio: no disponibles.

## Casos de uso
- Comparacion de contratos y politicas extensas: el modelo puede recibir documentos de cientos de miles de tokens y citar terminos antiguos y nuevos con version y numero de pagina, como en el ejemplo de prompt de la model card sobre periodos de garantia y apendices. Es adecuado por su ventana declarada de 1M tokens, aunque la longitud util real en MLX esta sin verificar.
- Analisis de documentacion tecnica con imagenes: al soportar entrada de texto e imagen en el modelo upstream, sirve para revisar diagramas, capturas de error o tablas escaneadas junto con el texto asociado, siempre que el runtime cargue el componente de vision.
- Investigacion sobre alineamiento y seguridad: al ser una version abliterated, resulta util para estudiar tasas de rechazo y comportamiento ante prompts sensibles en un entorno controlado, comparando con el modelo base no modificado. El LoRA original reporta metricas StrongREJECT y SimpleSafetyTests antes de la fusion.
- Prototipado local en Apple Silicon: el despliegue via mlx-lm 0.32.2 y el runtime hy4_mlx permite experimentar con un modelo de escala 220B dentro del ecosistema macOS, sin depender de CUDA.
- Evaluacion de tecnicas de cuantizacion: al ofrecer variantes afin 4 bits y 8 bits con los mismos sidecars Engram FP8, permite comparar degradacion de calidad frente a tamano de descarga (147.627 GiB frente a 219.562 GiB).
- Generacion multilingue ingles-chino: para tareas de traduccion o resumen entre ambos idiomas dentro de flujos internos donde no se exige el modelo completo en produccion.
- Extraccion de informacion sobre corpus juridicos o academicos: el patron de citar versiones y secciones se traslada a normativa o papers largos, con validacion humana de las citas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del adaptador LoRA (GCSA-AiLab/Hy4-Flash-Uncensored-LoRA) para resultados de StrongREJECT y SimpleSafetyTests medidos con el FP8 base y el adaptador cargado antes de la fusion, y advierte explicitamente de que esas puntuaciones no evaluan ninguna de las variantes MLX.

## Requisitos de hardware
- Descarga: 147.627 GiB para la variante 4bit y 219.562 GiB para la 8bit, mas memoria adicional para runtime y cache KV.
- Componente Engram: las cuatro ficheros engram-*.bin suman 61.47 GiB y son obligatorios en ambas variantes.
- VRAM/unified memory estimada para inferencia: no disponible como cifra oficial; como referencia, el peso descargado es de aproximadamente 148 GiB (4bit) y 220 GiB (8bit), a los que hay que sumar cache KV, runtime y los tensores de vision y dfly.
- GPU recomendadas: no disponible. La conversion esta orientada a Apple Silicon (MLX); para GPUs NVIDIA no se documenta ruta de ejecucion de estas variantes.
- Cabeza en GPU consumer: no. El tamano de pesos supera ampliamente la memoria de cualquier tarjeta consumer (RTX 4090 con 24 GB) e incluso de nodos de 8 GPU consumer.
- Opciones de despliegue: mlx-lm 0.32.2 junto con el runtime hy4_mlx incluido en el repositorio, invocado como python -m hy4_mlx.chat --model . --prompt "Hello!" --no-think --mtp-k 0. vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Verificacion: el autor indica que la ejecucion completa del modelo en Apple Silicon no ha sido verificada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/Hy4-Flash-Uncensored-MLX | ~220B totales, ~12B activos | 1,048,576 tokens (upstream) | 4bit y 8bit afin, MLX | other | Publico en Hugging Face, runtime hy4_mlx |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive | ~220B totales, ~12B activos | No disponible en la informacion | Formato archive del autor | other | Publico en Hugging Face |
| tencent/Hy4-flash-FP8 | ~220B totales, ~12B activos | 1,048,576 tokens | FP8 | No disponible en la informacion | Modelo oficial de Tencent |
| GCSA-AiLab/Hy4-Flash-Uncensored-LoRA | ~220B totales, ~12B activos | No disponible en la informacion | Adaptador LoRA con evaluacion StrongREJECT/SimpleSafetyTests | No disponible en la informacion | Publico en Hugging Face |

Alternativas de otros fabricantes con modelado comparable: no disponibles en la informacion proporcionada. Los modelos comparables disponibles son del mismo autor o el original de Tencent, por lo que la comparativa se limita al mismo linaje.

## Limitaciones y advertencias
- Alucinacion: riesgo presente en cualquier modelo de lenguaje; las citas y referencias a paginas o versiones del ejemplo de prompt deben verificarse siempre contra el documento fuente.
- Sesgos: el modelo esta entrenado principalmente en ingles y chino, por lo que el rendimiento fuera de esos idiomas no esta garantizado.
- Abliteration: el modelo ha sido modificado para reducir rechazos y puede generar contenido que el modelo base normalmente rehuse. Requiere politicas de contenido y supervision humana en entornos con usuarios finales.
- Evaluacion incompleta: contexto largo, razonamiento, herramientas y multimodalidad no estan verificados para estas conversiones MLX segun el propio autor.
- Ejecucion no verificada: la ejecucion completa en Apple Silicon no ha sido confirmada; el gran tamano de pesos y el requisito de cuatro ficheros engram-*.bin hacen improbable un despliegue practico en la mayoria de equipos.
- Licencia: la etiqueta es "other" y no se detallan los terminos. Es necesario revisar la licencia del runtime hy4_mlx incluida y la licencia del modelo upstream antes de cualquier uso comercial.
- Riesgo de descarga: el repositorio completo ocupa 325.6 GB; hay que seleccionar una unica variante con las rutas --include indicadas para evitar descargas completas y mantener la estructura de directorios esperada por el indice.
- Dependencia de runtime especifico: el modelo depende del codigo hy4_mlx y de una version concreta de mlx-lm (0.32.2), lo que introduce riesgo de obsolescencia y portabilidad.
- Rendimiento y latencia: no hay cifras publicadas; no debe planificarse un servicio en produccion sin mediciones propias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX
- Variante 4bit: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit
- Variante 8bit: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-8bit
- Repositorio Archive (README multilingue): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/README.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/README_zh.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/README_zh_Hant.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/blob/main/docs/pt.md
- Arbol de ficheros de la revision ba2390fc1: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/ba2390fc134e5c3d27f66c75af131675b20afafd
- Modelo base uncensored: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Adaptador LoRA con evaluacion: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo oficial de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
