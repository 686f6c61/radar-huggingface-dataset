# miggydev/DeepSeek-V4.1-Flash-1214-EXL3-3.55bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.55bpw es una cuantizacion EXL3 de 3,55 bits por peso (bpw) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario miggydev. El modelo base es un transformer de arquitectura MoE (mixture of experts) con torre de vision y bloques de borrador MTP/DSpark, orientado a tareas de image-text-to-text y conversacion con contexto muy largo (hasta 1M de tokens segun las pruebas del autor). La cuantizacion reduce el peso del checkpoint a unos 263 GB en el repositorio, concentrando el ahorro en los expertos enrutados (3-4 bits) mientras mantiene atencion, expertos compartidos y cabezales a 8 bits.

La relevancia de esta ficha radica en que demuestra que un modelo de ~131.500 millones de parametros totales puede ejecutarse en hardware de consumo agregado (2x RTX 3090 + RTX 4090, 72 GB de VRAM) descargando los expertos enrutados a CPU/RAM mediante ExLlamaV3 y el motor maya-ds4. Es una pieza practica para investigadores y desarrolladores que quieran evaluar un MoE grande con vision y tool calling sin acceso a un cluster de H100.

Hay que tener en cuenta que las tablas de calidad y velocidad provienen del propio autor de la cuantizacion y comparan contra una referencia UD-Q8_K_XL de Unsloth, no contra el modelo original en BF16. Ademas, el uso requiere descargar aparte las tablas Engram del modelo base (shards 47 y 48, ~189 GiB en FP8), que no estan incluidas en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y bloques MTP/DSpark (según model card del cuantizador) |
| Parametros totales | 131.508.652.882 (~131,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (segun pruebas del autor con maya-ds4); 32K evaluados en la tabla de calidad |
| Tipos de cuantizacion | EXL3 3,55 bpw promedio en expertos enrutados (4 bits en capas 0-10 y 29-39, 3 bits en capas 11-28); atencion, expertos compartidos, proyecciones de compresor/indexer y cabeza de salida a 8 bits; bloques MTP/DSpark y torre de vision a 6 bits; media global 3,60 bpw sin cabeza |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3, codebook `mul1`, `out_scales always`) |

## Arquitectura y entrenamiento

El modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 es un transformer de tipo mixture-of-experts con soporte multimodal (image-text-to-text), torre de vision y bloques de decodificacion especulativa MTP/DSpark. El checkpoint original se publico en FP8 / MXFP4, y esta cuantizacion EXL3 se genero con ExLlamaV3 v1.7.4 usando el codebook `mul1` y `out_scales always`, con calibracion por defecto de 250 filas x 2048 tokens. Los expertos enrutados asumen el presupuesto de bits (3 o 4 bits segun la capa) y el resto de componentes se mantiene a 8 bits para preservar calidad.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento, porque la informacion proporcionada no los incluye. Tampoco se detalla el mecanismo interno de las tablas Engram (dos tablas de embeddings de ~189 GiB en FP8 que el runtime lee por filas y que no se duplican en este repositorio). La innovacion tecnica destacable de esta ficha es precisamente el esquema de cuantizacion asimetrico por componente y el soporte de decodificacion especulativa con bloques DSpark a 6 bits, que el autor reporta activado en sus pruebas de velocidad.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 1M de tokens segun el motor maya-ds4).
- Razonamiento, matematicas y generacion de codigo (evaluados en la tabla de calidad del autor con KL y acuerdo top-1).
- Soporte de tool calling / function calling (conjunto de evaluacion especifico de tool calls).
- Capacidad multimodal image-text-to-text: la torre de vision esta incluida en los shards cuantizada a 6 bpw.
- Decodificacion especulativa mediante bloques MTP/DSpark (`-mb`, 6 bits), activada por defecto en las pruebas de velocidad.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 1M de tokens en pruebas del autor), lo que permite mantener el historial completo de una sesion sin truncar y responder con coherencia sobre pedidos, incidencias o documentacion extensa.
- Generacion de codigo en produccion: el soporte de tool calling y el buen comportamiento en el conjunto de codigo (KL 0,0012 y 99,6 % de acuerdo top-1 frente a la referencia Q8) lo hacen adecuado para integrarse en pipelines de CI/CD como asistente de revision de parches o generador de tests.
- Agentes multi-paso con acceso a herramientas: la combinacion de tool calling, contexto largo y bloques de borrador DSpark permite construir agentes que encadenan llamadas a APIs y mantienen estado durante muchas iteraciones.
- Analisis de documentos largos con imagenes: al ser image-text-to-text con torre de vision, puede recibir capturas, diagramas o paginas escaneadas junto a texto extenso y responder preguntas sobre el conjunto.
- Despliegue en laboratorio con hardware de consumo agregado: con 2x RTX 3090 + RTX 4090 (72 GB de VRAM) y 256 GB de RAM DDR4, el autor obtiene 48,2 tok/s en decodificacion con prompts de 1K, lo que permite prototipar un MoE de ~131,5 mil millones de parametros sin GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: los datos de KL y acuerdo top-1 frente a UD-Q8_K_XL permiten usar este checkpoint como referencia para estudiar el impacto de bajar de 3,7 a 3,55 bpw en tareas de chat, codigo, matematicas, tool calls y contexto de 32K.
- Procesamiento por lotes de texto web a gran escala: el autor evalua 8.184 posiciones de texto web crudo con KL 0,0372, lo que respalda su uso en tareas de continuacion o etiquetado sobre corpus extensos siempre que se acepte la perdida de calidad respecto a 8 bits.

