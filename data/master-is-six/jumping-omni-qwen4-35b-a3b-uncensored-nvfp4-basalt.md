# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es una cuantizacion en NVFP4 de un modelo multimodal derivado de Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B). Lo publica el usuario master-is-six como un fine-tuning "uncensored" (sin alineamiento de rechazo) sobre el modelo base, y esta empaquetado en la libreria Basalt con el formato NVFP4, pensado para inferencia eficiente en GPUs Blackwell. El pipeline declarado es image-text-to-text, por lo que conserva las capacidades de vision del modelo original.

El modelo resuelve el caso de quien necesita un modelo multimodal de gran tamano con contexto amplio ejecutable en hardware de consumo o en un unico nodo, gracias a la cuantizacion de 4 bits en formato NVFP4 y a la arquitectura MoE que solo activa una fraccion de los parametros. La relevancia actual radica en la combinacion de tres factores: cuantizacion NVFP4 nativa, soporte de decodificacion especulativa (tags dflash2 y mtp, multi-token prediction) y eliminacion de los filtros de rechazo del modelo alineado.

La ficha se basa unicamente en los metadatos disponibles del repositorio; no se han publicado detalles de entrenamiento, benchmarks ni especificaciones completas. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es Apache 2.0, aunque el autor no detalla las condiciones adicionales del acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (aproximadamente 3.000 millones, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA para Blackwell); el repo base admite otras, no detalladas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 empaquetado en libreria Basalt (no safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incorpora capacidades multimodales (entrada de imagen y texto) heredadas de Qwen4-35B-A3B. Los tags del repositorio indican multi-token prediction (mtp) y decodificacion especulativa dflash2 (RadixArk/Qwen4-35B-A3B-Dflash2 figura como modelo base), tecnicas que aceleran la generacion al predecir varios tokens por paso y verificar candidatos.

El proceso de post-entrenamiento declarado incluye SFT y RL (tags "sft", "rl", "post-trained"), y el autor lo etiqueta como "uncensored" y "enhanced-reference", lo que sugiere una eliminacion deliberada de comportamientos de rechazo y una posible mejora en el seguimiento de instrucciones de referencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del RLHF/DPO. La cuantizacion NVFP4 se aplica sobre el checkpoint resultante; no se detalla el esquema de calibracion ni si es post-training quantization o quantization-aware.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y genera respuestas en lenguaje natural.
- Conversacion multi-turno: apto para dialogos con historial, aunque la longitud de contexto no esta documentada.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas de forma independiente en esta cuantizacion.
- Modo "uncensored": el fine-tuning elimina los filtros de rechazo del modelo alineado, por lo que responde a peticiones que el modelo original rechazaria.
- Decodificacion especulativa: soporte de multi-token prediction (mtp) y dflash2 para acelerar la inferencia.
- Idiomas: ingles y chino (en, zh) segun los metadatos; no se declaran otros idiomas.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.

## Casos de uso

- Procesamiento de documentos con imagenes: extraccion y resumen de informacion de capturas, formularios o PDFs escaneados combinando entrada visual y texto, aprovechando el pipeline image-text-to-text.
- Generacion de codigo en pipelines internos: el modelo puede integrarse en herramientas de autocompletado o revision siempre que se valide su calidad en la cuantizacion NVFP4, ya que no hay benchmarks publicados.
- Asistentes de investigacion sin restricciones de contenido: util para exploracion de temas sensibles (seguridad, ficcion adulta, analisis de contenido) donde el modelo alineado rechazaria peticiones; requiere supervision humana.
- Atencion al cliente bilingue ingles-chino: conversaciones multi-turno en los dos idiomas declarados, con la salvedad de que el contexto maximo no esta documentado.
- Despliegue en un unico nodo o GPU de consumo: gracias a los ~3B parametros activos y a la cuantizacion NVFP4, el modelo puede ejecutarse en GPUs Blackwell de gama alta con menor huella de memoria que un denso de 35B en FP16.
- Prototipado rapido de aplicaciones multimodales: el formato Basalt y el soporte de decodificacion especulativa permiten iterar con baja latencia en entornos de desarrollo con hardware NVIDIA reciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 34,4 GB en NVFP4; se necesita al menos esa cantidad de VRAM mas overhead de activaciones y KV cache, por lo que se recomienda un minimo de 40-48 GB.
- GPU recomendadas: GPUs NVIDIA Blackwell (serie RTX 50, B200, GB200) por el soporte nativo de NVFP4; el formato puede no ser compatible con arquitecturas anteriores (Ampere, Hopper) sin conversion.
- GPU de consumo: cabe en RTX 5090 (32 GB) solo si se reduce el contexto o se aplica offloading; en RTX 4090 (24 GB) no cabe sin cuantizacion adicional o descarga a CPU.
- Opciones de despliegue: libreria Basalt (formato nativo del repo); no se confirma soporte en vLLM, llama.cpp, Ollama o TGI para NVFP4 en esta configuracion.
- Latencia y throughput: no disponibles; la decodificacion especulativa (mtp, dflash2) deberia reducir la latencia por token frente a decodificacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / ~3B activos | no disponible | Apache 2.0 | Gated en HF | Cuantizacion NVFP4, multimodal, sin alineamiento |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Publico en HF | Modelo original alineado, sin cuantizar |
| master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible | Apache 2.0 | Gated en HF | Version sin cuantizar del mismo fine-tuning |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | HF | Variante con decodificacion especulativa dflash2 |

## Limitaciones y advertencias

- Modelo "uncensored": la eliminacion de filtros de rechazo implica riesgo de generar contenido danino, ilegal o sesgado; no es apto para produccion sin moderacion externa.
- Alucinacion: como todo modelo generativo, puede inventar datos; la falta de benchmarks impide cuantificar su fiabilidad.
- Idiomas limitados: solo ingles y chino declarados; el rendimiento en castellano no esta garantizado.
- Contexto no documentado: se desconoce la ventana maxima, lo que dificulta planificar casos de uso con documentos largos.
- Formato NVFP4 propietario: requiere GPUs Blackwell y la libreria Basalt; la portabilidad a otros stacks (vLLM, llama.cpp) no esta confirmada.
- Acceso restringido: el repositorio es gated y exige aceptar condiciones; la licencia Apache 2.0 declarada puede verse matizada por dichas condiciones.
- Sin benchmarks: no hay evidencia publica de que la cuantizacion NVFP4 preserve la calidad del modelo original.
- Fecha de creacion futura (2026-12-08) en los metadatos: conviene verificar la vigencia y el mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base sin cuantizar: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
