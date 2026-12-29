# karwin7664/VX-P6-Uncensored-FITQ-5.1bpw

## Resumen

VX-P6-Uncensored-FITQ-5.1bpw es una cuantizacion GGUF de tipo FITQ-128 (Hadamard-trellis, "calibration-free" o sin imatrix) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. El autor es karwin7664 y el modelo se distribuye para su ejecucion nativa con el motor VoltaXceed (y sus forks por arquitectura de GPU: AmpereXceed, HopperXceed, etc.), no con llama.cpp estandar.

Se trata de una variante "uncensored" de un modelo base con arquitectura de mezcla de expertos (MoE, etiqueta `qwen4exp`) de 176.943.899.520 parametros totales segun los metadatos del Hub. El paquete contiene 82,73 GB de shards para GPU cuantizados a 5,26 bits por peso (bpw) mas 28,80 GB de PLE (`IQ4_NL`) residente en RAM, lo que situa el despliegue en el entorno de los 96 GB de VRAM. Incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificacion especulativa, lo que permite acelerar la generacion en GPUs Volta (V100).

Su relevancia actual radica en dos factores: por un lado, demuestra un flujo de cuantizacion que no requiere dataset de calibracion (zero-imatrix) manteniendo una fidelidad cercana a Q8_0 (KL_mean de 0,00623 frente a la referencia Q8_0, con 98,4% de coincidencia de argmax); por otro, ofrece una via de ejecucion para NVIDIA V100 (sm_70), hardware sin tensor cores modernos ni soporte habitual en las pilas de inferencia actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4exp`); transformer derivado de Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (pesos completos del modelo base, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 / FITQ T2..T5 (tipos de tensor GGUF 58..63), `FITQ_T5` en gate/up/down, `Q8_0` sin perdida en proyecciones densas, `BF16` en router, `IQ4_NL` para el PLE; 5,26 bpw efectivos |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF nativo FITQ-128 (shards GPU de 82,73 GB + 28,80 GB de PLE en RAM) + `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero. El modelo base Qwen3.8-Flash-Next se somete primero a un proceso de "uncensoring" (orcarouter) y a una conversion a GGUF y cuantizacion FITQ-128 por parte de karwin7664. La arquitectura subyacente es de mezcla de expertos segun la etiqueta `qwen4exp`, aunque no se detalla el numero de expertos, la relacion de activacion ni la dimension de capas.

