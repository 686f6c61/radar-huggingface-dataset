# karwin7664/VX-Llama-3.3-70B-Instruct-VTQ

## Resumen

VX-Llama-3.3-70B-Instruct-VTQ es una conversión cuantizada en formato GGUF del modelo Llama-3.3-70B-Instruct, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed / VoltaXceed-Dense. Incluye pesos nativos para el motor de inferencia `vxd` (VoltaXceed-Dense) y se distribuye junto con un borrador (*drafter*) Llama-3.2-1B-Instruct para decodificación especulativa, lo que permite ejecutar el modelo en GPUs de 32 GB (V100 o RTX 5090) con la totalidad de los pesos en VRAM.

El artefacto resuelve el problema de ejecutar un modelo denso de 70B parámetros en hardware con memoria limitada mediante cuantización vectorial/lattice VTQ (libre de calibración, formato GGUF v3), manteniendo verificación especulativa sin pérdida. Se publican dos variantes de precisión (VTQ_T3 de 26,63 GiB y VTQ_T4 de 33,89 GiB) más el borrador de 615 MiB.

Su relevancia radica en que demuestra throughput de 63,35 tok/s en una V100 32 GB (frente a 15,46 tok/s en modo autorregresivo puro) mediante decodificación especulativa, con verificación de integridad SHA-256 en hardware físico. Es un proyecto de nicho comunitario, no un lanzamiento oficial de Meta, y depende de un toolchain propio no estándar (CUDAXceed / VoltaXceed-Dense).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama-3.3-70B-Instruct) con cuantización VTQ; formato GGUF v3 |
| Parametros totales | 70B (heredados del modelo base; recuento sin verificar por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (no declarada en la model card; el modelo base Llama-3.3-70B-Instruct soporta 128K) |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + Attn T3P5 + Head T4) y VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles (se verifican generaciones coherentes en inglés y coreano) |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (pensado para motores CUDAXceed / VoltaXceed-Dense) |

## Arquitectura y entrenamiento

La base es Llama-3.3-70B-Instruct, un transformer denso decodificador de 70B parámetros desarrollado por Meta. Esta ficha no aporta detalles adicionales de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO); esa información corresponde a la model card oficial de Llama-3.3-70B-Instruct, no incluida aquí.

La contribución del autor es la cuantización VTQ 1.0 (calibration-free, vector/lattice, GGUF v3) convertida directamente desde `unsloth/Llama-3.3-70B-Instruct`. La innovación destacable es la decodificación especulativa con un borrador Llama-3.2-1B-Instruct empaquetado, con verificación sin pérdida (expansión esperada E[τ] = 6,89 en el conjunto sparkDash EN Structured). Todos los artefactos se validan en GPU física con sumas SHA-256 en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto y razonamiento en inglés, heredados de Llama-3.3-70B-Instruct (verificado también en coreano).
- Generación de código (conjuntos de prueba EN Code referenciados en la card).
- Respuestas estructuradas (conjunto EN Structured 1→200).
- Decodificación especulativa con borrador Llama-3.2-1B-Instruct (verificación sin pérdida).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, matemáticas o capacidades multilingües detalladas: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en GPU de 32 GB: la variante VTQ_T3 (26,63 GiB) cabe al 100 % en VRAM en una V100 32 GB o RTX 5090 32 GB, permitiendo ejecutar un modelo de 70B en hardware de una sola tarjeta.
- Aceleración en producción con decodificación especulativa: usar el borrador Llama-3.2-1B adjunto para pasar de 15,46 a 63,35 tok/s en V100 con verificación sin pérdida, adecuado para cargas interactivas.
- Despliegue en V100/Titan V (Volta): VoltaXceed-Dense está optimizado para `sm_70`, cubriendo hardware Volta sin kernels estándar de librerías más modernas.
- Despliegue en A6000/A100 con VTQ_T4: la variante de 33,89 GiB encaja en 48–80 GB VRAM para mayor calidad (SQNR 22,3 dB) en tareas sensibles a la precisión.
- Generación de código y respuestas estructuradas: con conjuntos de prueba EN Code y EN Structured verificados, apto para pipelines que exigen salida formateada.
- Evaluación cuantitativa de cuantización: integración con el cuantizador VTQ y comparativas SQNR para estudios de compromiso calidad/memoria.
- Inferencia multi-idioma con coreano e inglés verificado, para despliegues bilingües.

