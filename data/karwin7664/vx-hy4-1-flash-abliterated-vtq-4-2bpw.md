# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw es una cuantización GGUF v3 de 4,2 bits por peso (bpw) del modelo multimodal Hy4.1-flash en su variante "abliterated", publicada por el usuario karwin7664. El modelo original pertenece a Tencent (tencent/Hy4.1-flash) y la variante abliterated procede de mazinb/Hy4.1-flash-Abliterated, que elimina las direcciones de rechazo del modelo base. La cuantización emplea el formato propietario VTQ 1.0 (lattice/vectorial, sin calibración) y se distribuye en cinco shards GGUF que suman 84,98 GB (79,14 GiB) con el backbone MLA/dense en Q8_0 y embeddings y cabeza en BF16.

El modelo cuenta con 155.577.737.805 parámetros totales y arquitectura MoE (Mixture of Experts) multimodal con pipeline image-text-to-text, orientado a conversación y generación sobre entradas de imagen y texto en inglés, coreano, chino y japonés. Es relevante ahora porque permite ejecutar un modelo MoE multimodal de gran tamaño en GPUs NVIDIA desde Volta hasta Blackwell mediante el ecosistema CUDAXceed/VoltaXceed, sin necesidad de proceso de calibración durante la cuantización y con verificación de integridad explícita (checksums SHA-256 y comprobación de cabeceras GGUF).

La ficha describe una cuantización concreta, no un modelo nuevo: conviene evaluarla junto con el modelo base y la variante abliterated para entender el impacto en calidad y comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con backbone MLA/dense; cuantizada en GGUF v3 con VTQ 1.0 |
| Parametros totales | 155.577.737.805 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 4,2 bpw (backbone MLA/dense en Q8_0; embeddings y cabeza en BF16) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | GGUF v3 en 5 shards (84,98 GB / 79,14 GiB), con SHA256SUMS.txt |
| Libreria / runtime | cudaxceed (CUDAXceed, VoltaXceed y forks por arquitectura) |
| Pipeline | image-text-to-text |
| Tamano del repo | 85,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal de Tencent (Hy4.1-flash) con 155.577.737.805 parámetros totales, modificado mediante la técnica de abliteration para eliminar direcciones de activación asociadas a rechazos. La cuantización VTQ 1.0 a 4,2 bpw es una técnica vectorial/lattice sin calibración (calibration-free) que convierte los pesos a GGUF v3 manteniendo el backbone MLA/dense en Q8_0 y los embeddings y la cabeza en BF16. La receta de conversión documentada es `convert_hy41_abliterated_vtq.py --mode tiers --tiers 4.2bpw --source-repo mazinb/Hy4.1-flash-Abliterated`, con verificación independiente de cabecera GGUF v3, alineación y escalas de bloque finitas y no nulas.

No se han detallado en la información disponible los datos de entrenamiento (número de tokens, composición del dataset) ni si el proceso incluyó RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas específicas del modelo base (por ejemplo, decodificación especulativa o atención lineal). La cuantización sí incorpora innovaciones propias: VTQ 1.0 como cuantizador lattice/vectorial sin calibración, sharding en cinco archivos GGUF y comprobaciones de integridad explícitas.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, coreano, chino y japonés.
- Entrada multimodal image-text-to-text: procesa imágenes junto con texto (pipeline declarado).
- Razonamiento y generación de código: capacidades propias de un modelo base de 155 mM de parámetros, no documentadas específicamente en la información disponible.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Modo "uncensored": la variante abliterated suprime barreras de rechazo del modelo base, lo que cambia el comportamiento en consultas sensibles.
- Compatible con endpoints y con el tag `endpoints_compatible`.
- Multilingüismo limitado a en, ko, zh y ja según los metadatos del Hub.

## Casos de uso

