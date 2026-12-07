# batschu/Qwen4-35B-A3B-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Basalt es un pack de pesos preconvertidos en formato `.basalt` del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El pack lo publica el usuario batschu y está optimizado para ejecutarse en GPUs Blackwell de consumo, concretamente en una RTX 5090 para portátiles con 24 GB de VRAM, usando cuantización NVFP4 en los expertos enrutados y capas densas en Q6_K/Q8_0. El objetivo es hacer viable la inferencia local de un modelo de 35B parámetros totales con hasta 1M de tokens de contexto en hardware de gama alta para consumidores.

La relevancia del pack reside en su receta de despliegue medida: mantiene los 10.240 expertos enrutados residentes en VRAM (unos 21,4 GiB tras la carga) y externaliza la tabla PLE (embedding posicional) a RAM del host, de modo que el modelo completo cabe en una GPU de 24 GB con al menos 64 GB de RAM de sistema. Incorpora decodificación especulativa mediante un drafter externo DFlash 2 y cuantización KV en int8. El resultado son velocidades de decodificación de 350-600 tok/s en configuraciones greedy y multistream, con acierto en pruebas de aguja en un pajar hasta 987K tokens.

El modelo base Qwen4-35B-A3B es multimodal (pipeline image-text-to-text), con licencia Apache 2.0. Este pack concreto no incluye la sección DFlash 2 embebida: requiere descargar el drafter por separado desde RadixArk/Qwen4-35B-A3B-Dflash2. La información disponible no detalla la composición del dataset de entrenamiento ni los resultados de benchmarks académicos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP (multi-token prediction) y vision encoder; decodificación especulativa DFlash 2 |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | A3B (aproximadamente 3B activos, según nomenclatura) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantización | NVFP4 (expertos enrutados), Q6_K/Q8_0 (capas densas), Q8_0 (tabla PLE), Q2_0 (drafter MTP), KV int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (42,26 GiB / 45,37 GB); requiere motor Basalt, no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificación. Incluye un encoder de visión (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) que se usa como drafter especulativo en cuantización Q2_0. La arquitectura incorpora una tabla PLE (embedding posicional) de gran tamaño que, en este pack, representa la mayor parte del archivo y se mantiene fuera de VRAM, estacionándose en RAM del host.

El pack aplica una receta de cuantización mixta: NVFP4 en los expertos enrutados, Q6_K/Q8_0 en capas densas, Q8_0 en la tabla PLE y Q2_0 en el drafter MTP. La decodificación especulativa se delega a un drafter externo DFlash 2 (RadixArk/Qwen4-35B-A3B-Dflash2) con parámetro `df2_max_t=8` en la configuración para portátil. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modos de razonamiento configurables (none, low, high), medidos en 500, 437 y 485 tok/s respectivamente.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante vision encoder, con `--vision dynamic` en el motor.
- Contexto largo de hasta 1M tokens, validado con pruebas de aguja en un pajar hasta 987.121 tokens con recuperación correcta de la contraseña.
- Decodificación especulativa mediante drafter DFlash 2 externo, con aceleración de throughput en configuraciones multistream (hasta 596,8 tok/s con 8 streams).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento con niveles de esfuerzo (none/low/high) según las mediciones del autor.

## Casos de uso

- Asistente local de contexto largo: el modelo puede procesar documentos de cientos de miles de tokens (validado hasta 987K) en una sola GPU de 24 GB, útil para análisis de repositorios completos, expedientes o corpus legales sin fragmentación.
- Generación de código en estación de trabajo: con 530 tok/s en modo Python greedy, es viable para autocompletado y generación de funciones en un IDE local sin depender de la nube.
- Procesamiento multimodal de documentos: al aceptar imagen y texto, puede extraer información de capturas, diagramas y PDFs escaneados combinándolos con contexto textual extenso.
- Servicio multiusuario en un solo equipo: con 8 streams concurrentes a 596,8 tok/s agregados, puede atender a varios desarrolladores de un equipo pequeño desde una única RTX 5090.
- Análisis de razonamiento con esfuerzo configurable: los modos none/low/high permiten ajustar latencia frente a profundidad de razonamiento según la tarea (clasificación rápida frente a problemas matemáticos).
- Prototipado de agentes con contexto masivo: la ventana de 1M tokens permite mantener historiales de conversación y trazas de herramientas muy largos sin resumir, adecuado para pipelines de agentes de múltiples pasos.
- Investigación en eficiencia de inferencia: el pack sirve como referencia reproducible de cuantización NVFP4 con expertos residentes y PLE en RAM para estudiar compromisos VRAM/RAM en GPUs Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en una RTX 5090 para portátiles (24 GB, Olares One):

