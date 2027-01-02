# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF

## Resumen
Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF es una coleccion de cuantizaciones GGUF (2 y 3 bits, familia GSQ-RCO) de un modelo MoE multimodal Qwen4 experimental, mantenida por el usuario CreeJee. El checkpoint resulta de fusionar en una sola pasada en FP32 el modelo base ukisai/Swift-Qwen4-35B-A3B con las cuantizaciones GSQ-RCO de ISTA-DASLab y dos LoRA: Baguvics langleak-fix (190 modulos del tronco, escala 1.0) y LPFchan Multilingual-Fix v3.2 (rank 37, escala 0.80, lm_head), y almacenarlo uniformemente en Q8_0 para evitar la deriva de la doble cuantizacion en 2/3 bits.

El modelo es de tipo MoE con vision (pipeline image-text-to-text), soporte de MTP (multi-token prediction) para decodificacion especulativa mediante el bloque draft blk.40, y una tabla de embeddings por capa (PLE/Engram) para n-gramas. Los metadatos del Hub indican 20.480.458.752 parametros de pesos completos. El repositorio ocupa 136,8 GB y contiene la matriz completa de cuantizaciones (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_M, IQ3_S) pensada para llama.cpp, Unsloth, LM Studio, Ollama, Strata y Basalt. Con 39.623 descargas registradas, esta ficha interesa a quienes quieren ejecutar un MoE de 35B con contexto y vision en GPUs de 16-24 GB o en hosts de 64 GB+ de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (experimental, denominacion Qwen4exp) con vision, MTP y Per-Layer Embedding (PLE/Engram) |
| Parametros totales | 20.480.458.752 (pesos completos, metadatos Hub; la etiqueta "35B-A3B" no coincide con este dato) |
| Parametros activos | no disponible (etiqueta "A3B" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_M, IQ3_S (rama GSQ-RCO); la familia paralela UD incluye UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponibles en metadatos; la LoRA Multilingual-Fix v3.2 y las etiquetas "korean" indican refuerzo multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repartido en 2 shards; PLE y drafters en ficheros auxiliares) |

## Arquitectura y entrenamiento
Se trata de una arquitectura MoE con componente de vision (pipeline image-text-to-text), un bloque de prediccion multi-token (MTP, tensores blk.40, con fecha Dec 7/1207) para decodificacion especulativa, y una tabla de embeddings por capa (PLE/Engram) que almacena n-gramas por capa. Sobre el modelo base Swift-Qwen4-35B-A3B (derivado a su vez del experimental Qwen4-35B-A3B) se fusionan en una unica pasada en FP32 desde BF16 puro: los pesos GSQ-RCO de ISTA-DASLab, la LoRA langleak-fix de Baguvics (escala 1.0 sobre 190 modulos del tronco) y la LoRA Multilingual-Fix v3.2 de LPFchan (rank 37, escala 0.80 sobre lm_head). El resultado se almacena uniformemente en Q8_0 antes de cuantizar a 2/3 bits, evitando la deriva de la doble cuantizacion.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La tecnica de cuantizacion GSQ-RCO calibra los expertos MoE (2.75 bpw en IQ2_S, 3.50 bpw en IQ3_S, 3.7 bpw en IQ3_M) junto a una PLE en IQ4_NL, con una variante opcional de PLE en Q8_0 (20,27 GiB) para equipos con mas de 64 GB de RAM. Se incluyen drafter de decodificacion especulativa DFlash2 (dflash-Qwen4-35B-A3B-Q8_0.gguf, 431 MB, y Q4_K_M, 240 MB).

