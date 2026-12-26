# karwin7664/VX-P6-Uncensored-FITQ-3.4bpw

## Resumen

VX-P6-Uncensored-FITQ-3.4bpw es una cuantización GGUF nativa del tipo FITQ-128 (Hadamard-trellis) de `orcarouter/Qwen3.8-Flash-Next-Uncensored`, un modelo Mixture-of-Experts derivado de `Qwen/Qwen3.8-Flash-Next`. Lo publica el usuario `karwin7664` y está pensado específicamente para el motor de inferencia VoltaXceed (arquitectura Volta, es decir, GPU V100 y Titan V), con soporte para decodificación especulativa mediante un drafter `mtp.vxd` incluido.

La variante ocupa 55,04 GB en shards de GPU a 3,50 bits por peso, más 28,80 GB de proyecciones PLE (probablemente embedding/lm-head) en `IQ4_NL` residentes en RAM, y está calibrada sin imatrix (zero-imatrix). Su objetivo declarado es ofrecer una calidad próxima a `Q8_0` en hardware Volta de 64 GB de VRAM agregada (por ejemplo, 4× V100 de 16 GB o 2× V100 de 32 GB), con soporte de contexto de 128K en KV f16 sobre 4× 16 GB según el autor.

Es relevante porque combina tres elementos poco habituales en el ecosistema abierto: cuantización trellis con tipos de tensor GGUF propios (`FITQ_T2..T5`, IDs 58-63), un formato `mtp.vxd` para drafting especulativo, y una versión "uncensored" del modelo base. El límite importante es que esos tipos de tensor no los decodifica el `llama.cpp` estándar: exigen VoltaXceed u otro fork del ecosistema CUDAXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer; familia `qwen4exp`, según tags del repo |
| Parametros totales | 176.943.899.520 (≈176,9 B, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K en KV f16 sobre 4× V100-16GB según el autor; contexto nativo formal no disponible |
| Tipos de cuantizacion | FITQ-128 (`FITQ_T3` en gate/up, `FITQ_T3P5` en down, 3,50 bpw), `Q8_0` lossless en proyecciones densas, `BF16` en router, `IQ4_NL` en PLE |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | `qwen-community-1.0` (campo `license: other`) |
| Formato de pesos | GGUF con tipos de tensor nativos FITQ; shards de GPU + fichero `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.8-Flash-Next`, del que el repo indica arquitectura MoE dentro de la familia que el autor etiqueta como `qwen4exp`, con capacidades de speculative decoding y MTP (multi-token prediction). El paquete publicado es una receta de cuantización, no un entrenamiento nuevo: las capas gate y up se cuantizan con `FITQ_T3` y las capas down con `FITQ_T3P5`, habiendo adoptado el autor esas etiquetas como equivalentes a un 3,50 bpw aproximado; las proyecciones densas se conservan en `Q8_0` sin pérdida y el router en `BF16`. Los SQNR reportados son de 15,87 dB y 19,18 dB para las dos configuraciones FITQ.

La innovación técnica es la cuantización Hadamard-trellis FITQ-128 sin calibración (zero-imatrix): no depende de un matriz de importancia de calibración, lo que simplifica la reproducción. Se acompaña de un drafter universal `mtp.vxd` de 1,89 GB, y el autor declara compatibilidad con drafters auxiliares "4+1" (`vx-p6-ko-dmtp` y `vx-p6-ko-dflash2-gen3`). No se dan en la información disponible datos de número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO, porque el modelo base completo no se ha documentado aquí.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y código (el autor reporta una métrica `struct_en` de 215,4 en decodificación con drafter auxiliar, pero no se define ni se dan resultados de benchmarks estándar).
- Decodificación especulativa nativa: drafter `mtp.vxd` incluido; soporta modos `--no-relax` (strict) y `--relax 0.30`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponible en la información proporcionada.
- "Uncensored": variante del modelo base con censura reducida (según la ruta `Qwen3.8-Flash-Next-Uncensored`).

## Casos de uso

- Investigación sobre cuantización trellis: permite evaluar en producción la receta FITQ-128 sin calibración, comparando `KL_mean` y `KL_med` violación a violación frente a referencias `Q8_0` o imatrix.
- Repurposing de clústeres Volta: instituciones que aún tienen V100 de 16 o 32 GB pueden desplegar un modelo de ~177 B con MoE y contexto de 128K, frente a la imposibilidad de cargarlo en BF16.
- Decodificación especulativa sobre GPU heredadas: el drafter incluido `mtp.vxd` y los drafters "4+1" permiten estudiar el beneficio de especulación en Volta con motores propios, donde Tensor Core f16 es el cuello de botella.
- Servicio conversacional multilingüe (en/ko/zh): el modelo cubre tres idiomas y admite conversación multi-turno; encaja en backends con presupuestos de memoria divididos entre GPU y RAM.
- Investigación sobre modelos alineados y no alineados: al ser una variante "uncensored", sirve para estudios comparativos de refusal rate frente a la versión oficial, siempre que la licencia lo permita.
- Generación de código en entornos de desarrollo: los tags incluyen código y el autor reporta métricas `code` en sus benchmarks de decodificación, aunque sin valores publicados en esta información.
- Validación de infraestructura CUDA: útil para probar los kernels `sm_70` de VoltaXceed/CUDAXceed y las rutas de ejecución portables descritas en `src/arch/execution_tier.h`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (referencia 307 posiciones) | 0,01124 |
| KL_med vs Q8_0 | 0,00029 |
| Coincidencia de argmax | 303/307 (98,7 %) |
| Comparación con imatrix NL3-CNY256 (300K) | KL_mean 2,48× menor; KL_med 3,93× menor |
| Comparación con T4-IQ4XS (70,6 GB) | 98,0 % argmax frente a 98,7 %, con 15,5 GB menos de VRAM |
| SQNR router BF16 | 15,87 / 19,18 dB |

Rendimiento declarado en 4× V100-16GB NVLink (`0 misses`; GPU 2 a 877 MHz, GPUs 1/3/4/5 a 1.053 MHz), decodificación con 512 tokens y 4 dominios:

| Modo | tok/s |
|---|---|
| Sin MTP | 103,5 |
| MTP nativo strict (`--no-relax`) | 156,97 |
| MTP nativo relax (`--relax 0.30`) | 168,99 |
| Auxiliar 4+1 `vx-p6-ko-dmtp` strict | 156,51 |
| Auxiliar 4+1 `vx-p6-ko-dmtp` relax | 180,11 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: alrededor de 64 GB agregados según el autor; el núcleo de la cuantización son 55,04 GB de shards en GPU más 28,80 GB de PLE `IQ4_NL` en RAM.
- Configuraciones objetivo declaradas: 4× V100-16GB, reparto 16+16+32 GB y 2× V100-32GB. Con 4× 16 GB se soporta KV en f16 hasta 128K según la documentación.
- GPU compatibles: familia Volta (V100, Titan V) como objetivo principal; el ecosistema CUDAXceed ofrece forks para Turing, Ampere, Ada Lovelace y Blackwell, con distintos niveles de soporte.
- No cabe en GPU de consumo: un modelo de 176,9 B con 55 GB en shards excede cualquier tarjeta consumer actual (24 GB en RTX 4090 o 32 GB en RTX 5090); entraría solo en configuraciones multi-GPU o con offload a RAM.
- Despliegue: VoltaXceed (rama `feat/qfn-fitq-2p5-4p5`, versión >= 0.1.8) o el hub CUDAXceed. **No es compatible con `llama.cpp` estándar** porque los tipos de tensor FITQ (58-63) no están soportados; el autor remite a `VX-P6-Uncensored-T4-IQ4XS-IQ4NL` para un nivel compatible con `llama.cpp`.
- Latencia y throughput: 103,5 tok/s sin MTP hasta 180,11 tok/s con drafter auxiliar relax en 4× V100-16GB, según las cifras del autor. No se dan datos de latencia de primera token ni de throughput en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Formato / motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.4bpw | ≈176,9 B (MoE) | 128K f16 (4× V100-16GB) | KL_mean 0,01124; argmax 98,7 %; 157-180 tok/s en V100 4×16 | qwen-community-1.0 | GGUF FITQ; solo VoltaXceed/CUDAXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ≈176,9 B | no disponible | argmax 98,0 % (70,6 GB) | qwen-community-1.0 | GGUF estándar; compatible con llama.cpp |
| Qwen/Qwen3.8-Flash-Next (base) | ≈176,9 B (según metadatos del repo) | no disponible | referencia completa | qwen-community-1.0 | pesos originales, formato no disponible en esta ficha |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | ≈176,9 B | no disponible | cuantizaciones GGUF estándar (GGUF genérico) | qwen-community-1.0 | GGUF estándar |

La comparación directa con otras cuantizaciones de la misma familia indica que la FITQ-3.4bpw gana en ratio calidad/VRAM (0,01124 de KL frente a 0,02789 del imatrix de 300K) pero pierde portabilidad del motor: depende de un runtime fork del ecosistema CUDAXceed. Para la cuantización GGUF estándar, el mismo autor ofrece la variante T4-IQ4XS-IQ4NL.

## Limitaciones y advertencias

- Dependencia total de motor: los tipos de tensor FITQ-128 (IDs 58-63) no los entiende `llama.cpp` estándar ni, previsiblemente, vLLM, TGI u Ollama. Hay que usar VoltaXceed o CUDAXceed con una versión concreta (>= 0.1.8, rama `feat/qfn-fitq-2p5-4p5`).
- Es una cuantización agresiva de un modelo de ~177 B: aunque el `KL_mean` es bajo, el techo de calidad está acotado por la cuantización y no es equivalente a usar los pesos BF16 o FP8 originales. En tareas sensibles a errores de baja probabilidad (razonamiento largo, código) conviene validar con evaluaciones propias.
- Presupuesto de memoria dividido: los 28,80 GB de PLE en `IQ4_NL` residen en RAM, así que el rendimiento depende también del ancho de banda de la CPU y del bus PCIe/NVLink entre nodos.
- Benchmarks del autor realizados en un hardware concreto (V100 con relojes variables: 877 MHz en GPU 2 frente a 1.053 MHz en las demás), por lo que las cifras de tok/s son difíciles de reproducir fuera de esa configuración exacta.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de sesgo del modelo. Al ser una variante "uncensored", la tasa de rechazo de contenido sensible es presumiblemente menor, lo que implica mayores riesgos de contenidos inapropiados o inseguros en producción.
- Riesgo de contenido: la calificación "uncensored" implica que el modelo puede producir contenido no filtrado; conviene añadir guardarraíles externos en aplicaciones de cara a usuario.
- Idiomas: solo se declaran inglés, coreano y chino; el castellano no está entre los idiomas soportados.
- Licencia `qwen-community-1.0` (campo `license: other`): hay que revisar los términos de la licencia Qwen Community antes de usar el modelo comercialmente; no se detallan aquí las restricciones.
- No hay datos sobre soporte de tool calling, agentes, ventana de contexto oficial del modelo base ni número de parámetros activos; todo ello queda como no disponible en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizaciones GGUF estándar: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Drafter auxiliar 4+1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 4+1 (dflash2 gen3): https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta de cuantización FITQ-Volta: https://github.com/wjsghk7664/fitq-Volta
- Forks de arquitectura (AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed): https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/BlackwellXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Debates y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
