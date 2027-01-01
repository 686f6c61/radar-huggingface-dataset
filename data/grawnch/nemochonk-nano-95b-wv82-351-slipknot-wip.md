# Grawnch/nemochonk-nano-95b-wv82-351-slipknot-wip

## Resumen

NemoChonk-Nano-95B-A7B-3.51bpw-Weave (WV-v8.2 Dual-Slab Slip-Knot) es una cuantizacion elástica publicada por Grawnch sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, tambien denominado Mistral 5 Nano. El modelo base es un MoE híbrido de 95.000 millones de parametros totales con 7.000 millones activos, combinando Gated DeltaProduct, Sparse MQA, un MoE Shortcut de 512 expertos y Wide Residual. La cuantizacion reduca los pesos enrutados a 3,51 bits por peso (bpw) con precision dual variable por token.

Resuelve el problema de desplegar un MoE de 95B en GPUs de 8 GB a 96 GB manteniendo una calidad cercana a BF16. La innovacion clave es un mecanismo de precision elástica por token: una "Learned Cinch Gate" de 168 KB decide cuanto Slab-B (2,00 bpw) activar sobre una base residente de Slab-A (1,51 bpw), con un espinazo universal SWZ8_G32 de 8,5 bpw que sirve de referencia de calidad. Ademas incluye torre de vision multilingue y tres drafters especulativos para acelerar la decodificacion.

Es relevante ahora porque permite inferencia multimodal de un MoE de 95B en hardware consumer (hasta 8 GB con la puerta de precision al minimo) sin tumbarse a 8 bits, con un pipeline compatible con CUDA sm_60 a sm_120a, CPU y Vulkan. La version actual es WIP, con 281 descargas y fecha de actualizacion del 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Gated DeltaProduct + Sparse MQA + Shortcut MoE de 512 expertos + Wide Residual), traducida a cuantizacion Weave WV-v8.2 |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP-V3 dual-slab (Slab-A 1,51 bpw + Slab-B 2,00 bpw variable por token); espinazo SWZ8_G32 a 8,5 bpw; cuantizacion elástica con puerta aprendida (tau entre 0,0 y 1,01); version NVFP4 complementaria |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con LICENSE.md) |
| Formato de pesos | safetensors (espinazo, vision tower, cinch gate, MTP, IsoWreath, DFlash2), libreria custom "weave", servidor wv-serve |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Nano emplea una arquitectura híbrida que combina capas de estado lineal Gated DeltaProduct con atencion Sparse MQA, una capa MoE con 512 expertos enrutados y una ruta Wide Residual. Sobre ese base, Grawnch aplica una cuantizacion Weave WV-v8.2 "Dual-Slab Slip-Knot": los pesos enrutados se dividen en dos slabs, Slab-A (1,51 bpw, residente en GPU) y Slab-B (2,00 bpw, opcional y offloadable a PCIe), de modo que el coste de memoria y el trafico de Slab-B se controla con un umbral tau. A tau = 0 el modelo opera a 3,51 bpw completos; a tau = 1,01 solo con Slab-A (1,51 bpw) y cero trafico de Slab-B.

El espinazo SWZ8_G32 a 8,5 bpw (Cholesky-GPTQ) preserva las capas sensibles y la torre de vision en semantica densa, y se canaliza por un mecanismo llamado "168 KB Learned Cinch Gate" que actua por token. La cuantizacion es elástica en rango de VRAM: 8 GB a 96 GB. Tambien se incluyen tres drafters especulativos empaquetados (MTP nativo de 1 capa, IsoWreath-Parallel v2 de 5 capas con LiteTree-6 y DFlash2 SWZ4) para decodificacion especulativa. No se han publicado detalles sobre el dataset de entrenamiento, tokens, RLHF/DPO ni proceso de cuantizacion mas alla de la model card. El repo ocupa 96,0 GB.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text con torre de vision SWZ8_G32 empaquetada.
- Razonamiento y matematicas: heredado del base, con la evalucion KLD publicada sobre dominios "ALL-10", "Core-4" y "OOD-6".
- Codigo poliglota (dominio de evaluacion "OOD-6").
- Soporte de hasta 12 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi.
- Decodificacion especulativa con 3 drafters: MTP (1 capa), IsoWreath-Parallel v2 + LiteTree-6 (5 capas) y DFlash2 SWZ4.
- Precision elástica por token mediante la Cinch Gate (tau configurable); permite mezclar velocidades y presupuestos de memoria en la misma instancia.
- Carga compatible con CUDA sm_60 a sm_120a (Pascal a Blackwell), CPU y Vulkan.
- Tool calling / function calling: no disponible (no declarado en la model card).
- Agentes multi-paso: no disponible (no declarado).
- Modo pensamiento (etiquetas think): no disponible (no declarado).
- Audio: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa conversaciones con imagenes adjuntas gracias a la torre de vision y la ventana de 12 idiomas; la precision elástica permite reducion de coste por peticion en horarios de carga.
- Asistencia de codigo en produccion en GPUs consumer: desplegable en una RTX 4090 o 3090 (24 GB) usando la puerta de precision para mantener el Slab-A residente y tirar de Slab-B por PCIe cuando haga falta, con hasta 12 idiomas de codigo y comentarios.
- Servidor de bajo coste multi-cliente: con tau = 0,38 el 52,5% de los tokens activan Slab-B, lo que permite servir un MoE de 95B desde una GPU de 16 GB a traves de un servidor wv-serve con batching.
- OCR y extraccion de documentos: la torre de vision SWZ8 + pipeline image-text-to-text permite convertir facturas, formularios y capturas en texto estructurado, con soporte en francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, arabe e hindi.
- Inferencia en hardware legacy o sin GPU: la compatibilidad con CUDA sm_60 (Pascal) y con CPU/Vulkan permite ejecutar el modelo en estaciones de trabajo antiguas o en entornos edge donde no hay acceso a H100.
- Evaluacion rapida de MoE híbridos para investigacion: la combinacion de MTP, IsoWreath y DFlash2 permite comparar tres estrategias de decodificacion especulativa sobre la misma base, sin tocar el espinazo SWZ8.
- Generacion especulativa de alta latencia: en regimenes de offload PCIe (tau = 0,74, 20,7% Slab-B), el modelo puede combinarse con el MTP nativo para amortizar la latencia del trafico de pesos.
- Despliegue en Blackwell sm_120: la variante NVFP4 (companera) ofrece el perfil de maxima velocidad; esta version SWZ8 sirve como referencia de calidad y portabilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (KLD frente a BF16 sobre 40.920 posiciones en 10 dominios y 6 dominios OOD multilingues/codigo poliglota):

