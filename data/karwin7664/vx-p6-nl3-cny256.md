# karwin7664/VX-P6-NL3-CNY256

## Resumen
VX-P6-NL3-CNY256 es una cuantización comunitaria de 3 bits no lineal (`NL3-CNY256`) de Qwen3.8-Flash-Next, un modelo MoE de arquitectura `qwen4exp` con 48 capas y 176.943.899.520 parámetros de pesos completos (512 expertos, top-k 10 según la model card). La publicación corre a cargo del usuario karwin7664 y su objetivo es hacer 100 % residente en VRAM de 64 GB un modelo de esta escala, sin fallos de expertos (zero expert misses), empaquetando pesos densos, expertos enrutados y una tabla PLE de 28,8 GB en memoria RAM.

El interés técnico está en la combinación de tres piezas: cuantización no lineal calibrada con Hessian (column-Nyström rango 256, 300K tokens de calibración multilingües y de código), tipos de tensor propios `NL3_32`/`NL3_8` (IDs 51/53) y un borrador de decodificación especulativa Multi-Token Prediction (`mtp.vxd`, 1,89 GB) que el motor detecta automáticamente. Según la model card, esto permite un decodificado de 114,5 a 295,5 tokens/s (2,58x) sin GPUs adicionales y con 0 discrepancias.

