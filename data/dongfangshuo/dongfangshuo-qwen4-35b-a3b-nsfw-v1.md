# dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 es un ajuste fino en chino simplificado del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts de 35 000 millones de parametros totales y 3 000 millones activos con soporte multimodal de imagen a texto. Lo desarrolla el usuario dongfangshuo a partir de tres predecesores: el base Qwen/Qwen4-35B-A3B, la variante sin censura OpenUncensored/Qwen4-35B-A3B-Uncensored y el ajuste estilistico Gryphe/Qwen4-35B-A3B-StyleTune. El objetivo declarado es la escritura creativa para adultos, el juego de rol conversacional y las partidas de rol de mesa en chino.

El modelo se publica como pesos fusionados en BF16 (33 fragmentos, unos 106 GiB) junto con un LoRA independiente de 0,49 GiB, y el autor distribuye versiones cuantizadas GGUF (de Q3_K_M a Q8_0, con proyeccion visual `mmproj`) y NVFP4 en un repositorio separado. Su relevancia practica radica en que demuestra un flujo de desbloqueo y reestilizacion sobre un MoE multimodal de gran tamano con una atencion especial al comportamiento en contextos largos y a la estabilidad estilistica, algo poco habitual en ajustes comunitarios de este tamano.

Es importante senalar que se trata de un ajuste sectorial: el propio autor advierte de que la escritura creativa en ingles se degrada, de que el modo de razonamiento debe fijarse en nivel bajo con un presupuesto de 1024 tokens y de que la penalizacion por repeticion no debe superar 1,05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (tipo Qwen4 MoE, con capas MTP integradas) |
| Parametros totales | 35 000 millones (etiqueta del modelo; alcance sin verificar) |
| Parametros activos | 3 000 millones aproximadamente (segun la nomenclatura A3B) |
| Longitud de contexto | No disponible en ficha; el autor recomienda operar en 32K-64K y no superar 256K |
| Tipos de cuantizacion | BF16, GGUF Q3_K_M / Q4_K_M / Q5_K_M / Q6_K / Q8_0 (imatrix), NVFP4 |
| Idiomas soportados | Chino simplificado (zh); ingles funcional para问答, codigo y traduccion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado, 33 fragmentos), LoRA, GGUF, NVFP4 |

## Arquitectura y entrenamiento

El modelo hereda de Qwen4-35B-A3B una arquitectura Mixture-of-Experts con 35 000 millones de parametros totales y unos 3 000 millones activos por token, lo que permite desplegarlo en hardware de consumo con las tecnicas de descarga de expertos a memoria o disco. Segun la documentacion del autor, las capas PLE (capa de embeddings de parametros) representan aproximadamente la mitad del archivo cuantizado Q4_K_M (20,3 GiB de 41,3 GiB) y no necesitan residir en VRAM, de modo que el nucleo persistente ocupa solo unos 2,3 GiB. Se conservan ademas las capas MTP (perdicion multi-token) integradas en el modelo base (`blk.40`, `nextn_predict_layers = 1`).

El entrenamiento consistio en un ajuste fino supervisado con LoRA sobre los pesos de estilo y desbloqueo de Gryphe y OpenUncensored, fusionado posteriormente en BF16. El LoRA independiente afecta a las capas L20 a L39 mas `lm_head`. No se dispone de informacion sobre el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO. El autor indica que el modelo necesita un modo de razonamiento activado a nivel bajo con un presupuesto de 1024 tokens (hasta 1536 para esquemas muy extensos) y que desactivar la cadena de pensamiento produce fragmentacion de frases.

## Capacidades

- Generacion de texto creativo en chino simplificado, orientado a narrativa adulta de larga extension (parrafos de 4000 palabras como zona optima; tiradas de 8000-12000 palabras estables y hasta cerca de 20000 con esquema detallado).
- Entrada multimodal de imagen a texto (pipeline `image-text-to-text`), mediante la proyeccion visual `mmproj-BF16.gguf` de 0,84 GiB en las versiones GGUF.
- Juego de rol conversacional de multiples personajes y partidas de rol de mesa con barras de estado complejas.
- Estilo narrativo directo y sin censura, con el modo de razonamiento como mecanismo de control de calidad de salida.
- Conversacion multi-turno en contextos de hasta 64K tokens de forma fiable.
- Capacidades residuales del modelo base: respuesta a preguntas en ingles, generacion de codigo y traduccion ingles-chino a nivel funcional (sin mejora respecto al original).
- Compatibilidad con endpoints gestionados (etiqueta `endpoints_compatible`) y despliegue mediante Transformers, vLLM, llama.cpp, LM Studio y NVFP4 sobre RTX serie 50.

## Casos de uso

