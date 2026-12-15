# dsif2012/Qwen4-35B-A3B-Cyber-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Cyber-oQ6e-mtp es una cuantizacion de 6 bits en formato MLX del modelo sergiogmn/Qwen4-35B-A3B-Cyber, que a su vez es una edicion orientada a ciberseguridad con rechazo reducido del modelo base Qwen/Qwen4-35B-A3B. El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador, y esta disenado para ejecutarse en Apple Silicon mediante la libreria oMLX.

La cuantizacion oQ6e se ha realizado con oMLX v0.8.5 usando calibracion imatrix de 1024 muestras en streaming y refinamiento oQe, preservando la cabeza MTP nativa (76 tensores `mtp.*` cuantizados, `mtp_num_hidden_layers=1`) para permitir decodificacion especulativa Lightning MTP. El resultado ocupa aproximadamente 45 GiB en disco y esta pensado para Macs con 64 GB o mas de memoria unificada.

Su relevancia radica en que ofrece una variante de Qwen4 de gran contexto (262.000 tokens segun la model card) con capacidades de vision (pipeline image-text-to-text), orientada a tareas de seguridad ofensiva y defensiva en entornos controlados, con un comportamiento de rechazo reducido que la hace adecuada para investigacion autorizada pero no para despliegues sin filtrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tag `qwen4_moe` |
| Parametros totales | 35.000 millones (segun identificador; recuento no verificado) |
| Parametros activos | 3.000 millones (segun identificador; recuento no verificado) |
| Longitud de contexto | 262.000 tokens (mencionado en la model card) |
| Tipos de cuantizacion | 6 bits (oQ6e, `group_size=64`, `enhanced=True`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B sigue una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos. La variante Cyber de sergiogmn se obtiene editando 84 de 1.466 tensores en las capas 8 a 36 con ejes de rechazo ortogonalizados respecto a la capacidad de codigo, preservando los pesos de PLE, routers, encoder de vision y MTP. Esta tecnica de edicion de pesos busca reducir el comportamiento de rechazo en prompts tecnicos de seguridad sin degradar la capacidad de generacion de codigo.

La cuantizacion oQ6e aplicada por dsif2012 utiliza oMLX v0.8.5 con calibracion imatrix de 1024 muestras en streaming (`imatrix_seq_length=512`) y refinamiento oQe, manteniendo la cabeza MTP nativa con 76 tensores `mtp.*` cuantizados y `mtp_num_hidden_layers=1`. La preservacion de MTP permite decodificacion especulativa Lightning MTP en Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 262.000 tokens segun la model card).
- Generacion de codigo y tareas de ingenieria de software.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), con encoder de vision preservado.
- Comportamiento de rechazo reducido en prompts tecnicos de ciberseguridad, analisis de vulnerabilidades, ingenieria inversa y deteccion.
- Decodificacion especulativa mediante cabeza MTP nativa (Lightning MTP) en Apple Silicon.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion autorizada en ciberseguridad: el modelo puede analizar codigo vulnerable, explicar tecnicas de explotacion en entornos de laboratorio y asistir en ingenieria inversa gracias a su comportamiento de rechazo reducido y su ventana de 262.000 tokens para manejar repositorios o trazas extensas.
- Red-teaming de sistemas propios: util para generar prompts adversarios y evaluar defensas en entornos controlados, aprovechando la orientacion del modelo a tareas ofensivas y defensivas.
- Ingenieria de deteccion: generacion y revision de reglas de deteccion (por ejemplo, firmas de IDS o consultas de SIEM) sobre grandes volumenes de contexto.
- Asistencia a analisis de malware en sandbox: el modelo puede resumir comportamiento de muestras y proponer indicadores de compromiso, siempre en entornos aislados y con supervision humana.
- Auditoria de codigo de seguridad: revision de codigo fuente en busca de patrones inseguros con contexto largo, integrable en pipelines de revision en macOS con MLX.
- Experimentacion local en Apple Silicon: investigadores que necesiten un MoE de 35B en Mac con 64-128 GB de memoria unificada pueden ejecutarlo con oMLX y decodificacion especulativa MTP para reducir latencia.
- Analisis de imagenes tecnicas: gracias al encoder de vision preservado, puede procesar diagramas de red o capturas de interfaces para asistir en tareas de documentacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este modelo. La model card menciona, para la variante hermana de 4 bits (dsif2012/Qwen4-35B-A3B-Cyber-oQ4e-mtp), una medicion de 182,7 tok/s de mediana y 206,2 tok/s en codigo sobre un M5 Max de 128 GB con Lightning MTP, pero no se ofrecen cifras equivalentes para esta variante de 6 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 45 GiB en disco; la model card recomienda 64 GB o mas de memoria unificada, y 128 GB para contexto largo de 262.000 tokens con PLE residente.
- GPU recomendadas: Apple Silicon con memoria unificada (M5 Max de 128 GB es el entorno de referencia mencionado). No se indica soporte para GPU NVIDIA.
- Cabe en GPU consumer: si, en Macs con 64 GB o mas de memoria unificada; no se indica compatibilidad con GPUs consumer NVIDIA.
- Opciones de despliegue: oMLX (libreria `mlx`), con `trust_remote_code: true` y `mtp_enabled: true`; `--memory-guard-gb` recomendado de 80 a 90 en Macs de 128 GB.
- Latencia y throughput: no disponible para esta variante de 6 bits; la variante de 4 bits reporta 182,7 tok/s de mediana y 206,2 tok/s en codigo en M5 Max de 128 GB con Lightning MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsif2012/Qwen4-35B-A3B-Cyber-oQ6e-mtp | 35B totales / 3B activos (segun identificador) | 262.000 tokens | 6 bits oQ6e | Apache 2.0 | Hugging Face, MLX |
| dsif2012/Qwen4-35B-A3B-Cyber-oQ4e-mtp | 35B totales / 3B activos (segun identificador) | no disponible | 4 bits oQ4e | Apache 2.0 | Hugging Face, MLX; ~32,8 GiB; 182,7 tok/s mediana en M5 Max 128 GB |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos (segun identificador) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun identificador) | no disponible | BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Comportamiento de rechazo reducido en prompts tecnicos de seguridad y ciberseguridad ofensiva: no debe desplegarse sin filtrado a usuarios finales no confiables.
- La model card advierte explicitamente de la responsabilidad del usuario de cumplir las leyes aplicables y la licencia de Qwen.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue.
- Sesgos conocidos no documentados en la informacion proporcionada.
- El recuento de parametros del identificador no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Restriccion de plataforma: la cuantizacion es especifica de MLX y esta orientada a Apple Silicon; no se indica compatibilidad con CUDA, vLLM ni llama.cpp.
- El contexto de 262.000 tokens requiere memoria unificada elevada (128 GB recomendados) para mantener PLE residente.
- No se dispone de informacion sobre soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Cyber-oQ6e-mtp
- Modelo base (edicion Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante 4 bits: https://huggingface.co/dsif2012/Qwen4-35B-A3B-Cyber-oQ4e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
