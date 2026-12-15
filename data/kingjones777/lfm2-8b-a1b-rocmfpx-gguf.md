# kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF

## Resumen

LFM2-8B-A1B-ROCmFPX-GGUF es una coleccion de cuantizaciones GGUF del modelo LFM2-8B-A1B de Liquid AI, publicada por el usuario kingjones777. El modelo base es un transformer MoE de tipo Liquid Foundation Model con 8.339.930.560 parametros totales, 24 capas, dimension oculta de 2048 y 32 expertos, de los cuales aproximadamente 1.000 millones estan activos por token. La particularidad de esta publicacion es que emplea los tipos de cuantizacion ROCmFP4 y ROCmFPX, formatos de 4 a 8 bits disenados especificamente para GPUs AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) y que solo son compatibles con el fork `charlie12345/ROCmFPX` de llama.cpp, no con llama.cpp estandar.

La relevancia de esta ficha radica en que documenta una via de despliegue local de un modelo MoE de 8B en hardware AMD integrado con memoria unificada de 128 GB, con mediciones de rendimiento publicadas (hasta 3750 tok/s de prompt processing y 160,35 tok/s de generacion en la variante Q4_0_ROCMFP4_COHERENT). Es un ejemplo de cuantizacion orientada a un acelerador concreto mas que a la maxima compresion generica.

