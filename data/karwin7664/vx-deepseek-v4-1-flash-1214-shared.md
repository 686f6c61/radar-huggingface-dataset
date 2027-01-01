# karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared

## Resumen

VX-DeepSeek-V4.1-Flash-1214-Shared es un repositorio de pesos auxiliares ("sidecar") publicados por el usuario karwin7664 para el modelo DeepSeek-V4.1-Flash-1214, del que existen dos variantes base: la version original de deepseek-ai y la version sin censura de OpenUncensored. El repositorio no contiene el modelo completo, sino dos ficheros GGUF con las tablas de memoria condicional del mecanismo Engram (capas 1 y 14) y los pesos de vision del ViT y el aligner. Se distribuyen de forma independiente del tier de cuantizacion del backbone para que sean compartidos entre las distintas variantes VTQ del modelo.

Su relevancia practica es acotada pero concreta: permite completar el modelo principal en despliegues con el motor VoltaXceed (y el resto de motores de la familia CUDAXceed) para GPUs Volta sm_70 como la V100, con cuantizacion VTQ 1.0 de GGUF v3. El peso total del repositorio es de 203,7 GB y los metadatos del Hub indican 202.758.161.784 parametros para el modelo completo, dato que corresponde al modelo base y no a estos dos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo contiene pesos auxiliares) |
| Parametros totales | 202.758.161.784 (metadatos del Hub para el modelo base; no aplicable a los ficheros sidecar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 con UE8M0 (Engram); BF16 (Vision); VTQ 1.0 GGUF v3 para el backbone asociado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos ficheros: `DeepSeek-V4.1-Flash-1214-Engram-FP8.gguf` y `DeepSeek-V4.1-Flash-1214-Vision-BF16.gguf`) |

Detalle de los ficheros:

| Fichero | Formato | Tamano | Contenido |
|---|---|---|---|
| `DeepSeek-V4.1-Flash-1214-Engram-FP8.gguf` | FP8 E4M3 sin perdida mas UE8M0 y tablas hash I32/I64 precalculadas | 188,83 GiB | Tablas completas de memoria condicional Engram (capas 1 y 14) |
| `DeepSeek-V4.1-Flash-1214-Vision-BF16.gguf` | BF16 sin perdida | 925,6 MiB | ViT de 32 capas, aligner 3x3 y tokens delimitadores de imagen |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura completa del modelo DeepSeek-V4.1-Flash-1214, solo el contenido de los pesos auxiliares. Se mencionan de forma explicita dos subcomponentes. El primero es Engram, una estructura de memoria condicional con tablas hash indexadas (precalculadas en enteros de 32 y 64 bits) situada en las capas 1 y 14; se almacena en FP8 E4M3 con escala UE8M0 de forma sin perdida. El segundo es una torre de vision compuesta por un ViT de 32 capas, un aligner 3x3 y tokens delimitadores de imagen, almacenada en BF16 sin perdida.

El lado sin censura del modelo base, OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, segun la model card solo modifica 70 tensores densos del backbone (`layers.0..39.attn.wo_b` y `layers.10..39.ffn.shared_experts.w2`). Como consecuencia, tanto los pesos de Engram como los de vision son bit-identicos (SHA-256) a los de deepseek-ai/DeepSeek-V4.1-Flash-1214, lo que justifica que se compartan entre las dos variantes. La informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset o fases de RLHF/DPO no esta disponible.

## Capacidades

- No aplicable a estos ficheros aislados: no son un modelo ejecutable por si mismos y la model card no enumera capacidades del modelo base.
- La presencia de pesos de vision (ViT de 32 capas y aligner) esta documentada en la model card y es aplicable al modelo principal al que acompanan.
- Engram corresponde a un mecanismo de memoria condicional indexada por hash en las capas 1 y 14 del backbone.
- Compatibilidad con los motores CUDAXceed, VoltaXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed y TuringXceed para GPUs NVIDIA desde sm_61 hasta sm_121a, en arquitecturas MoE y densas.
- Soporte de ejecucion nativa en Volta sm_70 (V100 / Titan V), que es el objetivo principal del fork VoltaXceed.
- Pensada para combinarse con las cuantizaciones VTQ del backbone (por ejemplo, `VX-DeepSeek-V4.1-Flash-1214-Uncensored-VTQ-T3`), con despliegue en un directorio comun.
- Tool calling, agentes, modo de razonamiento, multilingue y demas capacidades del modelo base: no disponibles.

