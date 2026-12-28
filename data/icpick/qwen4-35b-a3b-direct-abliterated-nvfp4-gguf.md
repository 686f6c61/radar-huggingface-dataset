# IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF es una cuantización GGUF en formato NVFP4 del modelo Qwen4-35B-A3B, un modelo de lenguaje multimodal de arquitectura MoE (Mixture of Experts) desarrollado por Qwen. La versión ha sido preparada por IcPick e incorpora "abliteration" de bajo KLD, un ajuste de cuantización en 4 bits (NVFP4) y complementos para decodificación especulativa (DFlash2-Q8 + MTP).

El modelo es relevante porque combina un MoE eficiente con capacidad multimodal (visión-lenguaje) y una ventana de contexto muy extensa (hasta 1M tokens según la model card), empaquetada en un único archivo GGUF de ~39,67 GiB pensado para ejecutarse en una sola GPU Blackwell de 32 GB con offload de caché KV a RAM del host. Se distribuye bajo licencia Apache-2.0.

El proceso de "abliteration" elimina los mecanismos de rechazo del modelo base, lo que lo orienta a casos de uso sin restricciones de contenido generado, con implicaciones éticas y de seguridad que deben valorarse antes de su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, multimodal (image-text-to-text); variante quantizada NVFP4 con decodificación especulativa DFlash2 y MTP |
| Parametros totales | 56.376.752.001 (según metadatos del Hub); nombre comercial "35B-A3B" |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B) |
| Longitud de contexto | hasta 1M tokens (con KVMem / KV-cache offload) |
| Tipos de cuantizacion | NVFP4 (GGUF); provisiones de cuantización DFlash2-Q8 externa |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (NVFP4), más mmproj para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de arquitectura MoE con aproximadamente 56 mil millones de parámetros totales y ~3B activos por token, lo que permite una inferencia más eficiente que un modelo denso del mismo tamaño. La versión aquí presentada es una cuantización NVFP4 (punto flotante de 4 bits) publicada en un único archivo GGUF (~39,67 GiB) con adaptaciones específicas: "abliteration" de bajo KLD (orientada a eliminar mecanismos de rechazo en inglés y chino), un ajuste "concise think" que, según la model card, reduce en un 85 % la longitud de las etiquetas think, y soporte de decodificación especulativa mediante un módulo externo DFlash2-Q8 y MTP integrado. Incluye un componente mmproj para visión-lenguaje.

No se dispone de detalles sobre el dataset exacto de entrenamiento (número de tokens, composición), procesos de RLHF/DPO o innovaciones de atención del modelo base más allá de lo indicado. La model card menciona KV-cache offload a RAM del host ("KVMem") para habilitar el contexto de 1M en una sola GPU de 32 GB.

## Capacidades

- Generación de texto, razonamiento y capacidades conversacionales (modo "direct thinking" / pensamiento conciso).
- Capacidad multimodal de imagen a texto (vision-language, pipeline image-text-to-text con mmproj).
- Soporte de tool calling / function calling.
- Decodificación especulativa (DFlash2-Q8 externo) y MTP para acelerar la generación.
- Contexto extenso (hasta 1M tokens) con KV-cache offload.
- Multilingüe en inglés y chino (no se indica soporte de español).
- Capacidades sin contenido restringido ("uncensored") por la abliteración aplicada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de hasta 1M tokens, manteniendo el historial completo sin truncar.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para tareas de revisión, generación de parches o asistencia a desarrolladores.
- Análisis de documentos largos: resumen y extracción de información de informes extensos o contratos con contexto de 1M tokens.
- Procesamiento multimodal: descripción, extracción de datos o QA sobre imágenes mediante el componente mmproj.
- Agentes autónomos: razonamiento multi-paso y uso de herramientas para automatización de tareas.
- Investigación en alineación y seguridad: al ser una versión "abliterated", puede usarse para estudios comparativos sobre comportamiento sin restricciones y mecanismos de seguridad.
- Despliegue local en GPU consumer o de workstation Blackwell (32 GB): el formato NVFP4 con offload permite ejecutar un MoE de 35B-A3B en una única GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: archivo NVFP4 de ~39,67 GiB; requiere offload de caché KV a RAM del host para contexto largo. Orientado a una GPU Blackwell de 32 GB según la model card.
- GPU recomendadas: Blackwell de 32 GB (por ejemplo, serie RTX 50 o equivalente profesional con 32 GB); GPUs con menos VRAM no son adecuadas para el peso completo sin offload significativo.
- Cabe en GPU consumer: solo en modelos Blackwell de 32 GB; no cabe en GPUs de 16-24 GB sin cuantizaciones adicionales u offload.
- Opciones de despliegue: llama.cpp (formato GGUF), con scripts y motor de "1M KVMem" publicados por el autor en GitHub.
- Latencia y throughput: no disponibles. La decodificación especulativa (DFlash2-Q8 + MTP) está orientada a mejorar la velocidad de generación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.376.752.001 (A3B) | 1M (con KVMem) | Apache-2.0 | Modelo original sin abliterar ni cuantizar NVFP4 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~35B-A3B | no disponible | Apache-2.0 | Base NVFP4 sin abliteration |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~35B-A3B | no disponible | Apache-2.0 | Variante con decodificación especulativa DFlash2 |
| Este modelo (IcPick) | 56.376.752.001 (A3B) | 1M | Apache-2.0 | Combina NVFP4 + abliteration + DFlash2 + mmproj |

No se dispone de datos de rendimiento comparativos (benchmarks) en la información disponible.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede generar contenido sensible o inapropiado sin filtros, con implicaciones éticas y de seguridad relevantes para producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está garantizado.
- Licencia Apache-2.0: permite uso comercial con las condiciones estándar, pero la responsabilidad sobre el contenido generado tras la abliteración recae en el usuario.
- El contexto de 1M tokens depende del motor KVMem y de RAM del host; sin él, el contexto efectivo será menor.
- Cuantización NVFP4: posible degradación de calidad respecto al modelo base en tareas sensibles; no hay benchmarks publicados que lo cuantifiquen.
- Requiere hardware Blackwell de 32 GB o superior para el despliegue pretendido.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF
- Repositorio GitHub del autor (motor KVMem y scripts): https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
