# karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw es un paquete de tablas de búsqueda n-grama Engram cuantizadas, publicado por el usuario karwin7664, que complementa al modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No se trata de un modelo completo, sino de un artefacto de cuantización que contiene únicamente los tensores engram de las capas 1 y 14 (768.022.850 filas de dimensión 256) empaquetados en formato FITQ 1.0 packedrow con 4,06 bits por peso.

El paquete resuelve un problema de distribución: en lugar de duplicar los 202,76 GB de tablas Engram originales en FP8 dentro de cada release cuantizado, este archivo único de 99,84 GB (92,99 GiB) puede combinarse con cualquier versión del modelo base publicada con la opción table omit mediante la herramienta fitq-engram-assembler. La reducción de tamaño es de 102,92 GB (un 50,8 %) respecto a los valores FP8 originales.

Es relevante para desarrolladores que despliegan variantes cuantizadas de DeepSeek-V4.1 en GPUs con VRAM estricta, ya que permite compartir las tablas Engram entre distintas configuraciones de bits por peso (2.0, 2.5, 3.0, 3.25, 3.5 bpw) sin descargas redundantes. El repositorio ocupa 99,8 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FITQ 1.0 packedrow (t4, effort keep64); paquete de tablas Engram del modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | 768.022.850 filas x d=256 en los tensores engram de layers.1 y layers.14; parametros totales del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 packedrow, 4,06 bpw (objetivo 4.0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | FITQ (engram_4bpw.fitq) |

## Arquitectura y entrenamiento

El paquete contiene dos tensores engram (layers.1.engram.embed.weight y layers.14.engram.embed.weight) con 768.022.850 filas de dimensión 256, cuantizados con el esquema FITQ 1.0 en modo packedrow, configuración t4 y esfuerzo keep64, lo que arroja 4,06 bits por peso. La fidelidad medida frente al original FP8 es de 0,99752 en similitud coseno por filas, dentro del 0,025 % respecto a la configuración keep1024. La integridad se ha validado con fitq verify (ok=True, sin errores ni avisos), y el SHA-256 del archivo engram_4bpw.fitq es 2b57cc4ba261d4934faaeda5f5b800c24ca3d24c32bbc1ccc4bdb8b4239a2c9f.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO) ni sobre el tipo de atención o innovaciones del mismo. El ensamblador fitq-engram-assembler es puro Python 3.9+ sin dependencias, con I/O en streaming de 8 MiB y verificación SHA-256, y no requiere GPU ni PyTorch.

## Capacidades

- Paquete de tablas Engram cuantizadas para el modelo base DeepSeek-V4.1-Flash-1214, orientado a la generación de texto una vez ensamblado con un release table omit.
- Reutilizable entre releases FITQ de 2.0, 2.5, 3.0, 3.25, 3.5 y 4.0 bpw del mismo modelo base.
- Verificación de integridad criptográfica mediante SHA-256 y fitq verify.
- Ejecución compatible con los motores de la familia Xceed: CUDAXceed (hub principal), AmpereXceed, VoltaXceed, AdaXceed, BlackwellXceed y TuringXceed.
- Soporte de GPUs NVIDIA desde sm_61 hasta sm_121a, con tiers primary, compatible y portable.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües o modos especiales del modelo base.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1214 cuantizado en GPUs con VRAM limitada: el paquete aporta las tablas Engram a 4,06 bpw, reduciendo a la mitad el peso de las mismas frente a FP8 y encajando en configuraciones de memoria más ajustadas.
- Distribución multi-bpw desde una única descarga: un equipo que mantiene varias versiones cuantizadas (2.0 a 4.0 bpw) descarga este archivo una sola vez y lo combina con cada release table omit mediante fitq-engram-assembler.
- Integración en pipelines de CI/CD: el ensamblador puro Python sin dependencias facilita automatizar la unión de la tabla Engram con el modelo base dentro de contenedores de build, con verificación SHA-256.
- Inferencia en hardware Ampere (A100, RTX 30): los forks AmpereXceed y VoltaXceed dan soporte nativo a este paquete en GPUs sm_80/86 y sm_70.
- Evaluación de fidelidad de cuantización: la métrica de similitud coseno por filas (0,99752) permite comparar configuraciones keep64 frente a keep1024 antes de adoptar 4,0 bpw en producción.
- Investigación sobre cuantización trellis: el formato FITQ 1.0 packedrow y las herramientas fitq-Volta permiten analizar el impacto de distintos bpw en el comportamiento del modelo base.
- Inferencia en GPUs Turing (T4, 2080 Ti) mediante TuringXceed en tier portable, útil para entornos de bajo presupuesto o servidores antiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica de fidelidad | Valor |
|---|---|
| Similitud coseno por filas (keep64 vs FP8) | 0,99752 |
| Diferencia frente a keep1024 | 0,025 % |
| Tamano empaquetado | 99,84 GB (92,99 GiB) |
| Tamano original FP8 | 202,76 GB (188,83 GiB) |
| Reduccion | 102,92 GB (-50,8 %) |

## Requisitos de hardware

- VRAM para la tabla Engram: 99,84 GB (92,99 GiB) en disco; en memoria durante la inferencia depende del motor y del reparto de tablas, no especificado.
- El modelo base completo DeepSeek-V4.1-Flash-1214 no está incluido en este repositorio; el repo total ocupa 99,8 GB.
- GPUs compatibles según la model card: NVIDIA sm_61 a sm_121a, incluyendo V100, A100, RTX 30, RTX 40, B200, RTX PRO 6000 y DGX Spark.
- Motores: CUDAXceed (hub principal), AmpereXceed (A100, CMP 170HX, RTX 30), VoltaXceed (V100, Titan V), AdaXceed (RTX 40, L40S, RTX 6000 Ada), BlackwellXceed (B200, RTX PRO 6000, RTX 50, DGX Spark) y TuringXceed (2080 Ti, T4, Quadro RTX).
- Herramientas: fitq-engram-assembler (Python 3.9+ stdlib, sin GPU) y fitq-Volta (cuantizador FITQ 1.0 / FITQ-128 trellis).
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Naturaleza | Tamano | Licencia | Contexto |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw | Paquete de tablas Engram cuantizadas (FITQ 4,06 bpw) | 99,84 GB | MIT | no disponible |
| DeepSeek-V4.1-Flash-1214 original | Modelo completo (FP8) | tablas Engram de 202,76 GB | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4 | Release cuantizado table omit del mismo modelo base | no disponible | MIT | no disponible |

No se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo ejecutable por sí mismo: requiere ensamblarlo con un release table omit del modelo base mediante fitq-engram-assembler.
- La licencia MIT del paquete no cubre necesariamente la del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, cuya licencia no se indica en la información disponible; conviene verificar antes de uso comercial.
- La cuantización a 4,06 bpw introduce una pérdida de fidelidad de 0,99752 en similitud coseno; no hay evaluación de impacto en benchmarks de tarea final.
- Los repositorios asociados (CUDAXceed y forks) tienen pocas referencias visibles y 0 descargas registradas en el paquete, por lo que el soporte de la comunidad es limitado.
- La ejecución requiere GPUs NVIDIA; no hay soporte documentado para AMD, Apple Silicon o CPU.
- No se dispone de información sobre idiomas, sesgos, alucinación o comportamiento multilingüe del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Ensamblador: https://github.com/wjsghk7664/fitq-engram-assembler
- Hub principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed, https://github.com/wjsghk7664/TuringXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Patrocinios: https://github.com/sponsors/wjsghk7664
- Release relacionado: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4
