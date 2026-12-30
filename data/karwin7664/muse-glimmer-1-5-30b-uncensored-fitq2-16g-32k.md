# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k es una cuantizacion trellis FITQ 2.0 del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664. Se trata de un checkpoint image-text-to-text de proposito conversacional, con una ventana de contexto de 32 000 tokens y un bitrate efectivo de 3,24 bits por peso en 5 shards safetensors. La cuantizacion emplea redondeo trellis de dos caras sobre la salida oculta (`H_out`) y fue verificada frente al modelo original en BF16 mediante `fitq eval`.

El objetivo practico de esta version es reducir el peso del modelo para que quepa en GPUs de 16 GB de VRAM con 32k de contexto: el peso de texto ocupa 11,69 GiB, la parte de vision 1,35 GiB en formato fq6 y la cache KV de 32k requiere 0,482 GiB en FP16 o 0,241 GiB en INT8. El modelo base conserva los metadatos del Hub con 4 510 993 808 parametros de pesos completos, aunque la denominacion comercial habla de 30B; el repositorio completo ocupa 14,0 GB.

Es relevante ahora porque combina tres factores poco frecuentes: una variante sin filtros de contenido (uncensored), capacidad de vision y un formato de cuantizacion nuevo orientado a inferencia nativa con Tensor Cores a traves del ecosistema CUDAXceed. No obstante, la informacion publicada es escasa en cuanto a datos de entrenamiento, benchmarks y evaluaciones independientes, por lo que cualquier adopcion en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint trellis FITQ 2.0 sobre Muse-Glimmer; la model card no detalla la arquitectura interna) |
| Parametros totales | 4 510 993 808 (metadatos del Hub); la denominacion del modelo indica 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 32 000 tokens (32k) |
| Tipos de cuantizacion | FITQ 2.0 trellis, 3,24 bpw efectivos (16G-32k), redondeo trellis 2-sided H_out; vision en fq6 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (LICENSE preservada del modelo base) |
| Formato de pesos | safetensors (5 shards, FITQ 2.0, generado con fitq v2.0.1) |

Datos adicionales del checkpoint: peso de texto en GPU 11,69 GiB (12,55 GB), peso de vision 1,35 GiB, cache KV 0,482 GiB en FP16 y 0,241 GiB en INT8 para 32k. Tamano del repositorio: 14,0 GB.

## Arquitectura y entrenamiento
La informacion disponible no documenta la arquitectura interna del modelo base: no se especifica si es transformer denso, MoE o hibrido, ni el detalle de capas, atencion o conectores de vision. La model card solo indica que el pipeline es image-text-to-text, que se trata de un ajuste fino "uncensored" del modelo Muse-Glimmer-1.5-30B y que la relacion con el modelo base es de cuantizacion. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF, DPO o similares.

La innovacion tecnica documentada esta en la compresion: el checkpoint se genero con FIFQ 2.0 (v2.0.1) del proyecto Morrowmake/fitq, un cuantizador trellis de 15 codigos y contenedor v2 que aplica redondeo trellis de dos caras en `H_out`. El autor declara haber verificado el resultado directamente contra el modelo original en BF16 con `fitq eval`, aunque no se publican los valores numericos de esa evaluacion. La carga y ejecucion nativa del formato FITQ 2.0 depende de CUDAXceed v1.1 y de sus forks por arquitectura de GPU: VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y BlackwellXceed-Dense, cubriendo sm_70 hasta sm_121a.

## Capacidades
- Generacion de texto conversacional multi-turno con 32 000 tokens de contexto.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con torre de vision cuantizada en fq6.
- Ajuste "uncensored": ausencia declarada de filtros de rechazo sobre contenido sensible, orientada a uso sin restricciones de seguridad por contenido.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes, razonamiento multi-paso ni modo thinking.
- Cobertura multilingue: no disponible.
- No se documenta capacidades de audio.

