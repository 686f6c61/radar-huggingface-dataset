# karwin7664/VX-P6-Uncensored-FITQ-4.5bpw

## Resumen

VX-P6-Uncensored-FITQ-4.5bpw es una cuantizacion GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibracion) del modelo MoE Qwen3.8-Flash-Next en su variante Uncensored, publicada por el usuario karwin7664. El modelo base cuenta con 176.943.899.520 parametros totales (unos 177.000 millones) y esta pensado para ejecutarse sobre el motor de inferencia VoltaXceed, un runtime alternativo a llama.cpp que decodifica de forma nativa los tipos de tensor FITQ_T2 a FITQ_T5 (identificadores 58 a 63 del formato GGUF).

La relevancia de esta ficha reside en su enfoque de cuantizacion: el autor afirma obtener una distorsion de nivel Q4.5 (KL_mean de 0,00569 frente a una referencia Q8_0) sin emplear dataset de calibracion ni matriz de importancia (imatrix). El paquete se reparte en 72,66 GB de shards para GPU a 4,62 bits por peso, mas 28,80 GB de PLE (embeddings posicionales) residentes en RAM en formato IQ4_NL, y un drafter especulativo universal `mtp.vxd` de 1,89 GB.

El modelo esta orientado a hardware de 80-96 GB de VRAM, con enfasis explicito en GPUs Volta (V100 de 16 y 32 GB) mediante despliegue multi-GPU con pipeline parallelism. La licencia declarada es Qwen Community License 1.0, mientras que el motor VoltaXceed se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen3.8-Flash-Next; cuantizacion FITQ-128 Hadamard-trellis |
| Parametros totales | 176.943.899.520 (~177.000 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tabla de tiers menciona `128K f16 KV` para el tier 3.4bpw, sin confirmacion explicita del contexto maximo del modelo) |
| Tipos de cuantizacion | FITQ_T4 (gate/up), FITQ_T5 (down), Q8_0 sin perdida en proyecciones densas, BF16 en router, IQ4_NL en PLE; 4,62 bpw efectivos |
| Idiomas soportados | en, ko, zh |
| Licencia | Qwen Community License 1.0 (motor VoltaXceed: MIT) |
| Formato de pesos | GGUF (5 shards, tipos nativos FITQ 58-63) + `mtp.vxd` (drafter) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen3.8-Flash-Next, con aproximadamente 177.000 millones de parametros totales. Esta publicacion no entrena el modelo desde cero: aplica una receta de cuantizacion sobre los pesos del modelo Uncensored (orcarouter/Qwen3.8-Flash-Next-Uncensored). La receta combina FITQ_T4 para las matrices gate y up, FITQ_T5 para las matrices down, Q8_0 sin perdida en las proyecciones densas y BF16 en el router, con valores de SQNR declarados de 22,24 y 27,95 dB.

La innovacion tecnica principal es el esquema FITQ-128 con transformada de Hadamard y trellis, que el autor presenta como libre de calibracion (zero-imatrix). Ademas, el paquete incluye un drafter especulativo universal `mtp.vxd` (multi-token prediction) que permite decodificacion especulativa estricta con la opcion `--no-relax`, y es compatible con drafters auxiliares de tipo `4+1`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado: text-generation, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa nativa mediante el drafter `mtp.vxd` incluido y drafters auxiliares compatibles.
- Soporte multilingue limitado a ingles, coreano y chino.
- Variante "uncensored": el modelo base ha sido desbloqueado respecto a las restricciones de rechazo del modelo original.
- Servidor HTTP compatible con endpoints OpenAI y Ollama a traves de VoltaXceed (`vx serve`).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo thinking explicito.

## Casos de uso

