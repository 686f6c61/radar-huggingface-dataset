# BellflowerLabs/superposition-of-experts-post-trained

## Resumen
Superposition of Experts (SoE) es una familia de overlays aditivos de expertos que se acoplan en tiempo de inferencia sobre un modelo base congelado, en este caso Qwen/Qwen3.5-4B. El trabajo lo desarrolla BellflowerLabs (autoria de Breeana Bellflower, diciembre de 2026) y aborda un problema concreto: como obtener computo dinamico y esparsidad real en la capa MLP de un transformer ya entrenado sin modificar ni un solo peso del backbone. El repositorio no redistribuye el modelo base, sino 16 overlays por neurona y una rejilla de overlays alineados a bloques, junto con kernels Triton y CUDA-Graph para decodificacion esparsa.

La relevancia tecnica esta en que demuestra que los expertos solapados pueden identificarse dentro de un modelo post-entrenado cuando tanto el numero de neuronas por experto (k_e) como el numero de expertos activos por token (N) se aprenden de los datos, algo que su primer paper (SoE from scratch) no lograba con mascaras fijas top-2. El resultado practico es un "dial" de computo en inferencia: desplazar un unico escalar de sesgo del router barre el ancho MLP activo entre el 22,0 % y el 81,1 % sin reentrenar.