La innovacion tecnica es la receta FITQ-128 con cuantizacion trellis sobre transformada de Hadamard y sin calibracion (zero-imatrix): `FITQ_T5` en las matrices gate/up/down, `Q8_0` sin perdida en proyecciones densas y router en `BF16` (SQNR de 27,95 dB). Los tensores se almacenan con los tipos nativos 58..63, que solo decodifica VoltaXceed. El paquete incluye ademas un drafter MTP (`mtp.vxd`) para decodificacion especulativa y es compatible con drafters auxiliares "4+1" (karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3). No se detallan datos de entrenamiento (tokens, composicion, RLHF/DPO) porque el modelo es una cuantizacion de un modelo preexistente.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Compatible con el formato de endpoints del Hub (`endpoints_compatible`).
- Decodificacion especulativa nativa mediante `mtp.vxd` y soporte de drafters auxiliares.
- Multilingue limitado a ingles, coreano y chino.
- Variante "uncensored": se ha eliminado o relajado el filtrado de contenidos del modelo original, aunque no se especifican mecanismos concretos.
- Uso en modo chat y tareas base de generacion; no se documentan tool calling, capacidades de agente ni razonamiento multi-paso.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Generacion de texto en coreano e ingles sobre GPUs V100: el pack esta orientado expresamente a sm_70 (Volta) con 96 GB de VRAM agregados, lo que permite explotar hardware legado de centros de calculo en tareas de inferencia conversacional sin necesidad de equipos modernos.
- Servicio de chat multi-turno en produccion con `endpoints_compatible`: el drafter `mtp.vxd` reduce la latencia en generacion autoregresiva y el batch concurrente (`R=8`) alcanza 81,09 tok/s en configuracion 5x V100-16GB con PP-5 y offload parcial en RAM.
- Filtrar contenido no restringido con requisitos de baja censura: al ser una variante uncensored, encaja en aplicaciones editoriales, creativas o forenses donde el filtrado estricto del modelo base es limitante (con las advertencias legales correspondientes).
- Evaluacion de tecnicas de cuantizacion sin calibracion: la receta FITQ-128 zero-imatrix sirve como referencia para investigar cuantizacion trellis en MoE sin necesidad de dataset de calibracion, verificando KL frente a Q8_0.
- Estimacion controlada de fidelidad: la tabla de KL_mean/KL_med frente a Q8_0 (98,4% de coincidencia de argmax) permite decidir si la perdida de cuantizacion es aceptable para una tarea concreta frente a alternativas IQ4XS/IQ4NL.
- Investigacion sobre decodificacion especulativa MTP: el paquete permite comparar el drafter universal `mtp.vxd` con los drafters externos `vx-p6-ko-dmtp` y `vx-p6-ko-dflash2-gen3` en flujos VoltaXceed.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| KL_mean vs Q8_0 | 0,00623 | Posiciones 307 evaluadas |
| KL_med vs Q8_0 | 0,00006 | Posiciones 307 evaluadas |
| Coincidencia de argmax | 302/307 (98,4%) | Q8_0 |
| SQNR | 27,95 dB | Router / proyecciones |
| `prose_ko_c47` | KL_mean 0,000772, 35/35 argmax exacto | Q8_0 |
| Throughput 5x V100-16GB (PP-5, offload ligero en RAM) | 81,09 tok/s con batch concurrente R=8 | V100-16GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno de 96 GB agregados segun el autor (6x V100-16GB, 3x/4x V100-32GB o 5x V100-16GB con offload ligero en RAM).
- GPUs recomendadas: NVIDIA V100 (16 GB o 32 GB); el ecosistema Xceed cubre sm_61..sm_121a con forks nativos para Ampere (A100, RTX 30), Turing (T4, 2080 Ti), Hopper (H100, H200), Ada (RTX 40, L40S) y Blackwell (B200, RTX 50).
- GPU de consumo: el paquete completo de 113,4 GB no cabe en una unica GPU consumer; para single-GPU consumer existe la variante compatible con llama.cpp `karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Motores de despliegue: VoltaXceed (v0.1.8 o superior, rama `feat/qfn-fitq-2p5-4p5`) y los forks de arquitectura del ecosistema CUDAXceed; llama.cpp estandar no soporta los tipos FITQ-128.
- Latencia y throughput: el autor reporta 81,09 tok/s en 5x V100-16GB con batch R=8.
- Almacenamiento: tamano de repo de 113,4 GB; descargas en el Hub: 2.474.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Motor | Licencia | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-5.1bpw | 176.943.899.520 (MoE) | FITQ-128 5,26 bpw | VoltaXceed (tipos 58..63) | qwen-community-1.0 | Incluye `mtp.vxd` |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | IQ4_XS / IQ4_NL | llama.cpp estandar | no disponible | Alternativa compatible con llama.cpp |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Base "uncensored" usada como origen |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | GGUF generico | llama.cpp | no disponible | Base GGUF de la cadena |

## Limitaciones y advertencias

- Compatibilidad de motor restringida: los tipos FITQ-128 (58..63) solo los decodifica VoltaXceed y forks del ecosistema; no funciona con llama.cpp, vLLM o TGI estandar.
- Requiere VRAM elevada (entorno a 96 GB) o configuraciones multi-GPU con offload en RAM, lo que complica despliegues de bajo coste.
- Al ser una variante "uncensored" no se documenta el efecto sobre sesgos y contenido sensible; el operador asume la responsabilidad sobre la salida.
- La licencia qwen-community-1.0 no es una licencia open-source estandar; conviene revisar el termino concreto del LICENSE antes de uso comercial.
- El modelo base y la cadena de cuantizacion son de terceros, y las cifras de KL/SQNR se limitan a 307 posiciones de evaluacion, sin benchmarks de tareas estandar.
- Riesgo de alucinacion no cuantificado en la documentacion; el modelo no dispone de mecanismos de verificacion de hechos documentados.
- No se detallan parametros activos (MoE), ventana de contexto ni datos de entrenamiento, lo que impide dimensionar tareas con requisitos de contexto largo o estimar costes por token.
- Idiomas limitados a en, ko y zh; no hay soporte documentado para castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Base GGUF: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter `vx-p6-ko-dmtp`: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter `vx-p6-ko-dflash2-gen3`: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Forks: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- X (Twitter) del proyecto: https://x.com/CudaXceed