- Despliegue en clústeres de GPUs Volta heredadas: el modelo esta optimizado para 5 o 6 V100 de 16 GB o 3 V100 de 32 GB, lo que permite reutilizar hardware de centro de datos antiguo para servir un MoE de 177.000 M con 100 % de residencia en VRAM.
- Generacion de texto sin censura para investigacion: la variante Uncensored resulta adecuada para estudios sobre sesgos, robustez y comportamiento de modelos sin capas de rechazo, siempre dentro de los limites legales aplicables.
- Atencion al cliente multilingue en ingles, coreano y chino: el soporte nativo de estos tres idiomas permite construir asistentes conversacionales para mercados de Asia Oriental.
- Servicio compatible con OpenAI/Ollama: mediante `vx serve` se puede exponer el modelo como API HTTP y conectarlo a clientes existentes que hablen el protocolo OpenAI, sin reescribir integraciones.
- Inferencia de alto throughput en batch: con `R=8` concurrente el autor reporta 93,87 tok/s sobre 5x V100-16GB, un regimen adecuado para pipelines de generacion masiva por lotes.
- Experimentacion con cuantizacion de bajo bit: la escalera de siete tiers FITQ-128 (de 2,2 a 5,1 bpw) permite comparar calidad frente a tamano y elegir el punto de equilibrio para cada presupuesto de VRAM.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de cuantizacion frente a una referencia Q8_0 sobre 307 posiciones, y un dato de throughput. No se aportan resultados de MMLU, HumanEval, GSM8K ni similares.

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 | 0,00569 |
| KL_med vs Q8_0 | 0,00008 |
| Coincidencia argmax | 301/307 (98,0 %) |
| Throughput (5x V100-16GB, PP-5, R=8) | 93,87 tok/s |
| Residencia en VRAM | 100 % |

## Requisitos de hardware

- VRAM recomendada: 80-96 GB para el tier 4.5bpw (72,66 GB de nucleo en GPU + 28,80 GB de PLE en RAM).
- Configuraciones objetivo: 5x V100-16GB, 6x V100-16GB o 3x V100-32GB.
- No cabe en GPUs de consumo individuales (RTX 4090 de 24 GB, etc.); el tier minimo de la escalera (2,2bpw) requiere 48 GB.
- Motor de despliegue: exclusivamente VoltaXceed (version >= v0.1.8, rama `feat/qfn-fitq-2p5-4p5`). llama.cpp estandar no soporta los tipos FITQ; para ese caso existe el tier alternativo `VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Comandos de despliegue: `vx chat` para CLI y `vx serve` para servidor HTTP compatible con OpenAI/Ollama.
- Throughput estimado: 93,87 tok/s con batch concurrente 8 sobre 5x V100-16GB con pipeline parallelism de 5 etapas y cero misses.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.5bpw | ~177.000 M (MoE) | 72,66 GB GPU + 28,80 GB RAM | no disponible | Qwen Community 1.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-3.4bpw (mismo autor) | ~177.000 M (MoE) | 55,04 GB | no disponible | Qwen Community 1.0 | VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL (mismo autor) | ~177.000 M (MoE) | 70,6 GB | no disponible | Qwen Community 1.0 | llama.cpp estandar |
| Qwen3.8-Flash-Next (modelo base) | ~177.000 M (MoE) | no disponible | no disponible | Qwen Community 1.0 | multiple |

La comparativa se limita a los tiers del mismo autor y al modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Dependencia total del motor VoltaXceed: los tipos de tensor FITQ_T2 a FITQ_T5 no son decodificables por llama.cpp upstream ni por la mayoria de runtimes estandar, lo que reduce la portabilidad.
- Requisito de hardware poco comun: 80-96 GB de VRAM en GPUs Volta, lo que excluye practicamente todo el hardware de consumo.
- Solo tres idiomas (en, ko, zh): el rendimiento en castellano no esta garantizado ni documentado.
- Variante Uncensored: ausencia de capas de rechazo, con el consiguiente riesgo de generar contenido danino, sesgado o inapropiado; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de gran escala; no se documentan evaluaciones de veracidad.
- La licencia Qwen Community 1.0 puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegar en produccion.
- Las metricas de calidad publicadas son unicamente de fidelidad de cuantizacion (KL frente a Q8_0), no de rendimiento en tareas; no hay evidencia de benchmarks de capacidad.
- El modelo tiene 382 descargas y 0 likes, con fecha de creacion de diciembre de 2026; se trata de una publicacion reciente y poco validada por la comunidad.
- No se dispone de informacion sobre el contexto maximo real ni sobre el numero de parametros activos del MoE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF del modelo base: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar `vx-p6-ko-dmtp`: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar `vx-p6-ko-dflash2-gen3`: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
