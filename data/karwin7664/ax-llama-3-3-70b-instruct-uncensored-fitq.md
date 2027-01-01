# karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ

## Resumen

AX-Llama-3.3-70B-Instruct-Uncensored-FITQ es una conversión cuantizada en formato GGUF del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, una variante "abliterated" (sin los mecanismos de rechazo aplicados mediante la técnica de abliteración) de Llama 3.3 70B Instruct de Meta. Lo publica el usuario karwin7664 bajo el ecosistema de herramientas CUDAXceed / AmpereXceed-Dense, orientado a ejecutar modelos densos y MoE en GPUs NVIDIA con kernels CUDA nativos.

El modelo emplea cuantización FITQ (FITQ_T3, FITQ_T3P5 y FITQ_T4 según el archivo y el bloque de la red: FFN, atención y cabeza de salida), una técnica de cuantización trellis desarrollada por el mismo autor dentro de su toolchain fitq-Volta. Se distribuye con un drafter complementario Llama-3.2-1B-Instruct para decodificación especulativa, lo que permite acelerar la generación manteniendo verificación sin pérdida.

Su relevancia actual radica en que ofrece una alternativa de despliegue local de un modelo de 70B parámetros sin censura, con pesos ya cuantizados y verificados sobre hardware físico (generación coherente en inglés y coreano y verificación especulativa sin pérdida, con checksums en SHA256SUMS.txt), y con integración directa en el hub CUDAXceed y sus forks por arquitectura (Ampere, Ada, Hopper, Blackwell, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3 70B Instruct) |
| Parametros totales | 70B (según el nombre del modelo y el modelo base; no verificado de forma independiente) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ_T3, FITQ_T3P5, FITQ_T4 (cuantizacion trellis FITQ 1.0 / FITQ-128) |
| Idiomas soportados | No disponibles (la model card menciona generación coherente en inglés y coreano como verificación) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (library_name: amperexceed-dense) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva de Llama 3.3 70B Instruct de Meta. La arquitectura subyacente es un transformer denso de 70B parámetros. La variante "abliterated" se obtiene mediante abliteración, una técnica que modifica los pesos para eliminar la dirección de activación asociada al rechazo, reduciendo las negativas del modelo a peticiones sensibles.

La cuantización aplicada es FITQ (trellis quantization), con precisión variable por bloque: el archivo `llama3_3_70b_instruct_uncensored_fitq_t3.gguf` usa FITQ_T3 en FFN, FITQ_T3P5 en atención y FITQ_T4 en la cabeza de salida (26.63 GiB); el archivo `llama3_3_70b_instruct_uncensored_fitq_t3p5_t4.gguf` usa FITQ_T3P5 en FFN y FITQ_T4 en atención y cabeza (30.61 GiB). Se incluye además un drafter Llama-3.2-1B-Instruct (unsloth) para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y coreano (verificado por el autor); otros idiomas no disponibles.
- Razonamiento y generación de código heredados del modelo base Llama 3.3 70B Instruct.
- Modo "uncensored": ausencia de mecanismos de rechazo por abliteración, lo que permite respuestas a peticiones que el modelo original rechazaría.
- Decodificación especulativa mediante drafter Llama-3.2-1B-Instruct incluido.
- Compatibilidad con el ecosistema CUDAXceed y sus forks por arquitectura (Ampere, Ada, Hopper, Blackwell, Volta, Turing).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando respuestas con Llama 3.3 70B Instruct original en tareas sensibles, gracias a que los pesos están disponibles en GGUF cuantizado.
- Despliegue local en GPUs de 24-48 GB: la versión FITQ_T3 (26.63 GiB) cabe en una RTX 3090 24GB en modo híbrido 3-Way o en una GPU de 32 GB en VRAM completa, lo que facilita ejecutar un 70B en hardware de consumo o semi-profesional.
- Generación de texto en inglés y coreano en entornos sin conexión: el modelo permite ejecutar inferencia local con el hub CUDAXceed en GPUs NVIDIA desde sm_61 hasta sm_121a.
- Aceleración de inferencia con decodificación especulativa: el drafter Llama-3.2-1B-Instruct incluido permite reducir la latencia de generación manteniendo verificación sin pérdida, útil en aplicaciones interactivas.
- Evaluación de cuantización trellis FITQ: el modelo sirve como caso de prueba para el toolchain fitq-Volta y para comparar calidad entre FITQ_T3, FITQ_T3P5 y FITQ_T4 en un 70B.
- Experimentación con modelos sin censura en pipelines de generación creativa: para casos donde los rechazos del modelo base interfieren con la tarea, el modelo ofrece respuestas sin las restricciones de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 26.63 GiB para la versión FITQ_T3 y 30.61 GiB para la FITQ_T3P5_T4 (tamaños de archivo declarados por el autor).
- GPU recomendadas por el autor: 1× GPU de 32 GB para VRAM completa con FITQ_T3; RTX 3090 24GB en modo híbrido 3-Way; A6000 48GB o A100 80GB para VRAM completa con FITQ_T3P5_T4 y drafter complementario.
- Cabe en GPU de consumo: sí, en RTX 3090 24GB mediante modo híbrido 3-Way (según el autor).
- Opciones de despliegue: hub CUDAXceed y forks por arquitectura (AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense); también se mencionan plantillas de despliegue en Vast.ai y RunPod.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa con drafter Llama-3.2-1B-Instruct para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AX-Llama-3.3-70B-Instruct-Uncensored-FITQ | 70B (denso) | No disponible | llama3.3 | GGUF (FITQ) | Cuantizado con FITQ, uncensored, drafter 1B incluido |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B (denso) | No disponible | llama3.3 | Safetensors (modelo base) | Modelo base sin cuantizar, abliterated |
| Llama-3.3-70B-Instruct (Meta) | 70B (denso) | No disponible | llama3.3 | Safetensors / GGUF | Modelo original con alineación de seguridad |

## Limitaciones y advertencias

- Modelo "uncensored": la abliteración elimina los mecanismos de rechazo, por lo que puede generar contenido sensible, dañino o inapropiado sin filtros; requiere controles adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser una cuantización trellis de un modelo abliterated, la calidad puede divergir del modelo original.
- Idiomas: solo se ha verificado generación coherente en inglés y coreano; el soporte multilingüe no está documentado.
- Licencia llama3.3: sujeta a los términos de la licencia de Llama 3.3 de Meta; es necesario revisar las restricciones de uso comercial y de atribución antes de desplegar.
- Dependencia de hardware: el despliegue está orientado al ecosistema CUDAXceed y GPUs NVIDIA; no se documenta compatibilidad con llama.cpp, vLLM, Ollama u otros motores estándar.
- Tamaño del repositorio: 62.1 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- El recuento de parámetros no está verificado de forma independiente; el tamaño de 70B se infiere del nombre y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Toolchain FITQ: https://github.com/wjsghk7664/fitq-Volta
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