| Punto de operacion | Tasa Slab-B activa | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | Notas |
|---|---:|---:|---:|---:|---|
| R1 Full 3,51 bpw (tau = 0,0) | 100,0% | 0,03417 (0,0445 wire) | 0,02680 | 0,03909 | 93,95% Top-1, 99,77% Top-5, -0,06% dPPL vs BF16 |
| Balanced Elastic (tau = 0,3827) | 52,5% | 0,04921 | no disponible | no disponible | Default --slipknot-elastic |
| Turbo Offload (tau = 0,7383) | 20,7% | 0,08386 | no disponible | no disponible | Regimen de offload PCIe de alta velocidad |
| Pure Slab-A Floor (tau = 1,01) | 0,0% | 0,27094 | no disponible | no disponible | Cero trafico de Slab-B (suelo 1,51 bpw) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el articulo declara cobertura de 8 GB a 96 GB. A 3,51 bpw completos, los pesos ocupan aproximadamente 96 GB / (16 / 3,8124) ≈ 41 GB; con el suelo de 1,51 bpw son aproximadamente 18 GB para los pesos enrutados mas el espinazo SWZ8 a 8,5 bpw.
- GPUs recomendadas: H100/H200 o B200/GB200 para el regimen R1 completo sin offload; A100 80 GB para 3,51 bpw; RTX 4090 (24 GB) para regimen elástico con Slab-B en PCIe; GPUs de 8-16 GB solo en el suelo de Slab-A o con tau alto.
- Compatibilidad de computo: CUDA sm_60 a sm_120a (Pascal, Volta, Turing, Ampere, Ada, Hopper y Blackwell), CPU y Vulkan.
- Opciones de despliegue: servidor propio wv-serve v2.0.5+ (`wv-serve --model Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-Weave --port 8080`, con auto-descubrimiento de topologia, bcache de GPU, cinch gate y drafters MTP/IsoWreath); se menciona DFlash2 empaquetado. No se indica soporte oficial de vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF.
- Latencia y throughput: no se han publicado cifras concretas. La decodificacion especulativa (MTP/IsoWreath/DFlash2) y el regimen de offload PCIe estan pensados para acelerar la generacion, pero sin cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-3.51bpw-Weave (esta ficha) | 95B / 7B activos | no disponible | KLD 0,03417 a 3,51 bpw; 93,95% Top-1 | mistral-5-ecosystem-open-weight-license | Hugging Face, 281 descargas, WIP |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | no disponible | modelo base de referencia, BF16 | no disponible en la informacion | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave (companero) | 95B / 7B activos | no disponible | mismo perfil de calidad, mayor velocidad en Blackwell sm_120 y ajuste a 4-16 GB | misma licencia | Hugging Face (Grawnch) |
| Otros MoE cuantizados de ~95B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Version WIP: el propio identificador del repositorio incluye "-wip" y la model card no documenta una version estable.
- Licencia "other" con nombre mistral-5-ecosystem-open-weight-license: es necesario leer LICENSE.md antes de uso comercial; no es equivalente a Apache 2.0 ni a MIT.
- Riesgo de alucinacion: inherente al base y acentuado por la cuantizacion; el KLD de 0,27094 en el suelo de Slab-A (tau = 1,01) indica degradacion significativa cuando se usa solo Slab-A.
- Idiomas: 12 idiomas declarados, pero sin evaluacion publicada por idioma; el OOD-6 mide multilingue y codigo poliglota pero no desglosa.
- Contexto: longitud de contexto no disponible en la informacion; no se puede planificar uso de ventana larga sin confirmarlo.
- La libreria es "custom" (weave / wv-serve): no hay garantia de soporte en el ecosistema estandar (vLLM, llama.cpp, TGI), lo que limita la portabilidad en produccion.
- La cuantizacion elástica y los drafters especulativos pueden introducir diferencias de salida dependiendo de la GPU, la topologia PCIe y el valor de tau; conviene validar regresiones con tau = 0 antes de fijar produccion.
- El repo pesa 96 GB: los entornos con cuotas de almacenamiento o ancho de banda limitado pueden sufrir al descargar.
- No se documenta tool calling ni modo pensamiento; no asumir estas capacidades sin validacion empírica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Grawnch/nemochonk-nano-95b-wv82-351-slipknot-wip
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version NVFP4 companion: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.51bpw-NVFP4-Weave
- Licencia: LICENSE.md del repositorio (referenciado en la model card)
- Papers, blogs, demos y repositorio de codigo: no disponibles en la informacion proporcionada.
