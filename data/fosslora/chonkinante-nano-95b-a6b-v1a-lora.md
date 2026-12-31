# fosslora/Chonkinante-Nano-95B-A6B-v1a-LoRA

## Resumen

Chonkinante-Nano-95B-A6B-v1a-LoRA es un adaptador LoRA de rango 64 extraído del ajuste fino Chonkinante-Nano-95B-A6B-v1a, un build de prueba de TheDrummer destinado a ejecutarse sobre el modelo base NemoChonk-Nano-95B-A7B-Preview. El repositorio, publicado por fosslora, no contiene el adaptador original, sino una reconstrucción ajustada por diferencias entre checkpoints BF16 del base y de los builds de prueba v1a y v1b. Su función es permitir aplicar el ajuste de roleplay sobre el modelo base sin redistribuir pesos completos.

Técnicamente es un adaptador de 214 MB en GGUF (F16) y 429 MB en safetensors (PEFT, float32), con alfa igual al rango. El ajuste afecta a 224 matrices: las proyecciones de atención de las 40 capas, los expertos compartidos de 28 capas y los MLP densos de 4 capas. Los expertos enrutados (10 de 512 por token y capa) y el resto de los pesos no se modifican.

Es relevante porque documenta con precisión la fidelidad de una reconstrucción de LoRA, incluyendo tasas de coincidencia del token más probable frente a v1a (99,3 % con el adaptador cargado y 99,9 % fusionado en BF16 sobre WikiText-2; 95,7 % y 98,6 % en respuestas de roleplay). La licencia es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64, alfa = rango) sobre transformer Mixtral/MoE (base: NemoChonk-Nano-95B-A7B-Preview) |
| Parámetros totales | No disponible (el adaptador modifica 224 matrices de un base cuyo recuento no se declara) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la model card (en las comparativas se probó con texto de hasta 4.096 tokens) |
| Tipos de cuantización | Adaptador en GGUF F16 y safetensors float32 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador; requiere `llama.cpp` b13445 o posterior) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 con alfa igual al rango, reconstruido mediante ajuste a la diferencia entre los checkpoints BF16 del modelo base (NemoChonk-Nano-95B-A7B-Preview) y los builds de prueba v1a y v1b de Chonkinante-Nano-95B-A6B. La model card estima el error de reconstrucción en un 0,26 % del cambio introducido por el ajuste fino, calculado a partir de pruebas con respuestas conocidas. El ajuste original es obra de TheDrummer; este repositorio solo lo recupera como adaptador.

El adaptador cubre las 224 matrices que cambió el ajuste fino: proyecciones de atención de las 40 capas, expertos compartidos de 28 capas y MLP densos de 4 capas. Los expertos enrutados (512 expertos por capa, 10 seleccionados por token y capa) y el resto de pesos pertenecen al modelo base. La fidelidad se mide en coincidencia del token más probable en float32: sobre WikiText-2 (2.040 posiciones), 92,6 % sin adaptador, 99,3 % cargado y 99,9 % fusionado en BF16; sobre respuestas de roleplay (5.367 posiciones), 50,3 %, 95,7 % y 98,6 % respectivamente. Al forzar las selecciones de router de v1a, la coincidencia sube al 99,5 % cargado y al 100 % fusionado sobre 3.093 posiciones de respuesta. Fuerza 1,0 corresponde a v1a y fuerza 1,2 a v1b.

Validación realizada: el GGUF se comprobó en una versión reducida del base BF16 (40 capas completas, 16 de los 512 expertos enrutados por capa), con carga de sus 448 tensores y 98,6 % de coincidencia del token más probable frente a v1a en 1.209 posiciones (77,9 % sin adaptador). El safetensors se ejecutó en oMLX 0.8.10.dev2 sobre el build MLX de 4 bits, con tres chats de prueba coherentes y la comprobación de offload de expertos desactivada. La model card indica que no se probó el modelo completo en llama.cpp, ni cuantizaciones GGUF, PEFT, transformers, vLLM ni imágenes.

## Capacidades

