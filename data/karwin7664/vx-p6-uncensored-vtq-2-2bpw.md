# karwin7664/VX-P6-Uncensored-VTQ-2.2bpw

## Resumen
VX-P6-Uncensored-VTQ-2.2bpw es una cuantización GGUF v3 de muy baja precisión (2,38 bpw nominales, etiquetada como 2.2bpw en el nombre) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del checkpoint Qwen/Qwen3.8-Flash-Next. Lo desarrolla el usuario karwin7664 dentro del ecosistema Xceed (CUDAXceed/VoltaXceed y la herramienta de cuantización VTQ), y está orientado específicamente a GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V).

El modelo base es una arquitectura MoE de 48 capas con 176.943.899.520 parámetros totales según los metadatos del Hub, y esta build reparte los pesos entre 37,43 GB de shards GPU en formato vectorial/lattice VTQ y 28,80 GB de PLE (proyecciones de embedding) cuantizadas a IQ4_NL que residen en RAM. Incluye un drafter universal mtp.vxd para decodificación especulativa.

Su relevancia es técnica: propone un formato de cuantización sin calibración (zero-imatrix) con bloques de 128 elementos directamente consumibles por las instrucciones HMMA de Volta, lo que permite ejecutar un MoE de casi 177 000 millones de parámetros en hardware Volta sin staging en memoria compartida. Es un formato experimental y ligado a su propio motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp, 48 capas), decodificación especulativa con drafter mtp.vxd |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 lattice vector quantization (VTQ_T2 en gate/up y down de expertos MoE, 2,38 bpw), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (license: other) |
| Formato de pesos | GGUF v3 (tipos nativos VTQ_T2..VTQ_T5, IDs 64..69) + mtp.vxd |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer MoE identificado como qwen4exp con 48 capas. Esta build no se ha entrenado de nuevo: es una cuantización de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni procesos de RLHF/DPO del modelo base.

La innovación de esta ficha está en la cuantización y el mapeo al hardware. VTQ 1.0 es un esquema vectorial/lattice sin calibración (sin imatrix) que produce bloques GGUF de 128 elementos rebanables por filas. En tiempo de carga, VoltaXceed reordena esos bloques mediante memcpy en O(1) a super-tiles [M=8 × K=128] compatibles con mma.sync.aligned.m8n8k4 de Volta, eliminando el staging en memoria compartida (0 B SMEM), las barreras de warp, la multiplicación entera de 32 bits y los planos residuales xsum (0x6000 Direct-HMMA con residual central 0.0f). Los expertos MoE enroutados usan VTQ_T2 con SQNR de 10,22 dB (gate/up) y 10,21 dB (down). Se incluye un drafter universal mtp.vxd de 1,89 GB y vocabulario de draft de 64K, con compatibilidad declarada con drafters auxiliares vx-p6-ko-dmtp y vx-p6-ko-dflash2-gen3.

## Capacidades
- Generación de texto conversacional para los idiomas en, ko y zh.
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next (no cuantificados hasta el detalle en la información disponible).
- Soporte de decodificación especulativa mediante el drafter mtp.vxd incluido y drafters auxiliares compatibles.
- Variante "uncensored", derivada de Qwen3.8-Flash-Next-Uncensored, orientada a reducir rechazos de contenido.
- Ejecución en GPUs NVIDIA Volta mediante VoltaXceed (y en el resto de arquitecturas a través de los forks del ecosistema Xceed).
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- No se documentan tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso
- Inferencia de bajo coste en Tesla V100: aprovechar 3× V100-16GB o 2× V100-32GB para servir un MoE de 177 000 millones de parámetros cuantizado a 2,38 bpw, que sería inviable en BF16 con esa VRAM.
- Experimentación académica con cuantización lattice: el formato VTQ 1.0 y la receta zero-imatrix permiten evaluar la pérdida de calidad de un esquema vectorial frente a GGUF convencional, con SQNR medible por grupo de proyecciones.
- Investigación sobre decodificación especulativa: el drafter mtp.vxd y los drafters auxiliares de 4+1 tokens permiten medir speedups de aceptación sobre un modelo MoE real.
- Evaluación de modelos sin censura: análisis comparativo de tasas de rechazo y calidad conversacional entre la build sin censura y el checkpoint oficial Qwen3.8-Flash-Next.
- Desarrollo de kernels CUDA para sm_70: el mapeo directo a HMMA de Volta sirve como banco de pruebas para implementar super-tiles [8 × 128] sin shared memory.
- Prototipado de asistentes multilingües en inglés, coreano y chino con presupuesto limitado de VRAM, aceptando la degradación de cuantización.
- Archivo y distribución eficiente de pesos: 37,43 GB en shards GPU más 28,80 GB de PLE en RAM reducen notablemente el espacio frente a los 68,1 GB del repositorio completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Únicamente se reportan métricas de fidelidad de cuantización: SQNR de 10,22 dB para proyecciones gate/up y 10,21 dB para down en los expertos MoE ruteados, con Q8_0 declarado sin pérdida en proyecciones densas y BF16 en el router.