- Escritura de novelas adultas en chino: el modelo mantiene coherencia estilistica en salidas de 4000 palabras y tolera continuaciones de hasta 12000 palabras con esquema, lo que lo hace adecuado para generacion asistida capitulo a capitulo con contexto de 32K.
- Juego de rol conversacional con personajes persistentes: la ventana de 64K permite mantener fichas de personaje, histórico de la conversacion y reglas de la partida sin degradar la voz de cada personaje.
- Partidas de rol de mesa dirigidas por el modelo: con los estados definidos en el prompt, el autor reporta que sujeta escenas con varios personajes y barras de estado complejas, aun reconociendo que no es su punto fuerte.
- Generacion de dialogo "dirty talk" en asistentes conversacionales de proposito adulto: el autor lo situa como el escenario donde el ajuste rinde mejor tras el estilizacion.
- Traduccion y reescritura creativa de ingles a chino: el pipeline conserva competencia funcional en traduccion, util para localizar narrativa manteniendo el tono directo del modelo.
- Analisis de imagenes con comentario creativo en chino: la proyeccion visual permite describir imagenes y continuar a partir de ellas en una narracion, usando el pipeline multimodal con `mmproj`.
- Exploracion de investigacion sobre desbloqueo y reestilizacion de MoE multimodales: la publicacion de los pesos BF16, el LoRA independiente y los GGUF imatrix facilita estudiar el efecto del ajuste por capas en la estabilidad de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta comparaciones cualitativas (mejora de estilo respecto al Qwen4-35B-A3B original, inferior a modelos como el referido "Flash-Next NSFW" en iniciativa creativa, superior en conversacion diaria).

## Requisitos de hardware

- VRAM estimada segun cuantizacion (valores de los archivos publicados por el autor):
  - Q3_K_M: 37,1 GiB totales; parte no PLE aproximada de 16,8 GiB.
  - Q4_K_M: 41,3 GiB totales; 20,3 GiB en PLE descargables a memoria, 21,0 GiB en GPU, nucleo persistente de 2,3 GiB.
  - Q5_K_M: 44,6 GiB; Q6_K: 48,1 GiB; Q8_0: 55,9 GiB.
  - BF16 fusionado: ~106 GiB (no apto para GPU de consumo).
- Configuracion minima viable: 8-12 GB de VRAM + 32 GB de RAM en llama.cpp o LM Studio, descargando PLE y parte de expertos a memoria; con 16 GB de RAM es posible via `mmap` sobre SSD NVMe pero con velocidad reducida.
- Configuracion recomendada: 16-24 GB de VRAM + 32-64 GB de RAM con solo la PLE en memoria; 32 GB de VRAM o un Mac con 64 GB de memoria unificada para todos los expertos residentes.
- GPU recomendadas: RTX 4090 o similar de 24 GB para Q4_K_M-Q5_K_M con PLE en RAM; A100/H100 de 80 GB para BF16 o Q8_0 completo; series RTX 50 para la version NVFP4 con vLLM.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Transformers, vLLM, interfaz Chat de Strata (solo como API personalizada, al no reconocer GGUFs de un solo archivo de terceros), SillyTavern como frontend.
- Latencia y rendimiento: no disponible de forma cuantitativa; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 | 35B totales / ~3B activos | Recomendado 32K-64K, maximo 256K (no confirmado) | Escritura creativa adulta y rol en chino | Apache 2.0 | BF16, LoRA, GGUF, NVFP4 |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B totales / ~3B activos | No disponible | Ajuste estilistico de proposito general | No disponible | Base de este ajuste |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | No disponible | Desbloqueo de contenido | No disponible | Base de este ajuste |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Modelo general multimodal | No disponible | Repositorio oficial |
| dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | 35B totales / ~3B activos | No disponible | Desbloqueo con mejor desempeño en ingles | No disponible | GGUF |

No se dispone de datos comparativos de rendimiento cuantitativo frente a los modelos anteriores.

## Limitaciones y advertencias

- El modelo esta ajustado solo para chino simplificado: la escritura creativa y el rol en ingles se degradan sensiblemente, con fugas de caracteres chinos, repeticiones y cortes prematuros.
- El autor reconoce que el modelo no supera a alternativas como "Flash-Next NSFW" en iniciativa para contenido adulto, y que su punto debil es la consistencia en partidas de rol de mesa largas.
- El modo de razonamiento no puede desactivarse y no debe ampliarse con presupuesto excesivo, so pena de fragmentacion de frases.
- La penalizacion por repeticion no debe superar 1,05 (recomendado 1,03); valores superiores producen perdida de puntuacion, alteracion de nombres de personaje y texto incoherente.
- En contextos superiores a 64K aumenta la perdida de precision en datos concretos (cifras, contrasenas); el autor desaconseja pasar de 256K.
- Contenido explicitamente adulto y sin censura: no apto para entornos infantiles, productos orientados al publico general ni despliegues con politicas de contenido.
- Riesgo de alucinacion no evaluado con benchmarks; el ajuste sobre datos creativos puede incrementar la generacion inventada en tareas factuales.
- La tarjeta del modelo advierte que las cifras de parametros son no verificadas y que no deben inferirse tamanos de pesos o VRAM a partir del recuento.
- Importacion directa no soportada en Stratav0.2.44; requiere `llama-server` y conexion como API personalizada. En LM Studio puede ser necesario forzar el modo de razonamiento mediante plantilla Jinja para SillyTavern.
- No se han publicado datos de entrenamiento ni evaluaciones reproducibles.

## Enlaces

- Repositorio principal: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- LoRA independiente: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1/tree/main/lora
- Repositorio GGUF y NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
- GGUF Q4_K_M recomendado: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf
- Proyeccion visual: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/mmproj-BF16.gguf
- Carpeta NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/tree/main/nvfp4
- Discusion de la comunidad sobre el modo de razonamiento en LM Studio: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/discussions/2
- Base estilizada: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Variante alternativa para ingles: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
