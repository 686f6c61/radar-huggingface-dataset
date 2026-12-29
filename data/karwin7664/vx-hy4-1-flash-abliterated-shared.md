# karwin7664/VX-Hy4.1-flash-Abliterated-Shared

## Resumen

VX-Hy4.1-flash-Abliterated-Shared es un conjunto de sidecars GGUF v3 compartidos (tabla Engram en Q8_0, Vision en BF16 y drafter DFly2.1 en Q8_0) publicados por karwin7664 para el modelo abliterado `mazinb/Hy4.1-flash-Abliterated`, a su vez derivado de `tencent/Hy4.1-flash`. No es un modelo completo: es el complemento de 69,3 GB que los shards `VX-Hy4.1-flash-Abliterated-VTQ-*` necesitan para ejecutarse en los motores CUDAXceed y VoltaXceed (y sus forks por arquitectura: Turing, Ampere, Ada, Hopper y Blackwell).

El modelo base es un MoE multimodal de 63.360.615.936 parámetros con capacidad de image-text-to-text y soporte para inglés, coreano, chino y japonés. La variante "Abliterated" aplica una técnica de abliteración que elimina direcciones de rechazo del espacio de activaciones, de modo que el modelo responde sin las restricciones de seguridad del modelo original; la cuantización VTQ 1.0 se aplica sin calibración.

Es relevante ahora porque demuestra una arquitectura de despliegue poco habitual: separación de sidecars compartidos entre todos los niveles de cuantización VTQ, con verificación de integridad independiente en cabecera GGUF v3 y escalas de bloque verificadas, además de soporte declarado para un rango muy amplio de GPUs NVIDIA desde Volta hasta Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (base tencent/Hy4.1-flash) con tabla Engram y drafter DFly2.1 |
| Parámetros totales | 63.360.615.936 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | VTQ 1.0 (Q8_0 en sidecars Engram y DFly2.1; BF16 en Vision) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | tencent-hy-license (categorizada como "other") |
| Formato de pesos | GGUF v3 (sidecars) |

Archivos incluidos en el repositorio:

| Archivo | Función | Bytes | Tamaño |
|---|---|---:|---:|
| `Hy4.1-flash-Abliterated-Engram-Q8_0.gguf` | Sidecar tabla Engram Q8_0 | 67.321.139.936 | 62,70 GiB |
| `Hy4.1-flash-Abliterated-Vision-BF16.gguf` | Sidecar visión BF16 | 1.044.397.696 | 0,97 GiB |
| `VX-Hy4.1-flash-Abliterated-DFly21-Q8_0.gguf` | Sidecar drafter DFly2.1 Q8_0 | 910.535.488 | 0,85 GiB |
| `LICENSE` | Texto de licencia upstream | 13.942 | 13.942 B |
| `manifest.json` | Manifiesto de conversión y verificación | 1.196 | 1.196 B |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 63.360 millones de parámetros con pipeline image-text-to-text que acepta entradas de texto e imagen. La variante denominada "Engram" es una tabla adicional cuantizada a Q8_0; no se especifica en la información disponible su función concreta dentro del modelo, aunque su nombre sugiere una memoria de asociación o tabla de embeddings de gran tamaño (62,70 GiB para 67.321.139.936 bytes).

El componente "DFly2.1" actúa como drafter para decodificación especulativa, es decir, un modelo pequeño en Q8_0 que propone tokens que el modelo grande valida en paralelo. La conversión se realiza con el script `convert_hy41_abliterated_vtq.py --mode shared --source-repo mazinb/Hy4.1-flash-Abliterated` y la verificación de integridad incluye cabecera GGUF v3, alineación y comprobación de escalas de bloque finitas y no nulas en todos los archivos, más `SHA256SUMS.txt`. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La ablación ("abliterated") se aplica sobre `tencent/Hy4.1-flash` mediante la variante de mazinb (`mazinb/Hy4.1-flash-Abliterated`) antes de cuantizar. La cuantización VTQ 1.0 es sin calibración y opera por vectores/redes, según el repositorio VTQ del autor.

## Capacidades

- Generación de texto y capacidades multimodales image-text-to-text, con sidecar Vision en BF16 (0,97 GiB).
- Razonamiento y generación de código y matemáticas: presumiblemente en línea con el modelo base, pero no hay benchmarks disponibles en la información.
- Decodificación especulativa mediante el drafter DFly2.1 Q8_0 (sidecar de 0,85 GiB).
- Soporte multilingüe declarado: inglés, coreano, chino simplificado y japonés.
- Carácter "uncensored": la abliteración elimina los mecanismos de rechazo del modelo base.
- Soporte de ejecución multi-arquitectura mediante los forks de CUDAXceed: Volta (sm_70), Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- No hay información sobre tool calling, function calling ni uso como agente.

## Casos de uso

