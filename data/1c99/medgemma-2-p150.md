# 1c99/medgemma-2-p150

## Resumen

MedGemma 2 P150 (`1c99/medgemma-2-p150`) es un paquete de despliegue publicado por el usuario 1c99 que empaqueta los pesos sin modificar de `google/medgemma-2-26B-A4B-it`, el modelo medico multimodal de Google derivado de Gemma 4 26B-A4B, para ejecutarlo sobre hardware Tenstorrent p150. No es un modelo nuevo ni un fine-tuning: es una portabilidad de inferencia (contenedor, servidor HTTP propio y perfiles de cuantizacion específicos del acelerador) publicada con `tt-model-manager` 0.1.0, esquema de manifiesto 5.1.

El modelo subyacente combina un codificador de vision de 27 capas (hidden size 1152, posiciones rotatorias 2D) que agrupa los parches de una imagen en como maximo 1120 tokens suaves, con un decodificador mixto de expertos de 30 capas (hidden size 2816, 128 expertos con enrutado top-8, 25 capas de ventana deslizante de 1024 tokens y 5 capas globales, vocabulario de 262k tokens). El total es de 25,8B parametros con unos 3,8B activos por token.

Su relevancia es acotada pero clara: permite evaluar y prototipar un modelo medico multimodal de gran tamano en silicio alternativo a GPU, con dos perfiles de servicio (`fast` y `accurate`) y una API HTTP propia en el puerto 20000. El repo ocupa 1,0 GB, aunque los pesos reales (unos 52 GB) se descargan en tiempo de servicio desde el repositorio original con control de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: vision transformer de 27 capas + decodificador MoE de 30 capas |
| Parametros totales | 25,8B |
| Parametros activos | Aproximadamente 3,8B por token (128 expertos, top-8) |
| Longitud de contexto | No disponible de forma explicita; el decodificador usa 25 capas de ventana deslizante de 1024 tokens y 5 capas globales |
| Tipos de cuantizacion | `fast`: expertos en bfloat4_b, atencion y MLP denso en bfloat8_b, router/LM head/embedding en bf16. `accurate`: todos los pesos de matmul en bfloat8_b, router/LM head/embedding en bf16, con HiFi4 y acumulacion fp32 en varias operaciones |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (`license: other`) |
| Formato de pesos | Pesos originales de `google/medgemma-2-26B-A4B-it` descargados en tiempo de servicio; cache de tensores propia de Tenstorrent (`~/.cache/tt-model/medgemma-2-p150/tensors`) |

## Arquitectura y entrenamiento

