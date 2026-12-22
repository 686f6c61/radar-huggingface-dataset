# kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF

## Resumen

Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF es una cuantizacion de 8 bits en formato GGUF del modelo Qwen3.8-27B, publicada por el usuario kingjones777 y orientada especificamente a GPUs AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo). El modelo base es Qwen/Qwen3.8-27B, un transformer MoE de 26.896 millones de parametros de pesos completos segun los metadatos del Hub. La variante AGENT se distingue de la cuantizacion Q8_0_ROCMFPX estandar por conservar 13 de las 17 proyecciones de salida de atencion en Q8_0 completo, lo que incrementa la tasa de aceptacion de la decodificacion especulativa MTP.

El formato ROCmFPX es una extension de cuantizacion propia del proyecto charlie12345/ROCmFPX que no existe en llama.cpp upstream, por lo que requiere un motor de inferencia compatible (Super Roc, del propio autor, o builds de ROCmFPX). El modelo esta etiquetado para tool calling y uso como agente, con licencia Apache 2.0 y soporte declarado de ingles. Su relevancia actual radica en que permite ejecutar un modelo de 27B en 8 bits (26,28 GiB) en hardware AMD Strix Halo con 128 GB de memoria unificada, con decodificacion especulativa MTP que alcanza 26,62 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arch=qwen35 en GGUF), 851 tensores |
| Parametros totales | 26.895.998.464 (26,9B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargado en la medicion del autor); comando de ejemplo con 32.768 |
| Tipos de cuantizacion | Q8_0_ROCMFPX_AGENT (ftype 115), 8,39 bpw; tensor token_embd.weight en Q8_0 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (28.214.425.952 bytes, 26,2767 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de tipo mixture-of-experts (MoE) segun las etiquetas del repositorio y el campo `arch=qwen35` del GGUF. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: el autor parte de un GGUF BF16 de 51,3 GiB y lo cuantiza a 8,39 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion tecnica de esta variante es el enrutamiento de precision: en el grupo de 17 tensores `*output.weight`, la build estandar Q8_0_ROCMFPX usa 1 tensor en Q8_0 y 16 en ROCmFPX 8-bit (TYPE_103), mientras que la variante AGENT usa 13 en Q8_0 y 4 en ROCmFPX. Ese mayor numero de proyecciones de salida de atencion en precision completa (0,35 GiB adicionales) eleva la tasa de aceptacion del borrador MTP de 0,911 a 0,953, lo que se traduce en un 6,2 % mas de velocidad de decodificacion con decodificacion especulativa activada. Sin MTP las dos builds son indistinguibles (7,92 frente a 7,82 tok/s).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: 7/7 en la suite del autor en modo thinking y 7/7 en modo no-thinking, incluyendo argumentos multiples, objetos anidados, enums, rechazos, multi-turno, streaming y llamadas paralelas.
- Uso como agente con razonamiento multi-paso.
- Modo thinking activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Vision: la model card reporta "Vision: pass" con el mmproj BF16 del modelo base.
- Razonamiento aritmetico y conocimiento factual verificado por el autor: 17x23 = 391, capital de Japon = Tokio, dias de 2024 = 366.
- Generacion de codigo (medida a 7,8 tok/s en dos prompts de codigo).
- Cache de prompt: 6962 de 6986 tokens reutilizados en el segundo turno.

## Casos de uso

- Agentes locales con tool calling: el modelo esta cuantizado con enrutamiento AGENT precisamente para mantener coherencia en llamadas a herramientas; puede integrarse en un bucle de agente local sobre Super Roc o llama.cpp con ROCmFPX usando el flag `--jinja` para plantillas de chat.
- Asistente de codigo en estacion de trabajo AMD: con 131.072 tokens de contexto y 7,8 tok/s de generacion de codigo, es adecuado para autocompletado y refactorizacion en un Ryzen AI Max+ 395 con 128 GB, donde el modelo cabe entero en memoria unificada.
- Atencion al cliente multilingue en ingles: conversaciones multi-turno con cache de prompt (reutilizacion de casi 7000 tokens en el turno 2) reducen el coste de preprocesado en dialogos largos.
- Analisis de documentos con vision: la model card indica que la vision pasa con el mmproj BF16, por lo que puede procesar imagenes junto con texto en tareas de extraccion o resumen.
- Servidor de inferencia local de baja concurrencia: las mediciones son con una peticion a la vez; con 496,9-508,2 tok/s de prompt processing y 7,57-7,77 tok/s de generacion es viable para uso individual o equipos pequenos.
- Evaluacion de decodificacion especulativa MTP: esta variante sirve como referencia para medir el impacto del enrutamiento de precision en la tasa de aceptacion del borrador (0,953 frente a 0,911).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones del autor son de rendimiento y de la suite propia de tool calling:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 26,2767 GiB (28.214.425.952 bytes) |
| Bits por peso | 8,39 bpw |
| Tiempo de carga | 13 s |
| Prompt tok/s (p1k) | 496,9 |
| Prompt tok/s (p8k) | 508,2 |
| Generacion tok/s (p1k) | 7,77 |
| Generacion tok/s (p8k) | 7,57 |
| Generacion de codigo tok/s | 7,8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Decodificacion con MTP (mediana de 3) | 26,62 tok/s (rango 26,61-27,15) |
| Tasa de aceptacion del borrador MTP | 0,953 |

Comparativa de builds del mismo modelo en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4), con MTP:

