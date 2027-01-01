# karwin7664/VX-Hy4.1-flash-Abliterated-Shared

## Resumen
VX-Hy4.1-flash-Abliterated-Shared es un paquete de sidecars GGUF v3 compartidos («shared») derivados de `mazinb/Hy4.1-flash-Abliterated` (a su vez versión «abliterated» de `tencent/Hy4.1-flash`), preparado por el usuario karwin7664 para los motores de inferencia CUDAXceed/VoltaXceed. No es un modelo completo listo para ejecutar: representa los componentes compartidos entre todos los niveles cuantizados VTQ de la serie, incluyendo una tabla Engram Q8_0 (67.321.139.936 bytes), un sidecar de visión BF16 (1.044.397.696 bytes) y un drafter DFly2.1 Q8_0 (910.535.488 bytes), para un total de 69,28 GB (64,52 GiB).

El modelo subyacente es un MoE multimodal con unos 63.360.615.936 parámetros totales según los metadatos de Hugging Face, orientado a tareas de imagen-texto-a-texto en inglés, coreano, chino y japonés. La publicación es relevante por su enfoque: cuantización VTQ 1.0 sin calibración, «abliteration» (eliminación de alineamiento de rechazo) y sidecars compartidos entre niveles de cuantización para reducir almacenamiento duplicado y facilitar despliegue en GPUs Volta, Turing, Ampere, Ada, Hopper y Blackwell.

Se publica bajo la licencia `tencent-hy-license` (etiquetada como `other` en el Hub). La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que los apartados correspondientes se completan solo con lo documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con mezcla de expertos; detalles internos no disponibles) |
| Parametros totales | 63.360.615.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (tabla Engram), Q8_0 (drafter DFly2.1), BF16 (sidecar de visión); niveles VTQ 1.0 vector/lattice sin calibración (tamaños por nivel no disponibles) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF v3 (sidecars compartidos) |

## Arquitectura y entrenamiento
La información disponible indica que el modelo base es un MoE multimodal (`moe`, `multimodal`) con componentes específicos: una tabla Engram cuantizada en Q8_0, un codificador/visor de visión en BF16 y un drafter DFly2.1 en Q8_0, este último presumiblemente destinado a decodificación especulativa. El repositorio no documenta número de capas, dimensión oculta, número de expertos ni parámetros activos por token. La arquitectura interna no está descrita en detalle.

El repositorio es una conversión (modo `shared`) del modelo `mazinb/Hy4.1-flash-Abliterated`, que a su vez aplica «abliteration» sobre `tencent/Hy4.1-flash`. La receta de conversión indicada es `convert_hy41_abliterated_vtq.py --mode shared --source-repo mazinb/Hy4.1-flash-Abliterated`. Se verifica la integridad mediante cabeceras GGUF v3, alineamiento y comprobaciones de escalas de bloque finitas y no nulas, junto con un fichero `SHA256SUMS.txt`. No hay información sobre número de tokens de entrenamiento, composición del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades
- Generación de texto e imagen-texto-a-texto (pipeline `image-text-to-text`).
- Procesamiento multimodal mediante un sidecar de visión en BF16 separado.
- Multilingüe limitado a inglés, coreano, chino y japonés.
- Variante «abliterated» y etiquetada como `uncensored`, orientada a reducir rechazos en la generación.
- Decodificación especulativa potencial mediante el drafter DFly2.1 Q8_0.
- Compatible con los motores CUDAXceed y sus forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Soporte de tool calling, uso de agentes y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso
- Despliegue multimodal en GPUs Volta (V100/Titan V): los sidecars compartidos permiten reutilizar la tabla Engram y el codificador de visión entre distintos niveles de cuantización, reduciendo la huella total de almacenamiento.
- Investigación sobre cuantización VTQ 1.0: el repositorio incluye verificación de integridad (cabecera GGUF v3, escalas finitas, SHA-256), lo que lo hace útil como caso de estudio reproducible de cuantización sin calibración.
- Evaluación de modelos «abliterated» para experimentación en generación sin filtros: puede emplearse en estudios comparativos sobre cambios de comportamiento tras la ablación.
- Procesamiento de documentos y descripciones en inglés, coreano, chino o japonés mediante la ruta imagen-texto-a-texto, aprovechando el sidecar de visión BF16.
- Prototipado de asistentes multilingües en las cuatro lenguas soportadas, siempre que se disponga de los niveles VTQ complementarios que no están en este repositorio.
- Investigación sobre decodificación especulativa: el drafter DFly2.1 Q8_0 incluido permite estudiar la aceleración mediante draft-and-verify en los motores compatibles.
- Integración en pipelines de inferencia CUDAXceed a través de los forks específicos por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed), usando los scripts y manifiestos publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma precisa. El repositorio ocupa 69,3 GB en disco (64,52 GiB), pero corresponde solo a sidecars compartidos; los niveles VTQ cuantizados se almacenan aparte y no se detallan.
- GPUs recomendadas: según las etiquetas y los enlaces del repositorio, motores compatibles con NVIDIA desde `sm_61` hasta `sm_121a`; se mencionan explícitamente V100/Titan V (Volta), T4/2080 Ti/Quadro RTX (Turing), A100/RTX 30 (Ampere), RTX 40/L40S (Ada), H100/H200 (Hopper) y B200/RTX PRO 6000/RTX 50 (Blackwell).
- Consumo en GPU de consumo: no disponible; dado el tamaño total de los sidecars (más de 64 GiB), se requiere almacenamiento considerable y las GPUs de consumo individuales no parecen suficientes.
- Opciones de despliegue: CUDAXceed (repositorio principal) y sus forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-Shared | 63.360.615.936 (total) | no disponible | tencent-hy-license | Sidecars GGUF v3 compartidos para CUDAXceed |
| mazinb/Hy4.1-flash-Abliterated | no disponible | no disponible | no disponible | Modelo base del que deriva esta conversión |
| tencent/Hy4.1-flash | no disponible | no disponible | tencent-hy-license | Modelo original pre-ablation |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (MoE multimodal de tamaño similar) en parámetros activos, contexto o rendimiento.

## Limitaciones y advertencias
- Este repositorio contiene únicamente sidecars compartidos; no es un modelo completo y requiere los niveles VTQ correspondientes para su ejecución.
- La etiqueta `abliterated`/`uncensored` implica una reducción de los mecanismos de rechazo del modelo; el uso en producción debe considerar los riesgos de contenido inapropiado.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados limitados a inglés, coreano, chino y japonés; no se documenta el comportamiento en castellano.
- Licencia `tencent-hy-license` (`other`): deben revisarse las restricciones comerciales del texto completo en `LICENSE` antes de cualquier uso en producción.
- No hay resultados de benchmarks ni documentación de sesgos en la información proporcionada.
- La información de la arquitectura interna (expertos, parámetros activos, contexto) no está publicada en el repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-Shared
- Modelo base abliterated: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla y hardware cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Hy4.1-flash-Abliterated-Shared
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
