# geomslayer/zils-d3-mini-w53

## Resumen

`zils-d3-mini-w53` es un fine-tune de `Qwen/Qwen3.5-4B` publicado por el usuario geomslayer, orientado a la subred 127 (Zils, pool `d3-mini`) de Bittensor. Segun la model card, el modelo es un "Typed Decision Body" conforme a las reglas de validacion del validador del subnet: un cuerpo BF16 completo —incluida la torre de lenguaje (`language_model.*`) y la torre visual (`visual.*`)— ajustado sobre `zils-ai/z3-mini-weekly` (commit `7153747bd594`) a partir de resultados ya resueltos y cronologicos del dominio `zils.current`, procesados mediante un `PromptEncoder` con `noncausal_full_attention` y una cabeza de lectura fijada en FP32 de 255 codigos.

El objetivo no es la generacion libre de texto, sino la emision de decisiones tipadas ("typed decisions") para el mecanismo de evaluacion de Zils: el modelo produce una lectura sobre un conjunto discreto de 255 codigos que el validador puede verificar de forma determinista. Esta es la razon de que exista la restriccion de deriva indicada en la model card: el cambio Frobenius relativo estimado frente a `Qwen/Qwen3.5-4B` es de 0.02122, por debajo del limite de 0.15 impuesto a los participantes.

El modelo cuenta con 4.539.265.536 parametros de pesos completos segun los metadatos del Hub, se distribuye en `safetensors` con licencia Apache 2.0 y ocupa 9.1 GB en el repositorio. Su interes actual es acotado pero claro: sirve como referencia reproducible del formato de cuerpo validado por Subnet 127 y como punto de partida para el entrenamiento por el himno de cuerpo SHA-256 exigido por el protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B (torre de lenguaje y torre visual) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El cuerpo parte de `Qwen/Qwen3.5-4B`, un modelo multimodal de 4.5B parametros que combina un decodificador de lenguaje con una torre visual; la model card confirma que se conservan ambas (`language_model.*` y `visual.*`) y que el checkpoint se exporta en BF16 completo, por lo que la estructura no se altero respecto al modelo base, tan solo los pesos. El ajuste se realiza sobre `zils-ai/z3-mini-weekly` (commit `7153747bd594`), que encaja con la etiqueta `w53` del nombre y con el esquema de actualizaciones semanales de la pool `d3-mini`.

El procedimiento de entrenamiento descrito es especifico del dominio Zils: las muestras son resultados ya resueltos y ordenados cronologicamente del mercado/objetivo `zils.current`, codificados a traves de un `PromptEncoder` con atencion no causal completa (`noncausal_full_attention`), es decir, sin mascara causal sobre el prompt, y evaluados contra una cabeza de lectura fijada en precision FP32 con 255 codigos de salida. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus efectivo ni si hubo etapas de RLHF o DPO. El unico control de seguridad publicado es la deriva de pesos: un cambio Frobenius relativo de 0.02122 frente a Qwen3.5-4B, dentro del tope de 0.15 que el validador impone.

## Capacidades

- Emision de decisiones tipadas sobre un espacio discreto de 255 codigos mediante la cabeza de lectura fijada en FP32, que es la funcion principal del modelo dentro de Subnet 127.
- Procesamiento multimodal heredado del base: la torre visual (`visual.*`) se conserva en el checkpoint.
- Generacion de texto y razonamiento generales, limitados al comportamiento de Qwen3.5-4B, ya que el ajuste tiene una deriva de pesos pequena (0.02122).
- Manejo de prompts con atencion no causal completa, tal como se emplea durante el entrenamiento.
- Compromiso verificable de cuerpo mediante `zilsb2:<sha256>:<hf_commit_sha>:<hf_repo>`, que permite auditar la integridad del checkpoint.
- Soporte de tool calling, function calling, uso agente o modo de razonamiento explicito: no disponible como capacidad validada en la informacion proporcionada.
- Capacidades multilingues: no disponibles como dato declarado.

## Casos de uso

