# karwin7664/VX-P6-Uncensored-NL3-CNY256

## Resumen

VX-P6-Uncensored-NL3-CNY256 es una cuantización personalizada no lineal de 3 bits del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario karwin7664. Se trata de un modelo MoE con arquitectura qwen4exp de 48 capas y configuración 512E-K10 (512 expertos), con aproximadamente 176.900 millones de parámetros en pesos completos, destinado a generación de texto en inglés, coreano y chino.

El modelo no es un entrenamiento nuevo: es una cuantización "fresca" (sin reutilizar bytes del modelo base original) realizada específicamente para el motor de inferencia VoltaXceed, un fork de llama.cpp orientado a GPUs NVIDIA Volta (V100). Emplea tipos de tensor propietarios NL3_32 y NL3_8 (cuantización no lineal empaquetada en 4 bits para valores de 3 bits) que no son compatibles con llama.cpp estándar.

Su relevancia radica en que permite ejecutar un MoE de casi 177.000 millones de parámetros en equipos con 64 GB de VRAM (por ejemplo, 4× V100-16GB), combinando la parte densa en VRAM con una tabla PLE de 28,8 GB mapeada desde la caché de páginas de la RAM del host, e incluyendo un borrador especulativo MTP (mtp.vxd, 1,89 GB) que acelera la decodificación de hasta 115,22 tok/s a 297,48 tok/s según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp), 48 capas, 512 expertos (512E-K10), con tabla PLE |
| Parametros totales | ~176.943.899.520 (~176,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3_32 / NL3_8 (3 bits no lineal, L4-packed; tipos 51/53), IQ4_NL para tabla PLE (28,8 GB), Q4_K (cabeza MTP) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (shards, repo de 86,2 GB) + mtp.vxd (1,89 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next de Qwen, adaptado a una arquitectura de mezcla de expertos (MoE) identificada como `qwen4exp`, con 48 capas y 512 expertos bajo un esquema 512E-K10 (routing de 10 expertos por token). La cuantización de este fork se aplica a todos los tensores densos, a las 27 capas MoE enrutadas y a la tabla PLE. Para las capas MoE se utiliza un imatrix calibrado con 300.000 tokens, una descomposición de Hessian column-Nyström de rango 256 y block-LDLQ, lo que da lugar a los tipos NL3_32 y NL3_8. La tabla PLE, de 28,8 GB, se cuantiza con IQ4_NL.

No se detalla información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni procesos de RLHF o DPO. El rasgo técnico más destacable de esta publicación es la decodificación especulativa MTP (multi-token prediction): se incluye un `mtp.vxd` de una capa (1,89 GB) entrenado sobre el modelo base, con una cabeza Q4_K compacta (huella `5a393b88a1ee86be`), que actúa como borrador de 1 a 7 tokens en aproximadamente 1,7 ms. El modelo objetivo verifica los candidatos en una sola pasada paralela y solo acepta tokens exactos, garantizando cero discrepancias. Según el autor, esto rinde 297,48 tok/s en MTP puro y 315,47 tok/s combinado con una DFlash2 personalizada.

## Capacidades

- Generación de texto conversacional multilingüe limitada a inglés, coreano y chino.
- Razonamiento y generación de código (implícito en el modelo base, no detallado en la información disponible).
- Decodificación especulativa MTP integrada mediante `mtp.vxd`, con hasta 7 tokens candidatos por pasada.
- Variante "uncensored" / abliterated del modelo base, que elimina las capas de rechazo de contenido del modelo original.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No se documenta explícitamente soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Servicio conversacional en coreano: el modelo acepta conversaciones multi-turno en inglés, coreano y chino, lo que permite desplegar un asistente en coreano sobre volcados de pesos cuantizados a 3 bits cuando no se dispone de GPUs modernas.
- Investigación en cuantización de MoE a muy baja precisión: NL3_32 y NL3_8 sirven para estudiar el impacto de una cuantización no lineal de 3 bits con imatrix calibrado y Hessian de rango 256 en un modelo de 176,9B de parámetros.
- Reutilización de clústeres Volta heredados: el formato está optimizado para VoltaXceed en V100 (sm_70), de modo que infraestructura antigua pueda servir modelos de gran tamaño.
- Evaluación de decodificación especulativa MTP: el paquete `mtp.vxd` permite medir la ganancia de un borrador de 1 capa frente a la decodificación clásica (297,48 tok/s frente a 115,22 tok/s en el test del autor).
- Generación de texto sin filtros de contenido: la versión uncensored está orientada a aplicaciones de escritura creativa o redacción donde se requiere evitar rechazos de seguridad del modelo alineado original.
- Benchmarking de motores de inferencia sobre arquitecturas MoE de 512 expertos, comparando sharding TP-4 y mapeo de la tabla PLE desde page cache del host.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificacion sin MTP (4x V100 NVLink) | 115,22 tok/s |
| Decodificacion con MTP (`mtp.vxd`) | 297,48 tok/s (2,58x) |
| Decodificacion con MTP + DFlash2 Gen3 | 315,47 tok/s |
| MTP con cabeza Uncensored (comparacion) | 292,47 tok/s |
| Borrador de MTP | 1-7 tokens en ~1,7 ms, ~0,48 GB/GPU |
| Consumo de VRAM (shards 1-3) | 55,5 GB |
| Tabla PLE (shard 4) | 28,8 GB vía page cache del host |
| Discrepancias del MTP | 0 (verificacion exacta contra el objetivo) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 55,5 GB en GPU para los shards 1-3; la tabla PLE de 28,8 GB se mapea desde la RAM del host (se requiere RAM suficiente para page cache).
- GPU recomendadas: 4× V100-16GB con NVLink es la configuración validada por el autor; sistemas de 64 GB de VRAM en total (por ejemplo, A100 80GB, H100, RTX PRO 6000, B200 según los forks de la familia Xceed).
- Cabe en GPU de consumo: el tamaño completo no; no hay datos sobre configuraciones parciales en RTX 4090 o similares.
- Despliegue: exclusivamente mediante el ecosistema CUDAXceed / VoltaXceed (y sus forks TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed). llama.cpp estándar no soporta los tipos NL3_32 / NL3_8.
- Latencia y throughput: 115,22 tok/s base, 297,48 tok/s con MTP y 315,47 tok/s con MTP + DFlash2 sobre 4× V100 NVLink, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Requisitos | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-CNY256 | ~176,9 B | GGUF NL3 (3 bits) | qwen-community-1.0 | 64 GB VRAM + RAM host | Solo VoltaXceed/CUDAXceed |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base uncensored de esta cuantizacion |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | GGUF | no disponible | no disponible | Cuantizaciones GGUF estandar del mismo base |
| Qwen/Qwen3.8-Flash-Next | ~176,9 B (base) | safetensors/GGUF (no confirmado) | qwen-community-1.0 | no disponible | Modelo original con alineacion de seguridad |

## Limitaciones y advertencias

- El formato NL3 está vinculado a motores CUDAXceed/VoltaXceed; no es interoperable con llama.cpp, Ollama, vLLM ni otros runners sin soporte de los tipos 51/53.
- La variante uncensored/abliterated elimina las capas de rechazo del modelo base, lo que incrementa el riesgo de generar contenido dañino o sesgado y complica su uso en productos en producción con requisitos de moderación.
- No se han publicado resultados de benchmarks estándar del modelo cuantizado, por lo que su calidad frente al modelo original debe verificarse de forma empírica.
- La decodificación MTP introduce el requisito de que el borrador MTP esté alineado (misma huella) con el modelo objetivo; el paquete incluido depende de una cabeza Q4_K concreta.
- El mapeo de la PLE desde page cache del host depende de la memoria RAM disponible y de la latencia de acceso a memoria del sistema.
- La licencia qwen-community-1.0 impone términos de la familia Qwen; debe revisarse su compatibilidad con uso comercial antes de desplegarlo.
- Los idiomas de la model card se limitan a inglés, coreano y chino; no hay garantía de calidad en castellano u otros idiomas.
- No se indica la longitud de contexto soportada, lo que impide estimar su uso en tareas de contexto largo.
- El modelo es una cuantización no oficial del modelo base; la verificación numérica de todas las capas frente al original no está documentada fuera del test de MTP.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizaciones GGUF del base: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
