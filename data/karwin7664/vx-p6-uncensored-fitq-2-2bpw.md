# karwin7664/VX-P6-Uncensored-FITQ-2.2bpw

## Resumen

VX-P6-Uncensored-FITQ-2.2bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibración ni imatrix) del modelo Qwen3.8-Flash-Next en su variante «uncensored» publicada por el usuario orcarouter. Lo distribuye karwin7664 y está pensado específicamente para el motor de inferencia VoltaXceed, un fork de CUDAXceed orientado a GPUs Volta (V100, Titan V). El modelo original es un transformer de tipo MoE con 176.943.899.520 parámetros totales según los metadatos del Hub.

La cuantización reduce el núcleo en GPU a unos 37,43 GB a 2,38 bits por peso, complementados por 28,80 GB de PLE (proyecciones de embedding) residentes en RAM en formato IQ4_NL. El paquete incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificación especulativa, así que el objetivo de hardware declarado es de 48 GB de VRAM (por ejemplo, 3× V100 de 16 GB con holgura de KV de más de 10 GB).

Su relevancia ahora es doble: por un lado, permite ejecutar un MoE de 177.000 millones de parámetros en hardware Volta, que normalmente queda fuera de las compilaciones modernas de kernels para MoE; por otro, demuestra el formato FITQ-128 como alternativa de cuantización sub-3 bits. La contrapartida es que no es compatible con llama.cpp estándar y solo funciona con los motores de la familia Xceed.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `moe`, `qwen4exp`), cuantización FITQ-128 |
| Parámetros totales | 176.943.899.520 (~177.000 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ-128 (FITQ_T2 en gate/up/down), Q8_0 en proyecciones densas y en embedding/head, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | Inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (tipos de tensor FITQ_T2..FITQ_T5, identificadores 58..63) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura MoE de 176.943.899.520 parámetros totales. La variante distribuida aquí es una cuantización del checkpoint «uncensored» de orcarouter, que a su vez parte de Qwen/Qwen3.8-Flash-Next. La receta de cuantización es FITQ_T2 aplicada a las proyecciones `gate`, `up` y `down`, con proyecciones densas en Q8_0 sin pérdida, router en BF16 (SQNR declarado de 10,48 dB) y los tensores PLE en IQ4_NL alojados en RAM. La cuantización es «calibration-free» y no utiliza imatrix, lo que simplifica el proceso de conversión.

Se incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificación especulativa (MTP), además de compatibilidad con drafters auxiliares «4+1» publicados por el mismo autor. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, tampoco en la model card proporcionada; la etiqueta «uncensored» sugiere que se ha trabajado sobre las capas de rechazo del checkpoint original, pero no se documenta el método.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código (capacidades heredadas de Qwen3.8-Flash-Next; sin detalle en la model card).
- Decodificación especulativa mediante drafter MTP incluido (`mtp.vxd`) o drafters auxiliares compatibles.
- Comportamiento «uncensored»: el checkpoint de origen ha sido ajustado para reducir rechazos, según la nomenclatura de la variante de orcarouter.
- Soporte multilingüe limitado a en/ko/zh según los metadatos.
- No se documentan tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia de un MoE de 177.000 millones de parámetros en GPUs Volta: el formato FITQ_T2..T5 está implementado de forma nativa en VoltaXceed (`sm_70`), lo que permite aprovechar V100-16GB en un clúster de 3 tarjetas, escenario que otros motores basados en kernels modernos no cubren.
- Despliegue con presupuesto reducido de VRAM: con el núcleo en 37,43 GB y el PLE en 28,80 GB de RAM, se puede optar por 16+32 GB o descarga parcial a RAM, útil en máquinas con GPU pequeña y mucha memoria de sistema.
- Generación de texto en inglés, coreano o chino con baja latencia relativa: el drafter MTP de 1,89 GB añade decodificación especulativa, pensada para incrementar tokens por segundo en generación autoregresiva sobre V100.
- Prototipado de investigación sobre cuantización sub-3 bits: el modelo sirve como referencia reproducible de FITQ-128 sin imatrix (SQNR de router documentado en 10,48 dB) y para comparar con perfiles estándar como IQ4_XS o IQ4_NL publicados por el mismo autor.
- Generación de contenido conversacional en dominios con filtros estrictos, donde se requiere menor tasa de rechazos que en el checkpoint original.
- Evaluación de motores de la familia Xceed (CUDAXceed, VoltaXceed, AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed) como carga de trabajo MoE representativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la cuantización (SQNR del router: 10,48 dB) y tamaños de shard, no evaluaciones de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM declarada por el autor: 48 GB (3× V100-16GB con más de 10 GB de holgura para KV cache).
- Alternativas: configuración 16+32 GB (VRAM + RAM) o 1×/2× GPU con descarga parcial a RAM; el PLE (28,80 GB en IQ4_NL) se mantiene en memoria de sistema.
- GPUs objetivo nativas: Volta (V100 SXM2/PCIe, Titan V, `sm_70`) mediante VoltaXceed. Compatibilidad documentada en el resto de forks por arquitectura: Ampere (`sm_80/86`), Turing (`sm_75`), Hopper (`sm_90a`), Ada (`sm_89`), Blackwell (`sm_100a/103a/120a/121a`) y `sm_61..sm_121a` en el hub CUDAXceed.
- No cabe en GPUs de consumo con menos de 32-48 GB: no es viable en una RTX 4090 de 24 GB salvo con descarga intensiva a RAM.
- Opciones de despliegue: VoltaXceed (>= v0.1.8, rama `feat/qfn-fitq-2p5-4p5`), hub CUDAXceed y forks por arquitectura. No es compatible con llama.cpp estándar porque los tipos FITQ-128 (58..63) no están implementados allí; para llama.cpp existe la variante del mismo autor `VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Latencia y throughput: no disponibles.
- Tamaño total del repositorio: 68,1 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Licencia | Motor compatible |
|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.2bpw (este) | 176.943.899.520 totales (MoE) | FITQ-128 ~2,38 bpw + PLE IQ4_NL | qwen-community-1.0 | VoltaXceed / CUDAXceed (nativo FITQ) |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ~177.000 millones (mismo base) | IQ4_XS / IQ4_NL (~4 bits) | qwen-community-1.0 (heredada) | llama.cpp estándar |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~177.000 millones (mismo base) | Sin cuantizar | no disponible | Motores FP16/BF16 |
| Qwen/Qwen3.8-Flash-Next | ~177.000 millones (mismo base) | Original | qwen-community-1.0 | Motores habituales |

Conclusión de la comparativa: frente a las variantes IQ4, la FITQ-2.2 bpw reduce el núcleo de GPU en aproximadamente un 40 % (37,43 GB frente a los ~55-60 GB estimados de un IQ4_XS), pero exige VoltaXceed y descarga 28,80 GB de PLE a RAM. Frente al modelo sin cuantizar, solo el peso CUDA de una cuantización sub-3 bits hace viable ejecutarlo en 48 GB.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor FITQ_T2..T5 (58..63) no los decodifica llama.cpp estándar; cualquier pipeline en producción debe usar VoltaXceed o los forks de CUDAXceed.
- El PLE de 28,80 GB en RAM introduce un cuello de botella de memoria y posible penalización de latencia; no hay datos de throughput publicados que lo cuantifiquen.
- La cuantización a 2,38 bpw es agresiva: la fidelidad declarada se limita a SQNR de 10,48 dB en el router y no hay evaluación de degradación de calidad en tareas.
- Idiomas limitados a inglés, coreano y chino; no se documenta soporte de español.
- Naturaleza «uncensored»: puede producir contenido sensible o inapropiado sin filtros; en entornos productivos se necesitan barandillas externas.
- Licencia qwen-community-1.0 heredada del modelo base; conviene revisar las restricciones de uso comercial en el archivo LICENSE antes de desplegar.
- Riesgo de alucinación no cuantificado: sin benchmarks no hay base para estimar la fiabilidad.
- El ecosistema de motores Xceed está mantenido por un autor único, lo que implica un riesgo de mantenimiento y soporte.
- Con más de 40 GB de tensores, la carga y el arranque requieren almacenamiento rápido y tiempo de inicialización considerable.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de la variante uncensored: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar alternativo: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
