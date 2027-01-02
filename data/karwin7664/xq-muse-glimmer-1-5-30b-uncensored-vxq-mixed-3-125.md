# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-3.125

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-3.125 es una cuantización especializada en formato GGUF v3 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed (XQ v4.0). Se trata de un checkpoint denso de aproximadamente 27.850 millones de parámetros con cuantización mixta de 3,125 bits por peso (bpw) y calibración en 208 grupos mediante VXQ v2.1, que ocupa 12,0 GB en el repositorio (11,147 GiB de archivo) y reduce la huella de VRAM a unos 10,10 GiB.

El modelo está orientado a generación de texto conversacional y soporta inglés, coreano, chino y japonés. Su rasgo más distintivo es la etiqueta "uncensored": el modelo base está diseñado para minimizar las negativas a peticiones que los modelos alineados estándar rechazan, algo relevante para investigación sobre adversarialidad y para casos de uso que requieran poco filtrado.

La relevancia de esta ficha radica en que ejemplifica una tendencia concreta: cuantizaciones de precisión muy reducida (3,125 bpw) pero con calibración específica por arquitectura, pensadas para ejecutar modelos de ~28B parámetros en GPUs de consumo o en un único acelerador con 16 GB de VRAM o menos, lo que amplía el acceso a modelos de ese tamaño en despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según etiqueta "dense"); arquitectura detallada del modelo base no disponible |
| Parametros totales | 27.854.794.240 (≈27,85 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VXQ Mixed 3.125 bpw (VXQ v2.1, 208 grupos, GPTAQ + BCD + LA-4); token_embd en Q8_0 (~1,33 GiB en RAM de host) |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (librería cudaxceed / VTQ 1.0 codec) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, de arquitectura transformer densa con unos 27,85 B de parámetros. La cuantización se realizó con la herramienta XQ v4.0 (quantizer trellis/microscaling multimultiarquitectura) y el códec VTQ 1.0, generando un GGUF v3 con cuantización mixta de 3,125 bpw. El esquema concreto es VXQ v2.1 con 208 grupos calibrados, combinando GPTAQ, BCD y LA-4. La matriz de embeddings de tokens (token_embd.weight) se mantiene en Q8_0 (~1,33 GiB) y se resuelve en RAM de host mediante row gather de coste O(1), de modo que no consume VRAM.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset ni sobre el proceso de alineación (RLHF/DPO) del modelo base. La única información sobre su "desalineación" es la etiqueta "uncensored", que indica una instrucción deliberada para reducir rechazos. El modelo está diseñado para ejecutarse con CUDAXceed y sus forks específicos por arquitectura de GPU (Volta, Turing, Ampere, Ada, Hopper, Blackwell), sobre todos los targets NVIDIA sm_61..sm_121a.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código (capacidad genérica inferida del formato; no hay benchmarks publicados que la cuantifiquen).
- Multilingüe en inglés, coreano, chino y japonés.
- Modo "uncensored": el modelo base acepta peticiones que los modelos alineados rechazarían.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión, audio o modo thinking: no disponible.
- Despliegue compatible con CUDAXceed (hub principal) y forks por arquitectura de GPU.

## Casos de uso

- Investigación sobre seguridad y alineación: usar el modelo para estudiar cómo se comporta un modelo "uncensored" frente a peticiones sensibles y medir el impacto de la falta de alineación en la calidad y seguridad de las respuestas.
- Inferencia local en GPU de consumo: gracias a los ~10,10 GiB de VRAM necesarios con la cuantización VXQ 3,125 bpw, el modelo cabe en GPUs de 12-16 GB (p. ej., RTX 4070 Ti, RTX 4080, RTX 4090) y permite ejecutar un modelo de ~28B parámetros sin servidor.
- Prototipado multi-idioma (inglés, coreano, chino, japonés): para asistentes conversacionales dirigidos a usuarios de Asia oriental y mercados internacionales, con la advertencia de que el soporte de estos idiomas no está cuantificado por benchmarks.
- Generación de contenido creativo y de ficción: la ausencia de filtros permite explorar narrativas y personajes sin rechazos, útil en pipelines de escritura asistida con revisión humana.
- Evaluación comparativa de cuantizaciones: comparar la calidad de VXQ 3,125 bpw frente a cuantizaciones GGUF estándar de 4-5 bpw (Q4_K_M, Q5_K_M) del mismo modelo base para caracterizar la pérdida de calidad por compresión.
- Integración en pipelines de inferencia CUDAXceed: desplegar el modelo en servidores con GPUs NVIDIA de varias generaciones (V100, T4, A100, RTX 30/40, H100, B200) usando los forks específicos de arquitectura para aprovechar Tensor Cores a velocidad nativa.
- Generación de texto en entornos offline: el formato GGUF v3 permite cargar el modelo en infraestructuras aisladas sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el checkpoint usa 10,10 GiB de VRAM y un archivo de 11,147 GiB, sin cifras de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: ~10,10 GiB para los pesos del modelo, más la sobrecarga de contexto y KV cache; el embedding de tokens (Q8_0, ~1,33 GiB) se resuelve en RAM de host.
- GPU recomendadas: NVIDIA con sm_61..sm_121a según la matriz de forks de CUDAXceed: Volta (V100), Turing (T4, RTX 2080 Ti), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- ¿Cabe en GPU de consumo?: sí; con ~10,10 GiB de pesos, cabe en GPU de 12 GB o más (RTX 4070 Ti 12 GB, RTX 4080 16 GB, RTX 4090 24 GB), supeditado al tamaño de contexto. En GPU de 8 GB no cabe.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Despliegue en nube: la model card ofrece plantillas de 1-click en Vast.ai y RunPod.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-3.125 | ~27,85 B | no disponible | GGUF v3, VXQ 3,125 bpw | en, ko, zh, ja | Apache-2.0 | HF (0 descargas, 0 likes) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | ~27,85 B | no disponible | pesos originales (no cuantizados) | no disponible | Apache-2.0 | HF |
| Cuantizaciones GGUF estándar del mismo base (Q4_K_M, Q5_K_M) | ~27,85 B | no disponible | GGUF, 4-5 bpw | no disponible | Apache-2.0 | no confirmada en la información |

## Limitaciones y advertencias

- Riesgo de alucinación: no hay datos de evaluación que cuantifiquen la tasa de alucinación; el modelo está etiquetado como "uncensored", lo que puede aumentar la probabilidad de que invente contenido sin advertencias.
- Sesgos: no se dispone de evaluación de sesgos; la falta de alineación puede facilitar respuestas sesgadas o dañinas.
- Limitaciones de idioma: solo se declara soporte para en, ko, zh, ja; no se ha cuantificado la calidad en cada uno. El castellano no está entre los idiomas soportados.
- Calidad de cuantización: 3,125 bpw es una precisión muy baja; aunque la calibración por grupos (208 grupos) está diseñada para preservar calidad, no hay benchmarks publicados que lo confirmen. Se recomienda validar en la tarea concreta antes de producción.
- Compatibilidad: el formato GGUF v3 de VTQ 1.0 y el runtime CUDAXceed no son protocolos estándar de ecosistema (llama.cpp, vLLM); está pensado para ejecutarse con el toolchain XQ/CUDAXceed.
- Datos de uso: el modelo tiene 0 descargas y 0 likes en Hugging Face, sin historial de uso ni revisiones de terceros que validen su calidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los requisitos de atribución y redistribución; la licencia se conserva del modelo base.
- Advertencia de contenido: el modelo está deliberadamente "uncensored"; debe desplegarse con filtros y supervisión humana si se expone a usuarios finales.
- La arquitectura detallada del modelo base y la longitud de contexto no están documentadas en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-Mixed-3.125
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta XQ / VTQ: https://github.com/wjsghk7664/XQ
- Forks de arquitectura en GitHub: VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense (bajo https://github.com/wjsghk7664/)
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