## Requisitos de hardware
- VRAM objetivo: 48 GB en shards GPU (37,43 GB) más 28,80 GB de RAM host para el PLE IQ4_NL.
- Configuraciones de referencia del autor: 3× Tesla V100-16GB o 2× Tesla V100-32GB, más RAM del sistema.
- GPUs recomendadas: Tesla V100 y Titan V (sm_70, ejecución nativa con VoltaXceed); el ecosistema declara compatibilidad con Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50) mediante sus forks.
- No cabe en GPUs de consumo con menos de 48 GB de VRAM agregada; las RTX 4090 (24 GB) y RTX 3090 (24 GB) no pueden albergar los shards GPU completos.
- Motor de despliegue: VoltaXceed (nativo) o CUDAXceed como hub unificado. Los tipos tensoriales GGUF VTQ_T2..VTQ_T5 (IDs 64..69) requieren decodificación nativa en VoltaXceed; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Motor | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-2.2bpw (esta build) | 176,9 B totales | VoltaXceed (GGUF VTQ) | 2,38 bpw VTQ + IQ4_NL | qwen-community-license-1.0 | HF, 1454 descargas |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | llama.cpp / GGUF estándar | cuantizaciones GGUF convencionales | qwen-community-license-1.0 | HF |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | transformers, endpoints | pesos originales (BF16/FP16) | qwen-community-license-1.0 | HF |
| Qwen/Qwen3.8-Flash-Next (base oficial) | no disponible | transformers, vLLM y endpoints | pesos originales | qwen-community-license-1.0 | HF |

## Limitaciones y advertencias
- Formato propietario y motor específico: los tipos VTQ_T2..VTQ_T5 (IDs 64..69) no los decodifica un GGUF estándar; sin VoltaXceed o un fork Xceed compatible no hay inferencia.
- Dependencia de hardware: optimizado para Volta sm_70; en otras arquitecturas requiere los forks específicos (TuringXceed, AmpereXceed, etc.) y se pierde la ruta nativa Direct-HMMA.
- Requiere 28,80 GB de RAM host adicionales para el PLE, lo que descarta hosts con poca memoria.
- Cuantización muy agresiva (2,38 bpw, SQNR ~10,2 dB en expertos): se espera degradación medible frente a pesos originales; no hay benchmarks publicados que la cuantifiquen.
- Modelo "uncensored": puede generar contenido no filtrado y no es apto para producción cara al público sin moderación externa.
- Idiomas limitados a en, ko y zh; no hay soporte declarado de castellano.
- Licencia community qwen con condiciones adicionales; revisar el archivo LICENSE antes de uso comercial.
- Sin datos de contexto máximo, parámetros activos, latencia ni throughput en la información disponible.
- Licencia declarada como "other" en el Hub con license_link: LICENSE, lo que introduce ambigüedad adicional sobre términos.
- El repositorio pesa 68,1 GB; la descarga exige gestionar shards GPU y PLE por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.2bpw
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork para Volta: https://github.com/wjsghk7664/VoltaXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
