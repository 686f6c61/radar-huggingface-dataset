# karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw es una conversion cuantizada en formato GGUF v3 con cuantizacion VTQ 1.0 (Trellis Quantization) de tamano efectivo 4.2 bits por peso (bpw), publicada por el usuario karwin7664. Parte del modelo derivado OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez desciende de la arquitectura Qwen4-35B-A3B: un modelo de mezcla de expertos (MoE) con 256 expertos enrutados y 8 activos por token, disenado para generacion de texto.

El modelo conserva la arquitectura experimental "qwen4exp" del modelo base: 40 capas corporales (30 basadas en GDN y 10 en QSA), una capa MTP embebida (blk.40) para decodificacion especulativa tipo multi-token prediction y una tabla PLE (n-gram) en la capa 1, con una longitud de contexto anunciada de 1M tokens. La cuantizacion se realizo sin calibracion, directamente desde los safetensors en BF16 mediante codificacion en GPU (libvtq_enc.so), bajo el ecosistema VTQ 1.0 / CUDAXceed / VoltaXceed.

Su relevancia actual es tecnica: ofrece una variante de pesos reducida (32.5 GB en total, unos 20.5 GB de nucleo mas 11.5 GB de tabla PLE) orientada explicitamente a GPU de arquitectura Volta y Turing (sm_70 y sm_75), un nicho poco cubierto por los formatos de cuantizacion habituales. El repositorio registra 0 descargas y 0 likes en el momento de su creacion, por lo que se trata de un artefacto reciente y poco contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (qwen4exp: 30 capas GDN + 10 capas QSA, capa MTP embebida) |
| Parametros totales | 56.376.626.816 (según metadatos del Hub) |
| Parametros activos | 8 expertos enrutados de 256 por token (valor exacto no disponible) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | VTQ_T4 (superbloques de 128 elementos, 4.6711 bpw efectivo en el nucleo), Q8_0, IQ4_NL, BF16 y F32 sin cuantizar en proyecciones y estados sensibles |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (3 shards), cuantizacion VTQ 1.0 / Trellis Quantization |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas corporales repartidas en dos tipos de atencion: 30 capas GDN (bloques de propagacion de estado, similares a un modelo de espacio de estados) y 10 capas QSA con un indexer dividido (indexer.q_proj y indexer.k_proj). Incorpora una capa 41 (blk.40) de MTP nativa con nextn.eh_proj, lo que habilita decodificacion especulativa o multi-token prediction. Ademas, la capa 1 aloja una tabla PLE (per_layer_token_embd) que implementa un mecanismo de n-gramas almacenado en un shard independiente.

No se dispone de informacion sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF o DPO). La model card solo documenta el proceso de cuantizacion: la conversion se hizo sin calibracion, codificando los 10.240 expertos enrutados (40 capas x 256 expertos) en superbloques VTQ 1.0 de 128 elementos mediante la libreria GPU libvtq_enc.so. Se midio una relacion senal-ruido de cuantizacion (SQNR) de 22.313 dB en los expertos gate/up y down respecto al BF16 original, mientras que las proyecciones densas y output.weight en Q8_0 alcanzan un SQNR medio de 43.499 dB. Los parametros criticos (normas, ssm_a, ssm_conv1d, ssm_dt.bias, ssm_alpha/beta, router ffn_gate_inp, token_embd, hiperconexiones hc_*) se mantienen en BF16 o F32 exacto.

## Capacidades

- Generacion de texto conversacional en ingles, coreano, chino y japones.
- Razonamiento multi-paso y generacion de codigo en el modelo base (capacidades no verificadas en esta cuantizacion concreta).
- Decodificacion especulativa mediante la capa MTP embebida (blk.40).
- Ventana de contexto anunciada de hasta 1M tokens.
- Variante "uncensored": el modelo base ha sido ajustado para eliminar rechazos de seguridad, lo que afecta a su comportamiento en contenidos sensibles.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision o audio): no disponibles; la pipeline es text-generation.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible figura en el Hub, aunque no se documenta el detalle.

## Casos de uso

