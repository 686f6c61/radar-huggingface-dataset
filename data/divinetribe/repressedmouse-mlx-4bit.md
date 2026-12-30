# divinetribe/RepressedMouse-MLX-4bit

## Resumen

RepressedMouse-MLX-4bit es una conversion cuantizada a 4 bits del modelo multimodal Eas00000n/RepressedMouse, realizada por divinetribe para su ejecucion en Macs con Apple Silicon mediante la libreria mlx-vlm. El modelo original tiene 12.000 millones de parametros y una arquitectura Gemma4UnifiedForConditionalGeneration (gemma4_unified) orientada a tareas de imagen-texto-a-texto, es decir, entrada conjunta de imagenes y texto con salida conversacional.

La cuantizacion a 4 bits con group size 64 reduce el peso total del repositorio a 6,8 GB repartidos en dos shards y 1335 tensores, manteniendo la torre de vision intacta para no degradar la percepcion visual. El objetivo es permitir inferencia multimodal local en equipos con memoria unificada limitada: el autor indica un minimo de 16 GB de memoria unificada en un Mac con M1 o posterior.

El modelo es relevante ahora porque ocupa un nicho concreto: inferencia local multimodal en Apple Silicon con un formato nativo MLX, alternativa a las builds GGUF para Windows, Linux y GPUs NVIDIA o AMD. La licencia Apache 2.0 facilita el uso comercial, aunque no hay datos publicados sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), multimodal con torre de vision |
| Parametros totales | 12,0 B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group size 64); safetensors en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1335 tensores, 6,8 GB en 2 shards |

## Arquitectura y entrenamiento

El modelo deriva de Eas00000n/RepressedMouse, con arquitectura `Gemma4UnifiedForConditionalGeneration` (clase `gemma4_unified`) y 12.000 millones de parametros. Es un modelo multimodal de tipo vision-language: la model card menciona explicitamente que la torre de vision se mantiene intacta durante la cuantizacion, lo que indica un diseno con encoder visual separado acoplado a un decoder de lenguaje. El tag `qwen` aparece en los metadatos del repositorio, aunque no hay documentacion que precise el componente del tokenizador o del backbone de lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco hay detalles sobre innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. La conversion se realizo con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas sobre imagenes (pipeline image-text-to-text).
- Razonamiento aritmetico basico: el autor muestra una prueba con "17 * 23" resuelta correctamente con decodificacion greedy.
- Descripcion de imagenes: identificacion de formas, colores y texto presente en una imagen de prueba (circulo rojo, cuadrado azul, texto "MLX 42").
- Uso en modo solo texto mediante `num_images=0` y sin argumento `image=`.
- Soporte de chat template a traves de `apply_chat_template` de mlx-vlm.
- Ejecucion local en Apple Silicon (M1 o posterior) con memoria unificada.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modos de pensamiento avanzados.

## Casos de uso

- Asistente local de analisis de imagenes en Mac: el modelo permite describir el contenido de capturas de pantalla, fotos o diagramas directamente en el equipo, sin enviar datos a la nube, gracias a su ejecucion nativa con mlx-vlm y a la torre de vision intacta.
- Prototipado rapido de pipelines multimodal en Apple Silicon: un desarrollador puede cargar el modelo con unas pocas lineas de Python (`load`, `generate`) y validar flujos de imagen-mas-texto en local antes de mover el sistema a produccion.
- Automatizacion de tareas de documentacion visual: extraer texto y descripcion de imagenes de un repositorio o carpeta para generar resumenes o indices, aprovechando el soporte de entrada de imagen junto con prompts de texto.
- Chat conversacional local con soporte opcional de imagen: utilizado dentro de LM Studio en Mac con motor MLX, permite conversaciones de varios turnos con contexto visual sin depender de APIs externas.
- Evaluacion de cuantizacion en investigacion: comparar el comportamiento del modelo base Eas00000n/RepressedMouse con la variante 4-bit para medir el impacto de la cuantizacion en tareas de descripcion visual y aritmetica.
- Integracion en aplicaciones de escritorio para Mac: cualquier app que use mlx-vlm como backend puede incorporar el modelo para funciones de vision por computadora con latencia medida de 69,6 tokens/s con imagen y 91,4 tokens/s en texto.
- Pruebas de razonamiento aritmetico auxiliar en asistentes locales: el modelo resuelve operaciones simples como "17 * 23" en un solo paso, adecuado para validaciones rapidas de calculos en conversaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion documentada es la prueba manual del autor en un MacBook Pro M5 con 128 GB de memoria unificada, decodificacion greedy: 91,4 tokens/s en modo texto, 69,6 tokens/s con imagen y 7,6 GB de memoria pico. Las respuestas de esas pruebas (391 para 17*23; descripcion correcta de circulo rojo, cuadrado azul y texto "MLX 42") se presentan como verificaciones cualitativas, no como benchmarks estandarizados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,8 GB de pesos en disco; el autor reporta 7,6 GB de pico en inferencia con imagen. Recomendacion del autor: al menos 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M1 o posterior (el autor probo en un M5 con 128 GB). Para Windows, Linux, NVIDIA o AMD se remite a la build GGUF alternativa.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 16 GB o mas de memoria unificada. No esta disenado para GPUs discretas NVIDIA o AMD en este formato.
- Opciones de despliegue: mlx-vlm (Python) y LM Studio con motor MLX en macOS; para otras plataformas, divinetribe/RepressedMouse-GGUF.
- Latencia y throughput estimados: 91,4 tokens/s en texto y 69,6 tokens/s con imagen en el entorno de prueba referenciado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepressedMouse-MLX-4bit | 12,0 B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (MLX) |
| Eas00000n/RepressedMouse (base) | 12,0 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| divinetribe/RepressedMouse-GGUF | 12,0 B | no disponible | no disponible | Apache 2.0 (heredada del base) | Hugging Face (GGUF) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (multimodal de ~12 B en MLX) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas sobre fidelidad visual o textual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se documentan en la informacion disponible, por lo que no se puede garantizar un comportamiento multilingue ni un contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y atribuciones del modelo base Eas00000n/RepressedMouse al redistribuir.
- Caveats de produccion: el recuento de parametros del repositorio no ha sido verificado; no se debe inferir tamano de pesos a partir de el. No hay informacion sobre tool calling, agentes ni contextos superiores a unos pocos kilometros de tokens. El alcance de esta build es Apple Silicon con MLX: no es portable a CUDA ni a x86 sin convertir a otro formato.
- La unica evidencia de calidad son dos pruebas manuales del autor; no hay evaluacion independiente.
- El repositorio presenta actividad muy reciente y un numero de descargas moderado (82 al momento de la consulta), lo que reduce la madurez del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/RepressedMouse-MLX-4bit
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Variante GGUF: https://huggingface.co/divinetribe/RepressedMouse-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
