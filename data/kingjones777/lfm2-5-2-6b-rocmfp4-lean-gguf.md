# kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-LEAN-GGUF es una cuantizacion en 4 bits (formato ROCmFP4) del modelo base LiquidAI/LFM2.5-2.6B, publicada por el usuario kingjones777. La cuantizacion esta especificamente optimizada para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S, conocida como Strix Halo), un formato tensor de ejecucion que solo existe en el fork ROCmFPX de llama.cpp.

El modelo base pertenece a la familia LFM2.5 de Liquid AI, con arquitectura `lfm2` (hibrida, con componentes recurrentes segun los metadatos del propio archivo) y 2.697.198.592 parametros totales. El archivo GGUF ocupa 1.45 GiB y soporta una ventana de contexto de 131.072 tokens. Su relevancia radica en ser la primera cuantizacion ROCmFP4 publicada de cualquier checkpoint LFM2.5, con metricas de rendimiento medidas en hardware Strix Halo (hasta 3082,1 tok/s en procesamiento de prompt y 105,1 tok/s en generacion).

Es un modelo orientado a despliegue local en hardware AMD de consumo con memoria unificada, no a servidores de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` (familia LFM2.5 de Liquid AI; con estado recurrente segun la model card) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (ftype 101, `Q4_0_ROCMFP4_LEAN`); embedding de tokens en `Q5_K`; histograma del archivo: ROCmFP4 x166, F32 x99, Q5_K x1 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub; enlace a LICENSE del modelo base) |
| Formato de pesos | GGUF (266 tensores, 1.559.078.944 bytes / 1.45 GiB) |

## Arquitectura y entrenamiento

El archivo es una cuantizacion del modelo base LiquidAI/LFM2.5-2.6B, identificado en el Hub con arquitectura `lfm2`. La model card menciona explicitamente la existencia de "estado recurrente" en LFM2 (en relacion con el fallo de rollback del estado recurrente al usar decodificacion especulativa DSpark), lo que apunta a una arquitectura hibrida con capas recurrentes ademas de atencion. No se dispone de detalles sobre numero de capas, dimensiones de atencion, composicion del dataset de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO.

La innovacion tecnica propia de esta publicacion es el formato tensor ROCmFP4, que existe unicamente en el fork ROCmFPX de llama.cpp (desarrollado por Carlo Pasquale y colaboradores) y que no es compatible con llama.cpp estandar. La model card indica que todos los GGUF publicos previos de este modelo (incluidos los de LiquidAI y unsloth) usan k-quants estandar. Se ofrecen dos variantes con identico contenido salvo el embedding de tokens: LEAN (ftype 101, embedding `Q5_K`) y COHERENT (ftype 102, embedding `Q6_K`). El modelo tiene la proyeccion de salida atada a `token_embd.weight`, por lo que no existe un tensor `output.weight` separado.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento ("thinking") activable por peticion mediante `chat_template_kwargs.enable_thinking`; la model card indica que se puede desactivar con `--think off`.
- Soporte de tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Procesamiento de prompts largos: contexto cargado de 131.072 tokens y cache de prompt (4815 de 4854 tokens reutilizados en el segundo turno).
- Generacion de codigo: se reporta una metrica especifica de generacion de codigo (108,2 tok/s de media en dos prompts de codigo).
- Capacidades multilingues: no disponible (el Hub no lista idiomas).
- Vision, audio u otras modalidades: no disponible; el pipeline declarado es solo texto.

## Casos de uso

- Asistente local en portatil o mini-PC con Ryzen AI Max+ 395: el modelo cabe en 1.45 GiB de memoria unificada y alcanza 105 tok/s de generacion, lo que permite un asistente interactivo totalmente offline con contexto de hasta 131.072 tokens.
- Generacion de codigo en editor local: con 108,2 tok/s en prompts de codigo y soporte de tool calling, es viable integrarlo en un flujo tipo Continue o Aider sobre el fork ROCmFPX de llama.cpp.
- Agentes con llamadas a herramientas: la tasa de exito de 7/8 en tool calling (requerido y automatico) lo hace util para agentes ligeros de un solo paso o cadenas cortas, siempre que se acepte la tasa de fallo del 12,5 %.
- Procesamiento de documentos largos: la ventana de 131.072 tokens y el prompt processing de 2169,4 tok/s con 8k de contexto permiten resumir o consultar documentos extensos en local sin fragmentacion agresiva.
- Servidor de inferencia personal con API compatible OpenAI: la model card muestra un comando `superroc serve` con `--served-model-name` y el tag `endpoints_compatible`, lo que facilita conectarlo a clientes existentes.
- Integracion en Lemonade: la model card documenta el flujo `lemonade config set llamacpp.rocm_bin=...`, `lemonade pull`, `lemonade chat`, pensado para usuarios de escritorio en Windows/Linux con GPU AMD.
- Evaluacion de cuantizaciones ROCmFP4: util como referencia reproducible para comparar el formato ROCmFP4 frente a k-quants en el mismo modelo y hardware.

## Benchmarks y rendimiento

Datos medidos por el autor en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), ROCm 7.13.0, 125 GB de memoria unificada, Super Roc 0.20.1, una peticion a la vez:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3082,1 |
| Prompt tok/s (p8k) | 2169,4 |
| Generacion tok/s (p1k) | 105,1 |
| Generacion tok/s (p8k) | 90,1 |
| Generacion de codigo tok/s | 108,2 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 4815 / 4854 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |

Medicion adicional con `llama-cli -ngl 999 -fa on -c 512 -n 64 --temp 0 --seed 1234`: 104,9 t/s de generacion. Benchmark separado de 3 repeticiones con `-c 2048 -n 512`: 103,1 t/s sin drafter.

Efecto de la decodificacion especulativa DSpark (speculator publicado por LiquidAI):

| Configuracion | Generacion | Efecto |
|---|---:|---:|
| Sin drafter | 103,1 t/s | — |
| `--spec-type draft-dspark --spec-draft-n-max 8` | 83,4 t/s | -19,1 % |

Longitud media aceptada: 2,58 con tamano de bloque 9. El autor reporta resultados negativos en los tres tamanos de LFM2.5: -28,4 % (1.2B), -19,1 % (2.6B), -38,0 % (8B-A1B).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo ocupa 1.45 GiB (1.559.078.944 bytes), por lo que la huella de pesos es inferior a 2 GB; el consumo total dependera del contexto cargado (la model card reporta 131.072 tokens cargados en un equipo con 125 GB de memoria unificada).
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo), unica configuracion con velocidades medidas.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas residen en memoria del sistema con menor velocidad.
- GPU NVIDIA: no disponible; el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp para ROCm.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo), fork ROCmFPX de llama.cpp, Lemonade; no es compatible con llama.cpp estandar ni con vLLM/TGI/Ollama en su forma actual.
- Latencia y throughput: ver seccion de benchmarks (hasta 3082,1 tok/s de prompt y 105,1 tok/s de generacion en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ROCmFP4-LEAN (este) | 2,697 M | 131.072 | ROCmFP4 (ftype 101) | lfm1.0 | GGUF en Hub; requiere fork ROCmFPX |
| LFM2.5-2.6B (LiquidAI, original) | 2,6 B (aprox.) | no disponible en esta ficha | safetensors / k-quants GGUF | lfm1.0 | Hub oficial de LiquidAI |
| LFM2.5-2.6B GGUF de terceros (p. ej. unsloth) | 2,6 B (aprox.) | no disponible en esta ficha | k-quants estandar | lfm1.0 | GGUF en Hub; compatible con llama.cpp estandar |
| LFM2.5-1.2B / LFM2.5-8B-A1B | 1,2 B / 8 B-A1B | no disponible en esta ficha | k-quants / ROCmFP4 en preparacion | lfm1.0 | Hub de LiquidAI |

La diferencia clave frente a los GGUF estandar es el formato tensor ROCmFP4, que exige el fork ROCmFPX y no funciona en llama.cpp upstream; a cambio, el autor reporta velocidades especificas para Strix Halo que no estan publicadas para las builds k-quant.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp; no funciona con llama.cpp estandar, Ollama, vLLM ni TGI sin adaptacion.
- Hardware objetivo muy concreto: las velocidades publicadas solo aplican a Ryzen AI Max+ 395 / Radeon 8060S (gfx1151); para otras GPU AMD solo hay build de vista previa sin metricas.
- Decodificacion especulativa DSpark: el autor desaconseja explicitamente su uso con este modelo (-19,1 % de rendimiento y divergencia de salida por rollback no bit-exacto del estado recurrente). Requiere soporte real de rollback de estado recurrente antes de ser viable.
- Tool calling imperfecto: 7/8 en llamadas requeridas y automaticas, lo que implica aproximadamente un 12,5 % de fallos en la medicion del autor.
- Licencia lfm1.0 (etiquetada como `other` en el Hub): es necesario revisar el texto de la licencia del modelo base antes de cualquier uso comercial; no se detallan aqui sus restricciones.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue mas alla de lo que documente el modelo base.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas en la informacion disponible; las metricas son exclusivamente de rendimiento.
- La model card advierte que la comparacion con otras builds se hizo solo por contenido del repositorio, sin ejecutar ni medir builds de terceros.
- El repositorio tiene 180 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (fork de llama.cpp con formato ROCmFP4): https://github.com/charlie12345/ROCmFPX
