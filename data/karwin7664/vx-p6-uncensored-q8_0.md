# karwin7664/VX-P6-Uncensored-Q8_0

## Resumen

VX-P6-Uncensored-Q8_0 es una cuantizacion GGUF en 8 bits (8,50 bpw) de Qwen3.8-Flash-Next en su variante sin censura, publicada por el autor karwin7664 y empaquetada para la familia de motores de inferencia VoltaXceed/CUDAXceed. El modelo base es un transformer MoE de Qwen con 176.943.899.520 parametros totales segun los metadatos del Hub, y esta orientado a GPUs Volta (Tesla V100), aunque mantiene compatibilidad con llama.cpp estandar.

El repositorio ocupa 164,4 GB y separa los pesos densos cuantizados a Q8_0 en siete shards de menos de 20 GB mas un octavo shard con la tabla PLE en IQ4_NL (28,80 GB). Incluye ademas un drafter especulativo de una capa (`mtp.vxd`, 1,89 GB) para decodificacion especulativa con MTP.

Su relevancia radica en el nicho tecnico: permite ejecutar un MoE grande de Qwen en hardware Volta de 16 o 32 GB con velocidades de decodificacion documentadas de 30,60 a 88,14 tok/s, un caso que los backends habituales con kernels optimizados solo para Ampere o superiores no cubren bien. La licencia qwen-community-1.0 impone restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen, `qwen4exp`) con tabla PLE y cabezal MTP |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reportan pruebas de prefill a 4K, 16K y 32K) |
| Tipos de cuantizacion | Q8_0 (8,50 bpw) para pesos densos; IQ4_NL para la tabla PLE; matrices 2D densas en BF16 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF en 8 shards (7 shards Q8_0 de <20 GB + 1 shard IQ4_NL), mas `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen denominada internamente `qwen4exp`, con una tabla PLE (probablemente embedding posicional o de parametros laterales) que el autor separa en un shard independiente cuantizado a IQ4_NL. El proceso de cuantizacion convierte todas las matrices densas 2D que estaban en F32 a BF16 (sin matrices F32 2D residuales) y aplica Q8_0 al resto, lo que reduce el tamano frente al Q8_0 monolítico original de 188,2 GB en unos 25,7 GB. Incluye un drafter especulativo de una capa (`mtp.vxd`, 1,89 GB, huella 5a393b88a1ee86be, 0 discrepancias) que aprovecha el cabezal MTP del modelo base para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo deriva de la rama sin censura de orcarouter sobre Qwen/Qwen3.8-Flash-Next, por lo que el ajuste de seguridad propio de Qwen ha sido retirado o debilitado en esa cadena de derivacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, coreano y chino.
- Razonamiento y generacion de codigo y matematicas como capacidades heredadas del modelo base Qwen (no se documentan resultados especificos).
- Decodificacion especulativa mediante el drafter `mtp.vxd` incluido, compatible con el hub CUDAXceed y sus forks por arquitectura.
- Ejecucion nativa en GPUs Volta (V100, Titan V), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, CMP 170HX, RTX 30), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) a traves de los motores VoltaXceed/TuringXceed/AmpereXceed/AdaXceed/BlackwellXceed.
- Compatibilidad con llama.cpp estandar y compatibilidad con endpoints (tag `endpoints_compatible`).
- Respuestas sin los filtros de rechazo habituales del modelo base (variante "uncensored").
- El autor no documenta soporte explicito de tool calling, agentes, vision ni audio.

## Casos de uso

- Inferencia local en clústeres Volta heredados: con 1x V100-32GB se alcanzan 49,93 tok/s de decodificacion y 494,3 tok/s de prefill a 32K; con 4x V100-16GB en pipeline paralelo, 88,14 tok/s. Es una opcion realista para A100 antiguas o V100 que no tienen kernels optimizados en los backends mainstream.
- Despliegue de servicio HTTP conversacional mediante `vx serve` con `--stages auto`, que expone un endpoint compatible con el ecosistema de servidores de inferencia para integrarlo en aplicaciones de chat.
- Investigacion sobre decodificacion especulativa: el drafter `mtp.vxd` incluido permite comparar velocidad con y sin especulacion sobre el mismo checkpoint GGUF.
- Evaluacion comparativa de cuantizaciones: el reparto Q8_0 + IQ4_NL + BF16 y los shards de menos de 20 GB facilitan pruebas de calidad frente a variantes de menor bit-width de la misma familia (VX-P6-NL3-XXS a 2,96 bpw, VX-P6-NL3-CNY256 a 3,55 bpw).
- Procesamiento de documentos largos en ingles, coreano o chino: las pruebas de prefill a 32K (392,3 a 742,3 tok/s segun configuracion) indican capacidad practica de ingestas largas en una sola GPU.
- Generacion sin filtros de seguridad para investigacion de seguridad y red-teaming, escenario para el que el modelo está explicitamente etiquetado como `uncensored`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas de inferencia sobre Tesla V100 con 12 prompts, 512 tokens de salida, KV en f16 y relajacion 0,30:

| Hardware y topologia | Decodificacion (+ `mtp.vxd`) | Prefill S4 (`pf_hi`) |
|---|---:|---:|
| 4x V100-16GB (PP-4, PCIe x8, 877,5 MHz) | 88,14 tok/s | 742,3 tok/s a 32K |
| 4x V100-16GB NVLink (Gen3 x16, 1.053 MHz) | 78,69 tok/s | 206,2 tok/s a 4K / 376,8 tok/s a 16K |
| 1x V100-32GB (PCIe x16, 877,5 MHz) | 49,93 tok/s | 494,3 tok/s a 32K |
| 1x V100-16GB (PCIe x8, 877,5 MHz) | 30,60 tok/s | 392,3 tok/s a 32K |

## Requisitos de hardware

- Huella en disco y memoria: 164,4 GB en total, con 7 shards Q8_0 de menos de 20 GB mas un shard PLE IQ4_NL de 28,80 GB. El autor indica que la tabla PLE reside en RAM (28,80 GB) y el resto en GPU.
- VRAM estimada: la configuracion minima documentada es 4x V100-16GB (64 GB de VRAM agregada) o 1x V100-32GB; con 1x V100-16GB funciona pero requiere offload y rinde a 30,60 tok/s.
- GPUs objetivo: V100, Titan V (Volta); T4, 2080 Ti, Quadro RTX 6000/8000 (Turing); A100, RTX 30 (Ampere); RTX 40, L40S, RTX 6000 Ada (Ada); B200, RTX PRO 6000, RTX 50, DGX Spark (Blackwell).
- No cabe en GPUs de consumo con menos de 16 GB de VRAM. Con 16 GB solo es viable en V100-16GB con offload AVX2 documentado (4,06 GB/s/core).
- Opciones de despliegue: VoltaXceed (`vx chat` / `vx serve`), el hub CUDAXceed y sus forks por arquitectura, y llama.cpp estandar.
- Latencia y throughput: los valores de la tabla de benchmarks anteriores; no hay datos para GPUs Ampere, Ada o Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-Q8_0 | 176,94 B | Q8_0 + IQ4_NL PLE, 164,4 GB | no disponible | qwen-community-1.0 | Hugging Face, 458 descargas |
| VX-P6-Uncensored-NL3-XXS | no disponible | 2,96 bpw, 46,5 GB GPU + 28,8 GB PLE | no disponible | no disponible | Hugging Face (familia del mismo autor) |
| VX-P6-Uncensored-NL3-CNY256 | no disponible | 3,55 bpw, 55,5 GB GPU + 28,8 GB PLE | no disponible | no disponible | Hugging Face (familia del mismo autor) |
| Qwen3.8-Flash-Next (base) | no disponible | pesos originales | no disponible | qwen-community-1.0 | Hugging Face (Qwen) |

Las variantes NL3-XXS y NL3-CNY256 del mismo autor sacrifican precision para caber en 48 y 64 GB de VRAM, con velocidades reportadas superiores (hasta 272,70 tok/s en 4x y 318,64 tok/s, respectivamente). La variante Q8_0 prioriza fidelidad numerica frente a velocidad y huella.

## Limitaciones y advertencias

- El modelo es una variante sin censura: ha eliminado los filtros de rechazo del modelo base, por lo que puede producir contenido sensible o danino; no es apto para despliegues orientados al publico sin moderacion externa.
- Solo cubre ingles, coreano y chino; no hay soporte documentado de espanol.
- La licencia qwen-community-1.0 es de tipo "community" con restricciones; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K), por lo que no hay evidencia publica del impacto de la cuantizacion ni del ajuste sin censura sobre el rendimiento.
- Los datos de rendimiento solo cubren Tesla V100; no hay mediciones en Ampere, Ada ni Blackwell.
- La tabla PLE de 28,80 GB debe residir en RAM, lo que exige al menos 32 GB de memoria del sistema ademas de la VRAM.
- La decodificacion especulativa depende del drafter `mtp.vxd` incluido; su huella debe coincidir con el checkpoint (5a393b88a1ee86be) para funcionar.
- Riesgo de alucinacion no cuantificado; el modelo es de generacion de texto y no dispone de tool calling documentado.
- El autor principal del repositorio (karwin7664) publica bajo un ecosistema propio (CUDAXceed/VoltaXceed) con 0 likes y 458 descargas; la madurez del soporte de terceros es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura de origen: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de origen: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Configurador y simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Variante compacta NL3-XXS: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante NL3-CNY256: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