- Ajuste de estilo y comportamiento de roleplay sobre el modelo base (v1a con fuerza 1,0; v1b con fuerza 1,2).
- Mantiene las capacidades del base MoE (razonamiento, generación de texto y conversación) sin retrenar los expertos enrutados.
- Etiquetas *think*: el base puede generar razonamiento interno antes de la respuesta; la model card advierte que en pruebas de chat se redactó la escena en el pensamiento y de nuevo en la respuesta, hasta 950 tokens, por lo que recomienda permitir unos 1.400.
- Integración de adaptador en llama.cpp mediante `--lora FILE` o `--lora-scaled FILE:1.2`, y en oMLX con el formato PEFT.
- Sin datos sobre tool calling, function calling, agentes, visión o audio en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Roleplay conversacional de personajes: aplicar el adaptador a la fuerza 1,0 sobre el base GGUF reproduce el estilo de v1a en chats de texto con la plantilla de chat del base y un muestreo de temperatura 1,0 y min-p 0,005, reservando unos 1.400 tokens para respuestas por el razonamiento intermedio.
- Servidores de rol con variantes de intensidad: usar `--lora-scaled FILE:1.2` para obtener el comportamiento de v1b y `--lora FILE` para v1a con el mismo archivo y el mismo base.
- Experimentación con MoE y LoRA: el adaptador modifica solo los expertos compartidos y las proyecciones de atención, por lo que sirve para estudiar cómo un ajuste de 224 matrices altera la selección del router (10 de 512 expertos por token y capa) sin tocar los pesos enrutados.
- Despliegue con memoria limitada: el adaptador GGUF ocupa 214 MB frente a los pesos completos de un modelo de 95B de parámetros nominales; puede cargarse sobre builds cuantizados del base en llama.cpp (b13445 o posterior).
- Reproducibilidad de builds de prueba: fusionando el adaptador en BF16 sobre el base se alcanza el 99,95 % de los valores changed por v1a y por v1b, lo que permite reconstruir ambos builds desde un único adaptador.
- Flujos en Apple Silicon con MLX: el safetensors PEFT funciona en oMLX 0.8.10.dev1 o posterior junto al build MLX de 4 bits, para respuestas coherentes en pruebas de chat.
- Investigación sobre fidelidad de adaptadores reconstruidos: los datos de coincidencia de token más probable (WikiText-2 y diálogos de roleplay) son una referencia medible para comparar reconstrucciones de LoRA frente al ajuste original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye métricas de fidelidad del adaptador frente al build v1a, que se recogen a continuación.

| Métrica | Sin adaptador | Adaptador cargado | Adaptador fusionado en BF16 |
|---|---|---|---|
| Coincidencia del token más probable, WikiText-2 (2.040 posiciones) | 92,6 % | 99,3 % | 99,9 % |
| Coincidencia del token más probable, respuestas de roleplay (5.367 posiciones) | 50,3 % | 95,7 % | 98,6 % |
| Coincidencia con selecciones de router de v1a forzadas (3.093 posiciones) | No disponible | 99,5 % | 100 % |
| Fidelidad a valores cambiados (0,26 % de error estimado) | No disponible | No disponible | 99,95 % (v1a) y 99,95 % (v1b a fuerza 1,2) |
| Coincidencia en base reducida en llama.cpp (1.209 posiciones) | 77,9 % | 98,6 % | No disponible |

## Requisitos de hardware

