# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-BXQ-NVFP4

## Resumen

XQ-Qwen4-35B-A3B-Uncensored-BXQ-NVFP4 es un checkpoint cuantizado en formato GGUF v3 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin censura de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El autor, karwin7664, lo ha generado con su herramienta XQ v4.0, un cuantizador de múltiples arquitecturas basado en trellis y microescalado, específicamente optimizado para su motor de inferencia CUDAXceed.

Los metadatos del Hub indican 55.518.065.792 parámetros totales en los pesos, aunque la nomenclatura 35B-A3B sugiere 35.000 millones totales y 3.000 millones activos por token, una discrepancia que conviene verificar antes de desplegar. El repositorio ocupa 33,0 GB e incluye un núcleo NVFP4 de 20,01 GiB junto a un sidecar PLE IQ4_NL de 10,74 GiB en RAM de host. Es relevante ahora porque demuestra cuantización NVFP4 (bloque de 16 con escalas UE4M3 y valores E2M1) aplicada a un MoE de gran tamaño, con soporte declarado para Blackwell y Hopper.

La licencia Apache-2.0 del modelo base se conserva, pero el checkpoint solo es ejecutable de forma nativa con el ecosistema CUDAXceed, y el modelo ha sido publicado sin descargas ni likes, por lo que no existe evidencia pública de validación por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer; proyecciones densas y de expertos en NVFP4 |
| Parametros totales | 55.518.065.792 (según metadatos del Hub); 35B según nomenclatura del nombre |
| Parametros activos | 3B (según nomenclatura A3B); dato exacto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ v4.0 BXQ-NVFP4: NVFP4 (id=40, bloque 16, UE4M3 + E2M1) en MoE y proyecciones densas; Q8_0 en cabecera y embeddings; IQ4_NL en sidecar PLE |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (VTQ 1.0 codec), shards múltiples; librería cudaxceed |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez sigue la arquitectura Qwen4 con capa MoE y, según el autor, dos componentes de precisión distintos: las proyecciones de expertos y densas usan NVFP4 nativo (microescalado de bloque de 16 con escala UE4M3 y datos E2M1), mientras que la cabecera de salida y los embeddings se mantienen en Q8_0. Se menciona un sidecar PLE (embedded n-gram) en IQ4_NL almacenado en RAM de host, lo que reduce la VRAM requerida a costa de memoria del sistema.

