# Eurong2/cosmos3-policy-edge-openarm-rgb-render-fixed

## Resumen

Cosmos 3 policy (Edge) para OpenArm es un modelo de política robótica derivado de Cosmos3-Edge y ajustado por el usuario Eurong2 para el robot bimanual OpenArm. El modelo genera comandos de articulación de 28 dimensiones en forma de *action chunks* de 32 pasos a 20 Hz, condicionado por una vista RGB de la cámara de cabeza, un render del robot, el estado articular y una instrucción textual. A diferencia de otras variantes del mismo repositorio, esta versión permite que las acciones lean tanto el flujo RGB como el render.

La variante "fixed" corrige un error de entrenamiento presente en `Eurong2/cosmos3-policy-edge-openarm-rgb-render`: en la mayoría de las muestras de cada lote, el nivel de ruido añadido a las acciones no coincidía con el que se indicaba a la red. Este modelo se entrenó desde el modelo base con ese fallo corregido. El repositorio ocupa 20,2 GB e incluye pesos en formato de checkpoint distribuido de PyTorch (DCP), la configuración de entrenamiento y los ficheros de índice y normalización articular de OpenArm.

Se trata de un modelo experimental: no se ha ejecutado todavía en el robot físico ni en simulación en lazo cerrado, y fue entrenado únicamente con datos de simulación (7.069 episodios de pick-and-place, más 343 de validación). Es relevante para quien investigue políticas visuomotoras con predicción conjunta de vídeo y acciones sobre brazos bimanuales de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base Cosmos3-Edge; política visuomotora con predicción conjunta de RGB, render y acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionamiento por instrucción + 9 fotogramas de vídeo por cada 32 acciones) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; EMA en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch distributed checkpoint (DCP), con copias `net.*` (bfloat16) y `net_ema.*` (float32) |

## Arquitectura y entrenamiento

El modelo se construye sobre Cosmos3-Edge y actúa como política visuomotora: recibe una vista RGB de la cámara de cabeza, un render del robot, el estado articular y una instrucción, y predice de forma conjunta el RGB futuro, el render futuro y las acciones. La salida de acciones son comandos articulares de 28 dimensiones (OpenArm bimanual) en fragmentos de 32 pasos a 20 Hz. La resolución de vídeo indicada en la configuración es `resolution: '256'`, con 9 fotogramas de RGB y 9 de render por cada bloque de 32 acciones.

El entrenamiento se realizó desde el modelo base con 60.000 pasos y tamaño de lote 32, sobre 7.069 episodios simulados de pick-and-place (343 apartados para validación), sin datos de robot real. La velocidad de movimiento registrada es 1,0x. La corrección ("sigfix") arregla el desajuste entre el nivel de ruido aplicado a las acciones y el nivel comunicado a la red en la mayoría de muestras del lote. No se documentan detalles sobre RLHF/DPO ni sobre innovaciones de decodificación o atención.

## Capacidades

- Generación de comandos articulares de 28 dimensiones para el robot bimanual OpenArm, en *chunks* de 32 pasos a 20 Hz.
- Predicción conjunta de RGB futuro y render futuro junto con las acciones.
- Condicionamiento multimodal: imagen RGB de cámara de cabeza, render del robot, estado articular e instrucción textual.
- Las acciones pueden leer tanto la corriente RGB como la del render.
- Ejecución mediante servidor de política (`policy_server_c3policy.py`) con VAE Wan2.2 y tokenizador de texto de Cosmos3-Edge.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y modo de razonamiento: no disponibles (modelo orientado exclusivamente a control robótico).

## Casos de uso

- Manipulación bimanual en simulación: usar el modelo como política en entornos simulados de pick-and-place para evaluar el efecto de la corrección de ruido frente a la versión con el fallo.
- Investigación en políticas visuomotoras con predicción de vídeo: comparar las variantes del repositorio (solo render, render + RGB actual, RGB + render) sobre el mismo conjunto de episodios simulados.
- Generación de datos sintéticos de trayectorias: aprovechar la predicción de RGB y render futuros para inspeccionar la coherencia visual de las acciones propuestas antes de ejecutarlas.
- Integración en un pipeline de servidor de política: desplegar `policy_server_c3policy.py` en el puerto 8100 y alimentar observaciones desde un cliente de simulación o de un robot en banco de pruebas.
- Estudio de normalización articular: emplear `openarm_index/oa_v5sq20.json` y `oa_v5sq20_hand.npz` para convertir la salida del modelo en comandos articulares válidos y analizar el comportamiento en articulaciones que no se movieron durante el entrenamiento.
- Base para ajuste fino posterior: partir de estos pesos (bfloat16 o EMA en float32) para adaptar la política a datos reales del robot OpenArm o a otras tareas de pick-and-place.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito de tarea, tasas de error articular ni comparaciones cuantitativas con otras variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 20,2 GB e incluye dos copias de los pesos (`net.*` en bfloat16 y `net_ema.*` en float32), además de la configuración y los índices; la carga en memoria dependerá de si se usa solo la copia bfloat16 o también la EMA.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, se requiere una GPU con al menos 24 GB de VRAM para cargar los pesos en bfloat16, aunque el dato no está confirmado en la documentación.
- ¿Cabe en GPU de consumo? No disponible; no se indica compatibilidad con RTX 4090 ni con GPUs de menor VRAM.
- Opciones de despliegue: servidor propio `policy_server_c3policy.py` (repositorio `EuroMinyoung186/openarm-mine`, carpeta `cosmos3_policy`) con VAE `Wan2.2_VAE.pth` y tokenizador `Cosmos3-Edge/text_tokenizer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La política genera 32 acciones a 20 Hz, lo que implica un horizonte de 1,6 s por chunk, pero no se documenta el tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eurong2/cosmos3-policy-edge-openarm-rgb-render-fixed` (este) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| `Eurong2/cosmos3-policy-edge-openarm-render-only-fixed` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| `Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| `Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| `Eurong2/cosmos3-policy-edge-openarm-rgb-only` | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

Las diferencias documentadas entre variantes son únicamente qué flujo visual leen las acciones (solo render, render + RGB actual, RGB + render) y la velocidad de movimiento enseñada (1,0x frente a 0,7x en `slow07`). No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El modelo no se ha ejecutado en el robot físico ni en simulación en lazo cerrado; su comportamiento real es desconocido.
- Entrenado exclusivamente con datos de simulación (7.069 episodios de pick-and-place): probable brecha de dominio al transferir a cámara y robot reales.
- La versión original tenía un fallo en el nivel de ruido aplicado a las acciones; este modelo lo corrige, pero no se han publicado métricas que cuantifiquen la mejora.
- Se requiere la versión del código del 1 de enero de 2027 o posterior del servidor, que corrige cómo se alimentan las articulaciones que nunca se movieron durante el entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas soportados no disponibles; el condicionamiento por instrucción textual está presente, pero no se documenta su cobertura lingüística.
- El repositorio incluye dos copias de los pesos (bfloat16 y EMA float32) sin estado del optimizador; el tamaño de 20,2 GB puede dificultar el despliegue en GPUs de consumo.
- Riesgo de alucinación visual en la predicción de RGB y render futuros: no se documenta ninguna validación de coherencia de las imágenes generadas.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-render-fixed
- Variante solo render: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-only-fixed
- Variante render + RGB actual: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed
- Variante render + RGB actual a 0,7x: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07
- Variante solo RGB: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-only
- Código de servicio: https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy
- Instrucciones de instalación: `cosmos3_policy/OPENARM.md` en el repositorio anterior
