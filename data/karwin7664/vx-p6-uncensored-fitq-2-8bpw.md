# karwin7664/VX-P6-Uncensored-FITQ-2.8bpw

## Resumen

VX-P6-Uncensored-FITQ-2.8bpw es una cuantización GGUF nativa del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 176.943.899.520 parámetros totales, cuantizado mediante el esquema propietario FITQ-128 (Hadamard-trellis) a 3,02 bits por peso, sin necesidad de matriz de calibración (zero-imatrix). El resultado son 47,50 GB de shards para GPU más 28,80 GB de PLE residente en RAM en formato IQ4_NL.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible cuantizar un MoE de casi 177.000 millones de parámetros hasta ~3 bpw manteniendo una fidelidad alta frente a la referencia Q8_0 (KL medio de 0,03070 y coincidencia de argmax del 96,4% sobre 307 posiciones). Por otro, está diseñado específicamente para el motor VoltaXceed, que decodifica los tipos de tensor FITQ nativamente, lo que lo hace incompatible con llama.cpp estándar.

El modelo está pensado para hardware Volta (V100) y configuraciones de 64 GB de VRAM, e incluye un drafter universal mtp.vxd para decodificación especulativa. Los idiomas declarados son inglés, coreano y chino, y la licencia es Qwen Community License 1.0 (etiquetada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer, base Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona configuración 128K f16 KV en el tier 3.4bpw de la misma familia) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2P5 en gate/up, FITQ_T3 en down), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | Qwen Community License 1.0 (etiqueta "other" en HF) |
| Formato de pesos | GGUF (shards FITQ nativos, tipos de tensor 58..63) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer con arquitectura MoE (etiqueta "moe" y "qwen4exp" en la model card). La cuantización se aplica sobre la variante sin censura de orcarouter y sobre los GGUF intermedios de mradermacher. La receta FITQ-128 combina cuantización Hadamard-trellis de 128 dimensiones con una asignación por capas: FITQ_T2P5 para las proyecciones gate y up, FITQ_T3 para down, Q8_0 sin pérdida para las proyecciones densas y BF16 para el router, con valores SQNR de 13,05 y 15,87 dB.

La innovación principal es la calibración cero: no se usa imatrix, y aun así el autor reporta un KL mediano de 0,00053 frente a Q8_0, lo que supone 2,15 veces menos que la referencia NL3-CNY256 (55,5 GB, con imatrix de 300K) siendo 8 GB más pequeño. El modelo incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa, y es compatible con drafters auxiliares 4+1 (vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3) mediante el soporte Q8_0 de embedding y head de VoltaXceed. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational").
- Razonamiento y generación de código, heredados del modelo base Qwen3.8-Flash-Next (no se detallan capacidades específicas en la model card).
- Decodificación especulativa nativa mediante el drafter mtp.vxd incluido y drafters auxiliares 4+1.
- Servidor HTTP compatible con OpenAI y Ollama a través de `vx serve` de VoltaXceed.
- Multilingüe en inglés, coreano y chino.
- Variante sin censura (uncensored) respecto al modelo base.
- No se declara soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Despliegue en clústeres de V100 heredadas: con 4× V100-16GB NVLink y TP-4+EP-4 se obtienen 163,06 tok/s con batch concurrente R=8 y más de 15 GB de VRAM libre para caché KV multi-usuario, lo que permite reutilizar hardware Volta en producción.
- Servicio de chat multi-usuario: el servidor `vx serve` expone una API compatible con OpenAI y Ollama, de modo que se puede integrar como backend en aplicaciones existentes sin reescribir clientes.
- Inferencia de bajo coste por token: al operar a 3,02 bpw con calidad cercana a Q8_0 (96,4% de coincidencia de argmax), reduce el coste de VRAM frente a tiers superiores de la misma familia.
- Generación de texto sin censura para investigación: la variante uncensored permite estudiar comportamientos del modelo base sin los filtros de alineamiento, útil en evaluación de sesgos y robustez.
- Decodificación especulativa en producción: el drafter mtp.vxd incluido acelera la generación en cargas interactivas con `--no-relax` para decodificación estricta sin pérdida.
- Prototipado en configuraciones de 48 GB con offload ligero: el autor indica que el tier es viable con 48 GB haciendo offload parcial, lo que facilita pruebas en estaciones de trabajo con menos VRAM.
- Evaluación comparativa de cuantizaciones: sirve como punto intermedio en la escalera de 7 tiers FITQ-128 del autor para medir el equilibrio entre tamaño y fidelidad KL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio vs Q8_0 (307 posiciones) | 0,03070 |
| KL mediano vs Q8_0 | 0,00053 |
| Coincidencia de argmax | 296/307 (96,4%) |
| Throughput 4× V100-16GB NVLink, TP-4+EP-4, R=8 | 163,06 tok/s |
| VRAM libre tras carga (misma config) | >15 GB |
| Tamano core GPU | 47,50 GB (3,02 bpw) |
| PLE en RAM | 28,80 GB (IQ4_NL) |