- Participacion en Subnet 127 (Zils, pool `d3-mini`): el uso natural es servirlo como checkpoint candidato del pool; dado que es un body completo BF16 con SHA-256`d49cfa28...` y deriva dentro del limite, cualquier validador puede verificarlo contra el formato de compromiso `zilsb2`.
- Reproduccion de experimentos de reentrenamiento: la model card documenta cadena de base (`Qwen3.5-4B`), fuente intermedia (`zils-ai/z3-mini-weekly`, commit `7153747bd594`), codificador (`PromptEncoder`, `noncausal_full_attention`) y cabeza (FP32, 255 codigos), lo que permite reconstruir el pipeline en un entorno de investigacion sin depender del validador.
- Auditoria de integridad de modelos en mercados descentralizados: el campo `Body SHA-256` y la cadena de compromiso son la base para escribir scripts de verificacion de peso y antiguedad de modelos antes de aceptar una submission.
- Analisis de deriva de pesos como metrica de control de cambios: la cifra de cambio Frobenius relativo (0.02122 frente a Qwen3.5-4B, tope 0.15) permite construir un criterio automatizado de "continuidad" del checkpoint entre versiones semanales (w53 vs. w54).
- Referencia para fine-tunes de Qwen3.5-4B con torre visual congelada: el checkpoint muestra que es posible ajustar un 4.5B multimodal en BF16 conservando `visual.*`, estableciendo un punto de comparacion de tamanos y formatos para experimentos propios.
- Inferencia base de Qwen3.5-4B en entornos con GPU de 16 GB: al distribuirse en `safetensors` BF16 y no haber cambios estructurales, puede usarse como alternativa al base dentro de ese rango de VRAM si el caso de uso no necesita generacion libre extensa.
- Extraccion de 255 decisiones tipadas desde un texto o una imagen de entrada: la arquitectura con cabeza de lectura fijada admite usar el modelo como clasificador de 255 clases sobre prompts estructurados, siempre que se replique la codificacion del `PromptEncoder`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 9.1 GB solo de pesos (coincide con el tamano del repo), mas overhead de activaciones y del procesador visual; el total apropiado en una GPU de 16 GB o superior.
- VRAM en cuantizacion de 8 bits: no disponible (no se publican pesos cuantizados).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para cargas concurrentes; RTX 4080/4090 de 16-24 GB para inferencia individual en BF16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y, con cuantizacion adicional no publicada, potencialmente en tarjetas de 12-16 GB.
- Opciones de despliegue: no disponible como documentado; por formato `safetensors` con arquitectura Qwen3.5 es compatible con servidores que soporten esa familia (vLLM, TGI, llama.cpp via conversion a GGUF), aunque ninguno se cita en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geomslayer/zils-d3-mini-w53` | 4.539.265.536 | No disponible | Fine-tune de Qwen3.5-4B para decisiones tipadas de Zils (255 codigos) | Apache 2.0 | Hub de Hugging Face |
| `Qwen/Qwen3.5-4B` (base) | alrededor de 4.5B | No disponible | Modelo multimodal generalista de lenguaje y vision | Apache 2.0 | Hub de Hugging Face |
| `zils-ai/z3-mini-weekly` (fuente intermedia) | No disponible | No disponible | Checkpoint semanal del pool `d3-mini` de Zils | No disponible | Hub de Hugging Face |
| Otros fine-tunes de Subnet 127 | No disponible | No disponible | Cuerpos validados del mismo protocolo | No disponible | No disponible |

La diferencia frente al base se mide en dos cifras explicitas: deriva de pesos de 0.02122 en norma Frobenius relativa y cuerpo SHAt-256 `d49cfa28...`. En el resto de dimensiones (contexto, idiomas, benchmarks) no hay datos declarados.

## Limitaciones y advertencias

- Especializacion y riesgo de mal generalizacion: el ajuste se hace sobre `zils.current` con resultados resueltos cronologicamente; fuera de ese dominio el modelo se comporta como Qwen3.5-4B y no hay evaluacion independiente que valide su calidad.
- Cabeza de lectura especifica: la salida esperada es un codigo de los 255 fijados en FP32; usarlo como generador libre sin la cabeza puede dar resultados sin relacion con el objetivo de entrenamiento.
- Riesgo de alucinacion: no se evalua en la informacion disponible; al ser un modelo de lenguaje de 4.5B no hay garantia de fidelidad en generacion abierta.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero la cadena de base implica tambien las condiciones de Qwen3.5-4B, que no se detallan en la model card; verificar la licencia del base antes de distribuir derivados.
- Idiomas y contexto: sin datos declarados; las capacidades multilingues heredadas del base no estan verificadas para este fine-tune.
- Adopcion casi nula en el Hub: 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado ni demos publicadas.
- Deriva de pesos: el ajuste es pequeno (0.02122), lo que sugiere que el modelo puede estar cerca de la copia del base en comportamiento; conviene comprobar en validacion que la cabeza realmente discrimina los 255 codigos.
- Compatibilidad con herramientas: no hay garantia de soporte en vLLM/TGI/llama.cpp para esta variante concreta, al no existir configuracion ni recipe publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geomslayer/zils-d3-mini-w53
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fuente intermedia citada: https://huggingface.co/zils-ai/z3-mini-weekly (commit `7153747bd594`)
- Bittensor: https://bittensor.com
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
