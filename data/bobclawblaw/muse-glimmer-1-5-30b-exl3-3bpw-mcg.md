# BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg

## Resumen

Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg es una cuantizacion de 3,0 bits por peso (codebook `mcg`, formato EXL3) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario BobClawblaw. El checkpoint reduce el peso de 65,5 GiB en BF16 a 17,39 GiB, un factor de 3,8x, lo que permite ejecutar un modelo de 30B con vision y un contexto nativo de 1.048.576 tokens en hardware Apple Silicon mediante el motor TensorFold y kernels Metal 4 NAX.

La cuantizacion afecta exclusivamente a las 416 proyecciones lineales de los 52 bloques transformer (8 proyecciones por capa), mientras que los embeddings, el `lm_head`, todas las RMSNorm y el codificador visual ViT-G/14 de 50 capas se conservan en BF16. El modelo base emplea una ventana de contexto hibrida con atencion deslizante 3:1 de 2.048 tokens, RoPE con theta 500K y atencion completa sin posicion (NoPE) con compuerta, e incluye soporte de decodificacion especulativa DFlash-2 con un drafter oficial.

Es relevante para desarrolladores que necesitan desplegar un modelo multimodal de gran contexto en un unico equipo Apple Silicon sin recurrir a GPUs de datacenter, manteniendo precision numerica verificada (SNR medio de 15,62 dB) y paridad exacta en decodificacion especulativa (0/64 discrepancias en greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con atencion hibrida (3:1 deslizante-2048 RoPE / completa NoPE con compuerta) y torre visual ViT-G/14 de 50 capas |
| Parametros totales | 30B (9.337.648.128 parametros de pesos segun metadatos del Hub); 416 proyecciones lineales cuantizadas en 52 capas |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | EXL3 3,0 bpw con codebook `mcg`; embeddings, `lm_head`, normas y torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 17,39 GiB), libreria `tensorfold` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con dimension de modelo 6.656 y dimension de atencion 4.096 (proyeccion `q_proj` de 4096x6656, `k_proj`/`v_proj` de 256x6656, `o_proj` de 6656x4096) y MLP con dimension intermedia 19.968. La atencion combina capas de atencion deslizante de 2.048 tokens con RoPE theta=500K y capas de atencion completa sin posicion con compuerta, en proporcion 3:1, lo que permite alcanzar 1.048.576 tokens de contexto nativo. Incluye una torre visual ViT-G/14 de 50 capas con adaptador y proyeccion, y un drafter oficial DFlash-2 para decodificacion especulativa bit-exacta (0-ULP).

La cuantizacion se realizo capa por capa con el cuantizador TensorFold EXL3 v3 para Metal 4: busqueda Viterbi exacta de 16 bits en SRAM de threadgroup, `per_group_g=true`, `block_actorder=true`, `intra_tile_weights=true`, propagacion de error QEP con `alpha=0.25` y `damp=0.05`, sobre 131.072 tokens de datos de calibracion agentica (64 secuencias de 2.048 tokens), en 62,5 minutos en un Apple M5 Ultra. Los vectores de signo Hadamard (`suh`) son identicos entre `q_proj`/`k_proj`/`v_proj`/`gate_proj` y entre `mlp.gate_proj`/`mlp.up_proj`, lo que permite kernels fusionados de rotacion unica `QKVG` y `Gate+Up+SwiGLU+rot_in`. No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en modo multimodal image-text-to-text.
- Razonamiento logico, con modo de pensamiento (etiquetas think) activable: 10/10 en pruebas de logica tanto sin pensamiento como con pensamiento.
- Matematicas: 49/50 (98,0%) en GSM8K-50.
- Conocimiento general: 47/57 (82,5%) en MMLU-57.
- Vision: 6/6 en pruebas de vision; soporte de imagenes y PDF con hasta 4 imagenes y 4.096 tokens de imagen por peticion.
- Contexto largo de hasta 1.048.576 tokens con cache de prompt.
- Decodificacion especulativa DFlash-2 bit-exacta usando el drafter oficial `Muse-Glimmer-1.5-30B-assistant`.
- Servidor HTTP compatible con API (`tensorfold-native serve`) con soporte de paralelismo (`--parallel 2`) y cache de prompt de 16 GiB.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede procesar hasta 1.048.576 tokens de contexto y hasta 4 imagenes o PDF por peticion, lo que permite resumir o extraer informacion de informes extensos con figuras en una sola pasada.
- Asistente agentico de codigo en local: con 229,9 tok/s en dominio de codigo y 288,5 tok/s en salida estructurada en M5 Ultra, es adecuado para bucles agenticos multi-paso en estaciones de trabajo Apple Silicon sin depender de la nube.
- Atencion al cliente multimodal: la ventana de contexto larga y el soporte de imagenes permiten gestionar conversaciones multi-turno con historial extenso y capturas o documentos adjuntos.
- Procesamiento de PDF y formularios: el flag `--vision-pdf` y la torre ViT-G/14 en BF16 permiten extraer y razonar sobre contenido visual de documentos escaneados.
- Razonamiento matematico y logico en produccion: con 98,0% en GSM8K-50 y 10/10 en logica, es viable para tutoria automatizada o verificacion de calculos con modo de pensamiento.
- Despliegue en Apple Silicon con presupuesto de memoria ajustado: 17,39 GiB de checkpoint permiten ejecutar un modelo de 30B con vision y contexto de 1M tokens en un unico equipo M5 Ultra, con prefill frio de 1.414-1.520 tok/s entre 4K y 35K tokens.
- Cacheo de prompts para cargas repetitivas: con 16 GiB de cache de prompt y 88,4% de acierto en cache caliente en la prueba agentica Hermes (12K a 22K tokens, 19,3 s totales), es adecuado para aplicaciones con system prompts largos y estables.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Logica (sin pensamiento) | 10/10 |
| Logica (con pensamiento) | 10/10 |
| GSM8K-50 | 49/50 (98,0%) |
| MMLU-57 | 47/57 (82,5%) |
| Vision | 6/6 |
| SNR medio de reconstruccion | 15,62 dB (rango 13,73-16,31 dB) en 416 matrices |
| Velocidad standalone (M5 Ultra) | 47,1 tok/s sin especulacion; 118,1 tok/s con DFlash-2 Q4 NAX (0/64 discrepancias greedy) |
| Velocidad servida (M5 Ultra + DFlash-2) | 173,5 tok/s media especulativa en 4 dominios; 229,9 en codigo; 288,5 en estructurado; 4/4 EXACT |
| Prefill frio (4K a 35K tokens) | 1.414-1.520 tok/s constante |
| Hermes agentico (12K a 22K tokens) | PASS; 1.359,7 tok/s prefill frio turno 1; 88,4% cache caliente; 19,3 s total |

