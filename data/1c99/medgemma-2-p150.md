# 1c99/medgemma-2-p150

## Resumen

MedGemma 2 26B-A4B (`google/medgemma-2-26B-A4B-it`) es el post-entrenamiento medico de Gemma 4 26B-A4B desarrollado por Google. La ficha que nos ocupa, `1c99/medgemma-2-p150`, es un paquete de despliegue publicado por 1c99 que empaqueta esos pesos sin modificar para ejecutarlos en hardware Tenstorrent p150 mediante `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) y el servidor HTTP propio del modelo.

El modelo combina un codificador de vision de 27 capas con un decodificador de mezcla de expertos de 30 capas (25.8B parametros totales, unos 3.8B activos por token). Resuelve preguntas y respuestas sobre imagenes medicas y texto (por ejemplo, interpretar una radiografia de torax) y resulta relevante porque demuestra la ejecucion de un VLM medico de este tamano fuera de GPU, sobre aceleradores Tenstorrent, con perfiles de cuantizacion selectivos.

No se trata de un modelo nuevo ni de un fine-tuning: los pesos son identicos a los originales de Google y estan sujetos al gate de licencia de MedGemma. El repositorio (1.0 GB) no contiene los pesos, que se descargan en tiempo de servicio desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE + vision transformer (VLM): ViT de 27 capas + decodificador MoE de 30 capas |
| Parametros totales | 25.8B |
| Parametros activos | ~3.8B por token |
| Longitud de contexto | 1024 tokens en 25 capas sliding-window y 5 capas globales |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b, bf16, HiFi4 con acumulacion fp32 (segun perfil) |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (terms de Google) |
| Formato de pesos | pesos originales de `google/medgemma-2-26B-A4B-it` en Hugging Face; cache TT en `~/.cache/tt-model/medgemma-2-p150/tensors` |
| Vision | ViT de 27 capas, hidden size 1152, posiciones rotatorias 2D, hasta 1120 soft tokens por imagen |
| Decodificador | 30 capas, hidden size 2816, MLP denso GeGLU + 128 expertos con routing top-8 por capa |
| Vocabulario | 262k tokens |
| Hardware objetivo | Tenstorrent p150 (P150, un solo dispositivo) |
| Revision de pesos fijada | `7b3cfd24a9016d61812993108993b225c840f38e` |

## Arquitectura y entrenamiento

El modelo es un VLM con dos torres: un vision transformer de 27 capas (hidden size 1152, posiciones rotatorias 2D) cuyas caracteristicas de patch se agrupan en un maximo de 1120 soft tokens por imagen y se proyectan en un decodificador MoE de 30 capas (hidden size 2816). Cada capa del decodificador ejecuta en paralelo un MLP denso GeGLU y 128 expertos con routing top-8; 25 capas usan ventana deslizante de 1024 tokens y 5 son globales. El vocabulario es de 262k tokens.

Los pesos son los de `google/medgemma-2-26B-A4B-it`, post-entrenados por Google a partir de `google/gemma-4-26B-A4B-it` (Google DeepMind), con el informe tecnico de Gemma 4 en arXiv:2607.02770. Este repositorio no modifica ni reentrena los pesos: solo aporta el empaquetado, el servidor y los perfiles de ejecucion para p150. El detalle de datos de entrenamiento, filtrado del corpus y fases de alineacion (RLHF/DPO) remite a las model cards originales de MedGemma 2 y Gemma 4 y no se reproduces aqui.

La innovacion tecnica de este paquete es el reparto de precision por componente: el perfil `fast` baja los expertos a bfloat4_b y atencion/MLP denso a bfloat8_b; el perfil `accurate` pone todos los pesos de matmul en bfloat8_b y ejecuta con HiFi4 y acumulacion fp32 el prefill MoE, la atencion, el MLP compartido, las RMSNorm de un token, la LM head y la atencion en decode. La salida se genera de forma greedy.

## Capacidades

- Respuesta a preguntas visuales sobre imagenes medicas (una imagen por peticion) con prompt de texto y system prompt opcional.
- Generacion de texto y razonamiento en dominio biomedico y clinico derivado del post-entrenamiento medico de MedGemma 2.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`; el ejemplo incluido es una radiografia de torax con pregunta de si hay evidencia de aneurisma aortico.
- Una imagen por peticion, procesada con el processor y la plantilla de chat de los pesos fijados; maximo de 1120 soft tokens visuales.
- API: `POST /predict` (greedy, un prompt, imagen opcional), subconjunto no streaming de `POST /v1/chat/completions`, `GET /health`, `GET /info` y `GET /v1/models`.
- Sustituto funcional: los pesos publicos de Gemma 4 26B-A4B, con la misma arquitectura, se sirven con `MEDGEMMA2_SOURCE=gemma4` bajo sus propias condiciones de acceso.
- No se documentan tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Prototipado e investigacion en VQA medica: envio de una imagen y una pregunta corta a `/predict` para obtener una respuesta greedy, util para comparar con la referencia fp32 en CPU de los mismos pesos.
- Evaluacion offline de calidad: uso del conjunto de ejemplo VQA-RAD incluido en el repo para repetir pruebas y medir desviaciones frente a la referencia CPU.
- Ingenieria de puertos para aceleradores: trabajo sobre el backend Tenstorrent, comparando los perfiles `fast` y `accurate` en precision y consumo de cache (18 GB frente a 29 GB).
- Desarrollo sin acceso a pesos con gate: ejecucion de Gemma 4 26B-A4B como sustituto con la misma arquitectura para validar prompts, plantillas y flujos antes de solicitar acceso a MedGemma 2.
- Demostraciones locales aisladas de razonamiento sobre radiografias en entornos de investigacion, con salida breve (por ejemplo `max_new_tokens: 16`) y una sola imagen por consulta.
- Pruebas de integracion de API: el cliente `code/tt_medgemma2/server/client.py` (solo biblioteca estandar) permite construir peticiones para `/predict` y `/v1/chat/completions` desde cualquier PNG o JPEG y automatizar verificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: Tenstorrent p150 obligatorio (perfil de malla P150, un dispositivo). No se documenta ejecucion en GPU NVIDIA o AMD.
- Disco: unos 52 GB libres para los pesos descargados en tiempo de servicio, mas espacio para la cache TT en el host.
- Cache TT tras el primer arranque: unos 18 GB con el perfil `fast` y unos 29 GB con `accurate` (medido en la prueba de servicio v0.2.1 del 2026-12-23).
- Memoria del dispositivo y VRAM: no disponible.
- Software: Docker, Tenstorrent CLI `tt` (`uv tool install tenstorrent`) o `tt-model` solo, y `hf auth login` con una cuenta que haya aceptado los terminos de `google/medgemma-2-26B-A4B-it`.
- Despliegue: `tt serve 1c99/medgemma-2-p150` o `tt-model serve 1c99/medgemma-2-p150`; servidor HTTP en el puerto 20000 (o el siguiente libre).
- Primer arranque: compila kernels para el dispositivo, lo que tarda varios minutos; el servidor esta listo al registrar `Application startup complete`.
- Latencia y throughput: no disponibles, mas alla de la advertencia de que la primera puesta en marcha es lenta por la compilacion.
- Opciones de vLLM, llama.cpp, Ollama o TGI: no disponibles para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/medgemma-2-p150` | 25.8B totales, ~3.8B activos | ventana 1024 en 25 capas + 5 globales | Health AI Developer Foundations | Tenstorrent p150 | Publico, pesos con gate en HF |
| `google/medgemma-2-26B-A4B-it` | 25.8B totales, ~3.8B activos | igual que el anterior | Health AI Developer Foundations | GPU / CPU (referencia fp32) | Publico, pesos con gate en HF |
| `google/gemma-4-26B-A4B-it` | 26B clase A4B | igual que el anterior | licencia de Gemma | GPU / CPU | Publico; sustituye a MedGemma 2 con `MEDGEMMA2_SOURCE=gemma4` |

Los tres comparten arquitectura y pesos base; la diferencia esta en la licencia, el gate de acceso y el soporte de hardware. No se dispone de datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Los pesos son los originales de Google y estan sujetos a los terminos Health AI Developer Foundations; el servidor requiere un `HF_TOKEN` de una cuenta que haya aceptado dichas condiciones, por lo que no hay uso libre ni sin registro.
- No es un modelo nuevo ni un ajuste: 1c99 no ha modificado los pesos, de modo que cualquier limitacion de MedGemma 2 se hereda integra.
- Riesgo de alucinacion propio de modelos generativos, especialmente critico en respuestas clinicas; las respuestas son greedy y de longitud corta, sin validacion ni citas.
- Limite de una sola imagen por peticion y de 1120 soft tokens visuales, lo que restringe imagenes de alta resolucion o estudios con multiples cortes.
- La API no es compatible con OpenAI salvo un subconjunto no streaming de `/v1/chat/completions`; no hay streaming, tool calling ni agentes documentados.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue ni calidad con prompts en castellano.
- El perfil `fast` baja los expertos a bfloat4_b, con perdida de precision no cuantificada frente a `accurate`.
- Requiere hardware p150 y Docker; no es desplegable en GPUs convencionales con este paquete.
- El primer arranque compila kernels y necesita 52 GB de descarga y hasta 29 GB de cache, ademas de una revision de pesos fijada, lo que complica la reproducibilidad en entornos de CI sin red.
- Uso previsto declarado: investigacion, prototipado y evaluacion offline; no se declara apto para uso clinico en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/medgemma-2-p150
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Gemma 4 26B-A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