No hay información sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineamiento (RLHF, DPO) del modelo base ni del cuantizado. XQ v4.0 es el cuantizador empleado (trellis/microescalado multi-arquitectura, VTQ 1.0). El perfil de ejecución declarado es NVFP4 nativo en Blackwell (RTX 5090, RTX PRO 4000-6000, B200, B300) y W4A8-FP8 en Hopper (H100/H200), con ejecución portable vía puentes NVFP4 a FP8 QMMA en Ada y ejecución portable en Ampere, Turing y Volta.

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Razonamiento y respuesta multi-turno (pipeline text-generation, etiqueta conversational).
- Capacidad sin censura: el modelo base ha sido desalineado para eliminar rechazos sistemáticos, lo que amplía el rango de temas tratados.
- Soporte de cuantización NVFP4 optimizado para Tensor Cores de Blackwell y W4A8-FP8 en Hopper.
- Ejecución de expertos MoE con activación dispersa mediante los motores CUDAXceed, BlackwellXceed, HopperXceed, AdaXceed, AmpereXceed, TuringXceed y VoltaXceed.
- Compatibilidad declarada con endpoints (etiqueta endpoints_compatible).
- Tool calling, function calling, visión, audio, modo thinking y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto multilíngüe en producción: el modelo cubre inglés, coreano, chino y japonés, adecuado para plataformas con usuarios en mercados de Asia Oriental y anglófonos, siempre que la ventana de contexto (no disponible) resulte suficiente.
- Investigación sobre comportamiento de modelos sin censura: útil para estudiar sesgos, tasas de rechazo y calidad de respuestas en dominios donde los modelos estándar aplican filtros, comparando el checkpoint cuantizado con el original.
- Despliegue en servidores Blackwell con NVFP4: en GPU como B200, RTX 5090 o RTX PRO 6000, el formato NVFP4 permite explotar Tensor Cores de 4 bits nativos y reduce el ancho de banda de memoria respecto a FP16.
- Inferencia en memoria de host reducida: el sidecar PLE IQ4_NL en RAM permite servir el modelo en equipos con VRAM limitada, a costa de ancho de banda PCIe y mayor latencia por token.
- Evaluación de pipelines de cuantización XQ v4.0: el repositorio sirve como caso de estudio para medir pérdida de calidad de NVFP4 frente al modelo base, con la advertencia de que no hay benchmarks publicados.
- Experimentación con arquitecturas MoE en clústeres Hopper: en H100/H200, la ruta W4A8-FP8 con WGMMA facilita pruebas de throughput de un MoE de 35B con 3B activos.
- Aplicaciones de contenido creativo sin restricciones de filtrado: guiones, ficción o discusión de temas sensibles donde los modelos alineados rechazan peticiones, asumiendo la responsabilidad legal y ética del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica 20,01 GiB para el núcleo NVFP4 más 10,74 GiB de sidecar PLE en RAM de host; el total del repositorio es de 33,0 GB.
- GPU recomendadas: Blackwell (RTX 5090, RTX PRO 4000/5000/6000, B200, B300, DGX Spark) con NVFP4 nativo; Hopper (H100 SXM5/PCIe/NVL, H200, GH200) con W4A8-FP8 nativo.
- Compatibilidad portable: Ada (RTX 40, L40S, RTX 6000 Ada) mediante puente NVFP4 a FP8 QMMA; Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX) y Volta (V100) con ejecución portable.
- GPU de consumo: por el tamaño del núcleo (20,01 GiB) no cabe en tarjetas de 16 GB; una RTX 5090 de 32 GB es la opción de consumo viable declarada.
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura; la integración con vLLM, llama.cpp, Ollama o TGI no está documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-BXQ-NVFP4 | 55,5B metadatos / 35B-3B nominal | no disponible | sin benchmarks | apache-2.0 | solo CUDAXceed; 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B-3B nominal | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos Qwen4 35B-A3B cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

Fuera de su modelo base no se dispone de datos verificables para comparar con alternativas equivalentes; la ausencia de benchmarks impide afirmar ventajas de rendimiento frente a otros formatos de cuantización.

## Limitaciones y advertencias

- Discrepancia de tamaño: los metadatos del Hub declaran 55,5B parámetros frente a los 35B implícitos en el nombre; hay que confirmar el tamaño real antes de dimensionar hardware.
- Sin benchmarks: no hay mediciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen la degradación introducida por NVFP4 ni respecto al modelo base.
- Exclusividad de herramienta: el checkpoint solo está soportado nativamente por CUDAXceed y sus forks; otras herramientas (llama.cpp, vLLM, Ollama) no están documentadas y pueden no cargar este GGUF v3 con codificaciones propietarias.
- Modelo sin censura: la eliminación de controles puede producir contenido sensible, legalmente problemático o peligroso; el operador asume la responsabilidad del contenido generado.
- Riesgo de alucinación: no se ha publicado evaluación de fidelidad del modelo base ni del cuantizado; en generación libre el riesgo es comparable al de cualquier LLM sin validación.
- Idiomas limitados: solo inglés, coreano, chino y japonés; el castellano no está declarado como soportado.
- Cobertura de comunidad nula: 0 descargas y 0 likes, publicación reciente (1 de enero de 2027); no hay evidencia externa de estabilidad ni de reproducibilidad.
- Arquitectura objetivo restringida: el rendimiento NVFP4 nativo depende de Blackwell; en GPUs antiguas la ejecución portable puede degradar el throughput y la latencia.
- Licencia: Apache-2.0 permite uso comercial, pero las obligaciones de atribución deben cumplirse y el autor no ofrece garantías.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-BXQ-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Cuantizador XQ / VTQ: https://github.com/wjsghk7664/XQ
- Cloud templates: https://github.com/wjsghk7664/cudaxceed-cloud
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Qwen4-35B-A3B-Uncensored-BXQ-NVFP4
- RunPod: https://runpod.io?ref=f5b5tjov
- Twitter/X: https://x.com/CudaXceed