Es relevante ahora porque está orientado a hardware Volta (V100, `sm_70`), es decir, GPU de segunda mano y coste bajo por VRAM, mediante los motores VoltaXceed/CUDAXceed, y no es compatible con `llama.cpp` estándar para los tipos `NL3_*`. Es un modelo de texto, sin capacidades multimodales declaradas, con idiomas en/ko/zh y licencia qwen-community-1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`general.architecture == "qwen4exp"`), 48 capas, configuración de expertos `512E-K10` |
| Parámetros totales | 176.943.899.520 (dato de metadatos del Hub, pesos completos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `NL3_32` y `NL3_8` (3 bits no lineal embebido en L4, tipos de tensor 51/53); calibración `NL3-CNY256` (column-Nyström rango 256 + diagonal exacta + block-LDLQ); tag `imatrix` |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (campo de licencia `other`) |
| Formato de pesos | GGUF (repositorio de 86,2 GB) más `mtp.vxd` (1,89 GB) como borrador especulativo |

## Arquitectura y entrenamiento
La arquitectura base es un MoE de 48 capas con 512 expertos y top-k 10 (`512E-K10`), identificada internamente como `qwen4exp`. No se dispone de datos sobre el preentrenamiento original de Qwen3.8-Flash-Next (número de tokens, composición del dataset, si hubo RLHF o DPO): esa información no está en el material disponible. Sí se describe elaboración posterior: 27 capas MoE enrutadas (`gate_up_proj`) se recuantizan con calibración Hessiana basada en sketching de column-Nyström de rango 256, diagonal exacta y block-LDLQ, sobre un conjunto de 300K tokens multilingües y de código, proyectando a libros de códigos escalares no lineales de 8 niveles. La cuantización está empaquetada de forma alineada para kernels de dequantización de warp y Tensor Core en VoltaXceed.

Se incluye un borrador de decodificación especulativa de tipo Multi-Token Prediction en un único archivo `mtp.vxd` (1,89 GB, huella `5a393b88a1ee86be`), que VoltaXceed detecta automáticamente. La distribución en el repositorio es: fragmentos 1-3 (55,5 GB) con todos los pesos densos y los 24.576 expertos enrutados, para 4x V100-SXM2 de 16 GB (16+16+32 GB = 64 GB) o una GPU de 80 GB; fragmento 4 (28,8 GB) con la tabla PLE residente en RAM y mapeada por page cache. Los tipos de tensor propios requieren motores específicos (CUDAXceed o forks como VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).

## Capacidades
- Generación de texto conversacional (etiqueta `conversational`, pipeline `text-generation`).
- Razonamiento y código: la calibración incluye 300K tokens multilingües y de código; no se publican resultados específicos.
- Soporte multilingüe limitado a inglés, coreano y chino.
- Decodificación especulativa mediante MTP (`mtp.vxd`), con 0 discrepancias reportadas y 2,58x de aceleración en decodificación.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Visión, audio o modo de pensamiento (etiquetas think): no disponible.

## Casos de uso
- Inferencia de modelos de 176,9B en infraestructura Volta de segunda mano: usar 4x V100-16GB o una GPU de 80 GB permite servir el modelo con los 24.576 expertos en VRAM y la tabla PLE en RAM, evitando los 18,9 GB adicionales de VRAM que exigiría.
- Investigación en cuantización de bajo bit: institución o laboratorio que evalúe el impacto de cuantización no lineal calibrada (NL3) frente a RTN uniforme de 3 bits en capas MoE de gran tamaño, con el repo de 86,2 GB como objeto de estudio.
- Serving conversacional multilingüe en inglés, coreano y chino sobre V100: el modelo base usa esos tres idiomas y la decodificación especulativa eleva el rendimiento a 295,5 tokens/s en hardware sin Tensor Cores modernos, donde el código está cuantizado para dequantización alineada.
- Experimentos de decodificación especulativa: integrar `mtp.vxd` en pipelines de VoltaXceed para medir 114,5 vs. 295,5 tokens/s y validar la ausencia de discrepancias en entornos con GPUs limitadas.
- Documentación técnica y generación de código en inglés/coreano/chino: con la calibración en código y su longitud de pesos completa, para tareas de generación de texto asistido en entornos air-gapped con V100.
- Evaluación comparativa de motores CUDA: usar el modelo para validar el soporte de `sm_70` frente a `sm_75`, `sm_80`, `sm_89`, `sm_90a` y `sm_100a`/`120a` en los forks de CUDAXceed antes de migrar cargas de trabajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son de decodificación: 114,5 a 295,5 tokens/s (2,58x) con `mtp.vxd` y 0 discrepancias, según la model card, sin detalle de hardware concreto ni longitud de secuencia.

## Requisitos de hardware
- VRAM: residente 100 % en 64 GB (fragmentos 1-3 = 55,5 GB; fragmento 4, tabla PLE de 28,8 GB, mapeado en RAM por page cache). También válido en 1x 80 GB.
- GPU recomendadas: 4x V100-SXM2 16 GB (16+16+32 GB), o 1x GPU de 80 GB. El tag `v100` y la documentación apuntan a Volta como objetivo primario; los forks listan además architectures Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_100a/103a/120a/121a`).
- GPU de consumidor: no cabe en RTX 3090/4090 de 24 GB ni en RTX 5090 de 32 GB sin offload parcial; no se documenta un modo de despliegue en consumer que no sea con GPU de 80 GB o múltiples V100.
- Motores de despliegue: CUDAXceed (hub unificado) o forks por arquitectura (VoltaXceed `>= v0.1.1`, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). `llama.cpp` estándar no decodifica los tipos `NL3_*`.
- Latencia y throughput: 114,5 tokens/s sin borrador, 295,5 tokens/s con `mtp.vxd` (2,58x), 0 discrepancias; hardware y longitud de secuencia no especificados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Compatibilidad con llama.cpp |
|---|---|---|---|---|---|
| VX-P6-NL3-CNY256 | 176,9B (MoE 512E-K10) | no disponible | GGUF con `NL3_32`/`NL3_8` + `mtp.vxd` | qwen-community-1.0 | No (tipos de tensor 51/53 propietarios) |
| Qwen3.8-Flash-Next (base) | 176,9B (MoE 512E-K10) | no disponible | pesos originales | qwen-community-1.0 | no disponible |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | GGUF (GSQ-RCO) | no disponible | no disponible |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento frente a alternativas. La ventaja declarada de esta variante es la residencia completa en 64 GB de VRAM (zero expert misses) y el borrador MTP preconvertido.

## Limitaciones y advertencias
- Compatibilidad muy restringida: los tipos de tensor `NL3_32`/`NL3_8` no son decodificables por `llama.cpp` estándar ni por vLLM, TGI u Ollama sin adaptación; el requisito es CUDAXceed o un fork compatible.
- Dependencia del ecosistema: funciona con VoltaXceed `>= v0.1.1` y repositorios de un único autor (karwin7664); riesgo de continuidad y de mantenimiento en producción.
- Licencia `qwen-community-1.0` marcada como `other`: requiere revisión del archivo LICENSE antes de uso comercial; no es una licencia residualmente permisiva de tipo Apache 2.0.
- Cobertura de idiomas limitada a en, ko, zh: no hay soporte declarado para castellano, con lo que la calidad en español no está garantizada.
- Cuantización de 3 bits no lineal sobre capas MoE: aunque calibrada con 300K tokens, no se publican métricas de degradación frente al modelo original; el riesgo de alucinación y de deriva en tareas de razonamiento no está cuantificado.
- Requisito de memoria y hardware: 64 GB de VRAM reales más 28,8 GB de RAM mapeados; no hay cuantizaciones alternativas publicadas (no disponible) para entornos de 24-32 GB.
- `mtp.vxd` está etiquetado como opcional y dependiente del motor; su fingerprint puede invalidar el uso si cambia el archivo o la versión del motor.
- Datos no disponibles: parámetros activos, longitud de contexto, resultados de benchmarks, sesgos conocidos.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Repositorio unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork primario para V100): https://github.com/wjsghk7664/VoltaXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (plantilla con modelo): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-NL3-CNY256
- RunPod: https://runpod.io?ref=f5b5tjov
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización intermedia: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
