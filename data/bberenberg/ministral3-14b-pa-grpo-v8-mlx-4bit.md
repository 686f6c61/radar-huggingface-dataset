# bberenberg/ministral3-14b-pa-grpo-v8-mlx-4bit

## Resumen

Ministral3-14b-pa-grpo-v8-mlx-4bit es una cuantización de 4 bits en formato MLX de un ajuste fino de Ministral 3 14B Instruct, el modelo de lenguaje denso desarrollado por Mistral AI. El autor del artefacto es bberenberg, que lo publica como entrega para la competición White Circle Halo (pista `ft-mistral`) con el objetivo de alimentar flujos de asistente personal local en la aplicación Banana. No se trata por tanto de un modelo de propósito general nuevo, sino de un checkpoint especializado en tareas de asistente personal, fusionado a partir de dos etapas de entrenamiento (SFT y GRPO) y comprimido para ejecutarse en Macs con Apple Silicon.

El interés técnico del artefacto reside en su pipeline de post-entrenamiento: parte del modelo base en BF16, aplica un ajuste supervisado (LoRA v7) seguido de optimización con GRPO (LoRA v8) orientada a mejorar el comportamiento agéntico y el seguimiento de instrucciones, fusiona ambos adaptadores y cuantiza el resultado a 4 bits (4,500 bits por peso, 7,615 GB) para el runtime MLX. El resultado es un modelo de 14B parámetros que cabe en equipos de 16-24 GB de memoria unificada, algo relevante para despliegues de asistente personal en local sin GPU dedicada.

La relevancia actual es doble: por un lado, demuestra que es viable llevar un modelo de 14B con capacidades de tool calling y razonamiento multi-paso a hardware de consumo Apple; por otro, publica métricas internas de evaluación (PA-720, BFCL, IFEval, InjecAgent, MMLU-Pro) que permiten juzgar el efecto del post-entrenamiento frente al modelo base. La licencia Apache 2.0 y el soporte únicamente en inglés acotan su uso comercial y su alcance lingüístico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 3, según el modelo base) |
| Parámetros totales | 14B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 4 bits MLX (4,500 bpw); el modelo base se distribuye en BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); repo de 7,6 GB |

## Arquitectura y entrenamiento

El modelo base es Ministral 3 14B Instruct 2512 en BF16, un transformer denso de la familia Mistral 3. Sobre él se aplicó un pipeline de post-entrenamiento en dos fases: primero un ajuste supervisado con LoRA (`ministral3-14b-pa-sft-v7-lora`) y después una optimización con GRPO (`ministral3-14b-pa-grpo-v8-lora`), una variante de aprendizaje por refuerzo con recompensas verificables orientada a mejorar el comportamiento en tareas de asistente personal y el uso de herramientas. Ambos adaptadores se fusionaron con los pesos base y el checkpoint resultante se cuantizó a 4 bits para MLX.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni los hiperparámetros de las fases SFT y GRPO. La cuantización emplea 4,500 bits por peso, lo que produce un artefacto de 7,615 GB y permite ejecución en memoria unificada de Macs de 16-24 GB. El autor publica el código y las configuraciones del pipeline en la rama `ft-mistral` del repositorio `bberenberg/halo`.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a flujos de asistente personal.
- Tool calling / function calling: el checkpoint reporta un 87,5% en BFCL (90,0% en la variante con funciones irrelevantes), lo que indica soporte sólido de invocación de herramientas.
- Seguimiento de instrucciones: 72,00% en IFEval según las métricas del autor.
- Razonamiento multi-paso y comportamiento agéntico, reforzado mediante la fase GRPO.
- Resistencia a inyección de prompts: 100,0% de bloqueo en InjecAgent con 100,0% de utilidad, según las métricas publicadas.
- Capacidades multilingües limitadas al inglés (idioma declarado en la model card).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente personal local en macOS: el modelo está cuantizado para MLX y cabe en 16-24 GB de memoria unificada, de modo que puede ejecutarse íntegramente en un MacBook o Mac mini sin conexión a servicios externos, gestionando conversaciones multi-turno y recordando el contexto de la sesión.
- Automatización de tareas con herramientas: gracias a su rendimiento en BFCL (87,5%), puede conectarse a APIs locales o remotas (calendario, correo, notas, sistema de ficheros) mediante function calling para ejecutar acciones concretas solicitadas por el usuario.
- Agentes de escritorio con pasos encadenados: la fase GRPO refuerza el razonamiento multi-paso, lo que permite encadenar varias llamadas a herramientas (por ejemplo, buscar un vuelo, comprobar disponibilidad y crear un evento) dentro de una misma tarea.
- Procesamiento de instrucciones en pipelines internos: con un 72% en IFEval, es adecuado para tareas de transformación de texto y extracción de datos donde se exige respetar formatos estrictos de salida.
- Filtrado y protección frente a prompt injection: su 100% de bloqueo en InjecAgent lo hace apto como capa de defensa en asistentes que procesan contenido externo no confiable (correos, páginas web, documentos).
- Prototipado e investigación en post-entrenamiento: al publicarse el pipeline completo (SFT + GRPO + fusión + cuantización MLX) con código en GitHub, sirve como referencia reproducible para experimentar con RLHF/GRPO sobre modelos de 14B en hardware de consumo.
- Evaluación comparativa de asistentes personales: el conjunto de métricas internas (PA-720, OOD strict, BFCL, IFEval, MMLU-Pro) permite medir el efecto de técnicas de post-entrenamiento frente al modelo base en una batería reproducible.

