# Lourveton/image-diff

## Resumen

image-diff es un adaptador vision-language (VLM) especializado en describir diferencias entre pares de imagenes. Lo desarrolla Lourveton como proyecto academico y combina un codificador visual SigLIP2-so400m congelado con un modelo de lenguaje Qwen3-1.7B afinado mediante LoRA. El modelo recibe dos imagenes de 384x384 y genera una frase en ingles indicando que ha cambiado entre ellas, o bien que no hay diferencias.

El interes del modelo reside en su enfoque de fusion: en lugar de concatenar los tokens visuales de ambas imagenes, aplica una operacion de resta con compuerta sobre las caracteristicas de SigLIP2 (configuraciones R5 y R8) antes de proyectarlas al espacio del LLM. Esta resta explicita codifica la nocion de "diferencia" en el espacio latente, algo que los VLM genericos no hacen de forma nativa y que se traduce en mejoras sustanciales frente a Qwen3-VL-2B en tareas de change captioning.

Se distribuye en tres checkpoints (R1, R5, R8) de entre 124 y 146 MB que solo contienen los pesos entrenados (LoRA, proyector, embeddings de marcador de imagen y modulo de fusion); SigLIP2 y Qwen3-1.7B se cargan desde sus repos originales. La licencia es Apache 2.0 y el modelo solo responde en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM con encoder SigLIP2-so400m congelado + fusion por resta con compuerta + proyector MLP + Qwen3-1.7B con LoRA |
| Parametros totales | Qwen3-1.7B (1.700M) + SigLIP2-so400m (aprox. 400M) + adaptadores entrenados (36,3M en R5/R8; 31,0M en R1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por Qwen3-1.7B; cada imagen aporta 144 tokens tras el proyector) |
| Tipos de cuantizacion | no disponible (los checkpoints son `best.pt` en PyTorch; no se distribuyen GGUF ni safetensors cuantizados) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `best.pt` (PyTorch); SigLIP2 y Qwen3 se cargan desde sus repos originales |
| Tamano del repo | 0,4 GB |
| Resolucion de entrada | 384x384 por imagen, 576 patches por imagen en SigLIP2, 144 tokens por imagen tras el proyector |

## Arquitectura y entrenamiento

Cada imagen pasa por SigLIP2-so400m (congelado), que produce 576 patches. En las variantes R5 y R8 se aplica una fusion por resta: `f1' = f1 + gate·F(f1, f2)`, donde F es una operacion de sustraccion con compuerta aprendida; R1 prescinde de esta fusion. Despues, un proyector que agrupa 2x2 patches y aplica un MLP reduce cada imagen a 144 tokens, que se inyectan en Qwen3-1.7B junto con embeddings de marcador de imagen. El LLM lleva LoRA con rango 16 (17,4M parametros). Los modulos entrenados suman 13,6M (proyector), 5,3M (fusion, solo R5 y R8) y los embeddings de marcador.

El entrenamiento tiene dos fases. Primero, alineacion: solo se entrena el proyector sobre 100K muestras de LLaVA-Pretrain durante 1 epoch con lr 1e-3. Despues, SFT sobre 21.097 pares de imagenes durante 3 epochs con batch efectivo 16, lr 1e-4 para proyector y LoRA y 2e-4 para la fusion; el checkpoint se selecciona por menor val loss (epoch 2). Cada ejecucion tarda entre 1,5 y 2,3 horas en una RTX 4090. La unica diferencia entre R1, R5 y R8 es la codificacion posicional (`pe`) y la presencia de fusion: R1 usa `1d` sin fusion, R5 usa `mrope-i-reset` con resta y R8 usa `1d` con resta.

## Capacidades

- Descripcion de diferencias entre dos imagenes (change captioning) en ingles.
- Deteccion de ausencia de cambios: responde "nothing has changed" cuando las imagenes son equivalentes.
- Razonamiento visual comparativo sobre escenas, objetos y atributos modificados.
- Generacion de texto breve y descriptivo, con el estilo de los datasets de entrenamiento (spot-the-diff, magicbrush, clevr-change, birds-to-words).
- No soporta tool calling ni function calling de forma nativa.
- No esta disenado para razonamiento multi-paso ni uso agentico.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision adicional ni audio.

## Casos de uso

- Control de calidad en fabricacion: comparar imagenes de una pieza antes y despues de un proceso para detectar defectos o cambios no deseados, aprovechando la fusion por resta que resalta diferencias locales.
- Monitorizacion de obras o instalaciones: pares de fotos de una misma ubicacion en momentos distintos para generar un informe textual de cambios (objetos anadidos, retirados o movidos).
- Verificacion de edicion de imagenes: comprobar que una edicion (por ejemplo, en un pipeline de retoque) solo ha modificado la region prevista y describir el cambio resultante.
- Accesibilidad: generar descripciones automaticas de diferencias entre dos versiones de una imagen para usuarios con discapacidad visual.
- Analisis de datasets de change detection: etiquetado semiautomatico de pares de imagenes en tareas de teledeteccion o vision por computador, usando R8 como generador de descripciones de referencia.
- Documentacion de experimentos cientificos: comparar imagenes de microscopia o placas de cultivo tomadas en momentos distintos y obtener una descripcion textual de los cambios observados.
- Preprocesado en pipelines de moderacion o auditoria: detectar pares de imagenes casi identicas y descartar duplicados con ligeras variaciones.