## Benchmarks y rendimiento

Los datos disponibles son de calidad de cuantizacion (comparacion teacher-forced frente a UD-Q8_K_XL de Unsloth, ejecutada en el mismo motor) y de velocidad con maya-ds4. No hay benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion proporcionada.

Calidad (KL en nats / acuerdo top-1; menor KL es mejor):

| Conjunto (posiciones) | 3,7 bpw | 3,55 bpw | Mia-AiLab 2,9 bpw (referencia) |
|---|---|---|---|
| Todos (9.688) | 0,0201 / 96,5 % | 0,0256 / 96,3 % | 0,0291 / 95,9 % |
| Chat | 0,0107 / 97,1 % | 0,0128 / 97,3 % | 0,0217 / 96,5 % |
| Codigo | 0,0012 / 99,7 % | 0,0012 / 99,6 % | 0,0017 / 99,5 % |
| Matematicas | 0,0080 / 97,6 % | 0,0095 / 97,3 % | 0,0154 / 97,2 % |
| Tool calls | 0,0653 / 95,1 % | 0,0879 / 94,3 % | 0,0775 / 94,3 % |
| Contexto largo (32K) | 0,0200 / 93,2 % | 0,0228 / 92,9 % | 0,0340 / 91,8 % |
| Texto web crudo (8.184) | 0,0325 / 92,5 % | 0,0372 / 91,7 % | 0,0643 / 88,8 % |

Nota del autor: Mia-AiLab 2,9 bpw usa un conjunto de calibracion de conversacion de 4K mas fuerte, mientras que estos packs usan la calibracion por defecto de ExLlamaV3 (250 filas x 2048). Los numeros absolutos solo son comparables dentro de la misma tabla.

Velocidad (maya-ds4, contexto de 1M, DSpark activado, una peticion, 2x RTX 3090 + RTX 4090 = 72 GB VRAM, Threadripper PRO 3975WX, 256 GB DDR4-3200):

| Metrica | 1K prompt | 8K prompt | 32K prompt |
|---|---|---|---|
| Decodificacion (respuestas de 400 tokens) | 48,2 tok/s | 5,7 s | 680 tok/s |
| Prefill | no disponible | no disponible | 1.493 tok/s |