La rama de vision es un vision transformer de 27 capas con hidden size 1152 y posiciones rotatorias 2D; sus caracteristicas de parche se agrupan (pooling) en un maximo de 1120 tokens suaves por imagen y se proyectan al decodificador. El decodificador es un MoE de 30 capas con hidden size 2816: cada capa ejecuta en paralelo un MLP denso GeGLU y 128 expertos con enrutado top-8. La atencion alterna 25 capas de ventana deslizante de 1024 tokens con 5 capas globales, y el vocabulario es de 262k tokens.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la model card original de `google/medgemma-2-26B-A4B-it` y al informe tecnico de Gemma 4 (arXiv:2607.02770). El paquete no modifica los pesos: lo que aporta es la implementacion de inferencia para p150, con dos perfiles de precision y un servidor HTTP propio que expone `POST /predict`, `GET /health`, `GET /info`, `GET /v1/models` y un subconjunto no streaming de `POST /v1/chat/completions`.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imagenes medicas: un prompt de texto, un system prompt opcional y como maximo una imagen por peticion (el ejemplo de la model card es una radiografia de torax).
- Generacion de texto medico en modo greedy a partir de la respuesta del modelo.
- Procesamiento de prompts mediante el processor y la plantilla de chat de los pesos fijados.
- Soporte de system prompt explicito en la carga util de `/predict`.
- Endpoint compatible parcialmente con la API de chat de OpenAI (`/v1/chat/completions`), sin streaming.
- No se documentan tool calling, function calling, modo agente ni capacidades de audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de VQA medica sobre p150: enviar una imagen (por ejemplo, una radiografia) y una pregunta cerrada a `/predict` con `max_new_tokens` bajo para obtener una respuesta corta; util para validar el port antes de integrarlo en un pipeline.
- Evaluacion offline frente a la referencia en CPU fp32: la model card propone explicitamente comparar las salidas del servicio con la referencia fp32 de los mismos pesos, lo que sirve para medir la perdida de precision de los perfiles `fast` y `accurate`.
- Ingenieria del port a Tenstorrent: el repo incluye `code/tt_medgemma2/server/client.py` (solo biblioteca estandar) para construir peticiones desde cualquier PNG o JPEG, util para desarrollar y depurar el servidor.
- Trabajo sin acceso a los pesos con control de acceso: los pesos publicos de Gemma 4 26B-A4B, de la misma arquitectura, pueden servirse con `MEDGEMMA2_SOURCE=gemma4` bajo sus propias condiciones, lo que permite desarrollar la integracion sin solicitar acceso a MedGemma 2.
- Pruebas de integracion de API HTTP: el subconjunto no streaming de `/v1/chat/completions` permite conectar clientes existentes de chat para pruebas de humo, siempre que no se requiera streaming.
- Comparacion de perfiles de servicio: alternar `--profile fast` y `--profile accurate` para medir el compromiso entre huella de cache (unos 18 GB frente a unos 29 GB) y fidelidad numerica en un caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla P150). No se documenta ejecucion en GPU.
- Espacio en disco: unos 52 GB libres para los pesos, que se descargan en tiempo de servicio, mas espacio para la cache de tensores en `~/.cache/tt-model/medgemma-2-p150/tensors` (unos 18 GB en el perfil `fast` y unos 29 GB en `accurate`, medidos en la prueba de humo v0.2.1 del 23-12-2026).
- Tamano del repositorio en Hugging Face: 1,0 GB (no incluye los pesos).
- Requisitos de software: CLI de Tenstorrent (`uv tool install tenstorrent` o `tt-model serve`), Docker y un login de Hugging Face con los terminos de `google/medgemma-2-26B-A4B-it` aceptados; el token se pasa al contenedor como `HF_TOKEN`.
- Despliegue: `tt serve 1c99/medgemma-2-p150` o `tt-model serve 1c99/medgemma-2-p150`; el servidor escucha en el puerto 20000 (o el siguiente libre).
- Arranque: la primera ejecucion compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- VRAM, GPU recomendadas, latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/medgemma-2-p150` | 25,8B totales, ~3,8B activos | No disponible (ventana deslizante de 1024 en 25 capas) | Tenstorrent p150 | Health AI Developer Foundations | Publico en HF; pesos con control de acceso |
| `google/medgemma-2-26B-A4B-it` | 25,8B totales, ~3,8B activos | No disponible | No especificado en la informacion disponible | Health AI Developer Foundations | Publico en HF con control de acceso |
| `google/gemma-4-26B-A4B-it` | 25,8B totales, ~3,8B activos | No disponible | No especificado en la informacion disponible | No disponible | Publico en HF |

Los tres comparten arquitectura y pesos de partida; la diferencia es el destino de ejecucion y el empaquetado. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Licencia Health AI Developer Foundations: no es una licencia de codigo abierto permisiva; el uso comercial y sanitario esta sujeto a los terminos enlazados por el autor y requiere aceptar las condiciones de `google/medgemma-2-26B-A4B-it` para descargar los pesos.
- Los pesos son de acceso restringido: el servicio necesita un `HF_TOKEN` valido en el entorno que arranca el servidor.
- Una sola imagen por peticion y como maximo 1120 tokens suaves por imagen.
- La generacion es greedy y el endpoint `/v1/chat/completions` solo cubre un subconjunto no streaming; no es una API compatible con OpenAI completa.
- El servidor expone su propia forma de peticion y respuesta; no se puede asumir compatibilidad con clientes que esperen el esquema estandar.
- Dependencia de hardware propietario (Tenstorrent p150) y de Docker; la primera compilacion de kernels tarda varios minutos.
- Modelo de ambito medico: riesgo de alucinacion en respuestas clinicas y necesidad de validacion por personal cualificado antes de cualquier uso real; la model card lo enmarca en investigacion, prototipado y evaluacion offline.
- Sesgos conocidos y cobertura idiomatica: no disponibles.
- El perfil `fast` reduce los expertos a bfloat4_b, lo que puede degradar la fidelidad numerica frente a la referencia fp32; conviene medirlo caso por caso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/medgemma-2-p150
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Gemma 4 26B-A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
