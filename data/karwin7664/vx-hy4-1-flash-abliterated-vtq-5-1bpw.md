# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw es una cuantización GGUF v3 del modelo Hy4.1-flash-Abliterated (derivado de tencent/Hy4.1-flash), publicada por el usuario karwin7664. Se trata de una conversión sin calibración mediante el cuantizador vectorial VTQ 1.0 a 5,1 bits por peso, distribuida en seis shards GGUF que suman 103,55 GB (96,44 GiB). El modelo base es un Mixture-of-Experts multimodal abliterated —sin filtros de rechazo— con aproximadamente 155.577.737.805 parámetros totales según los metadatos del Hub.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño en GPUs con VRAM limitada, manteniendo un backbone MLA/dense en Q8_0 y los embeddings y cabezales en BF16. Es relevante ahora por su soporte en el ecosistema CUDAXceed/VoltaXceed, que ofrece ejecución nativa por arquitectura (Volta, Turing, Ampere, Ada, Hopper y Blackwell) y porque permite inferencia imagen-texto en entornos de investigación que requieren modelos sin censura.

La ficha corresponde a una cuantización comunitaria: la licencia subyacente es tencent-hy-license, los idiomas soportados son inglés, coreano, chino y japonés, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal; backbone MLA/dense en Q8_0 y embeddings/cabezal en BF16 |
| Parametros totales | 155.577.737.805 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 5,1 bpw (vectorial/lattice, sin calibración); backbone Q8_0; embd/head BF16 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | GGUF v3 en 6 shards (103,55 GB / 96,44 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de aproximadamente 155,6 mil millones de parámetros totales, con un backbone de atención MLA/dense. La cuantización VTQ 1.0 a 5,1 bpw se aplica de forma vectorial y sin calibración, manteniendo el backbone en Q8_0 y los embeddings y el cabezal en BF16 para preservar precisión en capas críticas. Los pesos se empaquetan en formato GGUF v3, con verificación de integridad de cabeceras, alineación y escalas de bloque mediante SHA256SUMS.

No se dispone de información sobre los datos de entrenamiento (número de tokens, composición del dataset, técnicas de RLHF/DPO) ni sobre innovaciones técnicas internas del modelo original más allá de su naturaleza MoE multimodal. La variante "Abliterated" indica una eliminación dirigida de las direcciones de rechazo, lo que da lugar a un modelo sin filtros de seguridad conversacionales.

## Capacidades

- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Razonamiento y generación de código (capacidad heredada del modelo base, sin benchmarks verificados).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües en inglés, coreano, chino y japonés.
- Modelo "uncensored": respuesta sin los rechazos habituales del modelo base tras el proceso de abliteración.
- Integración con los motores de inferencia CUDAXceed y sus forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).

## Casos de uso

- Investigación sobre seguridad y sesgos: permite analizar el comportamiento de un MoE sin filtros de rechazo para estudiar mecanismos de abliteración y su efecto sobre la calidad y los sesgos del modelo.
- Despliegue multimodal en GPUs Volta: el fork VoltaXceed permite ejecutar el modelo en V100 o Titan V, equipos que normalmente no pueden cargar un MoE de 155B sin cuantización.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite describir capturas, diagramas o capturas de pantalla dentro de aplicaciones de chat.
- Chat conversacional multilingüe en inglés, coreano, chino y japonés, orientado a usuarios que requieren respuestas sin restricciones temáticas.
- Investigación comparativa de cuantización: el modelo sirve como caso de estudio de VTQ 1.0 a 5,1 bpw frente a cuantizaciones conventionales (Q4_K_M, Q8_0) para medir degradación de calidad.
- Desarrollo de pipelines de inferencia con CUDAXceed: permite probar kernels nativos por arquitectura GPU (Ampere, Ada, Hopper) y medir throughput de un MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 97 GB en carga completa en VRAM (96,44 GiB de pesos más overhead de contexto y KV cache). Con offloading a memoria del sistema puede ejecutarse en GPUs con 24-48 GB, penalizando el throughput.
- GPU recomendadas: H100/H200 (80-141 GB) para ejecución completa en VRAM; A100 80 GB; L40S 48 GB (con offloading); RTX 6000 Ada / RTX PRO 6000 (48-96 GB).
- GPU consumer: no cabe en GPUs consumer x86 (RTX 4090 24 GB) sin offloading agresivo a CPU. En DGX Spark (Blackwell, soportado por BlackwellXceed) con memoria unificada sería viable.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). El modelo referencia el repositorio auxiliar karwin7664/VX-Hy4.1-flash-Abliterated-Shared. Otros runners compatibles con GGUF no están confirmados como soportados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw | 155,6B (metadatos) | no disponible | GGUF v3 VTQ 5,1 bpw | tencent-hy-license | Hugging Face (484 descargas) |
| mazinb/Hy4.1-flash-Abliterated | no disponible en la información | no disponible | safetensors (no confirmado) | licencia del modelo base | Hugging Face |
| tencent/Hy4.1-flash | no disponible en la información | no disponible | no disponible | tencent-hy-license | Hugging Face |

No se dispone de modelos comparables adicionales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se eliminan deliberadamente los mecanismos de rechazo, lo que puede producir respuestas dañinas o inapropiadas. No es adecuado para producción sin un filtro de salida.
- Licencia tencent-hy-license: es una licencia "other" con condiciones de uso específicas. Debe revisarse el texto de LICENSE antes de usar el modelo comercialmente.
- La cuantización a 5,1 bpw introduce degradación de calidad respecto al modelo base; no hay benchmarks publicados que la cuantifiquen.
- Idiomas limitados a en, ko, zh, ja; no hay soporte declarado de español ni de otros idiomas europeos.
- Riesgo de alucinación y sesgos: no se han publicado análisis de sesgo ni evaluaciones de seguridad específicas del modelo abliterated.
- Repo de 103,5 GB: los requisitos de memoria son elevados y el modelo no cabe en GPUs consumer sin offloading.
- La ejecución depende del ecosistema CUDAXceed; el soporte en otros runners GGUF (llama.cpp, Ollama, vLLM) no está confirmado.
- El modelo fue creado el 26 de diciembre de 2026 y tiene muy pocas descargas (484), por lo que su validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-5.1bpw
- Modelo base (abliterated): https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Repositorio auxiliar: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-Shared
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
