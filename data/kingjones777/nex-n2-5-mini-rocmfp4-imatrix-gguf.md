# kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-imatrix-GGUF es una cuantizacion en formato GGUF del modelo multimodal nex-agi/Nex-N2.5-mini, publicada por el usuario kingjones777. El modelo base es un transformer MoE de tipo Qwen3.5 con 35.107.181.936 parametros, 40 capas (30 de atencion lineal Gated DeltaNet y 10 de atencion completa), 256 expertos enrutados con 8 activos y una ventana de contexto de 262.144 tokens, con soporte de texto e imagen.

La aportacion principal de este repositorio es ofrecer pesos cuantizados a 4 bits especificamente optimizados para GPUs AMD mediante el formato ROCmFP4 (4,25 y 4,5 bits por peso), orientados a chips Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S). Se distribuyen tres variantes de calidad (FAST, STRIX_LEAN y COHERENT) con tamanos de 18,64 GB, 18,73 GB y 19,84 GB, ademas de un proyector de vision en BF16 de 0,9 GB. La licencia es Apache-2.0.

Es relevante porque permite ejecutar en local un modelo MoE multimodal de 35.000 millones de parametros en un chip integrado AMD con 128 GB de memoria unificada, con velocidades medidas de 1750,2 tok/s en procesamiento de prompt y 73,19 tok/s en generacion. El repositorio se actualizo el 30 de diciembre de 2026 y acumula 1487 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen3.5: 40 capas (30 Gated DeltaNet de atencion lineal + 10 de atencion completa), 256 expertos enrutados |
| Parametros totales | 35.107.181.936 |
| Parametros activos | 8 expertos enrutados activos (cifra exacta de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens en el modelo base; 131.072 tokens en la medicion publicada |
| Tipos de cuantizacion | ROCmFP4 4,25 bits (FAST), ROCmFP4 4,25-4,5 bits (STRIX_LEAN), ROCmFP4 4,5 bits (COHERENT); cabezal de salida en Q6_K (6,56 bits); routers en FP32; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj GGUF BF16 para vision |

## Arquitectura y entrenamiento

El modelo base nex-agi/Nex-N2.5-mini emplea una arquitectura hibrida de tipo Qwen3.5: 40 capas, de las cuales 30 son capas de atencion lineal Gated DeltaNet y 10 son capas de atencion completa, combinadas con un diseño MoE de 256 expertos enrutados y 8 activos por token. Esto reduce el coste por token frente a un modelo denso de tamano similar. El contexto declarado es de 262.144 tokens y el pipeline es image-text-to-text, con proyector de vision separado. No hay cabezal MTP (multi-token prediction) en ninguno de los dos repositorios.

La cuantizacion se genero con imatrix (matriz de importancia) por el autor del repositorio, kingjones777. Este segundo build mantiene los mismos anchos de bit y tipos de tensor que el build estandar, pero varía los valores de los pesos para mejorar la calidad, con el mismo coste de computo por token. El formato ROCmFP4 procede del trabajo del equipo ROCmFPX y de Carlo Pasquale. No se dispone de informacion sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento controlable mediante chat_template_kwargs.enable_thinking (por defecto desactivado en el comando de ejemplo).
- Procesamiento multimodal image-text-to-text mediante el proyector BF16 incluido.
- Capacidades de codigo: se han medido 73,6 tok/s en generacion de codigo.
- Soporte de tool calling / function calling: se reportan 7/8 llamadas correctas en modo requerido y 7/8 en modo automatico.
- Escenarios agente y razonamiento multi-paso con contexto largo de hasta 262.144 tokens.
- Ahorro de prefijo mediante cache de prompt: 6962 de 6986 tokens reutilizados en el segundo turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de codigo en una estacion de trabajo AMD Strix Halo: el modelo se integra en Super Roc o Lemonade para autocompletado y generacion de funciones a 73,6 tok/s, sin salida de datos a la nube.
- Atencion al cliente automatizada con contexto largo: la ventana de 131.072 tokens medidos permite mantener conversaciones multi-turno extensas y reutilizar el prefijo cacheado, con un coste menor en el turno 2 (6962/6986 tokens en cache).
- Analisis de documentos e imagenes: el proyector BF16 permite pasar capturas, diagramas o paginas escaneadas junto a texto en un mismo prompt, util para extraccion estructurada.
- Agentes autonomos con tool calling: los 7/8 aciertos en llamadas a funciones permiten encadenar busquedas, ejecucion de comandos y consultas a APIs en flujos multi-paso.
- Razonamiento offline en portatiles con Ryzen AI Max+ 395: el modelo de 18,6-19,8 GB cabe en los 128 GB de memoria unificada del chip, habilitando investigación o prototipado sin GPU dedicada.
- Generacion aumentada por recuperacion (RAG) en local: el contexto de 262.144 tokens permite inyectar documentacion extensa en el prompt y responder con citas, manteniendo privacidad.
- Evaluacion comparativa de cuantizaciones: los ficheros permiten reproducir mediciones de KLD frente a BF16 para elegir el equilibrio calidad/tamano en despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los datos medidos disponibles son de calidad frente a BF16 GGUF y de velocidad:

| Metrica | Valor |
|---|---|
| Carga (s) | 20 |
| Prompt tok/s (p1k) | 1750,2 |
| Prompt tok/s (p8k) | 1863,7 |
| Generacion tok/s (p1k) | 73,19 |
| Generacion tok/s (p8k) | 67,18 |
| Generacion de codigo tok/s | 73,6 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6962 / 6986 |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | off |

Calidad de cuantizacion (KLD frente a BF16 GGUF, corpus held-out wikitext-2 test, -c 2048, 40,920 tokens):

| Tier | Build | Tamano | KLD ↓ | Top-1 igual | PPL (x BF16) | KLD p99 |
|---|---|---|---|---|---|---|
| STRIX_LEAN | estandar | 17,46 GiB | 0,1044 ± 0,0014 | 86,66 % | 6,4740 ± 0,0798 (x1,0393) | 0,9267 |
| STRIX_LEAN | segundo build | 17,46 GiB | 0,0852 ± 0,0013 | 87,85 % | 6,3536 ± 0,0770 (x1,0200) | 0,7372 |
| | Delta | | -18,5 % (10,0 sigma) | +1,19 pp | -1,9 % (1,1 sigma) | -20,4 % |

## Requisitos de hardware

- VRAM: los ficheros ocupan 18,64 GB (FAST), 18,73 GB (STRIX_LEAN) y 19,84 GB (COHERENT), mas 0,9 GB del proyector mmproj BF16. El modelo va dirigido a un chip con 128 GB de memoria unificada.
- GPU principal declarada: Ryzen AI Max+ 395 / Strix Halo (gfx1151, Radeon 8060S). Preview en RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 adicional (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- Cabe en GPU consumer solo en el escenario de memoria unificada de Strix Halo; no se han publicado mediciones para GPUs Nvidia.
- Opciones de despliegue: Super Roc (motor local para Strix Halo) mediante `superroc serve`, y Lemonade (configurando llamacpp.rocm_bin=/opt/superroc/lemonade). El formato es GGUF y se apoya en llama.cpp/ggml.
- Latencia y throughput medidos en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, una peticion a la vez: carga 20 s, prompt 1750,2-1863,7 tok/s, generacion 67,18-73,19 tok/s (medido el 2026-11-23).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nex-N2.5-mini-ROCmFP4-imatrix-GGUF | 35,1 B (MoE, 8 activos) | 262.144 | GGUF ROCmFP4 | Apache-2.0 | Build imatrix, KLD 0,0852 en STRIX_LEAN |
| Nex-N2.5-mini-ROCmFP4-GGUF | 35,1 B (MoE) | 262.144 | GGUF ROCmFP4 | Apache-2.0 | Build estandar, KLD 0,1044 en STRIX_LEAN |
| nex-agi/Nex-N2.5-mini | 35,1 B (MoE) | 262.144 | no disponible | Apache-2.0 | Modelo base sin cuantizar |
| Qwen3.5 MoE (misma familia) | no disponible | no disponible | no disponible | no disponible | Referencia arquitectonica citada en las etiquetas |

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos; al ser una cuantizacion 4-bit existe perdida de calidad medible (KLD 0,0852-0,1044 en STRIX_LEAN, con un 12-13 % de top-1 distinto frente a BF16), lo que implica riesgo de alucinacion superior al modelo en BF16.
- Los routers se mantienen en FP32, pero los expertos y las capas recurrentes estan en 4,25-4,5 bits; tareas sensibles a precision numerica pueden degradarse.
- Las mediciones de velocidad solo cubren Strix Halo (gfx1151); en RDNA 3, RDNA 3.5 y RDNA 4 el soporte es preview y no hay datos publicados. En GPUs con menos memoria el modelo deja capas en memoria de sistema y baja velocidad.
- El contexto de 262.144 tokens del modelo base no cabe en una unica carga en estos ficheros; la medicion publicada uso 131.072 tokens.
- No se dispone de lista de idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- El archivo mmproj es obligatorio para las capacidades de vision; sin el, el pipeline degenera a texto.
- La licencia Apache-2.0 permite uso comercial, pero las etiquetas usan ROCmFP4, un formato que Hugging Face no reconoce y muestra etiquetas de precision incorrectas.

## Enlaces

- Repositorio: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Build estandar: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de pruebas en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
