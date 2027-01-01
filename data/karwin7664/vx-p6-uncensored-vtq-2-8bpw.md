# karwin7664/VX-P6-Uncensored-VTQ-2.8bpw

## Resumen

VX-P6-Uncensored-VTQ-2.8bpw es una cuantización GGUF v3 del modelo Qwen3.8-Flash-Next-Uncensored (derivado a su vez de Qwen/Qwen3.8-Flash-Next), publicada por el usuario karwin7664. Se trata de una build de tipo MoE con aproximadamente 176.900 millones de parámetros totales en pesos completos, cuantizada con el esquema propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization) y orientada de forma explícita a GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V).

El objetivo del autor es ofrecer una versión "sin censura" del modelo base que pueda ejecutarse con decodificación especulativa (borrador universal `mtp.vxd` incluido) en hardware Volta, que normalmente queda fuera de las optimizaciones modernas de Tensor Cores. La build se distribuye en dos componentes: shards GPU de 47,49 GB (~3,02 bpw efectivos) y una parte de embeddings PLE en formato IQ4_NL de 28,80 GB residente en RAM, lo que exige al menos 64 GB de VRAM agregada (4× V100-16GB o 2× V100-32GB) más 28,80 GB de RAM de sistema.

La relevancia actual radica en su enfoque de cuantización libre de calibración (sin imatrix), su arquitectura directa sobre HMMA de Volta y la disponibilidad de cuantizaciones alternativas en GGUF. El repositorio acumula 1352 descargas y se actualizó por última vez el 30 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), 48 capas, base Qwen3.8-Flash-Next (`qwen4exp`) |
| Parámetros totales | 176.943.899.520 (~176,9 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el paquete incluye vocabulario de borrador de 64K tokens para especulación) |
| Tipos de cuantización | VTQ 1.0: `VTQ_T2P5` (gate/up), `VTQ_T3` (down) para expertos MoE; `Q8_0` sin pérdida para proyecciones densas; `BF16` para router; `IQ4_NL` para PLE (28,80 GB en RAM); media ~3,02 bpw |
| Idiomas soportados | inglés, coreano, chino |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF v3 (bloques de 128 elementos); incluye `mtp.vxd` (borrador universal, 1,89 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.8-Flash-Next (`qwen4exp`) con 48 capas y diseño MoE. La cuantización VTQ 1.0 se aplica de forma jerárquica: los expertos enrutados usan `VTQ_T2P5` en las proyecciones gate/up y `VTQ_T3` en las proyecciones down, con valores reportados de SQNR de 12,81 dB y 16,17 dB respectivamente; el router se mantiene en BF16 y las proyecciones densas en Q8_0 sin pérdida.

La innovación técnica clave es el mapeo directo sobre HMMA de Volta: los bloques GGUF de 128 elementos (capa 1) se reordenan en tiempo de carga mediante memcpy O(1) en super-tiles `[M=8 × K=128]` compatibles con la instrucción `mma.sync.aligned.m8n8k4` (capa 2), eliminando staging en memoria compartida (0 B de SMEM), barreras de warp, multiplicaciones IMUL de 32 bits y planos residuales xsum. El proceso de cuantización es libre de calibración (zero-imatrix).

No se han publicado detalles sobre datos de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código (capacidades heredadas del modelo base Qwen3.8-Flash-Next; sin datos específicos publicados en la ficha).
- Decodificación especulativa mediante el borrador universal `mtp.vxd` incluido, con vocabulario de borrador de 64K tokens.
- Modo "uncensored": el modelo base ha sido modificado para eliminar filtros de contenido.
- Compatible con endpoints y pipeline `text-generation`.
- Soporte nativo en GPU NVIDIA Volta (V100, Titan V) y, según el ecosistema declarado, en Turing, Ampere, Ada, Hopper y Blackwell mediante los forks correspondientes de Xceed.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión/audio): no disponible.