SNR por proyeccion (media / minimo-maximo en dB): `q_proj` 15,76 (14,76-16,11); `k_proj` 15,58 (14,70-16,31); `v_proj` 15,52 (14,08-15,95); `self_attn.gate_proj` 15,52 (14,73-15,84); `o_proj` 14,95 (13,81-15,61); `mlp.gate_proj` 16,01 (14,82-16,31); `mlp.up_proj` 16,01 (14,70-16,31); `mlp.down_proj` 15,61 (13,73-16,07).

## Requisitos de hardware

- VRAM/memoria unificada: 17,39 GiB para los pesos en EXL3 3,0 bpw; el servidor de referencia reserva 16 GiB de cache de prompt, por lo que se recomienda al menos 48-64 GiB de memoria unificada para contexto largo.
- GPU recomendadas: Apple M5 Ultra (plataforma de referencia y de los benchmarks); el modelo esta optimizado para Metal 4 NAX y no se documentan GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo: disenado para Apple Silicon; no hay datos de ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `tensorfold-native serve` (motor TensorFold, rama `feat/muse-glimmer-metal-exl3`) o la receta llave en mano `cantkow/muse-glimmer-15-30b-exl3-m5-ultra`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47,1 tok/s sin especulacion y 118,1 tok/s con DFlash-2 en modo standalone; 173,5 tok/s de media servida con DFlash-2; prefill de 1.414-1.520 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Rendimiento | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg | 30B (9,34B en metadatos) | 1.048.576 | 17,39 GiB | MMLU-57 82,5%; GSM8K-50 98,0%; 118,1 tok/s spec | Apache-2.0 | Apple Silicon (Metal 4) |
| Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg | 30B | 1.048.576 | 20,32 GiB | MMLU-57 50/57; SNR 21,45 dB; 177,6 tok/s spec | Apache-2.0 | Apple Silicon (Metal 4) |
| Muse-Glimmer-1.5-30B (BF16) | 30B | 1.048.576 | 65,5 GiB | no disponible | Apache-2.0 | no disponible |

El hermano de 4,0 bpw ofrece mayor fidelidad numerica (21,45 dB frente a 15,62 dB) y mayor velocidad especulativa (177,6 frente a 173,5 tok/s de media) a cambio de 2,93 GiB adicionales. El modelo base en BF16 ocupa 3,8x mas espacio. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw introduce perdida de fidelidad: el SNR medio es de 15,62 dB, con minimos de 13,73 dB en `mlp.down_proj`, lo que puede degradar tareas sensibles a precision numerica.
- El checkpoint esta atado a la plataforma Apple Silicon con Metal 4 NAX y al motor TensorFold; no hay soporte documentado para CUDA, ROCm ni otros backends.
- La decodificacion especulativa requiere el drafter oficial `Muse-Glimmer-1.5-30B-assistant` en una revision concreta; sin el, la velocidad cae a 47,1 tok/s.
- No hay informacion sobre idiomas soportados; el comportamiento multilingue no esta verificado.
- No hay datos sobre sesgos, tasas de alucinacion ni soporte de tool calling.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el drafter deben verificarse en sus respectivas paginas.
- El contexto de 1.048.576 tokens requiere memoria adicional para la cache KV; el servidor de referencia usa 16 GiB de cache de prompt y paralelismo 2.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-3bpw-mcg
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Checkpoint hermano 4,0 bpw: https://huggingface.co/BobClawblaw/Muse-Glimmer-1.5-30B-EXL3-4bpw-mcg
- Receta Apple Silicon: https://github.com/cantkow/muse-glimmer-15-30b-exl3-m5-ultra
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/muse-glimmer-metal-exl3
- Registro de benchmarks: https://recipes.c21r.com/target/muse-glimmer-15-30b-exl3-3bpw-mcg-m5/20261219-044541-quick/
- Pagina de la receta: https://recipes.c21r.com/recipe/muse-glimmer-15-30b-exl3-m5-ultra/
