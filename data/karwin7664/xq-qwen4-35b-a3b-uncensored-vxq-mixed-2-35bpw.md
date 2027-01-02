# karwin7664/XQ-Qwen4-35B-A3B-Uncensored-VXQ-Mixed-2.35bpw

## Resumen

`karwin7664/XQ-Qwen4-35B-A3B-Uncensored-VXQ-Mixed-2.35bpw` es un checkpoint GGUF cuantizado de la familia Qwen4, en su variante MoE (Mixture of Experts) de 35B de parámetros totales y 3B activos, derivado del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`. Lo publica el usuario `karwin7664` con su herramienta propia XQ v4.0 y está pensado para ejecutarse en la librería CUDAXceed, un runtime de inferencia propio del mismo autor orientado a aceleración nativa sobre Tensor Cores de GPUs NVIDIA (Volta en adelante).

El interés técnico principal está en la cuantización VXQ v2.1 Auto-Mixed a 2,35 bits por peso (bpw) en las capas MoE, con cabezal y embeddings en Q8_0, lo que comprime un modelo de 55.518.065.792 parámetros hasta 21,432 GiB de GGUF. El objetivo declarado es que un V100 de 16 GB pueda cargar el modelo completo en VRAM con la técnica `DFlash-2`. Es, por tanto, una ficha de nicho: infraestructura de cuantización de muy baja precisión y runtime específico, no un modelo base nuevo.

La licencia declarada es Apache-2.0, heredada del modelo base, y los idiomas soportados oficialmente son inglés, coreano, chino y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), track Volta `sm_70` con formato `[8x128]` Quadpair `0x6000`; metadatos de Hub indican `qwen4exp` |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del repo indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ v4.0 VXQ v2.1 Auto-Mixed a 2,35 bpw en capas MoE; Q8_0 en cabezal y embeddings; sidecar PLE en IQ4_NL |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (2 shards, 21,432 GiB en total), más sidecar PLE IQ4_NL en RAM de host |
| Tamano del repositorio | 23,0 GB |
| Libreria de inferencia | cudaxceed |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez pertenece a la familia Qwen4 (tag `qwen4exp`). Se trata de una arquitectura MoE: el nombre indica 35B de parámetros totales con 3B activos por token, aunque los metadatos del Hub registran 55.518.065.792 parámetros de pesos completos, una discrepancia que la información disponible no resuelve. No hay datos en la model card sobre número de capas, dimensión oculta, número de expertos ni top-k.

La parte técnica documentada es la cuantización: XQ v4.0 aplica un formato VXQ v2.1 Auto-Mixed con cuantización trellis y microescalado, asignando 2,35 bpw a las capas MoE y manteniendo Q8_0 en el cabezal y en los embeddings. El checkpoint está especializado para GPU Volta (`sm_70`, V100) con formato `[8x128]` Quadpair `0x6000` y HMMA FP16 directo, es decir, generación de código específica para los Tensor Cores de Volta. Las capas PLE (probablemente embeddings posicionales o lookup de n-gramas) se sirven como sidecar IQ4_NL en memoria de host mediante la técnica denominada `DFlash-2`, en lugar de residir en VRAM.

No se proporciona información sobre el proceso de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste por preferencias. Tampoco hay detalle del proceso de "uncensoring" aplicado por el autor de `OpenUncensored/Qwen4-35B-A3B-Uncensored`.

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés (idiomas declarados en los metadatos).
- Modelo base etiquetado como "uncensored", lo que implica que se ha reducido o eliminado el rechazo ante determinadas peticiones; no hay documentación de cómo se hizo.
- Compatibilidad con endpoints de inferencia estándar (`endpoints_compatible` en los tags), pensado para servir como modelo de chat.
- Capacidad de razonamiento multi-paso: no documentada en la información disponible.
- Tool calling y function calling: no documentados.
- Soporte de agentes, visión, audio o modo de pensamiento con etiquetas think: no documentados; los tags no los mencionan.
- Ejecución mediante la librería CUDAXceed y sus forks de arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).

## Casos de uso

- Ejecución local de un MoE grande en una V100 de 16 GB: el checkpoint está calibrado para que el modelo completo quepa en VRAM junto al sidecar PLE en memoria de host, lo que permite inferencia de un modelo de decenas de miles de millones de parámetros en hardware con seis años de antigüedad.
- Servicio de chat multilingüe en inglés, coreano, chino y japonés: la declaración de idiomas cubre los cuatro mercados principales de Asia oriental y anglosajón, útil para despliegues que necesiten cobertura simultánea de esos idiomas.
- Investigación sobre cuantización de muy baja precisión: el formato 2,35 bpw con trellis y microescalado sirve como caso de estudio reproducible para evaluar la pérdida de calidad respecto al modelo en precisión completa.
- Experimentación con contenido sin filtros: el etiquetado "uncensored" lo hace adecuado para investigación sobre modelos de lenguaje con restricciones reducidas, con las precauciones legales y éticas correspondientes.
- Validación de rendimiento de CUDAXceed: el repo incluye foros de discusión y benchmarks, y el modelo actúa como banco de pruebas de los kernels `sm_70` del runtime.
- Despliegue en clústeres con GPU Blackwell o Hopper: los forks HopperXceed y BlackwellXceed declaran compatibilidad, aunque el checkpoint está especializado para Volta, por lo que el rendimiento en esas arquitecturas exigiría revalidación.
- Prototipado offline de asistentes conversacionales en entornos sin acceso a API: la licencia Apache-2.0 permite uso comercial y redistribución con los avisos correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni de tareas de generación en los cuatro idiomas soportados. El repositorio enlaza a una sección de "Discussions & Benchmarks" en GitHub, pero no hay cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: 21,432 GiB de GGUF más overhead de runtime; el autor apunta a una V100 de 16 GB con carga completa en VRAM y sidecar PLE en RAM de host mediante `DFlash-2`.
- GPU objetivo declarada: Volta `sm_70` (V100 16 GB), con build nativo VoltaXceed como primario.
- GPU compatibles declaradas: Turing (`sm_75`: T4, 2080 Ti, Quadro RTX 6000/8000), Ampere (`sm_80/86`: A100, RTX 30), Ada (`sm_89`: RTX 40, L40S, RTX 6000 Ada), Hopper (`sm_90a`: H100, H200, GH200) y Blackwell (`sm_100a/103a/120a/121a`: B200, RTX 50, DGX Spark).
- En GPU de consumo: cabe en GPUs de 16 GB o más de VRAM con las técnicas descritas; en GPUs de 24 GB (RTX 3090, RTX 4090) la carga sería más holgada pero el checkpoint no está especializado para Ada, así que se usaría el fork AdaXceed.
- Despliegue: exclusivamente mediante CUDAXceed o sus forks; no se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Opciones de despliegue en nube: la model card enlaza plantillas de Vast.ai y RunPod.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XQ-Qwen4-35B-A3B-Uncensored-VXQ-Mixed-2.35bpw | 55.518.065.792 (metadatos) / 35B-A3B nominal | no disponible | Apache-2.0 | GGUF v3, 21,432 GiB | Cuantizacion VXQ 2,35 bpw, runtime CUDAXceed |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B nominal | no disponible | Apache-2.0 | no disponible | Modelo base sin cuantizar |
| Otros modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay tres alternativas identificables en la información |

No se dispone de datos de rendimiento ni de contexto del modelo base, por lo que la comparativa se limita a la relación de derivación y a la licencia.

## Limitaciones y advertencias

- La etiqueta "uncensored" implica que el modelo puede producir contenido sensible o inapropiado; hay que evaluar su uso en producción con filtros externos y cumplimiento normativo.
- Discrepancia no resuelta entre el nombre (35B-A3B) y los metadatos del Hub (55.518.065.792 parámetros); conviene verificar el tamaño real antes de planificar el hardware.
- No hay información sobre longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas ni en tareas de recuperación sobre documentos extensos.
- La cuantización a 2,35 bpw conlleva pérdida de calidad no cuantificada; no hay benchmarks que la acoten frente al modelo base.
- Solo se declaran cuatro idiomas (en, ko, zh, ja); el rendimiento en castellano no está soportado oficialmente.
- El runtime es propietario del mismo autor (CUDAXceed) y no compatible con el ecosistema estándar llama.cpp/vLLM/Ollama; esto limita la portabilidad y el soporte de la comunidad.
- El repositorio muestra 0 descargas y 0 likes, y el modelo base proviene de un espacio sin verificación conocida; la madurez y el mantenimiento son inciertos.
- La licencia Apache-2.0 heredada permite uso comercial, pero conviene revisar el aviso de licencia conservado en el repo y las obras derivadas de la cadena de cuantización.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada para este checkpoint.
- Las plantillas de despliegue en Vast.ai y RunPod incluyen enlaces de referido del autor, lo que puede influir en la recomendación de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/XQ-Qwen4-35B-A3B-Uncensored-VXQ-Mixed-2.35bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantización XQ / VTQ: https://github.com/wjsghk7664/XQ
- Repositorio de despliegue en nube: https://github.com/wjsghk7664/cudaxceed-cloud
- VoltaXceed (fork Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (fork Turing): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (fork Ampere): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (fork Ada): https://github.com/wjsghk7664/AdaXceed
- HopperXceed (fork Hopper): https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed (fork Blackwell): https://github.com/wjsghk7664/BlackwellXceed
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Qwen4-35B-A3B-Uncensored-VXQ-Mixed-2.35bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
