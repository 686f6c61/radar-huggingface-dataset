# karwin7664/VX-P6-Uncensored-VTQ-4.2bpw

## Resumen

VX-P6-Uncensored-VTQ-4.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next-Uncensored, derivado a su vez del Qwen3.8-Flash-Next de Qwen. Lo publica el usuario karwin7664 y está diseñado específicamente para GPUs NVIDIA Volta (sm_70: Tesla V100 y Titan V) usando el motor de inferencia VoltaXceed.

El modelo es de arquitectura MoE (mixture of experts), con 48 capas y 176.943.899.520 parámetros totales según los metadatos del Hub. La cuantización reduce el peso a 4,30 bits por peso (bpw) en el núcleo GPU (67,63 GB en shards) más 28,80 GB residentes en RAM para el módulo PLE en formato IQ4_NL. Emplea una receta sin calibración (sin imatrix), con cuantizaciones VTQ_T4 para expertos MoE enrutados, Q8_0 sin pérdida en proyecciones densas y BF16 en el router.

Es relevante ahora porque permite ejecutar un modelo MoE grande en hardware Volta, tarjetas con limitaciones de memoria y sin soporte nativo en la mayoría de los motores mainstream. Incluye además decodificación especulativa mediante un drafter universal mtp.vxd de 1,89 GB, pensado para acelerar la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 48 capas |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | VTQ 1.0 (VTQ_T2..VTQ_T5), 4,30 bpw, Q8_0, BF16, IQ4_NL |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (other) |
| Formato de pesos | GGUF v3 (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, etiquetado como qwen4exp y con 48 capas. Se trata de una arquitectura MoE con expertos enrutados cuantizados en VTQ_T4 tanto en gate/up como en down, con un SQNR de 22,31 dB en ambos casos; las proyecciones densas se mantienen en Q8_0 (sin pérdida) y el router en BF16. Esta cuantización VTQ 1.0 es un esquema de lattice quantization sin calibración (sin imatrix).

La innovación técnica destacada es la compatibilidad nativa con Volta sm_70 para HMMA: los bloques GGUF de 128 elementos se reordenan en carga mediante memcpy O(1) a super-tiles [M=8 × K=128] para `mma.sync.aligned.m8n8k4`, eliminando staging en shared memory (0 B SMEM), barreras de warp y multiplicaciones 32-bit IMUL. Se incluye un drafter universal mtp.vxd (1,89 GB) con vocabulario de borrador de 64K, compatible también con drafters auxiliares 4+1 del propio autor. No se detallan los datos de entrenamiento ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional y de razonamiento.
- Modelo MoE con expertos enrutados internos.
- Capacidad multilingüe limitada a inglés, coreano y chino.
- Decodificación especulativa integrada mediante drafter mtp.vxd.
- Modelo "uncensored" según la nomenclatura del autor (sin alineamiento restrictivo declarado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de modo thinking / etiquetas think: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Inferencia en GPUs Volta (V100, Titan V): el formato VTQ y el motor VoltaXceed están optimizados para sm_70, permitiendo ejecutar un modelo MoE de 176B en configuraciones de 80 GB de VRAM repartidas entre varias tarjetas (5× V100-16GB o 3× V100-32GB).
- Investigación sin restricciones de alineamiento: modelos marcados como "uncensored" se usan en estudios de seguridad de modelos, evaluación de jailbreaks y generación de contenido no filtrado en entornos controlados.
- Generación de texto multilingüe en inglés, coreano y chino: útil para pipelines que requieren procesar contenido en esos tres idiomas sin modelos separados.
- Aceleración con decodificación especulativa: el drafter mtp.vxd incluido reduce la latencia en generaciones largas en combinación con el modelo principal.
- Cuantización y despliegue GGUF en entornos personalizados: al usar tipos VTQ propietarios (64..69), requiere motores compatibles (VoltaXceed, CUDAXceed) y sirve en pipelines internos de inferencia con esa toolchain.
- Experimentación con nuevas técnicas de cuantización lattice: el modelo es un caso práctico de VTQ 1.0 sin calibración, usado para validar el pipeline de cuantización y comparar SQNR con cuantizaciones estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 80 GB repartidos (67,63 GB de shards GPU VTQ + drafter mtp.vxd de 1,89 GB) más 28,80 GB de PLE residente en RAM.
- Configuraciones recomendadas: 5× V100-16GB o 3× V100-32GB, más host con al menos 28,80 GB de RAM para el PLE.
- GPU compatibles según el autor: Volta sm_70 (V100, Titan V); además hay foros compatibles para Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a) mediante CUDAXceed o los forks correspondientes.
- No cabe en GPU de consumo simple (p. ej. RTX 4090 de 24 GB) en esta cuantización de 4,30 bpw: requiere múltiples GPUs o sharding.
- Motores de despliegue: VoltaXceed (primary para sm_70), CUDAXceed (hub), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed. Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no confirmada; los tipos tensor VTQ son propietarios.
- Throughput y latencia estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-4.2bpw | 176,9B (MoE, 48 capas) | no disponible | qwen-community-license-1.0 | GGUF v3 VTQ, solo motor VoltaXceed/CUDAXceed |
| Qwen/Qwen3.8-Flash-Next | 176,9B aprox. | no disponible | qwen-community-license-1.0 | Pesos originales en Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | 176,9B aprox. | no disponible | no disponible | Variante uncensored del base |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | 176,9B aprox. | no disponible | no disponible | GGUF estándar para llama.cpp |

El modelo objeto de la ficha se diferencia por la cuantización VTQ 1.0 y la compatibilidad optimizada con Volta; el GGUF de mradermacher apunta a cuantizaciones estándar (llama.cpp), sin las optimizaciones específicas de sm_70.

## Limitaciones y advertencias

- La denominación "uncensored" implica ausencia de alineamiento restrictivo: riesgo elevado de contenido sensible y de sesgos no mitigados. No está indicado para producción sin filtros adicionales.
- Riesgo de alucinación estándar en modelos de lenguaje sin datos específicos de evaluación; no hay benchmarks publicados para calibrarlo.
- Idiomas limitados a en, ko, zh: el rendimiento en castellano no está garantizado y no figura entre los idiomas declarados.
- Longitud de contexto no disponible: no puede planificarse su uso en tareas de contexto largo sin verificar el límite real.
- Compatibilidad restringida: los tipos tensor VTQ (IDs 64..69) requieren motores propietarios (VoltaXceed/CUDAXceed). El modelo no es directamente consumible por llama.cpp o vLLM estándar.
- Licencia qwen-community-license-1.0: revisar términos para uso comercial; contiene restricciones de comunidad que pueden no permitir uso libre en producción.
- Modelo redistribuido por un tercero (karwin7664), no por Qwen: la calidad de la cuantización y del proceso "uncensored" depende del autor secundario.
- Necesita 28,80 GB de RAM host para el PLE, lo que limita el despliegue a servidores con memoria suficiente, no a estaciones de consumo.
- No hay métricas de throughput/latencia; la decodificación especulativa con mtp.vxd puede no funcionar óptimamente fuera de los motores compatibles.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
