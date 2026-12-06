# karwin7664/VX-P6-Uncensored-FITQ-2.8bpw

## Resumen

VX-P6-Uncensored-FITQ-2.8bpw es una cuantizacion GGUF del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del modelo Qwen3.8-Flash-Next de Alibaba. La publica el usuario karwin7664 bajo licencia Apache-2.0 y esta disenada especificamente para el motor de inferencia VoltaXceed, un fork de llama.cpp orientado a GPUs Volta (V100). El modelo emplea una arquitectura MoE (mezcla de expertos) con 176.943.899.520 parametros totales, segun los datos de safetensors del repositorio.

La innovacion principal de esta ficha no es el modelo en si, sino el esquema de cuantizacion: FITQ-128 (Hadamard-trellis) sin calibracion (zero-imatrix), que comprime el nucleo GPU a 47,50 GB con 3,02 bits por peso (bpw) y mantiene las proyecciones densas en Q8_0 sin perdida y el router en BF16. Ademas, incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificacion especulativa, lo que acelera la generacion en hardware limitado.

Es relevante ahora porque permite ejecutar un modelo de casi 177.000 millones de parametros en 64 GB de VRAM (por ejemplo, 4x V100-16GB con NVLink), un umbral inalcanzable para las cuantizaciones tradicionales de 4 bits. El repositorio acumula 324 descargas y esta pensado para despliegues multiusuario con cabecera KV amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la variante de 64 GB menciona "128K f16 KV" en el tier 3.4bpw) |
| Tipos de cuantizacion | FITQ_T2P5 (gate/up), FITQ_T3 (down), Q8_0 sin perdida en proyecciones densas, BF16 en router, IQ4_NL en PLE (28,80 GB en RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, IDs 58..63) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con arquitectura MoE segun las etiquetas del repositorio (`moe`, `qwen4exp`). La variante Uncensored procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, un ajuste sin censura del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion reside en la cuantizacion: FITQ-128 con transformada de Hadamard y trellis, sin matriz de importancias (zero-imatrix), que segun el autor logra un KL medio de 0,03070 frente a la referencia Q8_0 en 307 posiciones, con un 96,4% de coincidencia en argmax. El drafter `mtp.vxd` incluido habilita decodificacion especulativa, y el motor VoltaXceed soporta ademas drafters auxiliares `4+1` (`vx-p6-ko-dmtp` y `vx-p6-ko-dflash2-gen3`). Las proyecciones densas se conservan en Q8_0 sin perdida y el router en BF16 con SQNR de 13,05 y 15,87 dB.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado `text-generation` y tag `conversational`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next (no se detallan capacidades especificas en la informacion disponible).
- Decodificacion especulativa nativa mediante el drafter universal `mtp.vxd` incluido.
- Compatibilidad con drafters auxiliares `4+1` a traves del soporte de embeddings y cabecera Q8_0 de VoltaXceed.
- Soporte multilingue limitado a ingles, coreano y chino.
- Servidor HTTP compatible con OpenAI y Ollama mediante `vx serve`.
- Variante sin censura (uncensored), orientada a reducir rechazos en generacion.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Despliegue multiusuario en clústeres de V100: con 4x V100-16GB NVLink y TP-4+EP-4 se alcanzan 163,06 tok/s con lote concurrente R=8, dejando mas de 15 GB de VRAM libre para cache KV, lo que permite atender a varios usuarios simultaneamente en infraestructura Volta existente.
- Investigacion sobre cuantizacion extrema: el esquema FITQ-128 sin calibracion permite estudiar el impacto de comprimir un MoE de 177.000 millones de parametros a 3,02 bpw manteniendo un 96,4% de coincidencia en argmax frente a Q8_0.
- Generacion de texto sin restricciones de contenido: la variante Uncensored resulta adecuada para tareas creativas o de investigacion donde los filtros del modelo base limitan la respuesta, siempre con las salvaguardas legales oportunas.
- Servicio de chat compatible con OpenAI: mediante `vx serve` se expone una API HTTP que puede integrarse en aplicaciones existentes que ya consumen la interfaz de OpenAI u Ollama.
- Procesamiento de textos en coreano y chino: el soporte nativo de ko y zh permite tareas de generacion y resumen en estos idiomas sin traduccion intermedia.
- Aprovechamiento de hardware Volta legacy: equipos con V100 que no pueden ejecutar cuantizaciones modernas de 4 bits de modelos de este tamano encuentran aqui un tier que cabe en 64 GB y esta optimizado para esa arquitectura.
- Evaluacion comparativa de tiers de cuantizacion: la escalera de siete niveles del autor (2,2 a 5,1 bpw) permite seleccionar el equilibrio calidad/memoria adecuado para cada presupuesto de VRAM.

