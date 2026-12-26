# karwin7664/VX-P6-Uncensored-FITQ-5.1bpw

## Resumen

VX-P6-Uncensored-FITQ-5.1bpw es una cuantización GGUF de tipo FITQ-128 (trellis con transformada de Hadamard, sin calibración) del modelo MoE Qwen/Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. El artefacto principal ocupa 82,73 GB en shards para GPU a ~5,26 bits por peso, más 28,80 GB de ponderaciones PLE (embeddings por capa) en formato IQ4_NL residentes en RAM, sobre un total de pesos de 176.943.899.520 parámetros (aproximadamente 177 mil millones). El repositorio completo ocupa 113,4 GB.

El modelo está pensado para ejecución en GPUs Volta (V100) mediante el motor VoltaXceed y sus forks por arquitectura (AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed, CUDAXceed). Incluye un drafter `mtp.vxd` de 1,89 GB para decodificación especulativa mediante predicción multi-token (MTP), orientado a acelerar la generación en hardware de datacenter antiguo sin Tensor Cores modernos.

Su relevancia radica en que demuestra que un modelo MoE de 177 mil millones de parámetros puede servirse en un conjunto de 3 a 6 V100 (96 GB de VRAM) con una fidelidad cercana a Q8_0: KL media de 0,00623 frente a la referencia Q8_0 en 307 posiciones, con un 98,4 % de aciertos de argmax. Los pesos FITQ-128 requieren tipos de tensor GGUF propietarios (tipos 58 a 63) que sólo decodifica VoltaXceed, por lo que no son compatibles con `llama.cpp` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4exp` en la model card; detalles internos de capas no disponibles) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (tipos GGUF nativos FITQ_T2..FITQ_T5, numeros 58..63), IQ4_NL para el componente PLE, Q8_0 para proyecciones densas, BF16 para el router |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (identificador Hub `other`) |
| Formato de pesos | GGUF (shards para GPU + PLE en IQ4_NL), drafter `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next (etiqueta `qwen4exp`), un transformer MoE del que no se detallan número de capas, dimensión, número de expertos ni top-k en la información disponible. Sobre ese base, el publicador ha aplicado una receta denominada FITQ_T5: cuantización trellis Hadamard de 128 entradas sin calibración ni imatrix, aplicada a los tensores `gate`, `up` y `down` de los expertos, manteniendo proyecciones densas en Q8_0 sin pérdida y el router en BF16, con una relación señal-ruido (SQNR) de 27,95 dB.

El proceso de cuantización es deliberadamente independiente de datos de calibración (zero-imatrix), lo que elimina la necesidad de un corpus de calibración y reduce el riesgo de sobreajuste del soberano a un dominio concreto. La capa PLE (embeddings por capa) se mantiene en IQ4_NL y reside en RAM, no en VRAM. La model card no ofrece datos sobre el entrenamiento del modelo base (tokens, corpus, RLHF/DPO); la variante "Uncensored" proviene de orcarouter y no se documenta el método de edición.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Decodificación especulativa mediante MTP: drafter `mtp.vxd` de 1,89 GB incluido y compatibilidad con drafters auxiliares `4+1` (vx-p6-ko-dmtp, vx-p6-ko-dflash2-gen3).
- Multilingüe limitado a inglés, coreano y chino (tags `en`, `ko`, `zh`).
- Variante "uncensored": se ha reducido o eliminado la capa de rechazo del modelo base (no se documenta el alcance exacto).
- Compatibilidad con endpoints (`endpoints_compatible` en tags) mediante VoltaXceed.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso explícito en la información disponible.

## Casos de uso

- Servicio de inferencia en clústeres V100 existentes: con 3× V100-32GB o 6× V100-16GB (96 GB de VRAM) el modelo queda 100 % residente y se aprovechan GPUs Volta que no pueden ejecutar cuantizaciones que requieran Tensor Cores modernos.
- Despliegue con offload parcial: con 5× V100-16GB y un ligero offload a RAM se alcanzan 81,09 tok/s con batch concurrente R=8 y una tasa de acierto de expertos en VRAM del 99,1 %, útil para entornos con presupuesto de memoria limitado.
- Generación de texto masiva con decodificación especulativa: el drafter MTP integrado reduce el coste por token en generación autoregresiva de largas secuencias en GPUs de baja computación por token.
- Investigación sobre cuantización trellis: el repositorio sirve como referencia reproducible de FITQ-128 sin calibración, con métricas KL frente a Q8_0 para validar la receta en otros modelos MoE.
- Evaluación de robustez post-cuantización: los datos publicados (KL media 0,00623, mediana 0,00006, 98,4 % argmax) permiten usar el modelo como banco de pruebas de pérdida de calidad en dominios concretos como prosa en coreano (KL media 0,000772, 35/35 argmax exacto).
- Desarrollo de motores de inferencia: la implementación de los tipos GGUF FITQ_T2..FITQ_T5 en VoltaXceed y sus forks es el caso de uso natural para quien amplíe soporte de hardware o añada kernels CUDA para nuevas arquitecturas.

