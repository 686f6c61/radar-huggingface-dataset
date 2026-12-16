# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit es una conversion a formato MLX de 4 bits del modelo multimodal `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, publicada por el usuario divinetribe (Matt Macosko) para su ejecucion en Macs con Apple Silicon. El modelo original pertenece a AllenAI y esta construido sobre la arquitectura `Qwen3_5ForConditionalGeneration` (`qwen3_5`), con 9,7 mil millones de parametros y capacidad de procesamiento de imagen y texto (`image-text-to-text`).

La relevancia de esta publicacion es practica: permite ejecutar un modelo de vision-lenguaje de casi 10B en un Mac con 16 GB o mas de memoria unificada, manteniendo intacta la torre de vision y cuantizando el resto a 4 bits con tamano de grupo 64. El repositorio ocupa 6,0 GB repartidos en 2 shards y 1260 tensores, lo que lo hace viable en equipos de consumo Apple Silicon donde el modelo original en precision completa no cabria.

El modelo esta orientado a tareas conversacionales y de agente (la nomenclatura "LitAgent" y "SFT" sugiere un ajuste supervisado para uso agentico), aunque la model card no detalla el dataset de entrenamiento ni las capacidades agenticas especificas. No se dispone de informacion sobre benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), transformer multimodal con torre de vision |
| Parametros totales | 9,7B (segun model card del autor de la conversion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de AllenAI) |
| Formato de pesos | MLX safetensors (1260 tensores, 6,0 GB en 2 shards) |

## Arquitectura y entrenamiento

El modelo base es `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, de AllenAI, con arquitectura `Qwen3_5ForConditionalGeneration` y 9,7B parametros. Se trata de un modelo multimodal que procesa imagen y texto, con una torre de vision que en esta conversion MLX se mantiene intacta. La nomenclatura del nombre ("Single-SFT") sugiere un ajuste supervisado de una sola etapa sobre un modelo base Qwen3.5, pero la model card no proporciona detalles sobre el dataset, el numero de tokens de entrenamiento, la composicion de los datos ni si hubo RLHF o DPO.

La conversion a MLX fue realizada con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0. La cuantizacion a 4 bits con group size 64 reduce el peso a 6,0 GB, manteniendo la torre de vision sin cuantizar. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (verificado con una pregunta aritmetica: 17 x 23 = 391).
- Comprension de imagen y texto (`image-text-to-text`): descripcion de formas, colores y texto presente en imagenes (verificado en la model card con una imagen de prueba).
- Procesamiento multimodal con la torre de vision intacta tras la cuantizacion.
- Uso en modo solo texto con `num_images=0` y sin argumento `image=`.
- Orientacion a uso agentico y conversacional (por la nomenclatura "LitAgent" y "Single-SFT"), aunque no se detallan capacidades especificas de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones de texto en un Mac con 16 GB o mas de memoria unificada, con un rendimiento medido de 102,5 tokens/s en texto, lo que permite respuestas interactivas sin depender de la nube.
- Descripcion y analisis de imagenes en local: con la torre de vision intacta, puede describir el contenido de una imagen (formas, colores, texto) en un flujo `image-text-to-text`, util para catalogacion de imagenes o accesibilidad sin enviar datos a servicios externos.
- Asistente de escritorio para tareas de agente: la orientacion "LitAgent" y "SFT" sugiere uso en flujos agenticos; puede integrarse en aplicaciones de escritorio en Apple Silicon mediante `mlx-vlm` o LM Studio (motor MLX) para automatizar tareas locales.
- Prototipado de pipelines multimodales en investigacion: al ser una conversion MLX ligera (6,0 GB), permite experimentar con modelos de vision-lenguaje de 9,7B en equipos de consumo Apple Silicon sin necesidad de GPU dedicada.
- Verificacion aritmetica y razonamiento basico en local: el modelo resuelve operaciones como 17 x 23 correctamente en modo greedy, adecuado para asistentes de calculo o validacion rapida en entornos sin conexion.
- Despliegue en portatiles para demos: con 6,9 GB de memoria pico medida en un M5 de 128 GB, cabe en Macs de 16 GB, lo que facilita demostraciones portatiles de modelos multimodales.
- Uso en Windows, Linux, Nvidia o AMD: aunque esta version es MLX, el autor publica una build GGUF equivalente (`divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF`) para esas plataformas, ampliando el caso de uso a entornos no Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas cualitativas y de velocidad:

| Prueba | Resultado |
|---|---|
| Aritmetica de texto ("What is 17 times 23?") | 391 (correcto, greedy) |
| Descripcion de imagen de prueba | Descripcion correcta de formas, colores y texto |
| Velocidad en texto | 102,5 tokens/s |
| Velocidad con imagen | 101,6 tokens/s |
| Memoria pico | 6,9 GB |
| Hardware de prueba | MacBook Pro M5 con 128 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB o mas de memoria unificada en Apple Silicon (segun la model card); memoria pico medida de 6,9 GB en un M5 de 128 GB.
- GPU recomendadas: Apple Silicon M1 o posterior (unified memory); no aplica a GPU Nvidia/AMD en esta build MLX.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con 16 GB o mas; en Nvidia/AMD usar la build GGUF del mismo autor.
- Opciones de despliegue: `mlx-vlm` (Python), LM Studio con motor MLX en Mac; para Windows/Linux/Nvidia/AMD, la build GGUF.
- Latencia y throughput: 102,5 tokens/s en texto y 101,6 tokens/s con imagen, medidos en un M5 de 128 GB con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-MLX-4bit (este) | 9,7B | no disponible | MLX 4-bit | other | Hugging Face (divinetribe) |
| LitAgent-Single-SFT-9B (base AllenAI) | 9,7B | no disponible | safetensors (original) | other | Hugging Face (allenai) |
| LitAgent-Single-SFT-9B-GGUF (mismo autor) | 9,7B | no disponible | GGUF | other | Hugging Face (divinetribe) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas de uso comercial no estan detalladas en la informacion disponible; es necesario consultar la licencia del modelo base de AllenAI antes de uso en produccion.
- Sesgos conocidos: no disponibles; al ser un SFT sobre un modelo base, puede heredar sesgos del modelo original y del dataset de ajuste, no documentado.
- Riesgo de alucinacion: no cuantificado; en pruebas cualitativas la descripcion de imagen cometio un error menor (leyo "MX42" en lugar de "MLX 42"), lo que indica que la lectura de texto en imagenes puede ser imprecisa.
- Limitaciones de contexto o idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de plataforma: esta build es exclusiva de Apple Silicon (MLX); en otras plataformas requiere la build GGUF.
- Caveat de produccion: la cuantizacion a 4 bits con group size 64 puede degradar la precision respecto al modelo original; no hay evaluaciones cuantitativas publicadas que lo confirmen.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
