# BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw

## Resumen

Qwen3.8-Flash-Next-EXL3-4bpw es una cuantizacion de 4 bits por peso (4.0 bpw) del checkpoint oficial Qwen/Qwen3.8-Flash-Next, publicada por el usuario BobClawblaw mediante el cuantizador TensorFold EXL3 v3 con calibracion Full-Hessian. El modelo base es un Mixture of Experts con 48 capas (36 de atencion lineal GDN y 12 de atencion dispersa QSA), 512 expertos enrutados con top-10, `hidden_size=2560`, torre de vision nativa y una tabla PLE FP8 de 20 millones de entradas.

La ficha tiene como objetivo habilitar inferencia nativa con 1M de tokens de contexto (1.048.576) en un unico Apple M5 Ultra de 256 GB mediante Metal 4 NAX, con backbone Q8, PLE FP8 mapeado a disco, soporte de vision y decodificacion especulativa DFlash2. El paquete en disco ocupa aproximadamente 119 GiB: unos 73 GB de pesos para GPU y 51,2 GB de PLE.

Su relevancia actual reside en que demuestra que un MoE de gran escala puede servirse a contexto de un millon de tokens sobre hardware de consumo profesional (Apple Silicon), con resultados verificados de recuperacion de agujas multiples (12/12) y decodificacion especulativa con aceleracion de 1,80x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 36 capas GDN (atencion lineal) + 12 capas QSA (atencion dispersa) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere tamano) |
| Parametros activos | no disponible (top-10 sobre 512 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens (configurado; nativo 262.144 ampliado) |
| Tipos de cuantizacion | EXL3 4.0 bpw (`mul1`, `halves=8`) para expertos; backbone BF16/Q8; PLE FP8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (libreria `tensorfold`) |

## Arquitectura y entrenamiento

El modelo base combina 36 capas de atencion lineal GDN con 12 capas de atencion dispersa QSA, con 512 expertos enrutados y top-10, `hidden_size=2560` y `moe_intermediate_size=640`. Incluye una torre de vision nativa y una tabla PLE (probablemente embedding posicional o de contexto extendido) en FP8 con 20 millones de entradas. La configuracion de contexto se amplia a 1.048.576 tokens mediante `max_position_embeddings`, manteniendo la geometria RoPE nativa (`rope_theta=10.000.000`, `partial_rotary_factor=0.25`, `rope_type="default"`) sin YaRN, lo que segun el autor generaliza limpiamente hasta 1M.

La cuantizacion se realizo con TensorFold EXL3 v3 en modo Full-Hessian, con calibracion mixta 48x1024 y parametros como `--exact`, `--per-group-g`, `--intra-tile-weights`, `--block-actorder`, `--swiglu-balance`, `--adaptive-eb`, `--lam-gu-eye 0.02` y `--dn-suh-alpha 0.10`. Se preservan en BF16 el backbone, la cabeza MTP y la torre de vision; el PLE se mantiene en FP8 y se mapea a disco con precalentamiento en la cache de paginas de macOS. Se recomienda el drafter `incoai/Qwen3.8-Flash-Next-DFlash2` para decodificacion especulativa. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable y desactivable (`--no-thinking`).
- Codigo y matematicas: verificado con GSM8K-50 (98,0%) y MMLU de 57 materias (86,0%).
- Vision nativa: comprobacion de 6 casos (6/6) y soporte de PDF en linea mediante `--vision-pdf`.
- Tool calling y function calling: 5/5 en pruebas de herramientas.
- Agentes multi-paso: 4/4 en Hermes agentic con 90,2% de acierto en cache caliente.
- Salida estructurada: 18/18 en pruebas de structured output.
- Contexto largo: recuperacion multi-aguja 12/12 a 358k, 418k, 611k y 997k tokens.
- Decodificacion especulativa con DFlash2 (1,80x de aceleracion, hasta 2,05x en salida estructurada).

## Casos de uso

- Analisis de documentos extensos: el modelo mantiene 1M de tokens de contexto con recall verificado al 100% en NIAH, adecuado para revision de contratos, expedientes o bases de codigo completas en una sola pasada.
- Asistente de codigo en produccion: soporta tool calling, salida estructurada y agentes multi-paso, integrable en pipelines de CI/CD para revision y generacion de parches.
- Atencion al cliente multi-turno: con cache de prompt de 12 GiB y TTFT de 0,099-0,155 s en conversaciones de 48k tokens, permite dialogos largos con baja latencia.
- Procesamiento de PDF e imagenes: la torre de vision y `--vision-pdf` habilitan extraccion y razonamiento sobre documentos escaneados sin pipeline externo.
- Razonamiento matematico y analitico: GSM8K-50 al 98,0% con thinking desactivado, util para calculo asistido y verificacion de resultados.
- Despliegue local en Apple Silicon: pensado para servir en un unico M5 Ultra de 256 GB con Metal 4, evitando costes de GPU en la nube para cargas de contexto largo.
- Resumen y recuperacion sobre corpus masivos: RULER a 1M con 183 tok/s en codigo y 120 tok/s en prosa, viable para indexacion y QA sobre grandes volumenes.

## Benchmarks y rendimiento

Resultados verificados por el autor en 1x Apple M5 Ultra de 256 GB, contexto 1.048.576, DFlash2 activo, TensorFold 1.4.4:

| Prueba | Resultado |
|---|---|
| Logic Gate 10 preguntas (thinking off / on) | 10/10 (100%) / 10/10 (100%) |
| GSM8K-50 (thinking off) | 49/50 (98,0%), 156,7 tok/s |
| MMLU 57 materias (thinking off) | 49/57 (86,0%), 121,5 tok/s |
| Decodificacion especulativa (DFlash2 vs plano) | 138,5 vs 77,0 tok/s (1,80x), hasta 158,3 tok/s (2,05x) |
| Vision (6 casos) + PDF en linea | 6/6 (100%), 74,6 tok/s; PDF 1 pagina PASS en 2,42 s |
| Structured output / tools / Hermes agentic | 18/18 / 5/5 / 4/4 |
| Prefill en frio (4,4K / 17,5K / 35,0K) | 3.259,9 / 3.078,5 / 2.969,2 tok/s |
| RULER c=1 a 1M (codigo / lista / estructurado / prosa) | 183,0 / 169,1 / 145,6 / 120,2 tok/s |
| NIAH multi-aguja (358k-997k) | 12/12 (100%) |
| Multi-turno 48k cacheado | TTFT 0,099-0,155 s, 112-206,7 tok/s |

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 119 GiB en total; unos 73 GB de pesos para GPU y 51,2 GB de PLE FP8 mapeado a disco.
- GPU recomendadas: Apple M5 Ultra de 256 GB (configuracion de referencia verificada). No se documentan resultados en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo convencionales por el tamano total del paquete; el diseno apunta a Apple Silicon de gama alta.
- Opciones de despliegue: motor TensorFold (`tensorfold-native serve`) con Metal 4 y variables `TF_METAL4=1`, `TF_QWEN4_METAL4_KERNELS=1`, `TF_QWEN4_Q8_BACKBONE=1`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,06-0,17 s a 1M en RULER; decodificacion de 77-206,7 tok/s segun carga y modo; prefill de 2.969-3.259 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-EXL3-4bpw | no disponible (MoE 512 expertos, top-10) | 1.048.576 | GSM8K 98%, MMLU 86%, NIAH 12/12 | qwen-community-1.0 | Hugging Face (63 descargas) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | 262.144 nativo | no disponible | qwen-community-1.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | drafter | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; los benchmarks publicados son de opcion multiple y matematicas, no de generacion abierta.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Licencia: qwen-community-1.0 (etiquetada como `other`); es necesario revisar los terminos del archivo LICENSE antes de uso comercial.
- Restricciones de despliegue: el modelo depende de TensorFold y Metal 4; no hay soporte documentado para vLLM, llama.cpp u otros motores, lo que limita la portabilidad.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La decodificacion especulativa requiere el drafter DFlash2 y solo se ha verificado en Apple M5 Ultra.
- El PLE FP8 mapeado a disco exige precalentamiento en cache de paginas; sin el, el rendimiento puede degradarse.
- La cuantizacion a 4 bpw introduce perdida de precision; los resultados publicados son del autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-Flash-Next-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter recomendado: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Repositorio de receta y evidencia: https://github.com/BobClawblaw/qwen38-flashnext-exl3-4bpw-m5-ultra
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen38-exl3-metal4-decode
- Dossier de telemetria: https://recipes.c21r.com/target/qwen38-flashnext-exl3-4bpw-v3-m5/20261217-083919-logic/
- Logic Gate: https://recipes.c21r.com/logic/qwen38-flashnext-exl3-4bpw-v3-m5/
- Mirror de recetas: https://recipes.c21r.com/recipe/qwen38-flashnext-exl3-4bpw-m5-ultra/