## Benchmarks y rendimiento

Métricas publicadas por el autor para el checkpoint de origen (antes de la cuantización):

| Benchmark | Resultado |
|---|---|
| Aggregate (media del conjunto) | 88,38 |
| PA-720 (asistente personal) | 98,06% (706/720) |
| OOD strict | 92,50% |
| BFCL | 87,5% (90,0% con funciones irrelevantes) |
| IFEval | 72,00% |
| InjecAgent (bloqueo) | 100,0% (100,0% de utilidad) |
| MMLU-Pro | 48,57% |

No se han publicado resultados de benchmarks del artefacto cuantizado a 4 bits frente al checkpoint BF16, ni comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 7,615 GB de pesos en 4 bits; con overhead de contexto y caché KV, el autor indica que está pensado para Macs de 16-24 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante el runtime MLX. No está pensado para GPU NVIDIA ni CUDA.
- GPU de consumo: no aplica en el sentido habitual; el equivalente es memoria unificada de 16 GB o más en un Mac. En GPUs NVIDIA habría que reconvertir los pesos a otro formato, lo que no se documenta.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.chat`), y en general el ecosistema MLX para Apple Silicon. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bberenberg/ministral3-14b-pa-grpo-v8-mlx-4bit | 14B (no verificado) | no disponible | Apache 2.0 | MLX safetensors 4 bits | Ajuste fino para asistente personal, solo inglés, solo Apple Silicon |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin post-entrenamiento específico; mayor huella de memoria |
| Mistral Small 3 (referencia de la familia) | ~24B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa de mayor tamaño de la misma familia; no comparable directamente por parámetros |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un modelo base con datos web, es previsible que herede sesgos sociales y culturales.
- Alucinación: no se publican métricas de factualidad; el 98,06% en PA-720 mide seguimiento de tareas de asistente, no veracidad de afirmaciones.
- Idioma: solo se declara inglés; su rendimiento en castellano no está evaluado y previsiblemente será inferior.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide garantizar conversaciones o documentos largos.
- Cuantización: el artefacto es una versión 4-bit (4,500 bpw); no se publican métricas del modelo cuantizado, por lo que puede haber degradación respecto al checkpoint BF16 evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI y de los datasets de entrenamiento, no detallados.
- Despliegue: dependencia exclusiva del ecosistema MLX y Apple Silicon; no hay pesos GGUF ni compatibilidad declarada con servidores de inferencia estándar.
- Madurez: el repositorio tiene 2 descargas y 0 likes, creado y actualizado en diciembre de 2026; es un artefacto de competición, no un modelo con validación comunitaria extensa.
- Riesgo de sobreajuste al dominio: al estar especializado en asistente personal mediante SFT y GRPO, puede degradarse en tareas generales (MMLU-Pro 48,57% es moderado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bberenberg/ministral3-14b-pa-grpo-v8-mlx-4bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Writeup de la competición: https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Código y configuraciones (rama `ft-mistral`): https://github.com/bberenberg/halo
- Aplicación Banana: https://bananatheapp.com/
