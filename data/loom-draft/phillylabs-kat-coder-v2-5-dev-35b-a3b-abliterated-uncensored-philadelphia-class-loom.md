# loom-draft/PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom

## Resumen

PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` para el checkpoint GGUF `Q4_K_M` del modelo base `PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS`. No se trata de un modelo nuevo ni de un fine-tuning adicional: el paquete envuelve el GGUF sin modificar y lo adapta al runtime Loom de ROCm/hrx-system para su ejecución en GPUs AMD (en concreto, Strix Halo).

El interés del artefacto es de infraestructura más que de modelado: permite servir el modelo con `loom-serve` o con Lemonade sobre hardware AMD, con un rendimiento medido frente a llama.cpp ROCm en el mismo runner (por ejemplo, 77,6 tok/s de decodificación con prompt corto, un 9 % por encima de llama.cpp, y 1.699,3 tok/s de prefill con documento de 8k, un 19 % por encima). El modelo subyacente es un MoE de 35B de parámetros totales y 3B activos, orientado a código, según se deduce del nombre, aunque la model card del paquete no documenta detalles de arquitectura ni de entrenamiento.

El paquete se distribuye bajo licencia MIT, ocupa 0,1 GB en el repositorio (solo los artefactos Loom, no los pesos completos) y se marca explícitamente como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde el commit concreto de loom-port indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre del modelo base: 35B-A3B); detalles de arquitectura no disponibles |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `model.json` |
| Modelo base | PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS |
| Runtime | Loom (ROCm/hrx-system), con `loom-serve` o Lemonade |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo subyacente más allá de lo que sugiere su nombre (`35B-A3B`), que apunta a un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token. No se documentan número de capas, dimensión oculta, número de expertos, mecanismo de atención ni innovaciones concretas (atención lineal, decodificación especulativa, etc.). Tampoco hay datos sobre el dataset de entrenamiento, número de tokens, composición, ni si se aplicaron técnicas de RLHF, DPO o similares.

El aspecto técnico destacable del paquete es el propio pipeline de generación: `loom-port` (commit `85a695125d`) compila los kernels y programas `.loom` a partir del GGUF sin intervención de un LLM en el bucle, contra ROCm/hrx-system `cffb8e5e85`. El paquete incluye ajustes de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa de completions de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto y código: el modelo base está orientado a código (nombre "KAT-Coder"), aunque la model card del paquete no detalla capacidades concretas.
- API compatible con OpenAI: endpoint `/v1/chat/completions` servido por `loom-serve`.
- Contexto de 40.960 tokens por petición.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingües: no disponibles.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la soporta, según la model card).
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter publicado).
- Sampling: no determinado.

## Casos de uso

- Servicio de generación de código sobre GPU AMD: el paquete permite levantar un endpoint compatible con OpenAI (`/v1/chat/completions`) en hardware Strix Halo con `loom-serve`, útil para equipos que trabajan con ROCm y no quieren depender de CUDA.
- Asistente de programación en local para desarrolladores: con 40.960 tokens de contexto y un modelo MoE de 3B activos, es viable mantener conversaciones largas con archivos de código extensos en una máquina con GPU AMD integrada.
- Evaluación comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo runner, por lo que sirve como banco de pruebas para comparar motores de inferencia sobre el mismo GGUF.
- Integración en Lemonade: el flujo `lemonade pull` está documentado, lo que facilita desplegar el modelo en entornos que ya usan Lemonade como servidor local, una vez que la versión publicada soporte el runtime.
- Procesado de documentos largos en local: el prefill medido (1.213,8 tok/s con 32k de documento) permite alimentar prompts de hasta 40k tokens en un equipo de escritorio con Strix Halo, adecuado para resúmenes o análisis de repositorios.
- Prototipado de pipelines de CI/CD con modelos locales: la API OpenAI-style permite sustituir llamadas a servicios en la nube por un endpoint local en pruebas de integración, siempre que no se necesite concurrencia superior a 1 petición.
- Investigación sobre cuantización y empaquetado: el paquete documenta el proceso de generación con `loom-port` y los ajustes de ejecución, lo que lo hace útil como referencia para quien quiera portar otros GGUF a Loom.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D08, límite de 85 W), comparado con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts. Valores: mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,6 | +9 % |
| Decode tok/s, contexto 2k | 75,3 | +6 % |
| Decode tok/s, contexto 32k | 54,5 | -6 % |
| Prefill tok/s, documento 1k | 1.464,5 | +9 % |
| Prefill tok/s, documento 2k | 1.657,9 | +20 % |
| Prefill tok/s, documento 8k | 1.699,3 | +19 % |
| Prefill tok/s, documento 16k | 1.474,2 | +13 % |
| Prefill tok/s, documento 32k | 1.213,8 | +6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint es Q4_K_M de un MoE de 35B totales; como referencia orientativa, un Q4_K_M de 35B suele requerir del orden de 20-22 GB de pesos, más overhead de contexto, pero la model card no lo confirma.
- GPU recomendadas: AMD Strix Halo (medido en DevLab Dispatch runners a 85 W). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs AMD con memoria unificada tipo Strix Halo; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port) y Lemonade (pendiente de soporte en la versión publicada). llama.cpp ROCm se usa como referencia comparativa.
- Latencia y throughput: 77,6 tok/s de decode con prompt corto, 54,5 tok/s a 32k de contexto, y prefill entre 1.213,8 y 1.699,3 tok/s según longitud del documento, todo en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea; el modo de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom | 35B totales / 3B activos (según nombre) | 40.960 tokens (preset Loom) | MIT | Hugging Face (paquete Loom, 0,1 GB) | Runtime en borrador; solo AMD Loom |
| PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS (modelo base) | 35B totales / 3B activos (según nombre) | no disponible | MIT (heredada) | Hugging Face | GGUF Q4_K_M; soporta imagen según la model card del paquete |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | mismo modelo | configurado a 65.536 en el benchmark | MIT | GitHub | Motor de referencia; rendimiento entre -6 % y +20 % respecto a Loom según métrica |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Solo AMD: el paquete está orientado a GPUs AMD (Strix Halo); no hay soporte documentado para NVIDIA.
- Concurrencia de 1 petición: no apto para cargas con múltiples usuarios simultáneos sin escalado horizontal.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- Sin decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la soporta.
- Tool calling, razonamiento y sampling figuran como "no determinado": no hay garantía de que funcionen correctamente.
- Puertas de corrección sin evidencia (`kernel_tests`, `golden`, `compare`): no se ha verificado la equivalencia numérica frente a llama.cpp.
- El nombre del modelo incluye "UNCENSORED" y "ABLITERATED": es probable que se hayan eliminado o reducido salvaguardas del modelo original, lo que aumenta el riesgo de generar contenido inapropiado o peligroso en producción.
- Sesgos conocidos y riesgo de alucinación: no documentados en la model card; al ser un modelo orientado a código, cabe esperar alucinación en APIs y librerías, pero no hay datos publicados.
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base y de los datos de entrenamiento originales, no documentados aquí.
- Las mediciones de rendimiento se hicieron en runners concretos de DevLab Dispatch y pueden variar entre sesiones y equipos.

## Enlaces

- Hugging Face (paquete Loom): https://huggingface.co/loom-draft/PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom
- Modelo base en Hugging Face: https://huggingface.co/PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50626255557
