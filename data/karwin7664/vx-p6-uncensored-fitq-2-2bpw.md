# karwin7664/VX-P6-Uncensored-FITQ-2.2bpw

## Resumen

VX-P6-Uncensored-FITQ-2.2bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibración ni imatrix) de orcarouter/Qwen3.8-Flash-Next-Uncensored, un modelo MoE derivado de Qwen/Qwen3.8-Flash-Next con los filtros de rechazo eliminados. Lo publica el usuario karwin7664 dentro de su ecosistema VoltaXceed, orientado a ejecutar modelos MoE en GPUs NVIDIA Volta (V100) con tipos de tensor propios.

El paquete pesa 68,1 GB en el Hub: 37,43 GB de shards FITQ-128 a 2,38 bpw efectivos para el núcleo MoE, más 28,80 GB de embeddings PLE en IQ4_NL residentes en RAM. Los metadatos del Hub declaran 176.943.899.520 parámetros totales (unos 177 millardos), lo que lo sitúa en la categoría de MoE de gran tamaño con activación dispersa.

Es relevante ahora porque demuestra una vía de cuantización agresiva (por debajo de 2,5 bits por peso en las proyecciones MoE) con pérdida medida frente a Q8_0 (KL_mean 0,03682 sobre 307 posiciones) y con decodificación especulativa MTP nativa, lo que permite alcanzar 126-139 tok/s en tres V100 de 16 GB. La contrapartida es que exige un motor de inferencia específico (VoltaXceed), ya que llama.cpp estándar no decodifica los tipos FITQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next, etiqueta qwen4exp) con soporte MTP para decodificación especulativa |
| Parametros totales | 176.943.899.520 (~177 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2 en gate/up/down), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL en embeddings PLE |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-1.0 (campo license: other) |
| Formato de pesos | GGUF con tipos de tensor propietarios FITQ_T2..FITQ_T5 (ids 58..63), más drafter mtp.vxd |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen/Qwen3.8-Flash-Next a través de dos pasos intermedios: orcarouter/Qwen3.8-Flash-Next-Uncensored (eliminación de rechazos) y mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF. Sobre esa base, el autor aplica una cuantización FITQ-128 de trellis con transformada de Hadamard que no requiere calibración ni matriz de importancia (zero-imatrix). El router se mantiene en BF16 y las proyecciones densas en Q8_0, de modo que la pérdida se concentra en las matrices de los expertos (gate, up, down).

