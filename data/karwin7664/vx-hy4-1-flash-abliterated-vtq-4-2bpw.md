# karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw

## Resumen

VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw es una cuantizacion GGUF v3 de 4,2 bits por peso (bpw) del modelo multimodal Hy4.1-flash-Abliterated, un mixture-of-experts (MoE) de aproximadamente 155.580 millones de parametros totales y entorno a 85 GB en disco. La publica el usuario karwin7664 (ecosistema CUDAXceed/VTQ) y deriva de dos eslabones: el modelo abliterated de mazinb y, en ultima instancia, el Hy4.1-flash de Tencent. La cuantizacion es calibration-free, dividida en cinco shards GGUF con backbone Q8_0 y embeddings/cabeza en BF16.

Su interes practico es que reduce un MoE multimodal de ~156B a un paquete de ~79 GiB que puede ejecutarse en GPUs NVIDIA desde Volta (V100) hasta Blackwell mediante los motores CUDAXceed/VoltaXceed y sus forks por arquitectura. Ademas, la variante "Abliterated" elimina o atenúa mecanismos de rechazo (uncensored), algo demandado para casos de investigacion y despliegues privados sin filtros. Incluye soporte de image-text-to-text y multilingue en ingles, coreano, chino y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con MLA/dense backbone |
| Parametros totales | ~155.577.737.805 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 a 4,2 bpw (GGUF v3); backbone Q8_0, embd/head BF16 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | otorgada bajo tencent-hy-license (Other) |
| Formato de pesos | GGUF v3 (5 shards, ~85 GB / 79,14 GiB) |

## Arquitectura y entrenamiento

El modelo original Hy4.1-flash es un MoE multimodal que admite entradas image-text-to-text, segun la pipeline_tag del Hub. La variante publicada es una conversion de pesos con el cuantizador VTQ 1.0 (calibration-free) a 4,2 bpw, manteniendo el backbone MLA/dense en Q8_0 y los embeddings y cabeza en BF16, repartido en cinco archivos GGUF con checksums SHA-256 verificados y alineacion bloque a bloque comprobada.

No hay informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si se aplico RLHF/DPO en la informacion disponible. La calificacion "Abliterated" indica que el modelo base (mazinb/Hy4.1-flash-Abliterated) fue procesado para anular direcciones de rechazo, pero se desconoce la metodologia exacta (p. ej., ortogonalizacion de pesos o ajuste supervisado). El autor recomienda ejecutar con los motores CUDAXceed/VoltaXceed del mismo ecosistema.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) y conversacional multi-turno.
- Soporte de razonamiento y generacion de codigo (no hay benchmarks especificos publicados).
- Capacidades multilingues limitadas a ingles, coreano, chino y japones.
- Variante abliterated orientada a reducir rechazos y filtros de contenido (uncensored).
- Ejecucion en GPUs NVIDIA desde Volta (V100) hasta Blackwell mediante el ecosistema Xceed.
- No disponible explicitamente el soporte de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- **Investigacion en desalineamiento y seguridad**: evaluar como la abliteration afecta a politicas de rechazo y sesgos en un MoE multimodal de 156B, útil para estudios academicos que necesitan modelos sin RLHF protector.
- **Generacion de codigo en pipelines privados**: desplegar el modelo en GPUs Volta/Ampere/Hopper mediante CUDAXceed para asistencia de codigo sin telemetria ni filtros remotos.
- **Analisis de imagenes con descripcion en varios idiomas**: al soportar image-text-to-text y en/ko/zh/ja, sirve para documentar capturas o diagramas tecnicos en mercados asiaticos.
- **Chat conversacional interno sin moderacion corporativa**: la variante abliterated permite conversaciones directas sobre contenido sensible (juridico, medico, seguridad ofensiva) sin limitaciones por defecto.
- **Prototipos de investigación en MoE con cuantizacion de bajo bitwidth**: evaluar el impacto de 4,2 bpw frente a BF16 en calidad y throughput para arquitecturas MoE.
- **Despliegue en clústeres con GPUs heterogeneos**: la compatibilidad declarada con sm_61 a sm_121a facilita reutilizar V100, T4, A100, H100 y RTX 4090/50 con el mismo motor.
- **Generacion de contenido creativo sin filtros**: redaccion libre de ficcion, guiones o textos argumentativos que los modelos alineados suelen rechazar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 79,14 GiB de pesos en 4,2 bpw; con overhead de contexto y KV cache, se recomienda al menos 96-128 GB de VRAM agregada.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU con V100/T4 para reparto por shards.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en RTX 3090; requeriria offload a RAM o reparto por disco, no soportado de forma nativa por el motor.
- Opciones de despliegue: CUDAXceed (unificado), VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed segun la arquitectura GPU; no se menciona soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw | ~155,6B MoE | no disponible | tencent-hy-license | GGUF 4,2 bpw | Abliterated, multimodal, motor propietario CUDAXceed |
| mazinb/Hy4.1-flash-Abliterated | no disponible | no disponible | tencent-hy-license | pesos originales | Modelo base abliterated antes de cuantizar |
| tencent/Hy4.1-flash | no disponible | no disponible | tencent-hy-license | pesos originales | Modelo original de Tencent, alineado/uncensored no |
| Otros MoE cuantizados similares | no disponible | no disponible | no disponible | no disponible | No hay clasificacion comparable en los datos disponibles |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el proceso de abliteration puede amplificar sesgos y un comportamiento inseguro.
- Riesgo de alucinacion: no se han publicado evaluaciones; como toda cuantizacion a 4,2 bpw, puede degradar precision frente a pesos en BF16.
- Limitaciones de idioma: solo en, ko, zh y ja; no hay soporte declarado para castellano.
- Licencia: tencent-hy-license (Other) con terminos especificos que pueden restringir uso comercial; revisar LICENSE antes de produccion.
- Soporte exclusivo del ecosistema CUDAXceed/VoltaXceed: no es compatible de forma documentada con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad.
- Requiere GPU NVIDIA (sm_61..sm_121a) y aproximadamente 80 GiB de pesos, inviable en consumer GPU individuales.
- La naturaleza "uncensored/abliterated" implica riesgos legales y reputacionales en produccion publica; requiere moderacion externa.
- Verificar los SHA-256 publicados y los checksums del archivo `SHA256SUMS.txt` antes de ejecutar.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Abliterated-VTQ-4.2bpw
- Modelo base abliterated: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Modelo original Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Perfil y forks por arquitectura: https://github.com/wjsghk7664
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