Aproximadamente 215 GB de expertos enrutados se ejecutan en la via de CPU desde RAM (copiados, ~70 GB con paginas bloqueadas) y el resto reside en VRAM.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 263,2 GB; con la configuracion del autor caben ~72 GB de VRAM y el resto (unos 215 GB de expertos enrutados) se sirve desde RAM del sistema.
- GPU recomendadas: el autor usa 2x RTX 3090 + RTX 4090 (72 GB agregados). No se han publicado pruebas con A100, H100 ni con una sola GPU de consumo.
- Cabe en GPU de consumo: si, siempre que se combine con RAM del sistema suficiente (256 GB DDR4-3200 en las pruebas del autor) y se use un runtime que descargue expertos a CPU.
- Requisito adicional: descargar los shards 47 y 48 del modelo base (~189 GiB en FP8) para las tablas Engram; el autor indica que con SSD es suficiente porque se leen pocas filas por token.
- Opciones de despliegue: ExLlamaV3 (libreria declarada) y runtimes compatibles con EXL3 y DeepSeek-V4.1, como maya-ds4 de project-maya (usado en las pruebas). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 48,2 tok/s en decodificacion con prompts de 1K, 680 tok/s de prefill a 8K y 1.493 tok/s a 32K, medidos con una sola peticion y DSpark activado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.55bpw (este) | ~131,5 mil millones | hasta 1M (pruebas del autor) | EXL3 3,55 bpw, safetensors | MIT | Hugging Face (miggydev) |
| DeepSeek-V4.1-Flash-1214 (base) | ~131,5 mil millones | no disponible | FP8 / MXFP4 | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214 UD-Q8_K_XL (Unsloth) | ~131,5 mil millones | no disponible | cuantizacion Q8, safetensors | MIT | Hugging Face (Unsloth) |
| DeepSeek-V4.1-Flash-1214 EXL3 2,9 bpw (Mia-AiLab) | ~131,5 mil millones | no disponible | EXL3 2,9 bpw | no disponible | Hugging Face (Mia-AiLab) |

La comparativa se limita a variantes del mismo modelo base, que es la unica referencia presente en la informacion proporcionada. No se dispone de datos de modelos de otros proveedores con los que contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- La cuantizacion a 3,55 bpw introduce perdida de calidad medible: el KL pasa de 0,0201 a 0,0256 en el conjunto global y el acuerdo top-1 baja de 96,5 % a 96,3 % frente a la variante de 3,7 bpw; en tool calls el KL sube de 0,0653 a 0,0879.
- Los numeros de calidad y velocidad son autoinformados por el autor de la cuantizacion y se comparan contra UD-Q8_K_XL, no contra el modelo original en BF16; la calibracion por defecto (250 filas x 2048) puede penalizar dominios especificos.
- Requiere descargar aparte las tablas Engram (shards 47 y 48, ~189 GiB en FP8); sin ellas el modelo no funciona correctamente.
- El despliegue exige un runtime compatible con EXL3 y con DeepSeek-V4.1; no se garantiza soporte en vLLM, llama.cpp, Ollama o TGI.
- La torre de vision esta cuantizada a 6 bpw; los runtimes que solo leen la torre en BF16 (por ejemplo maya-ds4) deben tomarla del checkpoint de DeepSeek (tensores repartidos en los shards 1-34).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion proporcionada; debe asumirse el riesgo tipico de un modelo generativo de este tamano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT heredada del modelo base, sin restricciones adicionales conocidas para uso comercial; conviene verificar los terminos del modelo base en deepseek-ai/DeepSeek-V4.1-Flash-1214.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (15 de diciembre de 2026), por lo que no hay validacion comunitaria independiente.
- El rendimiento reportado depende de una configuracion concreta (72 GB de VRAM mas 256 GB de RAM DDR4-3200 de 8 canales); con menos RAM o menos canales el throughput caera de forma significativa.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/miggydev/DeepSeek-V4.1-Flash-1214-EXL3-3.55bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Motor maya-ds4 (project-maya): https://github.com/mw00/project-maya
- Licencia del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (referencia de licencia citada en la model card)
