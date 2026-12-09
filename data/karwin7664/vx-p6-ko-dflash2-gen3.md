# karwin7664/vx-p6-ko-dflash2-gen3

## Resumen

vx-p6-ko-dflash2-gen3 es un drafter de decodificacion especulativa (speculative decoding) de tipo DFlash2, entrenado por el usuario karwin7664 dentro del ecosistema VoltaXceed. No es un modelo generativo autonomo: es un modelo auxiliar de 5 capas que lee estados ocultos de cinco capas intermedias del modelo objetivo Qwen3.8-Flash-Next (capas 5, 15, 25, 35 y 45) y predice hasta 16 tokens futuros en una sola pasada paralela de denoising. Su funcion es acelerar la inferencia del modelo objetivo verificando despues cada bloque contra el modelo grande, de modo que la salida final no cambia.

El modelo tiene 603 millones de parametros en BF16 (1,20 GB de pesos) y esta especializado en coreano, ingles, codigo y salida estructurada. Se combina con el MTP de una capa del modelo base (mtp.vxd): el MTP cubre pasos muy cortos (1-2 tokens) y el DFlash2 toma el relevo con bloques de 16 tokens cuando ambos coinciden. En las pruebas del autor sobre 4+1 GPUs V100 con NVLink alcanza 318,64 tok/s en el modelo base (2,78x frente a no usar MTP) y 315,47 tok/s en la variante uncensored (2,74x).

La relevancia actual esta en el ambito del despliegue eficiente: permite aumentar el throughput de un modelo grande en hardware modesto (V100) sin reentrenar el modelo objetivo y sin alterar su distribucion de salida, gracias a la verificacion exacta contra el target.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (5 capas de atencion con ventana deslizante, 32Q / 8KV cabezas, head_dim 128, hidden_size 2560, intermediate_size 7680) |
| Parametros totales | 603.065.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo y de la ventana deslizante; no se especifica) |
| Tipos de cuantizacion | pesos en BF16; cuantizacion en carga a Q8_0 por VoltaXceed |
| Idiomas soportados | coreano (ko), ingles (en); vocabulario compacto de 65.536 tokens que incluye codigo |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | safetensors (BF16), con fichero de vocabulario vocab64k_ko_en.txt y SHA256SUMS.txt |
| Block size | 16 tokens por bloque especulativo |
| Capas objetivo (taps) | [5, 15, 25, 35, 45] |
| Modelo base | Qwen/Qwen3.8-Flash-Next y orcarouter/Qwen3.8-Flash-Next-Uncensored |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un drafter paralelo de bloques: en lugar de generar tokens candidatos uno a uno, ingiere los estados ocultos de cinco capas intermedias del modelo objetivo y produce de golpe hasta 16 tokens candidatos mediante una pasada de denoising. Cada bloque se verifica despues contra el modelo grande, por lo que la calidad de la salida final queda garantizada por la verificacion exacta (el autor reporta 0 mismatches). La arquitectura usa atencion con ventana deslizante y un cabezal LM reducido de 65.536 tokens (vocab64k_ko_en.txt) que cubre coreano, ingles y codigo, lo que reduce el coste del paso de prediccion.

El entrenamiento se realizo con un objetivo Soft-KL contra el modelo objetivo, segun indica la model card. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles. La innovacion principal es la integracion con VoltaXceed Hybrid Speculation: el MTP de una capa gestiona los pasos cortos y, mediante Layer-45 Early-Tap Streaming, el DFlash2 solapa la ingesta de contexto con las capas 46-47 del target (unos 0,99 ms de adelanto y 100% de acierto segun el autor), logrando una prediccion de bloque de 16 tokens en aproximadamente 1,4 ms en una V100 con cuantizacion Q8_0.

## Capacidades