## Casos de uso

- Despliegue en V100 (sm_70): ambos sidecar en FP8 y BF16 encajan con el fork VoltaXceed para completar el modelo cuantizado VTQ sin re-descargar los pesos auxiliares; es el escenario explicito del autor.
- Despliegue multiampere de un mismo backbone: al ser independientes del tier de cuantizacion, los mismos ficheros sirven para VoltaXceed, AmpereXceed, HopperXceed o BlackwellXceed asociados al mismo modelo base.
- Versionado de pesos de memoria condicional: las tablas Engram con hash I32/I64 precalculadas permiten firmar y verificar por SHA-256 que coinciden con los de deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Modelos de vision-lenguaje: los 925,6 MiB de ViT de 32 capas, aligner y tokens delimitadores son el componente necesario para habilitar la entrada de imagen en el backbone que usa estos sidecar.
- Control de buenas practicas en despliegue de modelos sin censura: la model card documenta que las modificaciones de OpenUncensored se limitan a 70 tensores del backbone, lo que permite aislar que riesgos son heredados del backbone y cuales no provienen de estos ficheros.
- Reproduccion y trazabilidad en entornos de investigacion: dos ficheros GGUF con formatos FP8 y BF16, licencia MIT y sincronizacion SHA-256, de 203,7 GB totales, para auditoria de pesos en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para los ficheros sidecar: aproximadamente 188,83 GiB (Engram FP8) mas 925,6 MiB (Vision BF16); sin cuantificacion adicional documentada.
- La VRAM total real del despliegue anade los pesos del backbone VTQ, que no se detallan en esta informacion.
- GPU objetivo principal: Volta sm_70 (V100, Titan V), con VoltaXceed como build primario.
- Compatibles documentadas: Ampere sm_80/86 (A100, CMP 170HX, RTX 30), Ada sm_89 (RTX 40, L40S, RTX 6000 Ada), Hopper sm_90a (H100 SXM5/PCIe/NVL, H200, GH200), Blackwell sm_100a/103a/120a/121a (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark), Turing sm_75 (Quadro RTX 6000/8000, 2080 Ti, T4) en modo portable y generico sm_61..sm_121a mediante CUDAXceed.
- No es viable en consumer GPU por el tamano del sidecar (188,83 GiB) aunque el backbone se cuantifique a bajo bit.
- Opciones de despliegue: solo motores CUDAXceed/VoltaXceed y forks compatibles; VTQ 1.0 como cuantizador GGUF v3. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | VX-DeepSeek-V4.1-Flash-1214-Shared | DeepSeek-V4.1-Flash-1214 (deepseek-ai) | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored |
|---|---|---|---|
| Parametros | 202.758.161.784 (metadatos del Hub) | 202.758.161.784 (segun metadatos) | 202.758.161.784 (segun metadatos) |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | no disponible | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Disponibilidad | GGUF sidecar, 203,7 GB | no disponible | no disponible |
| Modificaciones | solo sidecar | no disponible | 70 tensores densos modificados (attn.wo_b, shared_experts.w2) |

No se han proporcionado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el backbone `VX-DeepSeek-V4.1-Flash-1214-*-VTQ-*` en el mismo directorio o mediante symlink, y en la practica un motor de inferencia de la familia CUDAXceed.
- Tamano operativo de 188,83 GiB solo para los pesos sidecar: no es desplegable en consumer GPU.
- Los metadatos de idiomas del Hub aparecen vacios, lo que limita la evaluacion multilingue.
- La model card no documenta datos de entrenamiento, benchmarks ni contexto, de modo que la comparacion en calidad debe hacerse contra la documentacion del modelo base original.
- El modelo base "Uncensored" elimina restricciones de contenido; los ficheros sidecar al ser bit-identicos al modelo de deepseek-ai solo heredan el sesgo del backbone original, pero el despliegue final con la variante sin censura asume sus riesgos.
- Licencia MIT en el Hub, pero conviene verificar si el modelo base impone condiciones adicionales, dado que no se detalla su licencia en la informacion disponible.
- Riesgo de alucinacion no evaluado: no hay informes de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-DeepSeek-V4.1-Flash-1214-Shared
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork Volta, sm_70): https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
