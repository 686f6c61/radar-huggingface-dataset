# Martin2115/rc-v0-smolvla

## Resumen

`rc-v0-smolvla` es un checkpoint de SmolVLA publicado por el usuario Martin2115 como envio de comprobacion de pipeline ("pipeline-check submission") al hackathon AI Engine Reality Check de noviembre de 2026. No es un modelo entrenado para ninguna tarea robotica concreta: el propio autor indica que no ha sido entrenado para la celda UR12e del evento y que no se espera que puntue, sino que existe unicamente para ejercitar la carga, el warmup, la latencia de `/act` y el consumo de memoria dentro de la imagen evaluada.

Tecnicamente es una copia sin modificar del checkpoint SmolVLA de LeRobot 0.7.0, procedente de `lucaslim/rc-mock-smolvla-ft`, cuyos pesos son identicos a los de `lerobot/smolvla_base`. SmolVLA es una politica vision-language-action compacta que combina un backbone VLM (SmolVLM2-500M-Video-Instruct en este caso) con un cabezal de acciones, y aqui se distribuye junto con la cache offline del hub que contiene dicho backbone y su tokenizador.

Su relevancia es, por tanto, instrumental: sirve como referencia reproducible de empaquetado de un modelo LeRobot con dependencias offline y licencia permisiva (Apache-2.0), no como artefacto para produccion ni para investigacion de rendimiento. El repositorio ocupa 2,9 GB y acumula 26 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (politica vision-language-action sobre backbone VLM SmolVLM2-500M-Video-Instruct) |
| Parametros totales | 450.046.176 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (mas `config.json`, procesadores `policy_*processor*` y `train_config.json`) |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura SmolVLA de LeRobot 0.7.0: un backbone VLM (SmolVLM2-500M-Video-Instruct, con su tokenizador) que procesa observaciones visuales e instrucciones en lenguaje natural, acoplado a un cabezal que emite acciones continuas para control robotico. El paquete incluye el backbone como cache offline del hub de Hugging Face bajo `hub-cache/models--HuggingFaceTB--SmolVLM2-500M-Video-Instruct/`, de modo que la carga no requiere red.

No hay entrenamiento propio que documentar: los pesos son identicos a `lerobot/smolvla_base` y no se ha aplicado fine-tuning sobre ellos. El autor no proporciona datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones adicionales. La unica aportacion del repositorio es el empaquetado para el pipeline de evaluacion del hackathon.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje natural, heredadas de la politica SmolVLA base.
- Procesamiento de entrada multimodal imagen-texto mediante el backbone SmolVLM2-500M-Video-Instruct.
- Carga offline completa: el backbone y el tokenizador viajan dentro del repositorio como cache del hub.
- Servicio de inferencia mediante el endpoint `/act` del pipeline de evaluacion (carga, warmup y medida de latencia).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision general, audio: no disponible (la unica modalidad documentada es la de politica VLA).

## Casos de uso

- Verificacion de pipeline de despliegue: cargar el checkpoint en la imagen del hackathon para comprobar que LeRobot 0.7.0 resuelve dependencias, inicializa el modelo y responde en `/act` sin errores.
- Prueba de humo de latencia: medir el tiempo de warmup y el tiempo por peticion de `/act` con los 450 M de parametros para dimensionar el presupuesto temporal del contenedor.
- Medicion de memoria en la imagen evaluada: cuantificar el pico de RAM/VRAM durante la carga del safetensors de 2,9 GB y la cache del backbone, antes de sustituirlo por un checkpoint real.
- Plantilla de empaquetado offline: reutilizar la estructura `hub-cache/` para distribuir modelos LeRobot en entornos sin acceso a Hugging Face.
- Base para fine-tuning sobre un robot concreto: partir de `lerobot/smolvla_base` (pesos equivalentes) y entrenar sobre el dataset de la celda UR12e u otra tarea.
- Referencia de licencia y atribucion: usar el repositorio como ejemplo de redistribucion de componentes Apache-2.0 con credito a autores originales en pipelines internos.
- Pruebas de integracion continua: incluir el checkpoint en tests de regresion del cargador de politicas LeRobot sin coste de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el modelo no esta entrenado para la celda UR12e y que no se espera que puntue; no hay metricas de exito de tarea, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parametros en fp32 los pesos ocupan aproximadamente 1,8 GB, y el repositorio completo son 2,9 GB incluyendo la cache del backbone.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 4-6 GB de VRAM libre deberia poder alojar el modelo en fp32, pero no hay datos publicados de latencia ni throughput.
- Cabe en GPU de consumo: previsiblemente si (gama RTX 30/40 con 8 GB o mas), aunque no verificado por el autor.
- Opciones de despliegue: LeRobot 0.7.0 es el unico entorno documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no de politicas VLA).
- Latencia y throughput: no disponibles; el proposito declarado del checkpoint es precisamente medirlos en la imagen del hackathon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Martin2115/rc-v0-smolvla` | 450.046.176 | no disponible | sin benchmarks (no entrenado para tarea) | Apache-2.0 | Hugging Face, 26 descargas |
| `lerobot/smolvla_base` | ~450 M (pesos identicos) | no disponible | sin benchmarks publicados en esta ficha | Apache-2.0 | Hugging Face (modelo base oficial) |
| `lucaslim/rc-mock-smolvla-ft` | ~450 M (mismos pesos) | no disponible | sin benchmarks publicados en esta ficha | Apache-2.0 | Hugging Face |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | ~500 M (solo backbone VLM) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son identicos a `lerobot/smolvla_base` y no se ha realizado fine-tuning; no debe usarse como politica para la celda UR12e ni para tareas roboticas reales sin entrenamiento previo.
- El autor declara que no se espera que puntue en el hackathon; su unico fin es comprobar carga, warmup, latencia de `/act` y memoria.
- Sin datos de sesgos, alucinacion ni evaluacion cualitativa: al no haber entrenamiento ni evaluacion, no se pueden caracterizar comportamientos erroneos mas alla de los del modelo base.
- Idiomas y contexto no documentados; se desconoce el comportamiento del tokenizador fuera del ingles tecnico habitual en SmolVLM2.
- Licencia Apache-2.0 permisiva para uso comercial, pero con obligacion de atribucion a los autores originales (equipo LeRobot de Hugging Face, equipo Hugging Face TB y organizadores de Reality Check), tal como indica la model card.
- Dependencia estricta de LeRobot 0.7.0 y de la estructura de cache offline; fuera de ese entorno la carga puede fallar.
- Repositorio de muy baja traccion (26 descargas, 0 likes) y creado y actualizado el mismo dia: no hay historial de mantenimiento.
- No apto para produccion sin sustitucion por un checkpoint entrenado y evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Martin2115/rc-v0-smolvla
- Modelo base oficial: https://huggingface.co/lerobot/smolvla_base
- Checkpoint de origen: https://huggingface.co/lucaslim/rc-mock-smolvla-ft
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