El modelo base Qwen/Qwen3.5-4B tiene 4B parametros y el repo ocupa 4,3 GB, aunque los overlays pesan entre 182,3 MiB y 326,0 MiB. Los resultados se evaluan item-for-item contra el denso sobre 37.047 elementos de test (MC8, MMLU y GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen3.5-4B con capas SwiGLU MLP congeladas; overlays de mezcla de expertos solapados sobre las 32 capas MLP (294.912 neuronas) |
| Parametros totales | 4B en el modelo base (no redistribuido); los overlays son aditivos y ligeros (182,3-326,0 MiB en disco) |
| Parametros activos | Variable en inferencia: del 22,0 % al 81,1 % del ancho MLP segun el sesgo del router (dial de computo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato de overlay propio; el runtime usa Triton y CUDA-Graph) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Overlays propietarios en PyTorch (pytorch); el modelo base en safetensors se carga aparte desde Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento
La arquitectura subyacente es el transformer de Qwen3.5-4B, con 32 capas SwiGLU MLP que suman 294.912 neuronas. Sobre ese backbone 100 % congelado (los 426 tensores del backbone de texto permanecen intactos, con max_bit_drift == 0) se aprenden mascaras de neuronas solapadas organizadas en una rejilla completa 4x4: E en {128, 256, 512, 1024} expertos y u* en {60 %, 50 %, 40 %, 30 %}, lo que da 16 overlays por neurona. A diferencia del primer paper, aqui se aprenden conjuntamente el numero de neuronas por experto y el numero de expertos activos por token.

El entrenamiento parte de datasets publicos: HuggingFaceFW/fineweb-edu, HuggingFaceTB/smol-smoltalk, meta-math/MetaMathQA y m-a-p/CodeFeedback-Filtered-Instruction. Se incluyen ademas receipts de SFT con mascaras bloqueadas y realineamiento de pesos (por ejemplo, E512_U60 pasa a 68,11 % y E512_U50 a 68,03 %, con 68,46 % en GSM8K). La innovacion destacable es el runtime de decodificacion esparsa: kernels Triton para DeltaNet, RMSNorm, SwiGLU y CUDA-Graph, con evaluacion alineada a bloques (b en {16, 32}) y un overlay estrella b32_E512_U50 con mascaras estaticas de 0,56 MiB.

## Capacidades
- Generacion de texto en ingles con el mismo comportamiento del Qwen3.5-4B base, modulado por el overlay.
- Razonamiento matematico multi-paso: mantiene aritmetica de cadena de pensamiento completa en GSM8K (66,79 % con E512_U50 frente a 67,40 % del denso).
- Codigo e instrucciones: entrenado con CodeFeedback-Filtered-Instruction, conserva capacidad de generacion de codigo.
- Modo thinking: compresion de trazas redundantes de meta-planificacion y auto-duda (de 4.406 a 1.168 tokens medianos en redaccion abierta de problemas matematicos; de 2.509 a 388 en traduccion).
- Dial de computo en inferencia: un unico escalar de sesgo del router ajusta el ancho MLP activo sin reentrenar.
- Evaluacion zero-shot en 8 benchmarks de opcion multiple (MC8) y MMLU de 57 asignaturas.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles.

## Casos de uso
- Hosting de un solo usuario en GPU de consumo: el overlay E512_U50 reduce la latencia de decodificacion batch-1 en una RTX A6000 de 13,94 ms a 11,45 ms (1,22x), lo que permite servir el modelo en una sola GPU con menos ancho de banda de memoria.
- Despliegue en dispositivos edge: el paper confirma que reacoplar expertos aprendidos sobre un modelo congelado encaja mejor en inferencia de baja concurrencia, por lo que es adecuado para asistentes locales en portatiles con GPU.
- Razonamiento matematico con presupuesto de computo ajustable: usar E512_U50 para mantener GSM8K en 66,79 % mientras se recorta el ancho MLP al 50 %, util en entornos con VRAM limitada.
- Compresion de trazas de razonamiento: en pipelines de generacion de problemas matematicos o traduccion, el overlay recorta la longitud mediana de la traza (4.406 a 1.168 tokens), reduciendo coste de tokens de salida y latencia percibida.
- Investigacion sobre esparsidad en LLM: los 16 overlays y los receipts JSON permiten reproducir experimentos de identificacion de expertos y comparar KL de validacion frente al denso.
- Evaluacion de kernels Triton: el directorio dense_to_soe/ sirve como banco de pruebas para comparar decodificacion densa y esparsa con CUDA-Graph en A6000 y L40S.
- Servicio por lotes moderado en L40S: con el overlay alineado a bloques b32_E512_U50 se obtiene 1,10x en prefill y 1,20x-1,35x en MLP por lotes, adecuado para APIs de baja concurrencia.

## Benchmarks y rendimiento
Resultados sobre 37.047 elementos de test, evaluados item-for-item contra el denso Qwen3.5-4B. Tiempos de decodificacion esparsa solo con kernel matching en RTX A6000 a 512 tokens.

| Overlay | U% val | KL val | NLL delta | All-10 | MC8 | MMLU | GSM8K | Sparse-only A6000 | Tamano |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Denso (congelado) | 100,0 % | 0,0000 | 0,00 % | 70,04 % | 69,84 % | 74,36 % | 67,40 % | 1,00x (13,94 ms) | — |
| E512_U60 | 59,9 % | 0,0925 | +1,55 % | 67,34 % | 67,33 % | 70,16 % | 64,52 % | 1,15x (12,09 ms) | 243,9 MiB |
| E512_U50 | 50,1 % | 0,1153 | +2,25 % | 66,84 % | 66,76 % | 67,50 % | 66,79 % | 1,22x (11,45 ms) | 243,9 MiB |
| E256_U40 | 39,9 % | 0,1627 | +4,37 % | 65,14 % | 65,30 % | 66,03 % | 62,93 % | 1,30x (10,69 ms) | 202,8 MiB |
| E1024_U40 | 40,1 % | 0,1482 | +3,62 % | 65,03 % | 64,87 % | 64,34 % | 66,94 % | 1,28x (10,86 ms) | 326,0 MiB |
| E1024_U30 | 30,0 % | 0,2029 | +5,54 % | 63,35 % | 64,08 % | 61,05 % | 59,74 % | 1,37x (10,18 ms) | 326,0 MiB |
| b32_E512_U50 | 51,0 % | 0,1628 | +4,18 % | 65,79 % | 65,34 % | 68,17 % | 67,02 % | 1,09x dec / 1,10x pref (L40S) | 227,0 MiB |

Con SFT de mascaras bloqueadas y realineamiento de pesos se alcanzan E512_U60 a 68,11 %, E512_U50 a 68,03 % (68,46 % en GSM8K), E256_U40 a 66,29 % y E1024_U30 a 64,84 %.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros, por lo que en fp16 ronda los 8 GB y en cuantizaciones de 4 bits puede bajar a unos 2,5-3 GB, aunque el repo no publica cifras.
- GPU recomendadas: NVIDIA RTX A6000 (timings publicados) y NVIDIA L40S (receipts de serving, prefill y entrenamiento).
- Cabe en GPU de consumo: si, al ser un modelo de 4B; los overlays anaden solo 182,3-326,0 MiB y las mascaras estaticas del overlay de bloques ocupan 0,56 MiB.
- Opciones de despliegue: runtime propio con kernels Triton y CUDA-Graph (dense_to_soe/); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: decodificacion batch-1 en A6000 de 13,94 ms (denso) frente a 11,45 ms (E512_U50, 1,22x) y 10,18 ms (E1024_U30, 1,37x); hasta 1,43x en generacion real de 128 tokens; 1,10x en prefill y 1,20x-1,35x en MLP por lotes en L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoE post-trained (este) | 4B base + overlays | no disponible | Esparsidad dinamica sobre backbone congelado | apache-2.0 | Overlays en HF; base aparte |
| Qwen/Qwen3.5-4B (denso) | 4B | no disponible | Transformer denso | no disponible en la informacion | Hugging Face |
| SoE from scratch (paper 1) | no disponible | no disponible | Mezcla de expertos solapados entrenada desde cero | no disponible | Hugging Face (BellflowerLabs) |
| Alternativas MoE abiertas de ~4B | no disponible | no disponible | Mezcla de expertos nativa | no disponible | no disponible |

La comparacion cuantitativa directa con alternativas MoE de tamano similar no esta disponible en la informacion proporcionada; el unico contraste publicado es item-for-item contra el denso Qwen3.5-4B.

## Limitaciones y advertencias
- Solo ingles declarado; no hay soporte multilingue documentado.
- El backbone es 100 % congelado: el overlay no corrige sesgos ni conocimientos del modelo base, que se heredan intactos.
- Riesgo de alucinacion no evaluado en la informacion disponible; los benchmarks son de opcion multiple, MMLU y GSM8K, no de factualidad abierta.
- Perdida de calidad medible: el NLL aumenta entre un 1,55 % y un 5,54 % y el All-10 cae hasta 5,7 puntos en el overlay mas agresivo (E1024_U30).
- Los overlays por neurona requieren el runtime Triton propio; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en produccion estandar.
- El paper confirma que el reacople de expertos sobre modelo congelado es mas adecuado para un solo usuario y baja concurrencia; en lotes el beneficio se reduce (1,09x-1,10x).
- La licencia apache-2.0 cubre los overlays, pero el modelo base Qwen/Qwen3.5-4B se rige por su propia licencia, que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de herramientas y validacion externa aun inexistentes.

## Enlaces
- Hugging Face: https://huggingface.co/BellflowerLabs/superposition-of-experts-post-trained
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper 1 (SoE from scratch): https://doi.org/10.5281/zenodo.24729989
- Repo Paper 1: https://huggingface.co/BellflowerLabs/superposition-of-experts
- Paper PDF: paper/superposition_of_experts_post_trained.pdf (dentro del repositorio)
- Overlays por neurona: overlays/per_neuron/ (E128, E256, E512, E1024 x U60, U50, U40, U30)
- Overlays alineados a bloques: overlays/block_aligned/b32_E512_U50/
- Kernels Triton y CUDA-Graph: dense_to_soe/
- Receipts de evaluacion y tiempos: receipts/
- Manifiesto: release-index.json
