# loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con `loom-port` a partir del checkpoint GGUF `Qwen3.8-27B-Uncensored-Q4_K_M.gguf`, publicado por JonathanColetti. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una reempaquetado del GGUF original para el runtime Loom sobre ROCm/hrx-system, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El interés del paquete es de infraestructura más que de modelado: permite servir un GGUF de 27B con cuantización Q4_K_M mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, sin depender de llama.cpp. El modelo base es una variante "uncensored" de la familia Qwen3.8 de 27B, aunque la model card no documenta detalles de arquitectura, entrenamiento ni datos del checkpoint original.

El repositorio está en estado de borrador: 0 descargas, 0 likes, tamaño de repo 0,0 GB, y la mayoría de las comprobaciones de corrección y rendimiento figuran como "not yet re-measured". Además, el runtime necesario es un commit concreto de `loom-port` que aún no está incluido en las versiones publicadas de `hrx-loom` (0.3.0) ni en Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el GGUF base es de la familia Qwen3.8-27B; detalles no documentados) |
| Parametros totales | 27B (según el nombre del checkpoint base; no verificado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (único checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |
| Modelo base | JonathanColetti/Qwen3.8-27B-Uncensored-GGUF @ `45d0fc0` |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Runtime | Loom (`loom-serve`, `hrx-loom`), ROCm/hrx-system |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. El paquete Loom contiene programas generados (`.loom`) que implementan la inferencia del GGUF sobre el runtime hrx-system, junto con `tokenizer.json` y `llm_config.json` extraídos del checkpoint. La generación se realizó con `loom-port` en el commit `40c6eb6cf9`, compilado contra ROCm/hrx-system `4804a0259e` con backports del propio loom-port, y sin ningún LLM en el bucle de generación.

No se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras técnicas de alineación. Tampoco se detalla si el modelo base emplea atención lineal, decodificación especulativa u otras innovaciones: de hecho, la tabla de características indica que la decodificación especulativa "no aplica" en Loom y que el razonamiento/thinking está "not determined". La única innovación técnica explícita del paquete es el propio runtime Loom con `completion_spin_ns=4294967295` (espera activa de completions de GPU) y `--pool_backing=fixed` (pool de memoria preasignado).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y salida máxima de 4.096 tokens.
- Soporte de tool calling: no determinado en la card.
- Razonamiento / thinking mode: no determinado (existen gates `agent_think_off` y de razonamiento, pero sin resultados registrados).
- Ajuste de *reasoning effort*: no determinado.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): no determinado; existe un gate `sampling` sin evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene según la card.
- Entrada/salida de audio: no aplica.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Servicio local de chat en hardware AMD Strix Halo: el paquete está diseñado para ejecutarse en un Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, exponiendo un endpoint compatible con OpenAI en `127.0.0.1:8080`; útil para prototipos de asistentes locales sin GPU NVIDIA.
- Integración con Lemonade: `lemonade pull loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom` permite desplegar el modelo desde el gestor de Lemonade, aunque la card advierte que la versión publicada aún no puede servir estos programas y hay que compilar `loom-serve` desde el commit indicado.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye gates de corrección (`golden`, `compare`, `kl`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensados para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; es un caso de uso claro para ingenieros de runtime.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir o extraer información de documentos extensos en una sola pasada, siempre que la salida quepa en 4.096 tokens.
- Generación de texto sin filtros de contenido: al tratarse de una variante "uncensored", encaja en escenarios de investigación sobre comportamiento de modelos sin alineación restrictiva, con las cautelas legales y éticas correspondientes.
- Banco de pruebas de cuantización Q4_K_M a 27B: permite medir el impacto de la cuantización Q4_K_M en calidad y latencia sobre hardware AMD, comparando los gates `kl` y `compare` frente a la referencia f32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La card incluye una sección "Performance vs llama.cpp" para Strix Halo (gfx1151) que indica explícitamente que "the results for this package are not yet re-measured". Todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la card; por el tamaño del checkpoint (27B en Q4_K_M) se sitúa en el orden de 15-17 GB de pesos, más overhead de contexto y pool de memoria, pero no hay cifra oficial.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system y del dispositivo `amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade (con la salvedad de que la versión publicada aún no sirve estos programas).
- Comandos de referencia: `loom-serve --model=Qwen3.8-27B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a realizar.
- Concurrencia limitada a 1 petición simultánea, lo que restringe el throughput agregado en producción.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y el paquete es específico del runtime Loom sobre AMD, por lo que no hay alternativas directamente equivalentes documentadas en la card.

## Limitaciones y advertencias

- Estado de borrador: el paquete se generó con un commit de `loom-port` (`40c6eb6cf9`) que no está incluido en `hrx-loom` 0.3.0 ni en Lemonade; es necesario compilar `loom-serve` manualmente desde ese commit.
- Sin evidencia de corrección: todos los gates de corrección y rendimiento están sin medir; no hay garantía de que la salida coincida con la de llama.cpp.
- Concurrencia de 1 petición y salida máxima de 4.096 tokens: limita el uso en producción con múltiples usuarios.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tenga.
- Tool calling, razonamiento y muestreo: estado "not determined"; no se debe asumir su funcionamiento en producción.
- Modelo "uncensored": ausencia de filtros de contenido; riesgo de generar texto inapropiado o dañino y de alucinaciones no mitigadas por alineación.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base (`JonathanColetti/Qwen3.8-27B-Uncensored-GGUF`) no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- Idiomas soportados no documentados.
- Repositorio con 0 descargas y 0 likes, tamaño 0,0 GB: posible publicación incompleta o reciente; los pesos pueden no estar subidos.
- Sesgos conocidos: no disponibles.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom
- Checkpoint base: https://huggingface.co/JonathanColetti/Qwen3.8-27B-Uncensored-GGUF
- Repositorio loom-port (commit de referencia): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