## Benchmarks y rendimiento

| Metrica | VX-P6-FITQ-2.8bpw | NL3-CNY256 (300K imatrix) | T4-IQ4XS (GGUF estandar) |
|---|---|---|---|
| Tamano nucleo | 47,50 GB (3,02 bpw) | 55,5 GB (3,53 bpw) | 70,6 GB (4,36 bpw) |
| KL_mean vs Q8_0 | 0,03070 | 0,02789 | 0,00743 |
| KL_med vs Q8_0 | 0,00053 | 0,00114 | 0,00010 |
| argmax (307 pos) | 296/307 (96,4%) | 298/307 (97,1%) | 301/307 (98,0%) |
| VRAM recomendada | 64 GB | 64 GB | 80 GB |

Rendimiento en hardware: 4x V100-16GB NVLink (64 GB, TP-4+EP-4, 0 misses) alcanza 163,06 tok/s con lote concurrente R=8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB para el nucleo GPU (47,50 GB) mas cache KV; requiere ademas 28,80 GB de RAM para el PLE en IQ4_NL.
- Configuraciones validadas: 4x V100-16GB con NVLink, 2x V100-32GB, o 48 GB con offload ligero.
- GPU recomendadas: V100-16GB o V100-32GB (arquitectura Volta, objetivo del motor); no se documenta compatibilidad con A100, H100 o RTX 4090.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) sin offload masivo.
- Motor de despliegue: VoltaXceed (fork de llama.cpp) version >= v0.1.8, rama `feat/qfn-fitq-2p5-4p5`; llama.cpp estandar no soporta los tipos FITQ-128.
- Servidor HTTP compatible con OpenAI y Ollama mediante `vx serve`.
- Throughput medido: 163,06 tok/s con R=8 en 4x V100-16GB; latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | VRAM |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.8bpw | 176,9 B (MoE) | no disponible | FITQ-128 3,02 bpw | Apache-2.0 | 64 GB |
| VX-P6-Uncensored-FITQ-3.4bpw | 176,9 B (MoE) | 128K f16 KV | FITQ-128 3,50 bpw | Apache-2.0 | 64 GB |
| T4-IQ4XS (GGUF estandar) | 176,9 B (MoE) | no disponible | IQ4_XS 4,36 bpw | Apache-2.0 | 80 GB |
| NL3-CNY256 (300K imatrix) | 176,9 B (MoE) | no disponible | 3,53 bpw con imatrix | Apache-2.0 | 64 GB |

El tier 2.8bpw ofrece un equilibrio intermedio: es un 15% mas pequeno que el tier 3.4bpw y un 33% mas pequeno que el T4-IQ4XS, con peor KL que ambos pero sin necesidad de calibracion. Frente a NL3-CNY256, es 8 GB mas pequeno y mejora el KL mediano 2,15 veces, aunque empeora el KL medio.

## Limitaciones y advertencias

- Requiere el motor VoltaXceed; no funciona en llama.cpp estandar ni en la mayoria de herramientas de inferencia convencionales (vLLM, TGI, Ollama nativo).
- El PLE ocupa 28,80 GB de RAM adicionales, lo que eleva el requisito total de memoria del sistema.
- Solo soporta ingles, coreano y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La variante Uncensored elimina filtros de seguridad, con el consiguiente riesgo de generar contenido inapropiado, danino o ilegal; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva a 3,02 bpw (KL mediano de 0,00053, aunque con cola de error en el KL medio de 0,03070).
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza uncensored puede incumplir normativas de contenido en determinadas jurisdicciones.
- No hay datos publicados sobre tool calling, agentes, vision ni modo thinking; no debe asumirse su disponibilidad.
- Modelo con 0 likes y 324 descargas: ecosistema pequeno, poca validacion comunitaria y soporte limitado.
- La fecha de creacion (2026-12-06) y el modelo base Qwen3.8 no son verificables de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier compatible con llama.cpp estandar: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