## Casos de uso
- Investigacion sobre alineacion y censura: el modelo permite estudiar el comportamiento de un ajuste sin filtros frente al modelo base, analizando diferencias en tasas de rechazo y tipos de respuesta.
- Asistencia conversacional de larga duracion: los 32 000 tokens de contexto permiten mantener historiales extensos de dialogo y documentos adjuntos sin re-sumarizar, lo que encaja en sesiones de analisis continuado.
- Analisis de imagenes con descripcion conversacional: la entrada image-text-to-text permite preguntar sobre capturas, diagramas o fotos dentro de un flujo de chat; la torre de vision de 1,35 GiB anade coste de memoria acotado.
- Despliegue en servidores de 16 GB de VRAM: es el caso de uso principal del empaquetado 16G-32k, ya que el modelo cabe en RTX 4080/4090, A4000 o T4-class con la cache KV calculada (0,482 GiB en FP16).
- Prototipado de pipelines multimodales en entornos con GPUs Volta o Turing antiguas: los forks VoltaXceed-Dense y TuringXceed-Dense cubren tarjetas como V100, Titan V, T4 o 2080 Ti con ejecucion nativa del formato.
- Evaluacion de cuantizacion: como referencia practica para comparar la perdida de calidad de FITQ 2.0 a 3,24 bpw frente al BF16 de 30B, usando `fitq eval` sobre las mismas tareas.
- Generacion de contenido creativo sin restricciones editoriales: util en contextos donde los filtros de seguridad bloquearian fichas ficticias o escenarios sensibles, siempre con revision humana posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint fue evaluado con `fitq eval` contra el modelo BF16 original, pero no incluye las cifras obtenidas ni comparativas con modelos de referencia.

## Requisitos de hardware
- VRAM estimada: 11,69 GiB de pesos de texto, 1,35 GiB de vision y entre 0,241 GiB (INT8) y 0,482 GiB (FP16) de cache KV a 32k; total en torno a 13,3-13,5 GiB, disenado para GPUs de 16 GB.
- GPU recomendadas: objetivo declarado son tarjetas de 16 GB (RTX 4080/4090, L4, A4000). Los forks cubren Ampere (A100, RTX 30), Ada (L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200), Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark), Turing (T4, 2080 Ti, Quadro RTX 6000/8000) y Volta (V100, Titan V).
- Encaje en GPU de consumo: si, en GPUs de 16 GB o mas; en tarjetas de 12 GB no cabe el conjunto completo con 32k de contexto.
- Despliegue: CUDAXceed v1.1 (hub unificado) y sus forks por arquitectura son el unico runtime con soporte nativo FITQ 2.0 documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo afirma que el formato busca velocidad nativa de Tensor Cores, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k | 4 510 993 808 segun Hub (denominado 30B) | 32k | FITQ 2.0, 3,24 bpw, safetensors | Apache-2.0 | Cuantizado para 16 GB VRAM, runtime CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | BF16 (no confirmado) | Apache-2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| Otros modelos de 30B multimodal | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

La comparativa se limita al propio modelo base; no hay datos de benchmarks ni de terceros que permitan situarlo frente a alternativas de la misma categoria.

## Limitaciones y advertencias
- Riesgo de contenido inapropiado: al ser un ajuste "uncensored", el modelo puede producir respuestas sin filtros de seguridad, lo que exige moderacion adicional en cualquier producto orientado al publico.
- Sesgos: no hay informacion sobre composicion del dataset ni evaluaciones de sesgo; se desconoce el comportamiento en colectivos o temas sensibles.
- Alucinacion: no se han publicado evaluaciones de fidelidad; la cuantizacion a 3,24 bpw puede degradar la precision frente al BF16 original, y la model card no aporta cifras de esa perdida.
- Idiomas: no disponibles; no se puede garantizar el rendimiento en castellano.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base procede de un ajuste "uncensored" cuyas condiciones de uso y origen de datos no estan documentados.
- Dependencia de runtime: el formato FITQ 2.0 solo se ejecuta de forma nativa con CUDAXceed v1.1 y sus forks, con soporte limitado a GPUs NVIDIA; no hay compatibilidad documentada con ecosistemas estandar como vLLM o llama.cpp.
- Discrepancia en parametros: la denominacion habla de 30B pero los metadatos del Hub indican 4 510 993 808 parametros; conviene verificar el tamano real antes de planificar capacidad.
- Trazabilidad: el checkpoint proviene de un autor individual y tiene 0 likes y 2 008 descargas, con actualizacion reciente (28 de diciembre de 2026); no hay evaluaciones independientes.
- Etiquetas think: la model card no menciona etiquetas think ni modo de razonamiento explicito.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-16G-32k
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Forks: https://github.com/wjsghk7664/VoltaXceed-Dense · https://github.com/wjsghk7664/TuringXceed-Dense · https://github.com/wjsghk7664/AmpereXceed-Dense · https://github.com/wjsghk7664/AdaXceed-Dense · https://github.com/wjsghk7664/HopperXceed-Dense · https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos MoE + Dense: https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/HopperXceed · https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/Morrowmake/fitq