- Prediccion especulativa de hasta 16 tokens por bloque en una sola pasada paralela.
- Aceleracion de inferencia del modelo objetivo Qwen3.8-Flash-Next sin modificar su salida (verificacion exacta, 0 mismatches reportados).
- Especializacion en coreano (prosa, codigo y salida estructurada) e ingles.
- Cobertura de codigo y salida estructurada mediante el vocabulario compacto de 65.536 tokens.
- Integracion con el MTP del modelo base en modo hibrido (MTP + DFlash2).
- Compatibilidad con el motor VoltaXceed y su pipeline de benchmark (vx-spec bench).
- No es un modelo de chat ni de razonamiento autonomo: no soporta tool calling, agentes ni capacidades multimodales por si mismo.

## Casos de uso

- Servicio de inferencia de Qwen3.8-Flash-Next en produccion: desplegar el drafter junto al modelo objetivo en VoltaXceed para multiplicar el throughput (2,78x medido en el modelo base) sin cambiar las respuestas, gracias a la verificacion exacta de cada bloque.
- Atencion al cliente en coreano: el drafter esta optimizado para prosa coreana (234,7 tok/s en KO Prose frente a 113,7 sin MTP), lo que reduce la latencia percibida en conversaciones multi-turno.
- Generacion de codigo en coreano e ingles: el vocabulario incluye tokens de codigo y el autor reporta 305,6 tok/s en KO Code, adecuado para asistentes de programacion con alta carga.
- Salida estructurada (JSON, formatos tabulares): con 359,0 tok/s en KO Struct, es util en pipelines que generan respuestas parseables de forma masiva.
- Despliegue en hardware legacy: pensado para clusters de V100 con NVLink (4+1 GPUs), permite reutilizar infraestructura antigua para servir un modelo grande con aceleracion.
- Benchmarking y evaluacion de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible en el ecosistema VoltaXceed para comparar MTP, DFlash2 y combinaciones hibridas.
- Variante uncensored: para entornos de investigacion que requieren el modelo base sin filtros, el drafter mantiene la aceleracion (315,47 tok/s, 2,74x) con la misma verificacion.

## Benchmarks y rendimiento

Datos del autor sobre 4+1 V100 NVLink a 1.053 MHz, 12 prompts de 512 tokens, relax 0.30, 0 mismatches:

| Modelo objetivo | Configuracion | tok/s global | Speedup vs sin MTP | KO medio | EN medio | KO Prose | KO Code | KO Struct |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Base | Sin MTP | 114,50 | 1,00x | 114,0 | 115,0 | 113,7 | 114,7 | 113,7 |
| Base | mtp.vxd oficial | 295,50 | 2,58x | 264,0 | 335,5 | 211,1 | 282,4 | 324,2 |
| Base | san-digital-dflash2 (B=16) | 289,77 | 2,53x | 278,2 | 302,4 | 228,5 | 287,2 | 341,7 |
| Base | incoai-dflash2 (B=16) | 317,38 | 2,77x | 284,8 | 358,4 | 230,4 | 299,2 | 350,6 |
| Base | vx-p6-ko-dflash2-gen3 | 318,64 | 2,78x | 290,7 | 352,5 | 234,7 | 305,6 | 359,0 |
| Uncensored | Sin MTP | 115,22 | 1,00x | 114,9 | 115,6 | 114,9 | 114,7 | 115,0 |
| Uncensored | mtp.vxd oficial | 297,48 | 2,58x | 276,5 | 321,9 | 219,8 | 293,9 | 345,1 |
| Uncensored | san-digital-dflash2 (B=16) | 260,21 | 2,26x | 238,2 | 286,7 | 180,0 | 246,2 | 336,0 |
| Uncensored | incoai-dflash2 (B=16) | 304,77 | 2,65x | 271,4 | 347,5 | 220,3 | 268,3 | 359,0 |
| Uncensored | vx-p6-ko-dflash2-gen3 | 315,47 | 2,74x | 288,0 | 348,7 | 234,9 | 291,4 | 366,8 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo es un drafter y no se evalua con esas metricas.

## Requisitos de hardware