| Build | Tamano | Decode con MTP | Aceptacion |
|---|---|---|---|
| Q8_0_ROCMFPX (estandar) | 25,92 GiB | 25,07 tok/s | 0,911 |
| Q8_0_ROCMFPX_AGENT (esta) | 26,28 GiB | 26,62 tok/s | 0,953 |
| Q4_0_ROCMFP4_STRIX (4-bit) | 14 GiB | 38,32 tok/s | 1,000 |

## Requisitos de hardware

- VRAM/memoria estimada: 26,28 GiB para el archivo GGUF, mas overhead del motor y del mmproj de vision; el autor lo ejecuta en Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo). Hay una preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) sin velocidades publicadas.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, etc.) a 8 bits; harian falta al menos 32 GB de VRAM o descarga parcial de capas a memoria del sistema, con la penalizacion de velocidad correspondiente.
- Opciones de despliegue: Super Roc (motor del autor), llama-server con build de ROCmFPX, y Lemonade mediante `llamacpp.rocm_bin`. No funciona con llama.cpp upstream.
- Latencia y throughput: 7,77 tok/s de generacion sin MTP y 26,62 tok/s con MTP en las condiciones medidas; 496,9-508,2 tok/s de prompt processing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFPX-Q8_0-AGENT (esta) | 26,9B (MoE) | 131.072 | 26,62 tok/s con MTP en Strix Halo | Apache 2.0 | GGUF, solo ROCmFPX |
| Qwen3.8-27B Q8_0_ROCMFPX estandar | 26,9B (MoE) | 131.072 | 25,07 tok/s con MTP | Apache 2.0 | GGUF, solo ROCmFPX |
| Qwen3.8-27B Q4_0_ROCMFP4_STRIX | 26,9B (MoE) | 131.072 | 38,32 tok/s con MTP | Apache 2.0 | GGUF, solo ROCmFPX |
| Qwen3.8-27B BF16 (base) | 26,9B (MoE) | no disponible | no disponible | Apache 2.0 | GGUF BF16 de 51,3 GiB |

No se dispone de datos de modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El formato Q8_0_ROCMFPX_AGENT no lo carga llama.cpp de stock; requiere el fork charlie12345/ROCmFPX o Super Roc. Usar un motor incompatible produce un error de carga.
- La ventaja de rendimiento solo se materializa con decodificacion especulativa MTP activada; sin MTP la build es marginalmente mas lenta que la estandar (7,92 frente a 7,82 tok/s).
- La model card advierte de que la ruta `draft-mtp` con modelo separado tiene bugs conocidos en builds legacy.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Las velocidades publicadas corresponden a una unica peticion simultanea en un Ryzen AI Max+ 395; no hay datos de concurrencia ni de otras GPUs.
- La vision depende de un mmproj BF16 separado y no esta cuantizada en el archivo principal.
- La cuantizacion a 8,39 bpw introduce perdida de precision frente al BF16; no hay evaluacion cuantitativa de esa perdida en benchmarks estandar.
- Riesgo de alucinacion propio de los modelos de lenguaje: no se han publicado tasas de error en tareas factuales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el proyecto ROCmFPX tienen sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- ROCmFPX (formato de cuantizacion): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issues de Super Roc: https://github.com/kingjones30/superroc/issues/4