El repositorio ocupa 29,7 GB e incluye cuatro variantes de cuantizacion entre 4,41 GiB y 8,13 GiB. La licencia heredada del modelo base es LFM 1.0, de tipo "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Liquid Foundation Model 2), 24 capas, hidden 2048, 32 expertos |
| Parametros totales | 8.339.930.560 (~8,34B) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | 128.000 tokens (configurado en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4 (4-bit, ftype 102) y ROCmFPX (6-bit ftype 114 y 8-bit ftypes 111/115) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | lfm1.0 (campo `license: other`) |
| Formato de pesos | GGUF (requiere fork ROCmFPX de llama.cpp) |

Variantes publicadas:

| Archivo | ftype | Tamano | bpw | Decode mediano (tok/s) |
|---|---|---|---|---|
| `Q4_0_ROCMFP4_COHERENT` | 102 | 4,41 GiB | 4,54 | 146,61 |
| `Q6_0_ROCMFPX_AGENT` | 114 | 7,14 GiB | 7,35 | 104,09 |
| `Q8_0_ROCMFPX` | 111 | 8,02 GiB | 8,26 | 102,97 |
| `Q8_0_ROCMFPX_AGENT` | 115 | 8,13 GiB | 8,37 | 104,31 |

## Arquitectura y entrenamiento

El modelo base LFM2-8B-A1B es una arquitectura MoE de 24 capas con dimension oculta 2048 y 32 expertos, con aproximadamente 1.000 millones de parametros activos por token sobre un total de 8,34 mil millones. La publicacion no detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo original de Liquid AI y no se incluye en esta ficha.

La cuantizacion se realizo a partir de un GGUF en BF16 procedente de `unsloth/LFM2-8B-A1B-GGUF`, es decir, una fuente sin perdida y no una recuantizacion de un build de menor precision. Los formatos ROCmFP4 y ROCmFPX provienen del proyecto `charlie12345/ROCmFPX` y requieren su fork de llama.cpp, ya que llama.cpp estandar reporta `invalid ggml type`. Segun el autor, los GGUFs no contienen un tensor `output.weight` separado porque el embedding esta atado, por lo que la proteccion de la cabeza se aplica via `--token-embedding-type` (Q6_K en el build de 4 bits y Q8_0 en los de 6 y 8 bits). No se incluyen tensores MTP, EAGLE ni nextn, por lo que no hay decodificacion especulativa disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y aritmetica: el autor reporta 3/3 en pruebas cortas (17x23 = 391, capital de Japon = Tokio, dias de 2024 = 366) en todas las cuantizaciones.
- Generacion de codigo: se midio un rendimiento de 165,9 tok/s en dos prompts de codigo.
- Modo thinking: activable por peticion mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en el comando de ejemplo.
- Tool calling / function calling: los builds `AGENT` estan orientados a enrutado de llamadas a herramientas; el autor reporta 7/8 en tool calls requeridos y 7/8 en automaticos, aunque advierte que no se realizo una evaluacion formal de tool calling.
- Contexto largo configurable hasta 128.000 tokens, con cache de prompt (4833 de 4853 tokens cacheados en el segundo turno segun la medicion).
- Capacidades de agente multi-paso: no verificadas formalmente en la informacion disponible.

## Casos de uso

- Asistente local en hardware AMD Strix Halo: el modelo cabe en la memoria unificada de un Ryzen AI Max+ 395 con 128 GB y ofrece 160 tok/s de generacion en la variante de 4 bits, lo que permite conversaciones interactivas fluidas sin GPU dedicada.
- Generacion de codigo en IDE local: con 165,9 tok/s en prompts de codigo y soporte de tool calling, puede integrarse en asistentes de programacion que ejecutan llamadas a herramientas sobre el repositorio local.
- Enrutado de agentes y tool calling: los builds `AGENT` de 6 y 8 bits mantienen mas tensores en mayor precision para coherencia en llamadas a herramientas, adecuados para pipelines de agentes que encadenan funciones.
- Procesamiento de documentos largos: con 128.000 tokens de contexto y cache de prompt, es viable resumir o consultar documentos extensos en una sola sesion local.
- Prototipado y evaluacion de cuantizaciones ROCm: util para investigadores que comparan los formatos ROCmFP4 y ROCmFPX frente a cuantizaciones GGUF convencionales en gfx1151.
- Despliegue via Lemonade: el autor documenta integracion con Lemonade (`lemonade pull LFM2-8B-A1B-ROCmFPX`) para entornos de escritorio AMD, lo que facilita pruebas de usuario final.
- Chat conversacional en ingles con memoria de contexto: el pipeline es `text-generation` con etiqueta `conversational`, apropiado para asistentes de chat de un solo idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (gfx1151, ROCm, Super Roc 0.20.1, una peticion a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3750,0 |
| Prompt tok/s (p8k) | 2886,6 |
| Generacion tok/s (p1k) | 160,35 |
| Generacion tok/s (p8k) | 134,17 |
| Generacion de codigo tok/s | 165,9 (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 4833 / 4853 tokens |
| Contexto cargado | 128.000 tokens |
| Drafter | off |

El autor indica explicitamente que no se midio perplejidad, no se hizo comparativa de calidad frente al BF16, no se probo contexto largo y no se evaluo tool calling de forma formal.

## Requisitos de hardware

- VRAM/memoria estimada: entre 4,41 GiB (Q4_0_ROCMFP4_COHERENT) y 8,13 GiB (Q8_0_ROCMFPX_AGENT) de pesos, mas overhead de contexto KV para 128.000 tokens.
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) con memoria unificada de 128 GB.
- No es compatible con llama.cpp estandar: requiere el fork `charlie12345/ROCmFPX`, que reporta error `invalid ggml type` en el build oficial.
- Opciones de despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull LFM2-8B-A1B-ROCmFPX`), y el fork ROCmFPX de llama.cpp.
- Throughput medido: 160,35 tok/s de generacion y 3750 tok/s de prompt processing en p1k con la variante de 4 bits; 104,09 tok/s de decode en Q6_0_ROCMFPX_AGENT y 102,97 tok/s en Q8_0_ROCMFPX (mediana de 3, `-ngl 999 -c 4096 -fa on -fit off`).
- No se dispone de datos de VRAM para GPUs NVIDIA o consumer convencionales, ya que los tipos de cuantizacion son especificos de ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-8B-A1B-ROCmFPX-GGUF (esta ficha) | 8,34B totales, ~1B activos | 128.000 tokens (configurado) | lfm1.0 | GGUF ROCmFP4/ROCmFPX | Solo fork ROCmFPX |
| LiquidAI/LFM2-8B-A1B (base) | 8,34B totales, ~1B activos | no disponible en esta ficha | lfm1.0 | safetensors / GGUF | Hub oficial |
| unsloth/LFM2-8B-A1B-GGUF | 8,34B totales, ~1B activos | no disponible en esta ficha | lfm1.0 | GGUF estandar | llama.cpp estandar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos ROCmFP4 y ROCmFPX no funcionan en llama.cpp estandar; solo en el fork `charlie12345/ROCmFPX`. El autor advierte de ignorar los comandos autogenerados de "Use this model" del Hub.
- Solo ingles: los metadatos declaran `language: [en]`; no hay soporte multilingue documentado.
- Sin evaluacion de calidad: no se midio perplejidad ni comparativa A/B frente al BF16, por lo que no hay garantia cuantitativa de fidelidad.
- Sin pruebas de contexto largo: aunque se configura 128.000 tokens, el autor no documento pruebas de recuperacion en contextos extensos.
- Tool calling no evaluado formalmente: los builds `AGENT` estan nombrados para enrutado de herramientas, pero las 7/8 de tool calls son una medicion puntual, no un benchmark.
- Sin decodificacion especulativa: no hay tensores MTP/EAGLE/nextn, por lo que no se puede acelerar con drafter.
- Licencia LFM 1.0: es una licencia "other" que puede imponer restricciones al uso comercial; debe revisarse antes de produccion.
- Hardware muy especifico: las mediciones y la optimizacion estan orientadas a gfx1151; el rendimiento en otras GPUs AMD o NVIDIA no esta documentado.
- Repositorio de terceros: la publicacion es de kingjones777, no del desarrollador original Liquid AI; el credito de los pesos corresponde a Liquid AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- Fuente BF16 GGUF: https://huggingface.co/unsloth/LFM2-8B-A1B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Perfil de Donato Capitella (builds ROCmFPX para Strix Halo): https://github.com/kyuz0