## Benchmarks y rendimiento

Resultados sobre un conjunto de test de 1.171 pares de imagenes (spot-the-diff 386, magicbrush 392, clevr-change 199, birds-to-words 128, no-change 66). Metrica principal: CIDEr sobre pares con cambios.

| Modelo | CIDEr (pares con cambio) | spot-the-diff | magicbrush | clevr-change | birds-to-words | Pares iguales correctos |
|---|---|---|---|---|---|---|
| R8 | 200,1 | 161,2 | 239,7 | 197,7 | 51,6 | 62/66 |
| R5 | 200,7 | 164,7 | 234,1 | 207,3 | 50,7 | 56/66 |
| R1 | 199,3 | 164,0 | 236,1 | 193,9 | 56,7 | 58/66 |
| Qwen3-VL-2B zero-shot | 26,2 | 49,1 | 4,1 | 2,3 | 24,7 | 66/66 (pero declara "iguales" en 583/1.105 pares con cambio) |

Medias sobre 3 semillas:

| Configuracion | CIDEr | Pares iguales correctos |
|---|---|---|
| R8 | 197,1 | 89% |
| R1 | 194,7 | 88% |
| R5 | 194,3 | 79% |

La variacion entre semillas alcanza unos 10 puntos de CIDEr, por lo que las diferencias entre R1, R5 y R8 no son concluyentes. R8 es el mejor en conjunto; R5 destaca en clevr-change pero falla mas en pares sin cambios.

## Requisitos de hardware

- VRAM estimada: los adaptadores ocupan entre 124 y 146 MB, pero la inferencia requiere cargar SigLIP2-so400m (aprox. 0,8 GB en fp16) y Qwen3-1.7B (aprox. 3,4 GB en fp16). En total, en torno a 5-6 GB en fp16, mas overhead de activaciones.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento), A100 o H100 para lotes grandes; cualquier GPU consumer con 8 GB o mas deberia bastar para inferencia en fp16.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes con al menos 8 GB.
- Opciones de despliegue: el repositorio GitHub proporciona un demo web (Gradio en el puerto 7860) y un script de linea de comandos (`predict.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CIDEr (pares con cambio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| image-diff R8 | 1,7B (LLM) + 0,4B (vision) + 36M adaptadores | no disponible | 200,1 | Apache 2.0 | Hugging Face + GitHub |
| Qwen3-VL-2B (zero-shot) | 2B | no disponible | 26,2 | no disponible en la informacion | Hugging Face |
| VLM genericos de proposito general | variable | variable | no disponible | variable | variable |

La comparacion directa con Qwen3-VL-2B muestra la ventaja del enfoque especializado: el modelo generico tiende a declarar "sin cambios" en la mayoria de pares con diferencias (583 de 1.105), lo que hunde su CIDEr. No se dispone de datos de otros modelos especializados en change captioning en la informacion proporcionada.

## Limitaciones y advertencias

- Solo responde en ingles, con el estilo de los datasets de entrenamiento.
- Las fotos tomadas a mano con angulos muy distintos suelen clasificarse como "nothing has changed", porque el modelo aprendio que un ligero desencuadre no cuenta como diferencia.
- Errores al nombrar objetos en escenas cotidianas, ya que el dataset de entrenamiento contiene pocas imagenes de ese tipo.
- Alrededor del 10% de los pares sin cambios reciben una descripcion inventada de diferencias (falsos positivos).
- La varianza entre semillas es alta (hasta 10 puntos de CIDEr), por lo que las diferencias de rendimiento entre R1, R5 y R8 no son fiables.
- Los checkpoints no guardan la codificacion posicional ni el tipo de fusion; el codigo los infiere del nombre de la carpeta, por lo que renombrar los directorios rompe la carga.
- Es un proyecto academico sin mantenimiento ni garantias de produccion; conviene validar su comportamiento en el dominio concreto antes de desplegarlo.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia de los modelos base (Qwen3-1.7B y SigLIP2).

## Enlaces

- Hugging Face: https://huggingface.co/Lourveton/image-diff
- Repositorio GitHub (codigo, entrenamiento y analisis): https://github.com/nam10205/BTL_ML
- Documentacion de uso: `docs/SU_DUNG_MODEL.md` dentro del repositorio GitHub
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base visual: https://huggingface.co/google/siglip2-so400m-patch16-384