- **Atención al cliente automatizada multimodal**: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas o fotos (image-text-to-text) y responder en inglés, coreano, chino o japonés. Adecuado por su naturaleza multimodal y su tamaño MoE, que reduce el coste de cómputo por token.
- **Generación de código en producción**: utilizable como backend de asistentes de programación en los cuatro idiomas soportados, con despliegue somo servicio compatible con endpoints; requiere validar primero cómo afecta la abliteration al comportamiento de rechazo.
- **Análisis de documentos con imágenes en flujos de trabajo**: procesamiento de capturas de informes, diagramas o formularios en inglés o chino/japonés/coreano, integrado en pipelines internos de extracción y resumen.
- **Prototipado de agentes multimodales en GPU de gama media**: gracias a la familia CUDAXceed (Volta, Turing, Ampere, Ada, Hopper, Blackwell), se puede desplegar en GPUs desde V100/T4 hasta H100/B200 sin esperar a un stack específico del fabricante original.
- **Investigación en seguridad de modelos**: la variante abliterated permite estudiar el efecto de eliminar direcciones de rechazo sobre la calidad y el comportamiento del modelo en comparación con el base tencent/Hy4.1-flash, usando los checksums y la verificación de cabeceras para asegurar reproducibilidad.
- **Despliegue en entornos con requisitos de cuantización propia**: el formato VTQ 1.0 a 4,2 bpw ofrece una alternativa a GGUF estándar (Q4_K_M, Q5_K_M) con verificación de integridad, útil para auditorías internas de artefactos de modelos.
- **Aplicaciones de traducción automática entre en/ko/zh/ja**: con el modelo cargado en un servidor con GPU Ampere o posterior y mediante peticiones a un endpoint compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 84,98 GB (79,14 GiB) en disco; en memoria, la inferencia requiere cargar los pesos cuantizados (Q8_0 en backbone y BF16 en embeddings y cabeza), por lo que se necesita aproximadamente el tamaño del artefacto más overhead de activaciones y KV cache, no cuantificado en la información disponible.
- GPUs recomendadas: se soportan desde Volta (V100 / Titan V) hasta Blackwell (B200 / B300 / RTX PRO 6000 / RTX 50 / DGX Spark) mediante los repositorios VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; la familia Ampere incluye A100, CMP 170HX y RTX 30; Ada incluye RTX 40, L40S y RTX 6000 Ada; Hopper incluye H100 SXM5/PCIe/NVL, H200 y GH200.
- Cabe en consumer GPU: no en una única GPU de consumo (el artefacto supera 79 GiB); el soporte consumer se limita a RTX 30 y RTX 40/50 combinadas en configuración multi-GPU, cuya viabilidad exacta no está documentada.
- Opciones de despliegue: CUDAXceed v1.1.0 (hub), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; despliegue en la nube vía Vast.ai (plantilla f6573c917af02626ce43018beaf2dbfd) y RunPod (referido f5b5tjov). No se documenta vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Cuantizador asociado: VTQ (https://github.com/wjsghk7664/VTQ), toolchain de cuantización GGUF v3 vectorial/lattice sin calibración.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw (esta ficha) | 155,6 mM | no disponible | tencent-hy-license | Hugging Face, 1.274 descargas, 1 like |
| mazinb/Hy4.1-flash-Abliterated | no disponible | no disponible | no disponible | Hugging Face (base no cuantizado) |
| tencent/Hy4.1-flash | no disponible | no disponible | tencent-hy-license | Hugging Face (modelo original de Tencent) |
| Alternativas GGUF de modelos MoE multimodales de similares características | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de otras familias (por ejemplo, Mixtral, Qwen MoE o DeepSeek MoE) no se ha incluido porque la información proporcionada no incluye datos de contexto, parámetros activos ni rendimiento del resto de modelos; no sería riguroso construir la comparativa sin esos datos.

## Limitaciones y advertencias

- **Alucinaciones**: no hay benchmark disponible que cuantifique la tasa de alucinación; el tamaño del modelo no elimina este riesgo.
- **Abliteration**: la variante ha eliminado direcciones de rechazo, por lo que el modelo puede generar contenido que el modelo original bloqueaba; no es adecuado para entornos de producción sin políticas de moderación externas.
- **Licencia**: tencent-hy-license ("other"), no es una licencia abierta estándar; hay que revisar el fichero LICENSE (13.942 bytes, SHA-256 52755a6786f2f4b83b48cd7246aa9e34f7aac98563e4e60808ab02390799fdbd) antes de cualquier uso comercial.
- **Contexto**: la longitud de contexto no está documentada en la información disponible; no asumir ventanas de 128K o similares.
- **Idiomas**: solo en, ko, zh, ja según los metadatos; no hay confirmación de castellano ni de otros idiomas.
- **Formato proprietario**: VTQ 1.0 no es GGUF estándar; requiere el toolchain y los motores CUDAXceed/VoltaXceed compatibles, no se ha confirmado compatibilidad con llama.cpp, Ollama o vLLM.
- **Requisitos de memoria**: 79,14 GiB en pesos impiden su despliegue en una GPU de consumo; se necesita configuración multi-GPU o hardware de centro de datos.
- **Integridad**: el artefacto se distribuye en cinco shards y con SHA256SUMS.txt; es imprescindible verificar los checksums antes del despliegue.
- **Reputación del emisor**: la cuantización la publica un usuario individual (karwin7664) sobre un modelo base de Tencent; su mantenimiento y soporte a largo plazo no están garantizados.
- **Falta de datos**: no hay información sobre parámetros activos, benchmarks, tempo de contexto, datos de entrenamiento ni requisitos de hardware medidos; las estimaciones de rendimiento no se pueden hacer con rigor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw
- Modelo base abliterated: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura:
  - https://github.com/wjsghk7664/VoltaXceed
  - https://github.com/wjsghk7664/TuringXceed
  - https://github.com/wjsghk7664/AmpereXceed
  - https://github.com/wjsghk7664/AdaXceed
  - https://github.com/wjsghk7664/HopperXceed
  - https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (antes Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Despliegue 1-Click Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Hy4.1-flash-Abliterated-VTQ-4.2bpw
- Despliegue RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y gate de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