- VRAM para el adaptador: 214 MB en GGUF F16 o 429 MB en safetensors float32, más el modelo base completo.
- El base es un MoE de 95B de parámetros nominales con el sufijo A7B (unos 7B activos), pero no se dispone de datos de VRAM del base en la información proporcionada.
- En oMLX, la versión 0.8.10.dev2 rechaza la carga de LoRA mientras el offload de expertos MoE está activo, por lo que el base debe caber completo en memoria; la prueba realizada sobre el build MLX de 4 bits requirió eliminar esa comprobación.
- gpu recomendadas: no disponible.
- Opciones de despliegue confirmadas: llama.cpp (b13445 o posterior) para el GGUF y oMLX (0.8.10.dev1 o posterior) para el safetensors PEFT.
- oMLX y vLLM sobre el modelo completo: no probado según la model card. PEFT y transformers: no probados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Fuerza | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview | Modelo base (MoE) | No disponible | No disponible en esta búsqueda | Hugging Face (GGUF en lmstudio-community; MLX oQ4e-mtp) | Base de referencia |
| Chonkinante-Nano-95B-A6B-v1a-GGUF | Build ajustado (pesos completos) | 1,0 | Mistral 5 Ecosystem Open-Weight License | Hugging Face | 100 % de referencia en coincidencia |
| Chonkinante-Nano-95B-A6B-v1b-GGUF | Build ajustado (pesos completos) | 1,2 | Mistral 5 Ecosystem Open-Weight License | Hugging Face | 100 % de referencia en coincidencia |
| Chonkinante-Nano-95B-A6B-v1a-LoRA | Adaptador LoRA rango 64 | 1,0 / 1,2 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (0,6 GB de repo) | 99,9 % fusionado en BF16; 99,3 % cargado (WikiText-2) |

No se dispone de comparativas con otros modelos de la misma categoría no relacionadas con esta familia.

## Limitaciones y advertencias

- El adaptador no es el archivo LoRA original: es una reconstrucción ajustada a la diferencia entre checkpoints BF16, con un error estimado del 0,26 % del cambio del ajuste fino.
- La coincidencia frente a v1a baja en roleplay al cargar el adaptador (95,7 %) frente a fusionarlo (98,6 %); la model card atribuye la brecha al redondeo BF16 del merge original, que altera cerca del 1,5 % de las selecciones de router. Para máxima fidelidad hay que fusionar en BF16.
- Los datos del modelo base sobre parámetros, contexto e idiomas no están disponibles, por lo que no se pueden ceñir con precisión los límites de despliegue.
- Los expertos enrutados y el resto de pesos son los del base: el adaptador no mejora capacidades no cubiertas por el ajuste de roleplay.
- Riesgo de respuestas de longitud inusualmente larga por el razonamiento previo: se documentan hasta 950 tokens y se recomienda reservar unos 1.400.
- En oMLX, el offload de expertos MoE bloquea la carga del LoRA; la prueba se hizo con la comprobación desactivada, sin soporte oficial confirmado.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Las empresas que ofrezcan el modelo como servicio y las que superen 1.000 millones de dólares de ingresos en 12 meses necesitan una licencia separada de Mistral; el archivo LICENSE.md debe acompanar cualquier copia o merge distribuido.
- No se han probado cuantizaciones GGUF, PEFT, transformers ni vLLM; el uso en esos entornos debe validarse antes de producción.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-31: no hay evidencia comunitaria de uso en producción.
- Sesgos conocidos y tasas de alucinación: no disponibles.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/fosslora/Chonkinante-Nano-95B-A6B-v1a-LoRA
- Modelo base (GGUF): https://huggingface.co/BeaverAI/Chonkinante-Nano-95B-A6B-v1a-GGUF
- Build v1b (GGUF): https://huggingface.co/BeaverAI/Chonkinante-Nano-95B-A6B-v1b-GGUF
- Modelo base de referencia (NemoChonk-Nano-95B-A7B-Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Base GGUF para llama.cpp: https://huggingface.co/lmstudio-community/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Base MLX para oMLX: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Adaptador GGUF F16: https://huggingface.co/fosslora/Chonkinante-Nano-95B-A6B-v1a-LoRA/resolve/main/Chonkinante-Nano-95B-A6B-v1a-LoRA-F16.gguf
- Adaptador safetensors PEFT: https://huggingface.co/fosslora/Chonkinante-Nano-95B-A6B-v1a-LoRA/resolve/main/adapter_model.safetensors
- Configuración del adaptador: https://huggingface.co/fosslora/Chonkinante-Nano-95B-A6B-v1a-LoRA/resolve/main/adapter_config.json
- Licencia: https://huggingface.co/fosslora/Chonkinante-Nano-95B-A6B-v1a-LoRA/blob/main/LICENSE.md
- Patreon del autor del ajuste (TheDrummer): https://www.patreon.com/TheDrummer