- VRAM para el drafter: 1,20 GB en BF16; aproximadamente 0,6-0,7 GB con cuantizacion Q8_0 en carga.
- El modelo objetivo requiere su propio presupuesto: las variantes VX-P6 citadas ocupan entre 46,5 GB y 71,3 GB de VRAM GPU mas 28,8 GB de PLE, segun la configuracion.
- GPUs recomendadas: V100 con NVLink (escenario medido por el autor, 4+1 GPUs con el drafter en un dispositivo dedicado). No se documentan pruebas en A100, H100 ni RTX 4090.
- En consumer GPU: el drafter cabe en cualquier GPU con mas de 2 GB libres, pero el modelo objetivo de 48-80 GB no cabe en GPUs de consumo; el conjunto no es viable en una RTX 4090 sin offloading.
- Opciones de despliegue: exclusivamente VoltaXceed (comando vx-spec bench con las variables VX_DFLASH2_MODEL, VX_DFLASH2_VOCAB y VX_DFLASH2_DEVICE). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito del target: el GGUF objetivo debe tener token_embd.weight en IQ4_XS (por ejemplo VX-P6-NL3-CNY256 o VX-P6-Uncensored-NL3-CNY256).
- Latencia y throughput: prediccion de bloque de 16 tokens en aproximadamente 1,4 ms en V100 con Q8_0; adelanto de 0,99 ms con Early-Tap Streaming; throughput global de 315-319 tok/s en el escenario medido.

## Comparativa con modelos similares

| Drafter | Tipo | Bloques | Licencia | Rendimiento medido (Base, tok/s) | Disponibilidad |
|---|---|---|---:|---:|---|
| vx-p6-ko-dflash2-gen3 | DFlash2, 5 capas, 603 M parametros | 16 | qwen-community-1.0 | 318,64 (2,78x) | Hugging Face, ecosistema VoltaXceed |
| mtp.vxd oficial | MTP, 1 capa | secuencial (1-2) | la del modelo base | 295,50 (2,58x) | incluido con el modelo base |
| san-digital-dflash2 | DFlash2 publico | 16 | no disponible | 289,77 (2,53x) | Hugging Face (comunidad) |
| incoai-dflash2 | DFlash2 publico | 16 | no disponible | 317,38 (2,77x) | Hugging Face (comunidad) |

La ventaja del modelo es marginal en throughput global frente a incoai-dflash2 (318,64 frente a 317,38 tok/s en el target base), pero es superior en las metricas de coreano (290,7 frente a 284,8 de media; 234,7 frente a 230,4 en prosa) y en salida estructurada (359,0 frente a 350,6). En el target uncensored la diferencia es mayor (315,47 frente a 304,77 tok/s).

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter acoplado a Qwen3.8-Flash-Next y al motor VoltaXceed; no puede usarse con transformers, vLLM ni llama.cpp de forma directa.
- Dependencia estricta del target: requiere un GGUF concreto con token_embd.weight en IQ4_XS; otros targets o cuantizaciones pueden no ser compatibles.
- Cobertura linguistica limitada a coreano e ingles (mas codigo); el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente por el vocabulario compacto.
- Los benchmarks proceden unicamente del autor, en un unico escenario de hardware (V100 NVLink) y con 12 prompts; no hay validacion independiente.
- Riesgo de alucinacion: el drafter puede proponer tokens incorrectos, pero la verificacion exacta contra el target los descarta; el riesgo real es de rendimiento (menor tasa de aceptacion), no de calidad de salida.
- Licencia qwen-community-1.0: conviene revisar las condiciones para uso comercial, ya que los metadatos la etiquetan como "other" y el modelo deriva de Qwen3.8-Flash-Next.
- La variante uncensored del modelo base elimina filtros de seguridad; su uso en produccion conlleva riesgos de contenido no deseado.
- Sin datos publicados sobre sesgos, contexto maximo efectivo ni comportamiento fuera de los escenarios medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored del base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Familia VX-P6-NL3-XXS (base): https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Familia VX-P6-Uncensored-NL3-XXS: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Familia VX-P6-NL3-CNY256 (base): https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Familia VX-P6-Uncensored-NL3-CNY256: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Familia VX-P6-Uncensored-T4-IQ4XS-IQ4NL: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Familia VX-P6-Uncensored-NL4: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Familia VX-P6-Uncensored-T5-Q5K-Q51: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