El paquete incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa, compatible además con drafters auxiliares "4+1" del mismo autor (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el ajuste posterior a la eliminación de censura.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento de varios pasos y soporte de modo de pensamiento mediante etiquetas think (heredado de la familia Qwen3).
- Generación de código y matemáticas (capacidades declaradas por la familia base; sin benchmarks publicados en la información disponible).
- Sin filtros de rechazo (variante Uncensored), lo que amplía el rango de respuestas aceptadas.
- Decodificación especulativa nativa mediante MTP, con modos strict y relax.
- Compatible con endpoints de tipo conversacional (tag endpoints_compatible).
- No se declaran capacidades de visión ni de audio.
- Soporte de tool calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 177 B en hardware Volta: con tres V100-16GB (48 GB) y el drafter MTP se obtienen 126-139 tok/s, lo que convierte a este checkpoint en una alternativa para reutilizar clústeres de V100 en lugar de A100/H100.
- Investigación sobre cuantización extrema: el par KL_mean 0,03682 y argmax 95,4 % frente a Q8_0 permite comparar recetas de bits bajos (FITQ-128 frente a imatrix de 300K, con 9 GB menos de huella).
- Evaluación de robustez de modelos sin censura: útil para estudiar cómo afecta la eliminación de rechazos a sesgos y tasas de alucinación antes de desplegar variantes alineadas.
- Asistentes conversacionales multilingües en inglés, coreano y chino: la ventana de contexto no está documentada, por lo que conviene medirla empíricamente antes de usar历史的 largos.
- Generación de código en pipelines internos: el modelo puede servir como generador de borradores o revisor, siempre que el motor de inferencia elegido exponga una API compatible con OpenAI.
- Benchmarking de motores: comparar VoltaXceed frente a forks por arquitectura (AmpereXceed, HopperXceed, BlackwellXceed) usando el mismo checkpoint y el mismo drafter mtp.vxd.
- Despliegue con offload a RAM: el diseño separa 37,43 GB en VRAM y 28,80 GB de PLE en RAM, lo que permite configuraciones 16+32 GB o 1x/2x con offload en máquinas con poca VRAM.

## Benchmarks y rendimiento

Datos verificados por el autor frente a una referencia Q8_0 de 307 posiciones:

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 | 0,03682 |
| KL_med vs Q8_0 | 0,00261 |
| Coincidencia argmax | 293/307 (95,4 %) |
| Throughput sin MTP (3x V100-16GB, PP-3, 1053 MHz) | 68,39 tok/s |
| Throughput con MTP strict (--no-relax) | 126,30 tok/s |
| Throughput con MTP relax (--relax 0,30) | 139,71 tok/s |
| Tamaño frente a baseline imatrix 300K | 9 GB menor |
| SQNR del router BF16 | 10,48 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM objetivo: 48 GB (tres V100-16GB con más de 10 GB de margen para KV, o configuración 16+32 GB).
- Alternativa con offload: 1x o 2x GPU con parte del modelo en RAM; los 28,80 GB de PLE en IQ4_NL están pensados para residir en memoria del sistema.
- GPU recomendadas por el autor: V100 y Titan V (VoltaXceed, sm_70); también hay forks para Ampere, Turing, Hopper, Ada y Blackwell con distintos niveles de soporte.
- GPU de consumo: no hay datos de ejecución en RTX 4090 ni en GPUs de menos de 24 GB; el tamaño del paquete (68,1 GB) descarta en la práctica su ejecución completa en una consumer GPU sin offload.
- Motores de despliegue: VoltaXceed (nativo para este checkpoint) y los forks CUDAXceed por arquitectura. llama.cpp estándar no soporta los tipos FITQ_T2..FITQ_T5; para esa vía existe el tier T4-IQ4XS-IQ4NL del mismo autor.
- Latencia y throughput: 68,39 tok/s sin MTP, 126,30 tok/s con MTP strict y 139,71 tok/s con relax en 3x V100-16GB a 1053 MHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.2bpw | ~177 B (MoE) | No disponible | FITQ-128 (2,38 bpw) | qwen-community-1.0 | VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | Base equivalente | No disponible | IQ4_XS + IQ4_NL | qwen-community-1.0 | llama.cpp |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | Base equivalente | No disponible | Sin cuantizar | No disponible | Genérico |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | Base equivalente | No disponible | GGUF estándar | No disponible | llama.cpp |

No hay datos de rendimiento comparativos entre estas variantes en la información disponible, salvo la ventaja de 9 GB frente al baseline imatrix 300K.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor FITQ (ids 58..63) solo los decodifica VoltaXceed; usar llama.cpp estándar, vLLM o TGI con este repo no funcionará sin reconvertir.
- Modelo sin censura: la eliminación de rechazos puede aumentar la probabilidad de respuestas dañinas o sesgadas; no se documentan evaluaciones de seguridad.
- Riesgo de alucinación: no se publican benchmarks de veracidad; además, la cuantización a 2,38 bpw introduce pérdida medible (KL_mean 0,03682) frente a Q8_0.
- Idiomas limitados a inglés, coreano y chino; el español no está declarado oficialmente.
- Longitud de contexto no documentada: hay que validarla antes de usos con contextos largos.
- Licencia qwen-community-1.0 (campo license: other): conviene revisar las condiciones de uso comercial y las obligaciones de atribución antes de producción.
- Dependencia del ecosistema del autor (CUDAXceed y sus forks): la disponibilidad a largo plazo y el soporte comunitario de esos motores son limitados.
- El drafter MTP y los drafters auxiliares son específicos de esta familia; sustituirlos por otros puede degradar el throughput especulativo.
- Sin datos de latencia en configuraciones distintas de 3x V100-16GB.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Motor principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