## Benchmarks y rendimiento

Resultados verificados en silicio físico (sparkDash EN + sparkDash-KO, mejor de 3):

| Configuración | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---:|---:|---|
| V100 32GB · VTQ_T3 (AR puro) | sparkDash EN Code | 0,0 | 15,46 | E[τ]=1,00; 100 % en VRAM |
| V100 32GB · VTQ_T3 + Llama-3.2-1B | sparkDash EN Structured (1→200) | 0,0 | 63,35 | E[τ]=6,89; sin pérdida |

No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible; los datos disponibles son de throughput y calidad de especulación.

## Requisitos de hardware

- VRAM para VTQ_T3: 26,63 GiB; recomendada V100 32 GB o RTX 5090 32 GB (100 % en VRAM con borrador).
- VRAM para VTQ_T4: 33,89 GiB; recomendada A6000 48 GB o A100 80 GB (ejecución completa), o modo híbrido 3-way en 32 GB.
- Borrador Llama-3.2-1B-Instruct: 615 MiB.
- GPU soportadas por familia: Volta (V100/Titan V), Turing (T4, RTX 6000/8000, 2080 Ti), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100/H200/GH200), Blackwell (B200, RTX 50). Todas las familias indican compatibilidad.
- Motores de despliegue: CUDAXceed (hub unificado) o forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, etc.); cuantizador VTQ. No se indica compatibilidad con vLLM, TGI, Ollama o llama.cpp estándar.
- Latencia/throughput: 15,46 tok/s en AR puro y 63,35 tok/s con especulación en V100 32 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-Llama-3.3-70B-Instruct-VTQ | 70B denso, VTQ (26,63 / 33,89 GiB) | No disponible | llama3.3 | Hugging Face (comunidad) |
| Llama-3.3-70B-Instruct (original) | 70B denso, FP16 (~140 GB) | 128K | llama3.3 | Meta / Hugging Face oficial |
| unsloth/Llama-3.3-70B-Instruct | 70B denso, FP16/BF16 | 128K | llama3.3 | Hugging Face |
| Llama-3.2-1B-Instruct (borrador) | 1B denso | No disponible | llama3.2 | Hugging Face |

La ventaja de la variante VTQ es la reducción de huella (~26–34 GiB frente a ~140 GB en FP16) y la compatibilidad con toolchains CUDAXceed; la desventaja es la dependencia de motores no estándar y la ausencia de benchmarks de calidad (MMLU, HumanEval).

## Limitaciones y advertencias

- El recuento de parámetros de 70B procede del modelo base; el autor advierte de que el recuento no está verificado y no debe inferirse tamaño de VRAM a partir de él.
- Dependencia de toolchains propios (CUDAXceed, VoltaXceed-Dense, VTQ); no se documenta compatibilidad con motores de inferencia estándar como vLLM, Ollama o llama.cpp.
- No se declaran idiomas soportados ni longitud de contexto en la ficha; la ventana efectiva depende del motor CUDAXceed y del modelo base, no documentados aquí.
- Los benchmarks cubren únicamente throughput y calidad de especulación; no hay datos de precisión (MMLU, HumanEval, GSM8K), por lo que no se puede cuantificar la pérdida de calidad frente al modelo original.
- La licencia llama3.3 impone restricciones de uso comercial y de redistribución de la Llama 3.3 Community License; es responsabilidad del usuario revisarla.
- Existe riesgo de alucinación heredado del modelo base (Llama-3.3-70B-Instruct), no mitigado ni evaluado específicamente en esta conversión.
- El proyecto es comunitario (autor karwin7664), con 0 likes y 2045 descargas; menor garantía de soporte que un lanzamiento oficial.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Llama-3.3-70B-Instruct-VTQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Borrador especulativo: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Configuración GPU y simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