- Despliegue de inferencia multimodal en GPUs de gama amplia: el conjunto de sidecars permite ejecutar el modelo base en GPUs desde Volta (V100) hasta Blackwell (B200) mediante CUDAXceed o su fork de arquitectura correspondiente, cubriendo desde tarjetas de centro de datos hasta RTX 50.
- Decodificación especulativa en producción: el drafter DFly2.1 Q8_0 reduce la latencia de generación al proponer tokens que el MoE de 63 mil millones valida, un patrón útil en servicios con requisitos interactivos.
- Aplicaciones multimodales en producción sin dependencia de servicios en la nube: el modelo acepta imagen y texto como entrada, lo que permite procesamiento de documentos, capturas de pantalla y contenidos visuales en infraestructura propia.
- Evaluación de riesgos y estudios de seguridad: al tratarse de una variante abliterada con sidecars etiquetados y hashes verificables, es útil para investigadores que comparan el comportamiento de un modelo antes y después de eliminar direcciones de rechazo.
- Integración en pipelines de CI/CD de inferencia: la separación entre shards VTQ y sidecars compartidos permite actualizar o fijar una versión de sidecars mediante `SHA256SUMS.txt` en procesos de despliegue reproducibles.
- Atención multilingüe en inglés, coreano, chino y japonés: aplicable a asistentes y procesamiento de documentos en usuario final en esos cuatro idiomas.
- Uso como base para cuantizaciones adicionales o ajuste fino: el autor proporciona receta de conversión (`convert_hy41_abliterated_vtq.py --mode shared`) que podría servir de plantilla, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio completo: 69,3 GB (64,52 GiB) de sidecars; hay que sumar el tamaño de los shards `VX-Hy4.1-flash-Abliterated-VTQ-*` correspondientes al nivel de cuantización elegido, no disponibles en esta información.
- VRAM mínima estimada: no disponible de forma exacta, pero superior a los 64,52 GiB de sidecars más los shards VTQ; se necesita al menos un nodo multi-GPU o una GPU con más de 80 GB en la práctica.
- GPUs recomendadas: el soporte declarado cubre toda la familia NVIDIA desde Volta hasta Blackwell. Para el tamaño del conjunto completo, H100 SXM5/PCIe/NVL, H200, GH200, B200, B300 Ultra y RTX PRO 6000 son las opciones con memoria suficiente.
- Compatibilidad con GPUs de consumo: el soporte de motor incluye Turing (RTX 2080 Ti), Ampere (RTX 30), Ada (RTX 40) y Blackwell (RTX 50), pero el volumen total de pesos (más de 64 GiB solo en sidecars) hace improbable que quepa en una única GPU de consumo con menos de 128 GB de VRAM; no se ha publicado un nivel de cuantización VTQ cuya suma con los sidecars quepa en 24 GB.
- Opciones de despliegue: CUDAXceed como hub unificado y los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. No hay información sobre soporte con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos publicados en la información disponible sobre alternativas del mismo tamaño (MoE multimodal de ~63B). Se pueden citar los modelos que forman la cadena de derivación:

| Modelo | Rol | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `tencent/Hy4.1-flash` | Modelo base original | 63.360.615.936 | tencent-hy-license | Hugging Face |
| `mazinb/Hy4.1-flash-Abliterated` | Base abliterada, sin cuantizar | 63.360.615.936 | tencent-hy-license (derivada) | Hugging Face |
| `karwin7664/VX-Hy4.1-flash-Abliterated-Shared` | Sidecars GGUF v3 compartidos | (pesos del modelo base) | tencent-hy-license | Hugging Face, 1.138 descargas |

No hay información sobre modelos similares de terceros (como alternativas MoE multimodales de ~60B) en los datos proporcionados.

## Limitaciones y advertencias

- Es un conjunto de sidecars, no un modelo autónomo: no puede ejecutarse sin los shards `VX-Hy4.1-flash-Abliterated-VTQ-*`, que no están incluidos en este repositorio.
- La abliteración elimina las negativas de seguridad del modelo base. El modelo puede generar contenido que el modelo original rechazaría, incluyendo contenido peligroso o no deseado; es un riesgo significativo en producción.
- Licencia `tencent-hy-license` con etiqueta "other": las condiciones de uso comercial y de redistribución deben revisarse en el archivo `LICENSE`; no se pueden asumir permisos por defecto.
- No hay datos de benchmarks ni de evaluación de calidad tras la abliteración; se desconoce el impacto de este proceso en el rendimiento en tareas de razonamiento y código.
- Solo se declaran cuatro idiomas (en, ko, zh, ja); no se garantiza el comportamiento en otros como el castellano.
- Riesgo de alucinación: no cuantificado en la información disponible.
- El pipeline image-text-to-text depende del sidecar Vision en BF16 y de la compatibilidad del motor; sin CUDAXceed o un fork compatible, no hay información de que sea utilizable con otros runtimes.
- La arquitectura MoE con 63 mil millones de parámetros y sidecars de 69 GB exige infraestructura de centro de datos; el despliegue en GPUs de consumo no está documentado y es inviable en un solo dispositivo de menos de 128 GB de VRAM con los datos disponibles.
- Los hashes SHA-256 y el `SHA256SUMS.txt` permiten verificar integridad, pero no existe información sobre auditoría externa de la conversión ni de la abliteración.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-Shared
- Modelo base abliterado: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- CUDAXceed (hub principal): https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- VoltaXceed (Volta, sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (Turing, sm_75): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (Ampere, sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (Ada Lovelace, sm_89): https://github.com/wjsghk7664/AdaXceed
- HopperXceed (Hopper, sm_90a): https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed (Blackwell, sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador VTQ 1.0): https://github.com/wjsghk7664/VTQ
