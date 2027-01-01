# Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed

## Resumen

Cosmos3-policy-edge-openarm-render-current-rgb-fixed es un modelo de politica robotica (vision-language-action) derivado de Cosmos3-Edge y ajustado por Eurong2 para el robot bimanual OpenArm. Predice comandos articulares de 28 dimensiones en forma de chunks de 32 acciones a 20 Hz, a partir de una imagen RGB de la camara de cabeza, un render del propio robot desde la misma camara, el estado articular y una instruccion textual.

La particularidad de esta version es que corrige un fallo de entrenamiento presente en las variantes previas `cosmos3-policy-edge-openarm-render-current-rgb` y `cosmos3-policy-edge-openarm-rgb-render`: el nivel de ruido aplicado a las acciones no coincidia con el que la red creia recibir en la mayoria de muestras del batch. Este checkpoint se reentrena desde la base con la corregido.

El modelo se entrena exclusivamente con datos de simulacion (7.069 episodios de pick-and-place, 343 reservados para validacion) y, segun el autor, no ha sido evaluado todavia: no hay metrica offline, ni prueba en lazo cerrado, ni ejecucion sobre el robot real. Todo lo relativo a licencia o idiomas no esta documentado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Cosmos3-Edge; entorno de diffusion/flow con torre de video-wan y tokenizador de texto; detalles exactos no documentados en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada en ventanas de 9 frames de video por cada 32 acciones, a 20 Hz) |
| Tipos de cuantizacion | no disponible; checkpoint en bfloat16 (`net.*`) y float32 (EMA, `net_ema.*`) sin estado del optimizador |
| Idiomas soportados | no disponibles (recibe instruccion textual, pero el autor no declara lista de idiomas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch distributed checkpoint (DCP); archivos asociados: `config.yaml`, indice de episodios `openarm_index/oa_v5sq20.json` y normalizacion articular `openarm_index/oa_v5sq20_hand.npz` |

Otros datos relevantes: tamano del repositorio 20.2 GB; salida de acciones 28-D en chunks de 32 pasos a 20 Hz; resolucion de video `256`; `base`: Cosmos3-Edge.

## Arquitectura y entrenamiento

El modelo sigue el esquema de politica Cosmos3 (vision-language-action) adaptada a control continuo: toma como entrada una vista RGB de la camara de cabeza, un render del robot desde esa misma camara, el estado articular y la instruccion; y predice conjuntamente el RGB futuro, el render futuro y las acciones. Hay una restriccion de atencion explicita: las acciones pueden leer el stream de render y el frame RGB actual, pero la atencion desde las acciones hacia el RGB futuro esta bloqueada. Esta topologia de atencion es la que diferencia a la variante `render-current-rgb` de las variantes `render-only` y `rgb-only`.

El entrenamiento se hizo con 7.069 episodios simulados de pick-and-place (343 adicionales reservados), sin datos de robot real, manteniendo la velocidad original de las trayectorias (1.0x). Se realizaron 60.000 pasos con batch de 32, condicionando video RGB y render (9 frames cada uno por bloque de 32 acciones) a resolucion `256`. La correccion que da nombre a esta version afecta al nivel de ruido aplicado a las acciones respecto al que se informaba a la red en el resto del batch; se reentreno desde la base y no cambia el codigo del servidor. El repositorio incluye `config.yaml` con la configuracion de entrenamiento (las rutas son de cluster) y el indice/normalizacion articular necesarios para traducir la salida del modelo a comandos conjuntos.

## Capacidades

- Generacion conjunta de acciones motoras, imagen RGB futura y render futuro del robot.
- Salida de comandos articulares bimanuales de 28 dimensiones en chunks de 32 pasos a 20 Hz.
- Condicionamiento multimodal por texto (instruccion), imagen RGB actual, render y estado articular.
- Politica VLA especifica para pick-and-place bimanual en simulacion sobre OpenArm.
- Restriccion de atencion que impide filtrar informacion del RGB futuro hacia las acciones (controlado para no usar el futuro "visto").
- Soporte de tool calling / agentes: no disponible (no es un modelo de texto generalista).
- Multilingue: no disponible.

## Casos de uso

- Simulacion de pick-and-place bimanual en Isaac Sim/Gazebo: el modelo genera chunks de 32 acciones a 20 Hz a partir de la camara de cabeza y estado articular, permitiendo evaluar politicas en entornos simulados de la misma distribucion que los datos de entrenamiento (7.069 episodios).
- Benchmarking de politicas VLA de borde en OpenArm: sirve como punto de comparacion frente a las variantes `rgb-only`, `render-only` y `render-current-rgb` reentrenadas con la correccion de ruido, siempre que se ejecute la evaluacion en lazo cerrado que aun falta.
- Investigacion sobre condicionamiento visual de acciones: la restriccion de atencion (acciones leen el render y el RGB actual, no el RGB futuro) lo hace util para estudiar la contribucion del render frente a la imagen real en el control.
- Estudio de reproduccion de fallos de entrenamiento: la correccion documentada del nivel de ruido en las acciones es un caso reproducible para analizar desalineacion entre ruido muestreado e informado a la red.
- Prototipado offline de movimientos: aunque no hay metrica offline publicada, el checkpoint y el `openarm_index` permiten comparar acciones generadas entre versiones (`slow07` a 0.7x velocidad frente a 1.0x) en el conjunto de validacion de 343 episodios.
- Pipeline de investigacion en simulacion: el codigo de servidor en `openarm-mine/cosmos3_policy` expone el modelo por puerto TCP (8100) con VAE y tokenizador externos, lo que facilita conectarlo a un bucle de simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado (ni error offline, ni test en lazo cerrado, ni ejecucion sobre el robot).

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 20.2 GB (incluyendo checkpoint bfloat16 y EMA float32 en DCP, y el config); no se desglosa el tamano del `net.*` de bfloat16.
- GPUs recomendadas: no disponible. Por el tamano del checkpoint (base Cosmos3-Edge con torre de video mas tokenizador de texto), cabe esperar una GPU de datacenter, pero el autor no da recomendaciones ni aval.
- GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras.
- Despliegue: servidor propio basado en Python (`rj/policy_server_c3policy.py`, puerto 8100) que requiere VAE `Wan2.2_VAE.pth` y tokenizador `Cosmos3-Edge/text_tokenizer`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica cifra temporal es la frecuencia de ejecucion de las acciones (20 Hz, chunks de 32 pasos), sin datos medidos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (`render-current-rgb-fixed`) | no disponible | 32 acciones a 20 Hz; entrada 9 frames RGB + 9 render | sin evaluar (declare del autor) | no disponible | HF, 20.2 GB |
| `Eurong2/cosmos3-policy-edge-openarm-render-current-rgb` | no disponible | mismo formato | sin evaluar; entrenado con el bug de ruido | no disponible | HF |
| `Eurong2/cosmos3-policy-edge-openarm-render-only-fixed` | no disponible | acciones leen solo render | sin evaluar | no disponible | HF |
| `Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07` | no disponible | mismo formato, movimientos a 0.7x | sin evaluar | no disponible | HF |

No se dispone de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en ninguna forma: sin metrica offline, sin test en lazo cerrado y sin ejecucion en el robot real.
- Solo se entreno con datos de simulacion (7.069 episodios de pick-and-place); el autor advierte que no hay datos de robot real, por lo que la brecha sim-a-real no esta cuantificada.
- Tarea y distribucion muy restringidas: pick-and-place bimanual sobre OpenArm, con instrucciones de ese dominio; no es un modelo generalista.
- Licencia no especificada en el repo; no se puede asumir uso comercial.
- Idiomas e instrucciones verbales: no documentados.
- El checkpoint contiene `net.*` y `net_ema.*` en formatos distintos (bfloat16 y float32) y sin estado del optimizador; el consumidor debe elegir cual de los dos usar.
- La correccion respecto a versiones anteriores es solo de entrenamiento; el codigo del servidor no cambia. Los resultados de las variantes con el bug no deben usarse como referencia de rendimiento.
- Los datos de normalizacion articular (`oa_v5sq20_hand.npz`) y el indice de episodios son necesarios para convertir la salida a comandos; sin ellos la salida no es directamente utilizable.
- `config.yaml` contiene rutas de cluster que no son portables.
- Riesgo de alucinacion visual y de acciones inestables: no cuantificado; el modelo predice RGB y render futuros junto con las acciones, por lo que el estado imaginado puede divergir del real en lazo cerrado.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed
- Codigo de servicio: https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy
- Instrucciones de setup: https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy/OPENARM.md
- Variantes relacionadas:
  - https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb
  - https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-render
  - https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-only-fixed
  - https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07
