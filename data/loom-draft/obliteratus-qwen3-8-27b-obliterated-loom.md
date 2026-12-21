# loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom

## Resumen

OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el proyecto loom-port a partir del checkpoint GGUF sin modificar `Qwen3.8-27B-OBLITERATED-Q4_K_M.gguf`, publicado por el usuario OBLITERATUS. No es un modelo nuevo ni un fine-tuning adicional: es una reempaquetado del GGUF base para el runtime Loom sobre GPUs AMD (en concreto, Strix Halo), con el objetivo de ofrecer una alternativa de inferencia a llama.cpp ROCm con mejor rendimiento en prefill.

El modelo subyacente pertenece a la familia Qwen3.8 de 27.000 millones de parámetros, en cuantización Q4_K_M, con una ventana de contexto servida de 40.960 tokens por petición y un máximo de 4.096 tokens de salida según el preset. El paquete se publica bajo licencia MIT y está orientado a un caso muy concreto: ejecutar el modelo en hardware AMD Strix Halo con el runtime Loom, con un servidor compatible con la API de OpenAI (`/v1/chat/completions`).

Su relevancia es acotada pero clara: demuestra que el ecosistema Loom puede igualar o superar a llama.cpp ROCm en procesamiento de prompt (hasta +54 % en documentos de 1k tokens) manteniendo un decode comparable, lo que interesa a quien despliegue modelos grandes en APUs AMD con memoria unificada. Hay que tener en cuenta que el runtime es un borrador (`draft runtime`) y que las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8; el paquete no detalla la arquitectura interna) |
| Parametros totales | 27.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); el GGUF se ejecuta con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (única cuantización empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Qwen3.8-27B-OBLITERATED-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento; la model card se centra exclusivamente en el empaquetado y el rendimiento del runtime. Lo que sí se documenta es el pipeline de generación del paquete: los programas `.loom` se producen con `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime, y sin ningún LLM en el bucle de generación. El checkpoint GGUF se usa sin modificar respecto al original de OBLITERATUS.

Técnicamente, lo destacable no está en el modelo sino en el runtime: Loom compila kernels específicos para el dispositivo AMD objetivo y sirve el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). La model card advierte de que se trata de un runtime en borrador: ni hrx-loom 0.3.0 publicado ni Lemonade pueden servir estos programas todavía, y es necesario compilar `loom-serve` desde el mismo commit de loom-port con Bazel. No hay decodificación especulativa (no existe cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Procesamiento de prompts largos: hasta 40.960 tokens por petición en el preset Loom.
- Capacidad multimodal de imagen: el modelo original la soporta, pero Loom no la implementa (marcado como no soportado en la tabla de características).
- Tool calling / function calling: no aplicable según la model card.
- Modo de razonamiento / thinking: no determinado.
- Esfuerzo de razonamiento configurable: no aplicable.
- Decodificación especulativa: no aplicable.
- Audio de entrada o salida: no aplicable.
- Muestreo: no determinado.
- Concurrencia: limitada a una petición simultánea.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint `/v1/chat/completions` compatible con clientes OpenAI, lo que permite integrarlo en herramientas existentes sin adaptadores.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición y un prefill de 518 tokens/s en documentos de 1k y 297 tokens/s en 32k, es adecuado para resumir o extraer información de contratos, informes o expedientes que no deben salir de la máquina.
- Evaluación comparativa de runtimes de inferencia: el paquete incluye metodología reproducible (mismo GGUF, mismo runner, mismos prompts, mediana de 3 sesiones) contra llama.cpp ROCm, útil para equipos que decidan qué motor usar en hardware AMD.
- Investigación sobre cuantización y despliegue en APUs: al ser un GGUF Q4_K_M de 27B ejecutado sobre memoria unificada, sirve como banco de pruebas para medir el equilibrio entre calidad de cuantización y throughput en GPUs integradas.
- Prototipado de pipelines de generación de texto en entornos con restricciones de licencia: la licencia MIT del paquete facilita su uso interno y su redistribución en herramientas propias.
- Servicio de un solo usuario para tareas de redacción técnica o generación de código asistida: con 13,4 tokens/s de decode en prompt corto y 4.096 tokens de salida máxima, encaja en flujos interactivos de un único operador más que en servicios multiusuario.
- Validación de kernels generados automáticamente: el propio paquete documenta puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`), lo que lo convierte en un caso de estudio para quien desarrolle compiladores de kernels para AMD.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` usando el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto de 2k | 13,2 | +1 % |
| Decode tok/s, contexto de 32k | 11,0 | -4 % |
| Prefill tok/s, documento de 1k | 518,1 | +54 % |
| Prefill tok/s, documento de 2k | 513,6 | +48 % |
| Prefill tok/s, documento de 8k | 480,7 | +38 % |
| Prefill tok/s, documento de 16k | 422,4 | +25 % |
| Prefill tok/s, documento de 32k | 297,6 | -4 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: Loom se sirve con espera activa y el preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build. Sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de ±3 % se considera empate. Mediciones del 20 de diciembre de 2026 en un runner X2-LA03-S04-D06 con Linux. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un Q4_K_M de 27B, lo que en la práctica ronda los 16-17 GB de pesos, pero la model card no publica la cifra.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), único dispositivo validado en las mediciones.
- GPU recomendadas: no se documentan alternativas NVIDIA ni otras AMD; el paquete está generado específicamente para el backend `amdgpu://` de Loom.
- Cabe en GPU de consumo: sí, en APUs Strix Halo con memoria unificada suficiente; no hay datos para GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con Bazel), Lemonade (`lemonade pull loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom`), y `loom-fetch` para descargar el paquete. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.loom` es específico de este runtime.
- Latencia y throughput: 13,4 tokens/s de decode en prompt corto, 13,2 en contexto de 2k y 11,0 en 32k; prefill de 518,1 tokens/s en 1k y 297,6 en 32k, a 85 W de límite de potencia.
- Nota de compatibilidad: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hace falta el build del commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom (este) | 27B | 40.960 tokens (preset Loom) | `.loom` + `model.json`, runtime Loom | MIT | Hugging Face, 262 descargas |
| OBLITERATUS/Qwen3.8-27B-OBLITERATED (base) | 27B | no disponible | GGUF Q4_K_M, ejecutable en llama.cpp | MIT (según el paquete derivado) | Hugging Face |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | GGUF, runtime llama.cpp | MIT (del modelo) | Referencia de la comparativa |

El paquete Loom no cambia el modelo, solo el motor: frente al GGUF original ejecutado en llama.cpp ROCm, gana entre un 25 % y un 54 % en prefill de documentos de 1k a 16k tokens, empata en decode hasta 2k de contexto y pierde un 4 % en contexto de 32k. No hay datos de calidad comparada con otros modelos de 27B de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con un commit concreto de loom-port y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, por lo que no está verificado que la salida coincida token a token con la referencia de llama.cpp.
- Sin soporte de imagen: aunque el modelo original es multimodal, Loom no implementa entrada de imagen.
- Concurrencia limitada a una petición simultánea, lo que descarta su uso como servidor multiusuario.
- Máximo de 4.096 tokens de salida por petición, insuficiente para tareas que requieran respuestas muy largas.
- Tool calling, decodificación especulativa y esfuerzo de razonamiento no están soportados o no están determinados.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto del modelo base en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base OBLITERATUS/Qwen3.8-27B-OBLITERATED, no incluida en la información disponible.
- Rendimiento medido únicamente en Strix Halo a 85 W; no hay garantía de traslación a otras GPUs AMD o a configuraciones de mayor potencia.
- El repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere que los pesos no están alojados en este repo y se descargan desde el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50618647764): https://github.com/loom-fun/loom-port/actions/runs/50618647764