- Investigacion sobre cuantizacion de baja precision en GPU antiguas: permite estudiar la calidad de VTQ 1.0 en Volta y Turing frente a formatos como Q4_K_M o IQ4_XS, ya que es uno de los pocos artefactos que codificacion con libvtq_enc.so y publica SQNR medidos.
- Despliegue en servidores con Tesla V100 o T4 (sm_70/sm_75): el nucleo de 20.458 GB mas el shard PLE de 11.520 GB cabe en configuraciones de una o dos GPU de esas generaciones, un nicho en el que llama.cpp no ofrece soporte optimizado para esta arquitectura.
- Experimentacion con decodificacion especulativa: la capa MTP blk.40 embebida permite probar estrategias de prediccion multi-token y medir aceleracion en inferencia, siempre que el runtime VoltaXceed la active.
- Generacion de codigo o asistencia a la programacion en ingles: el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo, aunque este artefacto es una cuantizacion agresiva a ~4.67 bpw efectivos que puede degradar la precision en tareas sensibles.
- Procesamiento de conversaciones con contexto muy largo (hasta 1M tokens segun la model card): util para analisis de documentos extensos o historiales de chat, con la reserva de que la cuantizacion puede degradar el recall en posiciones lejanas.
- Evaluacion comparativa de runtimes: el repositorio incluye SHA256SUMS, manifest.json y verificacion via vx inspect, lo que facilita reproducir experimentos de comparacion entre VTQ y otros formatos en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Los unicos datos numericos son las metricas internas de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR expertos gate/up (VTQ_T4 vs BF16) | 22.313 dB |
| SQNR expertos down (VTQ_T4 vs BF16) | 22.313 dB |
| SQNR medio proyecciones densas Q8_0 | 43.499 dB |
| bpw efectivo del nucleo | 4.6711 bpw (etiquetado como 4.2bpw en el nombre) |
| Tamano nucleo | 20.458 GB / 19.053 GiB |
| Tamano shard PLE (IQ4_NL) | 11.520 GB / 10.74 GiB |

## Requisitos de hardware

- VRAM estimada: unos 20.5 GB para el nucleo (shards 1 y 2) mas 11.5 GB para el shard PLE, total aproximadamente 32 GB en disco; en inferencia, el pico de VRAM dependera del runtime, pero se situa en torno a 20-32 GB segun se cargue el PLE completo o se page.
- GPU recomendadas: arquitecturas Volta y Turing (sm_70 y sm_75, por ejemplo Tesla V100, T4, RTX 20xx), que son el objetivo explicito de la cuantizacion dentro del proyecto VoltaXceed/CUDAXceed.
- Cabe en GPU de consumo: si, en RTX 20xx con 24 GB (RTX 2080 Ti) solo si el shard PLE se gestiona fuera de memoria; en GPUs Ampere/Ada se recomienda la variante FITQ del mismo autor en lugar de esta VTQ.
- Opciones de despliegue: motores nativos CUDAXceed y VoltaXceed (comandos vx inspect y vx serve); llama.cpp no esta contemplado porque la conversion no usa llama.cpp y el formato VTQ 1.0 no es compatible con GGUF estandar. vLLM, Ollama y TGI no soportan VTQ segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw | 56.4B totales / 8 expertos activos | 1M | VTQ_T4 4.2bpw + Q8_0 + IQ4_NL | Apache-2.0 | GGUF VTQ 1.0, solo Volta/Turing |
| Qwen4-35B-A3B-Uncensored-FITQ (mismo autor) | 56.4B | 1M | FITQ (Ampere/Ada/Blackwell/Metal) | Apache-2.0 (herencia) | Rapida, multiplataforma |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56.4B | 1M | BF16/FP16 completo | Apache-2.0 | Hub, ~112 GB |
| Qwen/Qwen4-35B-A3B original | 56.4B | 1M | Completo | Apache-2.0 | Hub oficial |

No se dispone de comparativa con alternativas de terceros en cuantizaciones estandar (Q4_K_M, AWQ, GPTQ) porque no hay datos proporcionados sobre esos artefactos para esta arquitectura.

## Limitaciones y advertencias

- Calidad de cuantizacion: un SQNR de 22.313 dB en los expertos MoE es bajo para tareas de razonamiento o codigo de precision, y la cuantizacion a ~4.67 bpw efectivos puede introducir degradacion measurable frente al BF16.
- Riesgo de alucinacion: los modelos cuantizados agresivamente tienden a aumentar la tasa de alucinacion; no hay evaluaciones publicadas que lo cuantifiquen en este caso.
- Variante uncensored: el ajuste del modelo base elimina filtros de seguridad, por lo que puede generar contenido sensible o inapropiado; el despliegue en produccion requiere filtros externos.
- Compatibilidad de runtime: no es un GGUF estandar de llama.cpp; solo funciona con los runtimes CUDAXceed/VoltaXceed del mismo autor, lo que limita la portabilidad y encarece el mantenimiento.
- Restriccion de hardware: orientado a sm_70/sm_75; en Ampere, Ada o Blackwell el autor recomienda los checkpoints FITQ, lo que indica que VTQ no es portable a esas arquitecturas.
- Idiomas: solo se declaran en, ko, zh, ja; el soporte de espanol no esta documentado y no puede asumirse.
- Contexto: la ventana de 1M tokens es la declarada para el modelo base y no se ha verificado su rendimiento efectivo tras la cuantizacion, especialmente con la tabla PLE comprimida a IQ4_NL.
- Estado del repositorio: creado en diciembre de 2026, con 0 descargas y 0 likes; no hay evidencia externa de uso en produccion ni validacion independiente aparte de las comprobaciones del propio autor.
- Licencia: Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" del modelo base puede implicar obligaciones regulatorias dependiendo del pais y del caso de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-Uncensored-VTQ-4.2bpw
- Modelo base derivado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Variante FITQ (Ampere/Ada/Blackwell/Metal): https://huggingface.co/karwin7664 (buscar Qwen4-35B-A3B-Uncensored-FITQ)