## Capacidades
- Generacion de texto, razonamiento, codigo y matematicas: capacidades heredadas del modelo base Qwen4 experimental (sin detalles cuantitativos disponibles).
- Vision: pipeline image-text-to-text; el modelo acepta imagenes junto a texto.
- Multilingue: la LoRA Multilingual-Fix v3.2 y la etiqueta "korean" indican un refuerzo especifico de idiomas, sin lista completa disponible. El fusionado incluye el parche langleak-fix para mitigar el envenenamiento por contexto largo ("langleak").
- Decodificacion especulativa: soporte de MTP (multi-token prediction) mediante el bloque draft blk.40 y drafters DFlash2, que requiere llama.cpp >= b13077 y `--spec-type draft-mtp`.
- N-gramas por capa: PLE/Engram en GPU o CPU (`-ot per_layer_token_embd=CPU`).
- Compatibilidad con llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+; carga directa GGUF desde v0.2.47+) y Basalt.
- Tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en GPU de 16 GB: el shard IQ2_S ocupa 13,19 GiB; con la PLE en CPU puede ejecutarse en una RTX 4060 Ti 16 GB o 4070 Ti Super, adecuado para pruebas y desarrollo personal.
- Inferencia en GPU de 24 GB: IQ3_S (16,02 GiB) o IQ3_M (17,42 GiB) caben en RTX 4090 o 3090 con contexto moderado; util para prototipos con vision.
- Asistente multimodal local: al ser image-text-to-text, un pipeline de vision para extraer informacion de capturas, diagramas o facturas puede desplegarse sin API externa (limitaciones de contexto no confirmadas).
- Servidor llama.cpp con MTP en CPU/servidor mixto: combinando llama-server con `--spec-type draft-mtp` y PLE en RAM, un servidor con 64 GB+ de RAM y GPU de 16-24 GB puede servir a varios usuarios con decodificacion acelerada.
- Desarrollo de agentes locales en llama.cpp/Ollama/LM Studio para tareas multilingues (coreano e idiomas europeos) con mayor robustez que el base original gracias a la LoRA Multilingual-Fix y al parche langleak.
- Evaluacion comparativa de cuantizaciones GSQ-RCO: los cinco niveles (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_M, IQ3_S) permiten medir el trade-off precision/tamano en un MoE para elegir el punto optimo en produccion.
- Integracion en herramientas de escritorio (LM Studio/Basalt/Strata): usuarios con equipos modestos pueden cargar los GGUF con modelos PLE para n-gramas y usar el modo chat multimodal.
- Experimentacion en decodificacion especulativa: los drafter DFlash2 (240-431 MB) permiten probar MTP en llama.cpp >= b13077 sobre el mismo modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (shard principal + PLE en GPU): IQ2_S ≈ 13,2 GiB; IQ3_XXS ≈ 15,1 GiB; IQ3_S ≈ 16,0 GiB; IQ3_M ≈ 17,4 GiB; sumar la PLE IQ4_NL (10,73 GiB) o Q8_0 (20,27 GiB) si se coloca en GPU, y entre 240-431 MB del drafter DFlash2.
- Con la opcion recomendada `-ot per_layer_token_embd=CPU` (PLE en RAM), la VRAM necesaria es aproximadamente la del shard, lo que permite ejecutar IQ2_S en GPUs de 16 GB e IQ3_* en GPUs de 24 GB.
- GPU recomendadas: RTX 4060 Ti 16 GB (IQ2_S), RTX 4080/3090/4090 24 GB (IQ3_S/IQ3_M y hasta IQ3_M con contexto amplio), A100/H100 para servidores multiusuario.
- Hosts solo CPU/RAM: la variante PLE Q8_0 (20,27 GiB) esta pensada para 64 GB+ de RAM, por lo que requiere un host con 64-96 GB de RAM para funcionar sin GPU dedicada.
- Despliegue: llama.cpp >= b13077 (`--spec-type draft-mtp`, `--flash-attn on`, `--jinja`), Unsloth Dynamic v3.5, LM Studio, Ollama, Strata v0.2.29+ (v0.2.47+ para carga directa), Basalt.
- Muestreo recomendado por el autor: `--temp 0.7 --top-p 0.95 --top-k 20 --repeat-penalty 1.05`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 20,48B (MoE, ~3B activos segun etiqueta) | no disponible | no disponible | Apache-2.0 | GGUF en Hub (39.623 descargas) |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | ~35B MoE | no disponible | no disponible | no disponible en la informacion | GGUF en Hub |
| Swift-Qwen4-35B-A3B (ukisai) | ~35B MoE, ~3B activos | no disponible | no disponible | no disponible en la informacion | Hub (modelo base) |
| Swift-Qwen4-35B-A3B-Unified-Radiance / oMLX (CreeJee) | 20,48B | no disponible | no disponible | Apache-2.0 | Hub (variantes ROCm y Apple Silicon) |

Los benchmarks no estan disponibles para ninguno de los modelos comparados en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias
- La discrepancia entre la etiqueta "35B-A3B" (35B) y los parametros reales (20,48B) sugiere que el nombre comercial no es fiable; hay que validar el tamaño antes de planificar hardware.
- El checkout se distribuye en cuantizaciones de 2 y 3 bits con calibracion GSQ-RCO; la perdida de precision frente al BF16 original puede afectar razonamiento y codigo, aunque no hay evaluaciones publicadas.
- MTP solo funciona en llama.cpp >= b13077 con `--spec-type draft-mtp`; builds entre b12971 y b13076 ignoran silenciosamente los tensores blk.40 y desactivan la decodificacion especulativa.
- La PLE en GPU consume VRAM considerable (10,73 GiB IQ4_NL o 20,27 GiB Q8_0); sin `-ot per_layer_token_embd=CPU` puede forzar offload y degradar throughput.
- No se documenta el numero de tokens de contexto soportado ni la lista completa de idiomas; el refuerzo multilingue se concentra en la LoRA Multilingual-Fix v3.2 y en la etiqueta "korean".
- El modelo base es "Qwen4exp" experimental; no hay garantias de estabilidad de API ni de resultados publicados.
- Licencia Apache-2.0 en el modelo, pero los drafter DFlash2 incluyen ficheros DFLASH_LICENSE y DFLASH_NOTICE con terminos propios que deben revisarse antes de uso comercial.
- No hay datos de sesgos ni de tasas de alucinacion; conviene evaluarlos en el dominio concreto antes de produccion.
- El repo pesa 136,8 GB; descargar solo los shards y ficheros de la cuantizacion deseada.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Variante Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante Unsloth UD GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