## Casos de uso

- Despliegue en clústeres Volta existentes: la build está diseñada específicamente para sm_70, lo que permite reutilizar flotas de V100 (4× V100-16GB o 2× V100-32GB) sin migrar a Ampere o Hopper para ejecutar un MoE de este tamaño.
- Investigación sobre cuantización sin calibración: permite comparar el esquema VTQ 1.0 frente a GGUF estándar (Q4_K_M, IQ4_XS) en un MoE real, con SQNR medible por tipo de capa.
- Generación de texto en producción con throughput elevado: la decodificación especulativa con el borrador `mtp.vxd` reduce la latencia por token en modelos MoE grandes.
- Uso conversacional multilingüe (inglés, coreano, chino) en aplicaciones que requieran esos tres idiomas sin filtros de contenido del proveedor original.
- Integración en entornos corporativos con restricciones de hardware: al requerir solo 64 GB de VRAM agregada más RAM de sistema, encaja en estaciones con 2× V100-32GB.
- Evaluación de seguridad y análisis de riesgo de modelos "uncensored": útil para estudios sobre el impacto de eliminar los filtros en modelos base.
- Benchmarking de frameworks de inferencia: permite comparar CUDAXceed y sus forks (VoltaXceed, AmpereXceed, etc.) sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada por el autor es el SQNR de la cuantización VTQ 1.0 (12,81 dB en `VTQ_T2P5`, 16,17 dB en `VTQ_T3`), que mide fidelidad numérica, no calidad de modelo.

## Requisitos de hardware

- VRAM estimada: al menos 64 GB agregados (shards GPU de 47,49 GB a 3,02 bpw), repartidos en 4× V100-16GB o 2× V100-32GB.
- RAM de sistema: 28,80 GB adicionales para la parte PLE (IQ4_NL), residente en memoria host.
- GPU objetivo: NVIDIA Volta (V100-16GB, V100-32GB, Titan V); compatible con Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell según el ecosistema Xceed.
- No cabe en GPU consumer estándar: una RTX 4090 de 24 GB no puede ejecutar la build completa en un solo dispositivo.
- Despliegue: CUDAXceed (hub principal) y forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; hay plantillas de despliegue en la nube (Vast.ai y RunPod) enlazadas en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Hardware objetivo |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-2.8bpw (este) | 176,9 mil millones | no disponible | qwen-community-license-1.0 | GGUF v3 + VTQ 1.0 | Volta (sm_70) |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | qwen-community-license-1.0 | GGUF | GPU NVIDIA genérica |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | qwen-community-license-1.0 | safetensors (probable) | GPU NVIDIA genérica |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | qwen-community-license-1.0 | safetensors | GPU NVIDIA genérica |

No se dispone de comparación de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": los filtros de contenido han sido eliminados, por lo que puede generar contenido dañino, ilegal o inapropiado. No es adecuado para uso público sin capas de moderación adicionales.
- Sesgos: no hay documentación sobre sesgos en inglés, coreano o chino.
- Riesgo de alucinación: probablemente elevado tras la modificación "uncensored", sin evaluación publicada.
- Licencia qwen-community-license-1.0: verificar restricciones para uso comercial, ya que la licencia padre puede imponer condiciones adicionales al ser un modelo derivado.
- Idiomas limitados a inglés, coreano y chino; no hay soporte declarado de castellano.
- Requisitos de hardware muy específicos: la build VTQ está optimizada para Volta y depende de CUDAXceed/VoltaXceed; no es directamente ejecutable con llama.cpp, vLLM ni Ollama estándar.
- La parte PLE (28,80 GB) debe residir en RAM host, lo que puede introducir latencias adicionales y requiere un sistema con al menos 32 GB de RAM libre.
- El repositorio no tiene likes ni documentación de benchmarks, lo que indica un uso limitado y poca validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-2.8bpw
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base (uncensored): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