## Benchmarks y rendimiento

Referencia: `Q8_0` sobre 307 posiciones.

| Metrica | Valor |
|---|---|
| KL media vs Q8_0 | 0,00623 |
| KL mediana vs Q8_0 | 0,00006 |
| Aciertos de argmax | 302/307 (98,4 %) |
| SQNR del router en BF16 | 27,95 dB |
| Prosa coreana (prose_ko_c47), KL media | 0,000772 |
| Prosa coreana, argmax exacto | 35/35 |
| Throughput en 5× V100-16GB, R=8 | 81,09 tok/s |
| Tasa de acierto de expertos en VRAM | 99,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM objetivo: 96 GB para residencia completa (6× V100-16GB, 3× o 4× V100-32GB).
- Configuración mínima práctica: 5× V100-16GB (80 GB) con offload ligero a RAM, manteniendo el 99,1 % de acierto de expertos en VRAM.
- RAM adicional: 28,80 GB para el componente PLE en IQ4_NL.
- Almacenamiento: 113,4 GB para el repositorio completo; 82,73 GB de shards de GPU.
- No cabe en GPU de consumo actual (RTX 4090 de 24 GB, RTX 5090) ni en configuraciones de una sola V100.
- Motores compatibles: VoltaXceed (objetivo principal, `feat/qfn-fitq-2p5-4p5` / ≥ v0.1.8), CUDAXceed como hub unificado, y forks según arquitectura (AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed). No es compatible con `llama.cpp` estándar por los tipos de tensor FITQ-128; para ese caso el autor remite a VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: 81,09 tok/s con batch 8 en 5× V100-16GB con offload parcial; para configuraciones fully residentes no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fidelidad) | Licencia | Formato / motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-5.1bpw | ~176,9 M parametros totales (MoE) | no disponible | KL media 0,00623 vs Q8_0; 98,4 % argmax | qwen-community-1.0 | GGUF FITQ-128, volata/V100 |
| VX-P6-Uncensored-FITQ-2.2bpw (misma familia) | ~176,9 M parametros totales (MoE) | no disponible | tier inferior de la misma escalera; sin cifras en la información disponible | qwen-community-1.0 | GGUF FITQ-128 |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL (misma familia) | ~176,9 M parametros totales (MoE) | no disponible | no disponible | qwen-community-1.0 | GGUF compatible con llama.cpp |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | referencia del linaje | qwen-community-1.0 | safetensors probablemente |

La ficha no dispone de datos de modelos alternativos de terceros (contexto, parámetros activos o benchmarks) para una comparación rigurosa.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos GGUF FITQ_T2..FITQ_T5 sólo se decodifican en VoltaXceed y sus forks; `llama.cpp` estándar falla con estos tensores.
- Especialización de hardware: la receta está optimizada para Volta (V100); en otras generaciones se ejecuta vía forks "Compatibles" (Ada, Blackwell) sin garantía de rendimiento.
- Multilingüe limitado a inglés, coreano y chino; no se documenta cobertura de español ni otras lenguas.
- La variante "Uncensored" puede alucinar o generar contenido sensible con más frecuencia y no contar con las salvaguardas del modelo original; en producción requiere moderación propia.
- Riesgo de alucinación: no se han evaluado tareas de conocimiento factual, código ni matemáticas; los datos publicados sólo miden fidelidad de la cuantización frente a Q8_0, no la calidad absoluta del modelo base.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones adicionales de uso y redistribución (identificador `other`); hay que revisar el enlace de licencia antes de su uso comercial.
- No se documentan parámetros activos ni ventana de contexto: hay que consultar la model card del modelo base Qwen3.8-Flash-Next para planificar prompts largos.
- El repositorio pesa 113,4 GB y el modelo completo requiere 96 GB de VRAM más 28,80 GB de RAM; el coste de infraestructura es alto pese a la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de la variante sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tiers de la familia FITQ-128: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter MTP: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter DFlash: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Licencia: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw/blob/main/LICENSE
