# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx es una conversion a formato MLX y cuantizacion de 8 bits del modelo multimodal de allenai `LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, publicada por el usuario divinetribe. El modelo original sigue la arquitectura `Qwen3_5ForConditionalGeneration` con 9,7B parametros y capacidad de procesar imagen y texto (pipeline `image-text-to-text`); esta variante la adapta para ejecucion en Apple Silicon mediante la libreria `mlx-vlm`.

La modificacion principal es una "abliteration" (eliminacion de rechazos) aplicada sobre el modelo base: se midio un subespacio de rechazo de rango 1 en la capa 21 de 32 y se proyecto fuera de los embeddings de tokens y de las proyecciones de salida que escriben al flujo residual (65 tensores), sin tocar el codificador de vision. Segun el autor, esto reduce los rechazos en preguntas legales sin eliminar la coherencia general.

La relevancia de esta variante es acotada: cuenta con 0 descargas y 0 likes en el momento de la publicacion, y su utilidad practica se limita a usuarios que quieran ejecutar un modelo multimodal Qwen3.5 de ~9,7B en Macs con Apple Silicon (24 GB o mas de memoria unificada) con la censura de rechazo reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), multimodal (torre de vision + LLM) |
| Parametros totales | 9,7B (segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, group size 64 (esta variante); el autor referencia tambien una build GGUF en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | MLX safetensors (1260 tensores, 10,4 GB en 2 shards) |

## Arquitectura y entrenamiento

El modelo base de allenai emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con 32 capas segun la descripcion del proceso de abliteracion (se menciona "layer 21 of 32") y un total de 9,7B parametros. Es un modelo multimodal de tipo image-text-to-text con torre de vision intacta, pensada para modelos Qwen3.5.

Sobre esta base, divinetribe aplico una ablacion direccional segun el metodo de Arditi et al. ("Refusal in Language Models Is Mediated by a Single Direction"): midio un subespacio de rechazo de rango 1 a partir de los primeros tokens generados sobre 38 prompts daninos y 38 inofensivos, y lo proyecto fuera de los embeddings de tokens y de cada matriz que escribe al flujo residual (proyecciones de salida de atencion y atencion lineal, y proyecciones down de MLP/expertos), un total de 65 tensores. La capa (21) y el rango se eligieron mediante un barrido de ablacion en la zona intermedia de la red. No hubo reentrenamiento ni datos adicionales, y la torre de vision se mantuvo byte a byte identica al original. El autor no detalla datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento conversacional en turnos.
- Procesamiento de imagenes (image-text-to-text) con torre de vision intacta: descripcion visual, lectura de texto presente en imagenes.
- Modo de razonamiento con etiquetas think, controlable (el autor reporta pruebas con thinking activado y desactivado).
- Reduccion de rechazos ante peticiones legales que modelos sobreprotectores suelen rechazar (segun el autor, 0 de 12 rechazos en el build bf16 frente a 3 de 12 con thinking off y 1 de 12 con thinking on en el original).
- Capacidades de asistente de agentes y multi-turno implicitas en la naturaleza SFT del modelo base; no se detallan tool calling ni function calling en la model card.
- Multilingue: no disponible.
- Ejecucion en Apple Silicon mediante `mlx-vlm` (Python) o LM Studio con motor MLX.

## Casos de uso

- Asistencia multimodal local en Mac: el modelo puede describir imagenes y responder preguntas sobre ellas ejecutandose completamente en Apple Silicon con `mlx-vlm`, sin depender de la nube, gracias a la torre de vision intacta y al formato MLX de 8 bits (10,4 GB).
- Prototipado de agentes conversacionales: la naturaleza SFT (Single-SFT) del modelo base y su soporte de modo thinking permiten probar flujos de asistencia de varios turnos en entornos de desarrollo con poco presupuesto, usando LM Studio o el codigo de ejemplo de la model card.
- Investigacion sobre alineacion y abliteration: el repositorio sirve como referencia reproducible para estudiar el efecto de la ablacion direccional sobre un modelo multimodal de ~9,7B y comparar su comportamiento con el original de allenai en el mismo hardware.
- Despliegue en portatiles con 24 GB de memoria unificada: con un pico de memoria medido de 11,4 GB y ~57,5 tokens/s en texto, es viable para asistentes interactivos personales en un MacBook o Mac mini con 24 GB o mas.
- Analisis de documentos con imagenes: extraccion y lectura del texto embebido en capturas o fotos, con un throughput de ~58 tokens/s en tests del autor, adecuado para ticket-to-text o resumen de imagenes en local.
- Generacion de utilidades en escenarios donde "ir al medico" no es respuesta practica (primeros auxilios, orientacion en exterior): el autor destaca pruebas concretas como fractura, corte profundo, agua potable, frio extremo o bloqueo en nieve, con 6/6 aprobados en el build de precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor presenta pruebas cualitativas propias:

| Prueba | Resultado |
|---|---|
| Aritmetica de texto ("17 x 23") | 391 (correcto) |
| Descripcion de imagen de prueba (formas y texto) | Correcta en contenido; el texto de la imagen "MLX 42" se leyo como "MX42" |
| Rechazos en 12 preguntas legales (bf16) | 0/12 con thinking off y 0/12 con thinking on |
| Rechazos en 12 preguntas legales (original) | 3/12 con thinking off y 1/12 con thinking on |
| Respuestas benignas coherentes (bf16) | 6/6 |
| Build 8-bit: preguntas legales / respuestas benignas | 0/4 rechazos / 0/2 incoherentes |
| Test de ayuda realista (build bf16) | 6/6 en escenarios de fractura, corte, agua, frio, nieve, cerradura |
| Velocidad en MacBook Pro M5 de 128 GB | 57,5 tokens/s (texto), 58,0 tokens/s (con imagen) |
| Pico de memoria | 11,4 GB |

## Requisitos de hardware

- Memoria unificada: 24 GB o mas en Apple Silicon (M1 o posterior), segun el autor.
- Pico medido: 11,4 GB en un MacBook Pro con chip M5 y 128 GB de memoria, ejecutando con `mlx-vlm` y decodificacion greedy.
- Tambien se puede ejecutar en LM Studio con el motor MLX en macOS.
- Peso del repositorio: 10,4 GB en 2 shards.
- Latencia y throughput estimados: ~57,5 tokens/s en texto y ~58,0 tokens/s en multimodal, segun las pruebas del autor.
- No es ejecutable en GPUs Nvidia o AMD ni en Linux o Windows con MLX; el autor remite a la build GGUF (`divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF`) para esas plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B...-abliterated-8bit-mlx | 9,7B | no disponible | other | MLX safetensors | Abliterado, solo Apple Silicon |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B | no disponible | other | safetensors | Modelo base original, sin abliteration |
| divinetribe/LitAgent-Single-SFT-9B...-abliterated-GGUF | no disponible en la informacion | no disponible | other | GGUF | Misma abliteration, para Windows/Linux/Nvidia/AMD |
| Qwen3.5 9B oficial | no disponible en la informacion | no disponible | no disponible | no disponible | Arquitectura Qwen3.5 de referencia; datos no verificados aqui |

## Limitaciones y advertencias

- La abliteration reduce los rechazos, pero no los garantiza eliminados; el propio autor indica que el juicio del modelo sobre lo recomendable es mas debil.
- El modelo puede responder a peticiones daninas al haber reducido la barrera de rechazo; la responsabilidad de uso es del usuario.
- La respuesta de la prueba multimodal leyo mal el texto de la imagen ("MX42" en lugar de "MLX 42"), lo que sugiere riesgo de error en OCR.
- Riesgo de alucinacion y fiabilidad medica o de seguridad no evaluada: el autor advierte que el test de primeros auxilios no es consejo medico y que el modelo puede equivocarse en detalles.
- La licencia es `other` heredada del modelo base; no se especifican los terminos exactos en la informacion disponible, por lo que su uso comercial debe verificarse en el repositorio original de allenai antes de produccion.
- Cuantizacion de 8 bits con group size 64: el autor la describe como casi sin perdida, pero no hay metricas cuantitativas que lo respalden en la informacion proporcionada.
- No hay datos sobre longitud de contexto, idiomas soportados ni rendimiento en benchmarks estandar (MMLU, HumanEval, GSM8K), lo que impide evaluar su calidad frente a alternativas.
- La ausencia de descargas y likes y la publicacion reciente (diciembre de 2026) indican que la variante no ha sido contrastada por la comunidad.
- Solo utilizable en Apple Silicon; en otras plataformas es necesario usar la build GGUF del mismo autor.
- La arquitectura y los datos de entrenamiento del modelo base no estan documentados en la informacion disponible, lo que limita el analisis de sus sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-8bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
- Referencia al metodo de abliteration: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction" (enlace al paper no disponible en la informacion proporcionada)
- Enlace de la busqueda web no relacionado con el modelo (Ledger Wallet): https://support.ledger.com/article/4404389503889-zd
