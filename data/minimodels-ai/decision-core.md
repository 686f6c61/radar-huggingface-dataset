# minimodels-ai/decision-core

## Resumen

minimodels-ai/decision-core es un modelo de clasificación de texto derivado de google/gemma-4-31b-it, publicado por minimodels-ai bajo licencia Apache 2.0. Su propósito declarado es servir como "modelo de decisión calibrado" a través de un endpoint nativo `/v1/systemone` que devuelve tres salidas: `choice`, `score` y `noul`. No es un modelo de chat generalista, sino un componente de decisión pensado para integrarse en sistemas que necesitan elegir entre opciones con una puntuación calibrada.

El modelo se distribuye junto a un runtime propio escrito en C++20 y CUDA, denominado Skyfall 1.1.33, que se empaqueta en el propio repositorio junto con los pesos, los pesos de un draft especulativo (`speculator/`) y la configuración de calibración (`configs/calibration.json`). El repositorio ocupa 23,8 GB e incluye un Dockerfile para ejecución completamente offline (`--network none`), lo que sugiere un despliegue autocontenido sin dependencias externas en tiempo de inferencia.

Su relevancia es limitada pero específica: se trata de un modelo de nicho con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso muy concreto (decisión calibrada con runtime propio) y con documentación mínima más allá de las instrucciones de despliegue. La información pública disponible es escasa en cuanto a arquitectura, datos de entrenamiento, idiomas y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de google/gemma-4-31b-it (transformer); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (según los tags del repositorio); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; incluye además pesos de draft especulativo en `speculator/` y fuentes C++20 en `skyfall/` |

## Arquitectura y entrenamiento

La única información estructural disponible es que el modelo se construye sobre google/gemma-4-31b-it y que se distribuye en cuantización de 4 bits. El repositorio incluye un directorio `speculator/` con pesos de draft, lo que indica el uso de decodificación especulativa (speculative decoding) como técnica de aceleración de inferencia. También incluye `configs/calibration.json`, lo que apunta a un proceso de calibración posterior al entrenamiento para ajustar las puntuaciones de decisión (`score`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documenta la innovación concreta del esquema "systemone" ni el significado exacto de las salidas `choice`, `score` y `noul` más allá de su nombre. El runtime Skyfall 1.1.33 es un componente propietario del autor, escrito en C++20/CUDA, y su arquitectura interna no está descrita en la model card.

## Capacidades

- Clasificación de texto con salida estructurada en tres campos: `choice`, `score` y `noul`.
- Decisión calibrada: la inclusión de `calibration.json` sugiere que las puntuaciones se ajustan para ser interpretables como probabilidades o niveles de confianza.
- Decodificación especulativa mediante pesos de draft incluidos en el repositorio.
- Servicio mediante API HTTP con endpoints `/health`, `/v1/models` y `/v1/systemone` (y alias `/v1/systemone/decide`).
- Ejecución offline autocontenida en contenedor Docker con `--network none`.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Enrutamiento de peticiones en pipelines de IA: el modelo puede actuar como clasificador que decide a qué componente o modelo derivar una consulta, devolviendo `choice` con una puntuación calibrada que permite fijar umbrales de confianza en el enrutador.
- Filtrado previo de contenido en producción: dado un texto de entrada, el modelo asigna una decisión binaria o multiclase con `score`, útil como primera etapa de un pipeline de moderación antes de invocar un modelo generativo más costoso.
- Triage de tickets o incidencias: clasificación automática de solicitudes entrantes en categorías predefinidas, con la puntuación de calibración para derivar los casos ambiguos a revisión humana.
- Control de calidad en generación: evaluar si una respuesta generada por otro modelo cumple un criterio (aceptar/rechazar) usando la salida `choice` y el `score` como señal de confianza.
- Sistemas de decisión con requisitos de reproducibilidad: al empaquetar pesos, configuración de calibración y runtime en un único contenedor offline, encaja en entornos aislados (redes air-gapped, cumplimiento estricto) donde no se permite descargar dependencias en tiempo de ejecución.
- Selección de herramientas o acciones en un agente: usar el modelo como componente de decisión entre un conjunto cerrado de opciones, aprovechando la calibración para descartar decisiones de baja confianza y activar un fallback.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 23,8 GB e incluye pesos en 4 bits, pesos de draft especulativo y fuentes; no se puede derivar una cifra fiable de VRAM a partir del tamaño del repo.
- GPU recomendadas: no disponible. El runtime Skyfall 1.1.33 usa CUDA (`--gpus all` en el ejemplo de Docker), por lo que requiere GPU NVIDIA, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: contenedor Docker propio con runtime C++20/CUDA (Skyfall 1.1.33). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/decision-core | No disponible | No disponible | Clasificación / decisión calibrada | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31b-it (modelo base) | No disponible en la información proporcionada | No disponible | Generación de texto / instrucciones | No disponible en la información proporcionada | Hugging Face |
| Alternativas de clasificación calibrada | No disponible | No disponible | Clasificación | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría. El único punto de referencia claro es el modelo base google/gemma-4-31b-it, del que decision-core hereda la arquitectura pero del que no se documentan diferencias de rendimiento.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no describe arquitectura interna, datos de entrenamiento, idiomas ni evaluación, lo que dificulta una validación independiente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopción ni de revisión por parte de la comunidad.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos (23,8 GB), que incluye pesos en 4 bits, draft especulativo y fuentes.
- El runtime Skyfall 1.1.33 es propietario del autor y no se documenta su funcionamiento interno; el despliegue queda ligado a ese runtime concreto.
- La licencia del modelo es Apache 2.0, pero el modelo base (google/gemma-4-31b-it) puede tener sus propias condiciones; conviene revisar `NOTICES.md` y la licencia del modelo base antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible, al tratarse de un modelo de clasificación con salidas estructuradas.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- No se documenta soporte para tool calling, agentes ni generación de texto libre; no debe asumirse que el modelo pueda usarse como chat generalista.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-core
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