| Carga de trabajo | Resultado |
|---|---:|
| Python greedy (pico) | 514,7 tok/s |
| 3 prompts greedy / media por defecto | 353,7 / 327,6 tok/s |
| Razonamiento none / low / high | 500 / 437 / 485 tok/s |
| 4 / 8 streams | 447,6 / 563,1 tok/s |
| Aguja 63.357 tokens | 8.192 tok/s prefill, 281,7 tok/s decode, PASS |
| Aguja 257.346 tokens | 7.486 tok/s prefill, 189,0 tok/s decode, 100% acierto expertos, PASS |
| Aguja 514.609 tokens | 6.446 tok/s prefill, 180,1 tok/s decode, PASS |
| Aguja 989.443 tokens | 5.063 tok/s prefill, 106,0 tok/s decode, 86,6% acierto, PASS |

Mediciones del 5 de diciembre sobre la revisión `d3ddafb4`: media greedy 3 prompts de 370,0 tok/s (repetición 376,8), Python greedy 530,4 tok/s, 8 streams 596,8 tok/s, VRAM tras carga 21.370 MiB. En la prueba de aguja del 5 de diciembre, con 987.121 tokens de prompt, el prefill fue de 5.161 tok/s, TTFT de 191,6 s, 85,9% de acierto de caché de expertos y 25,3% de tráfico PCIe, con resultado PASS.

## Requisitos de hardware

- VRAM estimada: unos 21,4 GiB tras la carga en la configuración medida (RTX 5090 portátil de 24 GB).
- RAM del host: al menos 64 GB para `--ple-io ram`, que estaciona unos 20,3 GiB de la tabla PLE en RAM; con menos de 64 GB debe usarse `--ple-io direct`.
- GPU recomendadas: RTX 5090 (portátil o de escritorio, arquitectura Blackwell). El autor menciona un ajuste `df2_max_t=40` para escritorio de 32 GB; en portátil de 175 W rinde igual en single-stream y peor en 8 streams.
- Cabe en GPU de consumo: sí, en RTX 5090 de 24 GB con la receta indicada. No se recomienda el nivel `--mmap-experts` de 16 GB porque los 10.240 expertos caben en VRAM.
- Opciones de despliegue: motor Basalt (fork Maxrio9/basalt, pin `qwen4-nvfp4` en commit `d3ddafb4cd75557d9fc17e2e5bcd7a6ae67aae3c`, con `patches/before-load.patch`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Throughput estimado: 350-600 tok/s en decodificación según carga; prefill de 5.000-8.500 tok/s según longitud de prompt.
- Almacenamiento: 45,37 GB para el archivo `.basalt` más el drafter DFlash 2 externo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-NVFP4-Basalt (este) | 35B totales, ~3B activos | 1M | Apache 2.0 | `.basalt`, motor Basalt | Optimizado para RTX 5090 24 GB; requiere drafter externo |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar; requiere más VRAM |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors FP8 | Cuantización FP8 oficial; base de este pack |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter especulativo | no aplica | no disponible | no disponible | Componente externo necesario para decodificación especulativa |

No se dispone de datos de benchmarks del modelo base para comparar rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- El pack no incluye la sección DFlash 2: sin el drafter externo RadixArk/Qwen4-35B-A3B-Dflash2 la decodificación especulativa no funciona y el rendimiento cae.
- Requiere el motor Basalt con un pin de commit concreto y un parche (`before-load`) que no está en la versión RC2 upstream; no es un formato estándar ni portable a otros motores.
- El autor advierte explícitamente de no sustituir el archivo por la revisión `jesdga` `85d2c8607e`.
- La configuración medida es específica de una RTX 5090 portátil de 175 W; los resultados en otras GPUs pueden diferir.
- Con menos de 64 GB de RAM hay que usar `--ple-io direct`, lo que cambia el perfil de rendimiento.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo base de Qwen, hereda los sesgos de su dataset de entrenamiento, no detallado.
- Idiomas soportados no disponibles en la ficha; verificar antes de desplegar en producción multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del drafter por separado.
- El tamaño del archivo (45,37 GB) y la necesidad de GPU Blackwell limitan el despliegue a hardware muy concreto.

## Enlaces

- Hugging Face del pack: https://huggingface.co/batschu/Qwen4-35B-A3B-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de receta: https://github.com/batschu/Qwen4-35B-A3B-RTX5090M-Basalt
- Artículo del autor: https://batschu.com/recipes/qwen4-35b-a3b-rtx5090m/
- Motor Basalt (fork Maxrio9): https://github.com/Maxrio9/basalt
- Motor Basalt (jesdga95, PR #1263): https://github.com/jesdga95/basalt
- Recetas NVFP4: https://github.com/aktor-lab/Qwen4-Basalt-NVFP4
- Herramientas PLE IO: https://github.com/CallitaCrushes/blackwell-builder-lab
