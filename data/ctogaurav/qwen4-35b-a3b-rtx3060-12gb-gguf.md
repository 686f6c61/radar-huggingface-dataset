# ctogaurav/Qwen4-35B-A3B-RTX3060-12GB-GGUF

## Resumen

Qwen4-35B-A3B-RTX3060-12GB-GGUF es un paquete de despliegue publicado por el usuario ctogaurav que redistribuye la cuantización dinámica UD-Q4_K_XL (generada por Unsloth) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. El objetivo del repositorio no es publicar pesos nuevos, sino documentar y hacer reproducible la ejecución del modelo completo a precisión Q4_K_XL en una GPU consumer de 12 GB de VRAM (RTX 3060) con 32 GB de RAM de sistema.

La relevancia del paquete radica en que el modelo completo ocupa 34,59 GiB en disco y su "engram" (shard adicional) pesa 10,73 GiB, por lo que no cabe íntegramente en 12 GB de VRAM. La solución propuesta mantiene los expertos enrutados en RAM del host y lee de forma perezosa desde NVMe, sin podar expertos ni bajar a 2 bits, alcanzando 56,2 tokens por segundo en decodificación frente a los 16-42 t/s de la carga con mmap.

El repositorio incluye scripts de instalación, conversión, ajuste, barrido de parámetros, pruebas de humo y registro de mediciones, todo bajo licencia Apache-2.0 con atribución a Unsloth y a ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con cabeza MTP integrada (`qwen4exp.nextn_predict_layers = 1`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el autor cita 35B de modelo base y 20,5B de engram |
| Parametros activos | Aproximadamente 3B (según el nombre A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF dinámica UD-Q4_K_XL (Unsloth); también referenciados GSQ-RCO de ISTA-DASLab |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards: shard 1 UD-Q4_K_XL, shard 2 engram, `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. Incluye una cabeza MTP (multi-token prediction) integrada con `nextn_predict_layers = 1`, que se utiliza en este paquete para decodificación especulativa.

La cuantización UD-Q4_K_XL fue producida por Unsloth y se distribuye sin modificar (byte a byte, con hashes SHA-256 verificados). Según los datos citados por el autor, esta cuantización conserva un 95,0 % de precisión frente al BF16 (95,3 %) con un KLD de 0,0375 y un 93,2 % de acuerdo top-1. El repositorio no aporta información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La contribución técnica del paquete es de despliegue: mantiene los expertos enrutados en RAM del host, lee el engram de 10,73 GiB de forma perezosa desde NVMe, y demuestra que `--load-mode none` mejora el rendimiento entre un 25 % y un 60 % frente a mmap (55-57 t/s frente a 16-42 t/s inestables). También mide que dedicar VRAM a la caché de expertos rinde más que dedicarla a capas estáticas de expertos (56,4 t/s con 5 capas GPU y 4,25 GiB de caché, frente a 47,0 t/s con 11 capas estáticas).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas: capacidades esperadas de un modelo Qwen4, aunque no se documentan métricas específicas en la información disponible.
- Generación de código: no documentada explícitamente en la model card.
- Soporte multimodal parcial: el paquete incluye `mmproj-BF16.gguf`, lo que sugiere soporte de visión en el modelo base, pero no se detalla en la información proporcionada.
- Decodificación especulativa mediante la cabeza MTP integrada (`nextn_predict_layers = 1`).
- Compatibilidad con llama.cpp, Ollama y LM Studio (etiquetas del repositorio).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con RTX 3060 de 12 GB: el paquete está diseñado específicamente para ejecutar el modelo completo a Q4_K_XL en una GPU consumer con 32 GB de RAM, manteniendo los expertos enrutados en memoria del host y leyendo el engram desde NVMe. Es adecuado para desarrolladores que quieren probar un MoE de 35B sin GPU de datacenter.
- Evaluación de cuantizaciones en hardware limitado: los scripts de barrido y medición permiten comparar configuraciones (capas GPU, tamaño de caché de expertos, modo de carga) con registros de RAM libre y porcentaje de CPU ocupada, útil para investigadores que estudian el trade-off entre VRAM y throughput.
- Prototipado de asistentes conversacionales: el modelo se etiqueta como `conversational` y se integra con Ollama y LM Studio, lo que facilita montar un chatbot local para pruebas internas sin depender de APIs externas.
- Reproducción de resultados de cuantización: el repositorio incluye hashes SHA-256 y manifiestos que permiten verificar que los shards redistribuidos son idénticos a los de Unsloth, útil para auditorías de procedencia en proyectos de investigación.
- Docencia y formación en despliegue de MoE: el paquete documenta explícitamente un fallo (LM Studio mide 1,5-2,8 t/s en un host de 32 GB porque mantiene el engram residente), lo que sirve como caso práctico de por qué la gestión de memoria importa en modelos MoE.
- Integración en pipelines de CI/CD para pruebas de regresión de rendimiento: los scripts de re-medición permiten fijar umbrales de tokens por segundo y detectar degradaciones tras cambios de versión de llama.cpp o de drivers.
- Comparación de estrategias de cuantización: el repositorio referencia las cuantizaciones GSQ-RCO de ISTA-DASLab y builds comunitarios podados a 12 GB, lo que permite contrastar calidad frente a velocidad de forma controlada.

## Benchmarks y rendimiento

| Metrica | Valor | Fuente |
|---|---|---|
| Precisión vs BF16 | 95,0 % vs 95,3 % | Unsloth (redistribuido) |
| KLD / acuerdo top-1 | 0,0375 / 93,2 % | Unsloth (citado, no medido en este repo) |
| Tamano del artefacto | 34,59 GiB | Unsloth (espejo byte a byte) |
| VRAM planificada | 10,61 GiB | Este proyecto |
| VRAM medida | ~11,0-11,7 GiB | Este proyecto |
| Decodificación en RTX 3060 / 32 GB RAM | 56,2 t/s | Este proyecto |
| Decodificación con `--load-mode none` | 55-57 t/s | Este proyecto |
| Decodificación con mmap | 16-42 t/s (inestable) | Este proyecto |
| Caché de expertos (5 capas GPU + 4,25 GiB caché) | 56,4 t/s | Este proyecto |
| Capas estáticas de expertos (11 capas) | 47,0 t/s | Este proyecto |
| LM Studio en host de 32 GB | 1,5-2,8 t/s | Este proyecto (fallo documentado) |
| Host comunitario de 62 GiB | 61,4 t/s | Referencia externa citada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,61 GiB planificados, ~11,0-11,7 GiB medidos en inferencia con UD-Q4_K_XL.
- RAM del host: 32 GB recomendados; el engram de 10,73 GiB se lee de forma perezosa desde NVMe.
- Almacenamiento: 34,59 GiB para los shards GGUF, más espacio para el engram si se separa.
- GPU recomendadas: RTX 3060 de 12 GB es el objetivo del paquete; GPUs con más VRAM (RTX 4090, A100, H100) permitirían mayor caché de expertos y mejor throughput, aunque no se documentan cifras para esas tarjetas.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB con las técnicas de gestión de memoria descritas.
- Opciones de despliegue: llama.cpp (con `--load-mode none`), Ollama, LM Studio (con la advertencia de rendimiento documentada), y scripts propios de instalación y ajuste incluidos en el repositorio.
- Latencia y throughput: 56,2 t/s en decodificación en RTX 3060 con 32 GB de RAM; 55-57 t/s con `--load-mode none`; 16-42 t/s con mmap; 1,5-2,8 t/s en LM Studio en host de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RTX3060-12GB-GGUF (este repo) | 56,4B totales (35B base + engram), ~3B activos | No disponible | 56,2 t/s en RTX 3060; 95,0 % vs BF16 | Apache-2.0 | Hugging Face, 1.518 descargas, 1 like |
| unsloth/Qwen4-35B-A3B-GGUF | Mismo modelo base | No disponible | No publica cifras para 12 GB; 61,4 t/s en host de 62 GiB | Apache-2.0 | Hugging Face (upstream de los pesos) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | Mismo modelo base, cuantización GSQ-RCO | No disponible | No disponible | Apache-2.0 (según el repo) | Hugging Face (referenciado, no redistribuido) |
| Builds comunitarios podados a 12 GB | Modelo base con expertos podados | No disponible | Más rápidos por residencia total en VRAM, pero con pérdida de calidad | No disponible | Comunidad; no redistribuidos en este repo |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye modelos de otras familias con los que contrastar.

## Limitaciones y advertencias

- El repositorio no mejora el modelo: la precisión y el KLD son los de Unsloth y los bytes son idénticos a los del upstream. Cualquier expectativa de mejora de calidad es infundada.
- El rendimiento de 56,2 t/s depende de las condiciones del host (RAM libre y porcentaje de CPU ocupada se registran antes de cada medición); en máquinas con carga de escritorio los resultados pueden degradarse.
- LM Studio presenta un rendimiento muy bajo (1,5-2,8 t/s) en hosts de 32 GB porque mantiene el engram residente; no es una opción recomendada para este paquete.
- La carga con mmap es inestable (16-42 t/s) y no reproducible; se recomienda `--load-mode none`.
- Los builds comunitarios podados a 12 GB son más rápidos por residencia total en VRAM, pero sacrifican capacidad de expertos y calidad; el repositorio no recomienda uno sobre otro, solo documenta el trade-off.
- La licencia Apache-2.0 permite uso comercial, pero exige preservar avisos de atribución a Unsloth, Qwen y las obras referenciadas; el repositorio no está afiliado ni respaldado por Alibaba, el equipo Qwen, Unsloth AI, ISTA-DASLab ni RadixArk.
- No se documentan sesgos conocidos, riesgos de alucinación específicos, ni limitaciones de idioma o contexto en la información disponible.
- El modelo base no tiene datos publicados de benchmarks estándar en este repositorio, por lo que la evaluación de capacidades concretas (código, matemáticas, tool calling) queda pendiente de verificación externa.
- El shard del engram (10,73 GiB) debe residir en almacenamiento NVMe para que la lectura perezosa sea viable; discos lentos degradarán el throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ctogaurav/Qwen4-35B-A3B-RTX3060-12GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización upstream de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Documentación de evaluación del repositorio: `docs/EVALUATION.md` (referenciada en la model card)
- Manifiesto de procedencia: `docs/manifest.json` (referenciado en la model card)
- Atribución: `docs/ATTRIBUTION.md` (referenciado en la model card)