Comparación con referencias de la misma tabla del autor: NL3-CNY256 (55,5 GB, imatrix 300K) obtiene KL medio 0,02789 y mediano 0,00114; T4-IQ4XS (70,6 GB, GGUF estándar) obtiene 0,00743 y 0,00010. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM recomendada: 64 GB (4× V100-16GB con NVLink, 2× V100-32GB, o 48 GB con offload ligero).
- GPU objetivo: familia Volta (V100), por el soporte nativo de VoltaXceed; no se documenta soporte en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) sin offload agresivo, no documentado.
- Motor de despliegue: VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5); llama.cpp estándar no soporta los tipos FITQ-128.
- Servidor HTTP compatible con OpenAI y Ollama mediante `vx serve`.
- Throughput medido: 163,06 tok/s con R=8 en 4× V100-16GB NVLink; latencia individual no disponible.
- Espacio en disco: repo de 78,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano core | bpw | KL mediano vs Q8_0 | VRAM recomendada | Licencia |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.8bpw | 176,9 B | 47,50 GB | 3,02 | 0,00053 | 64 GB | Qwen Community 1.0 |
| VX-P6-Uncensored-FITQ-2.2bpw | 176,9 B | 37,43 GB | 2,38 | 0,00261 | 48 GB | Qwen Community 1.0 |
| VX-P6-Uncensored-FITQ-3.4bpw | 176,9 B | 55,04 GB | 3,50 | 0,00029 | 64 GB | Qwen Community 1.0 |
| NL3-CNY256 (referencia imatrix 300K) | 176,9 B | 55,5 GB | 3,53 | 0,00114 | 64 GB | no disponible |
| T4-IQ4XS (GGUF estándar) | 176,9 B | 70,6 GB | 4,36 | 0,00010 | 80 GB | no disponible |

## Limitaciones y advertencias

- Incompatible con llama.cpp estándar: requiere VoltaXceed para decodificar los tipos de tensor FITQ-128 (58..63). Para llama.cpp existe el tier alternativo VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Solo documentado para GPU Volta (V100); no hay validación publicada en Ampere, Hopper ni Ada.
- La variante uncensored puede generar contenido no filtrado; requiere revisión y políticas de uso en producción.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad.
- Idiomas limitados a inglés, coreano y chino; el castellano no está declarado como soportado.
- Licencia Qwen Community License 1.0: revisar restricciones de uso comercial antes de desplegar.
- Longitud de contexto no especificada para este tier; el tier 3.4bpw de la misma familia menciona 128K f16 KV.
- La calidad se mide solo con KL frente a Q8_0 en 307 posiciones; no hay benchmarks de tareas downstream publicados.
- Requiere verificar la integridad con SHA256SUMS.txt antes de cargar los shards.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedios: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter coreano dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter coreano dflash2 gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
