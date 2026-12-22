# kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF

## Resumen

Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF es una cuantización de 4 bits del modelo Agnes-3.0-Flash de Agnes-AI, publicada por el usuario kingjones777. El modelo original es un transformer denso de 33.000 millones de parámetros con una ventana de contexto de 262.144 tokens y capacidad multimodal de texto e imagen. Esta versión está empaquetada en formato GGUF y optimizada específicamente para el motor Super Roc sobre GPUs AMD Strix Halo (gfx1151), en particular el Ryzen AI Max+ 395 con 128 GB de memoria unificada.

La aportación principal de esta variante frente a su build hermano estándar es el calibrado con matriz de importancia (imatrix) en el cuantizador ROCmFP4: en lugar de aplicar escalas por bloque sin ponderación, se seleccionan mediante una búsqueda exhaustiva que minimiza el error ponderado por la activación de calibración. Según las mediciones del autor, esto reduce la divergencia KL respecto al modelo BF16 entre un 11,6 % y un 16,4 % sin cambiar el tamaño del archivo ni el coste por token.

El modelo está pensado para inferencia local en hardware AMD con memoria unificada, con decodificación especulativa mediante un cabezal MTP integrado, soporte de visión y un modo de razonamiento configurable por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas delta-rule y capas globales (54 delta-rule × 8 + 18 globales × 7 = 72 capas de tronco) |
| Parametros totales | 33B (dato de la model card del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (modelo base); 131.072 tokens cargados en la medición publicada |
| Tipos de cuantizacion | ROCmFP4 de 4 bits en dos niveles: Q4_0_ROCMFP4_STRIX_LEAN (16,82 GiB) y Q4_0_ROCMFP4_COHERENT (17,77 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en BF16 (mmproj) |

## Arquitectura y entrenamiento

El modelo base Agnes-3.0-Flash emplea una arquitectura transformer densa con 72 capas de tronco, combinando 54 capas con regla delta (delta-rule) y 18 capas globales. El modelo incluye un cabezal MTP (multi-token prediction) integrado que se usa como drafter para decodificación especulativa, y un proyector de visión separado en formato BF16 para el procesamiento de imágenes. El contexto máximo del modelo base es de 262.144 tokens.

Esta cuantización concreta no ha sido reentrenada: es un proceso de cuantización post-entrenamiento sobre el modelo BF16 de Agnes-AI. La matriz de importancia se calculó sobre el GGUF BF16 con 129 fragmentos de 512 tokens usando el conjunto de calibración bartowski calibration_datav3.txt, y cubre 558 entradas correspondientes a todos los pesos de matmul de las 72 capas del tronco (la proyección de salida y el bloque MTP no tienen entradas). El cuantizador ROCmFP4 con `--imatrix` elige la escala de cada bloque mediante búsqueda exhaustiva minimizando el error ponderado por la activación de calibración. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector de visión BF16.
- Generación de código: el autor reporta 32,6 tok/s de media en dos prompts de código.
- Tool calling / function calling: medido en 7/8 aciertos en modo required y 7/8 en modo auto.
- Decodificación especulativa con drafter MTP integrado (`--speculative mtp -d 3`).
- Caché de prompt: en la medición publicada, 6.961 de 6.986 tokens del segundo turno se sirvieron desde caché.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la ficha).

## Casos de uso

- Asistente de código local en un Ryzen AI Max+ 395: el modelo genera código a 32,6 tok/s con 131.072 tokens de contexto cargados, suficiente para mantener un repositorio mediano en ventana y evitar enviar código a la nube.
- Automatización de agentes con tool calling: los 7/8 aciertos medidos en modo required y auto permiten construir pipelines de agentes multi-paso en local, con la caché de prompt reduciendo el coste de los turnos sucesivos.
- Análisis de documentos e imágenes: el proyector de visión BF16 permite pasar capturas, diagramas o páginas escaneadas junto con texto en la misma conversación, con un contexto de hasta 262.144 tokens en el modelo base.
- Razonamiento con modo think bajo demanda: al activar `enable_thinking` por petición, se puede usar el modelo para tareas de razonamiento matemático o planificación sin pagar el coste de razonamiento en consultas triviales.
- Servidor de inferencia local compatible con OpenAI: el tag `endpoints_compatible` y el servidor `superroc serve` permiten exponer el modelo en `127.0.0.1:8080` y conectarlo a clientes existentes.
- Integración con Lemonade: el flujo `lemonade pull` / `lemonade chat` permite desplegar el modelo en escritorios con GPU AMD sin configurar llama.cpp a mano.
- Evaluación de cuantizaciones: la tabla de KLD frente a BF16 publicada por el autor sirve como referencia para decidir entre el tier STRIX_LEAN (16,82 GiB) y el COHERENT (17,77 GiB) según la memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de calidad de cuantización frente al GGUF BF16 sobre wikitext-2 test (40 fragmentos × 1.023 tokens puntuados = 40.920 tokens) y métricas de velocidad en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0:

| Tier | Build | Tamano | KLD vs BF16 | Same top-1 | PPL (x BF16) | KLD p99 |
|---|---|---:|---:|---:|---:|---:|
| Q4_0_ROCMFP4_STRIX_LEAN | standard | 16,82 GiB | 0,0438 ± 0,0010 | 91,29 % | 6,4877 ± 0,0792 (x1,0250) | 0,4262 |
| Q4_0_ROCMFP4_STRIX_LEAN | imatrix | 16,82 GiB | 0,0387 ± 0,0010 | 91,52 % | 6,4269 ± 0,0777 (x1,0154) | 0,3863 |
| Q4_0_ROCMFP4_COHERENT | standard | 17,77 GiB | 0,0385 ± 0,0009 | 91,39 % | 6,4290 ± 0,0780 (x1,0157) | 0,3765 |
| Q4_0_ROCMFP4_COHERENT | imatrix | 17,77 GiB | 0,0322 ± 0,0008 | 92,11 % | 6,4004 ± 0,0772 (x1,0112) | 0,3131 |

| Metrica de inferencia | Valor |
|---|---|
| Tiempo de carga | 4 s |
| Prompt tok/s (p1k) | 446,3 |
| Prompt tok/s (p8k) | 440,5 |
| Generacion tok/s (p1k) | 25,5 |
| Generacion tok/s (p8k) | 34,86 |
| Generacion de codigo tok/s | 32,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

## Requisitos de hardware

- VRAM/memoria estimada: 16,82 GiB para el tier STRIX_LEAN y 17,77 GiB para COHERENT, más el proyector de visión BF16 y la caché KV para el contexto cargado. El repositorio completo ocupa 38,1 GB.
- GPU objetivo: AMD Strix Halo (gfx1151), en concreto Ryzen AI Max+ 395 con 128 GB de memoria unificada y Radeon 8060s.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). El autor no publica velocidades para estos chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden mantenerse en memoria del sistema a menor velocidad.
- Despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull` / `lemonade chat`), y llama.cpp como base subyacente.
- No hay datos publicados de compatibilidad con CUDA, vLLM u Ollama para esta cuantización ROCmFP4 concreta.
- Throughput medido: 446,3 tok/s de prompt processing y 25,5-34,86 tok/s de generación, una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix (esta ficha) | 33B denso | 262.144 | Apache-2.0 | GGUF para Super Roc / ROCmFP4 |
| kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF | 33B denso | 262.144 | Apache-2.0 | GGUF para Super Roc / ROCmFP4, sin imatrix |
| Agnes-AI/Agnes-3.0-Flash (modelo base) | 33B denso | 262.144 | Apache-2.0 | Pesos originales BF16 |

No se dispone de datos sobre modelos comparables de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de calidad medible: KLD de 0,0322-0,0387 frente a BF16 y coincidencia top-1 del 91,52-92,11 %. Para tareas sensibles a la precisión numérica conviene usar el modelo BF16.
- El autor no ha publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas concretas no está verificado de forma independiente.
- Las velocidades publicadas corresponden exclusivamente a un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0; no hay datos para otras GPU AMD ni para CUDA.
- Las builds para RDNA 3, RDNA 3.5 y RDNA 4 son de vista previa y sin velocidades publicadas; el propio autor pide reportes de fallos en el issue #4 del repositorio.
- El contexto cargado en la medición es de 131.072 tokens, la mitad del máximo del modelo base (262.144); no se ha verificado el comportamiento a contexto completo.
- Los idiomas soportados no están declarados en la ficha, por lo que no se puede garantizar cobertura multilingüe.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene revisar las condiciones de las herramientas de cuantización (ROCmFPX, llama.cpp) y del motor Super Roc antes de desplegar en producción.
- El repositorio tiene 672 descargas y 0 likes en el momento de la consulta, lo que indica una adopción comunitaria muy limitada y poca validación externa.
- El conteo de parámetros del repositorio no está verificado por la plataforma; el dato de 33B procede de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Build hermano estándar: https://huggingface.co/kingjones777/Agnes-3.0-Flash-Preview-MTP-ROCmFP4-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
