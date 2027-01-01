# changh95/nat-vla-450m-libero-spatial

## Resumen

NAT-VLA 450M — LIBERO-Spatial Fine-Tuned es un checkpoint de un modelo de vision-lenguaje-accion (VLA) para control robótico, publicado por el usuario changh95 y derivado de `ahad-j/nat-vla-450m`. Está afinado sobre el conjunto de datos `lerobot/libero_spatial_image` (422 episodios de entrenamiento, 51.778 fotogramas, 10 tareas LIBERO-Spatial) para generar trayectorias de efector final en un brazo robótico Franka Panda a partir de observaciones RGB e instrucciones en lenguaje natural.

El modelo combina un codificador visual SigLIP2-768 de 12 capas con un backbone LFM2-350M híbrido de 16 capas (10 capas ShortConv y 6 capas de atención completa) y un tokenizador de acciones discreto (`ahad-j/nat-tokenizer-h32-l4-c6400`) que produce 14 tokens por cada bloque de 32 pasos de acción. El checkpoint completo tiene 540.222.460 parámetros en formato safetensors y se distribuye con la librería `lerobot`.

Su relevancia radica en dos aspectos: por un lado, demuestra el ajuste fino de un VLA de menos de 600 millones de parámetros sobre un único chip Tenstorrent Blackhole (cómputo BF16 con TTNN y pesos maestros/AdamW en FP32); por otro, alcanza un 65,0 % de éxito en evaluación cerrada sobre LIBERO-Spatial (13 de 20 episodios) con una latencia mediana de 28,26 ms por paso de planificación en el acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA multimodal: vision tower SigLIP2-768 (12 capas) + backbone LFM2-350M híbrido (16 capas: 10 ShortConv + 6 FullAttn) + proyector multimodal + tokenizador de acciones discreto |
| Parametros totales | 540.222.460 (metadatos del Hub); 313,8 M entrenables en el ajuste fino |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ajuste fino usó BF16 en cómputo y FP32 en pesos maestros) |
| Idiomas soportados | no disponible (las instrucciones de LIBERO-Spatial están en inglés) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (diseño compatible con `ahad-j/nat-vla-450m` y con `NATVLAMegakernel`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño VLA de dos torres: un codificador visual SigLIP2-768 de 12 capas (congelado durante el ajuste fino, con características `NAT_VISION` precalculadas) y un backbone de lenguaje LFM2-350M de 16 capas que alterna 10 capas ShortConv con 6 capas de atención completa. La salida se tokeniza en un espacio discreto mediante `ahad-j/nat-tokenizer-h32-l4-c6400`, congelado, que representa cada bloque de 32 pasos de acción con 14 tokens. El horizonte de ejecución en bucle cerrado es `n_action_steps = 8`, correspondiente al primer límite latente causal NAT.

El ajuste fino se realizó sobre `lerobot/libero_spatial_image` (422 episodios de entrenamiento, 51.778 fotogramas; 10 episodios de validación, 1.192 fotogramas), con muestreo equilibrado por tarea. Se entrenaron las 16 capas del backbone LFM2-350M, `embedding_norm` y los embeddings de estado/acción enlazados en el rango `[65536:91401]`, en total 313,8 M parámetros; el `vision_tower` y el `multi_modal_projector` permanecieron congelados. La optimización usó AdamW en dos fases (`betas=(0.9, 0.95)`, `weight_decay=0.01`, `clip=1.0`, `batch_size=32`): 2.500 pasos con tasa de 1,5e-4 a 1e-5 y 2.000 pasos con tasa de 8e-5 a 5e-6, sumando 4.500 pasos y unas 2,8 épocas sobre 144.000 muestras. El prompt de sistema fue `setup="franka panda robotic arm"` con `control_mode="end effector delta pose"`; el estado de 8 dimensiones se normaliza con cuantiles `q01`/`q99` de `norm_stats.json` y las acciones de 7 dimensiones se emiten en rango `[-1, 1]`. Todo el entrenamiento se ejecutó en un único chip Tenstorrent Blackhole.

## Capacidades

- Generación de comandos de movimiento de efector final (7 dimensiones, delta de pose) a partir de imágenes RGB de cámara `agentview` y `wrist` más una instrucción en lenguaje natural.
- Planificación de acciones en bloques: emite 32 pasos por predicción y ejecuta 8 por ciclo de replanificación en bucle cerrado.
- Comprensión visuo-lingüística: combina el codificador SigLIP2-768 con el modelo de lenguaje LFM2-350M para condicionar la acción en la instrucción textual.
- Ejecución de tareas de manipulación de objetos en el entorno LIBERO-Spatial (recoger un cuenco negro y colocarlo en un plato en distintas configuraciones de la escena).
- Integración directa con el megakernel `NATVLAMegakernel` sin cambios de arquitectura ni de kernel.
- Paridad numérica con PyTorch FP32: 70 de 70 tokens NAT discretos idénticos en 5 observaciones de LIBERO-Spatial (`action PCC = 1.000000`, `MAE = 0.00000`).
- Multilingüismo: no disponible; las instrucciones evaluadas están en inglés.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible (modelo orientado exclusivamente a control robótico).

## Casos de uso

- Manipulación robótica en bucle cerrado: el modelo recibe las imágenes de cámara de muñeca y de vista cenital junto con una instrucción del tipo "pick up the black bowl on the stove and place it on the plate" y devuelve 32 pasos de acción, de los que se ejecutan 8 antes de replanificar; es adecuado porque fue afinado exactamente sobre ese esquema de control con horizonte 8.
- Evaluación comparativa de políticas VLA en el benchmark LIBERO-Spatial: sirve como línea base reproducible de 540 M parámetros con resultados publicados tarea a tarea (13 de 20 episodios, 9 de 10 tareas con al menos un éxito).
- Prototipado de control robótico sobre hardware Tenstorrent: permite validar el pipeline completo `tt-lerobot` (carga de safetensors, megakernel de tres etapas y ejecución en chip Blackhole) con una latencia mediana de 28,26 ms y 35,4 Hz de frecuencia de planificación.
- Investigación en tokenización discreta de acciones: el uso de un tokenizador congelado que comprime 32 pasos en 14 tokens y mantiene paridad exacta con PyTorch facilita experimentos de cuantización discreta de trayectorias sin reentrenar el codificador visual.
- Integración en simuladores MuJoCo con renderizado EGL: el checkpoint se ha evaluado con `MUJOCO_GL=egl` y `max_steps=260`, por lo que encaja en pipelines de evaluación automatizada en entornos sin pantalla.
- Desarrollo de modelos derivados: al conservar el diseño safetensors original de `ahad-j/nat-vla-450m`, puede usarse como punto de partida para ajustes finos en otras suites de tareas robóticas con el mismo formato de observaciones (dos cámaras RGB, estado de 8 dimensiones, instrucción textual).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Éxito en bucle cerrado LIBERO-Spatial (MuJoCo, 10 tareas × 2 episodios) | 13 / 20 (65,0 %); IC 95 % de Wilson [43,29 %, 81,88 %] |
| Tareas con al menos un éxito | 9 / 10 |
| Tareas con 2 / 2 éxitos | T2, T3, T5, T7 |
| Latencia mediana en Blackhole | 28,26 ms (p10 28,22 ms; p90 28,31 ms) |
| Frecuencia de planificación | 35,4 Hz (412 llamadas en vivo) |
| Latencia E2E mediana | 45,59 ms |
| Paridad PyTorch FP32 vs Blackhole | 70 / 70 tokens (100,0 % de coincidencia exacta); action PCC = 1,000000; MAE = 0,00000 |

Desglose por tarea LIBERO-Spatial:

| Tarea | Instrucción | Éxito | Pasos (episodios superados) |
| :---: | :--- | :---: | :---: |
| T0 | pick up the black bowl between the plate and the ramekin and place it on the plate | 0 / 2 | — |
| T1 | pick up the black bowl next to the ramekin and place it on the plate | 1 / 2 | 107 |
| T2 | pick up the black bowl from table center and place it on the plate | 2 / 2 | 103, 103 |
| T3 | pick up the black bowl on the cookie box and place it on the plate | 2 / 2 | 86, 82 |
| T4 | pick up the black bowl in the top drawer of the wooden cabinet and place it on the plate | 1 / 2 | 141 |
| T5 | pick up the black bowl on the ramekin and place it on the plate | 2 / 2 | 81, 90 |
| T6 | pick up the black bowl next to the cookie box and place it on the plate | 1 / 2 | 112 |
| T7 | pick up the black bowl on the stove and place it on the plate | 2 / 2 | 123, 127 |
| T8 | pick up the black bowl next to the plate and place it on the plate | 1 / 2 | 144 |
| T9 | pick up the black bowl on the wooden cabinet and place it on the plate | 1 / 2 | 110 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 540.222.460 parámetros, el peso en BF16 ocupa aproximadamente 1,08 GB y el repositorio completo 1,2 GB, más las activaciones del codificador SigLIP2-768 y del backbone LFM2-350M.
- Hardware de referencia: 1 chip Tenstorrent Blackhole, con `TTNN` en BF16 para cómputo y FP32 para pesos maestros y AdamW durante el entrenamiento.
- GPU convencionales: no se han publicado mediciones en A100, H100 ni RTX 4090; el autor validó la paridad numérica frente a una implementación de referencia en PyTorch FP32.
- GPU de consumo: por el tamaño de pesos (en torno a 1 GB en BF16), es previsible que quepa en GPUs de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `tt-lerobot` con `NATVLAMegakernel` sobre Tenstorrent Blackhole (ruta documentada en el README); despliegue en vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: mediana de 28,26 ms por llamada en Blackhole (35,4 Hz de planificación), con E2E mediana de 45,59 ms; no hay datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea / benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAT-VLA 450M — LIBERO-Spatial | 540,2 M | no disponible | LIBERO-Spatial: 13 / 20 (65,0 %) | lfm1.0 | Hugging Face |
| `ahad-j/nat-vla-450m` | no disponible (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| `changh95/nat-vla-base-p150` | no disponible (kernel) | no disponible | no disponible | no disponible | Hugging Face |
| `LiquidAI/LFM2-VL-450M` | no disponible | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino cubre las 10 tareas de LIBERO-Spatial con un único brazo Franka Panda y escenas de simulación; no hay evidencia de transferencia a otros robots, objetos o entornos reales.
- Rendimiento parcial: la tasa de éxito es del 65,0 % con 20 episodios, y la tarea T0 no se superó en ningún intento; el intervalo de confianza del 95 % va de 43,29 % a 81,88 %, lo que indica alta incertidumbre estadística por el tamaño de muestra.
- Normalización acoplada: el estado de 8 dimensiones requiere los cuantiles `q01`/`q99` de `norm_stats.json` y las acciones se emiten en `[-1, 1]`; usar la escala incorrecta invalida las trayectorias.
- Horizonte de ejecución fijo: el README indica ejecutar `pred.actions[:8]` por ciclo; no hay datos sobre otros horizontes o sobre estabilidad en episodios más largos que `max_steps=260`.
- Dependencia del megakernel: la ruta de ejecución documentada es `NATVLAMegakernel` sobre Tenstorrent Blackhole; no se han publicado instrucciones ni métricas para backends alternativos.
- Idiomas: no se especifican idiomas soportados; las instrucciones evaluadas y el prompt de sistema están en inglés.
- Licencia: se distribuye bajo LFM Open License v1.0 (heredada de `LiquidAI/LFM2-VL-450M`); es necesario revisar sus condiciones antes de uso comercial en producción.
- Sesgos: no se han publicado análisis de sesgos del modelo ni de las escenas de entrenamiento.
- Riesgo de alucinación en instrucciones: al ser un modelo de acción condicionado por lenguaje, instrucciones fuera del dominio de LIBERO-Spatial pueden producir trayectorias plausibles pero incorrectas sin señal de error.
- Sin datos de cuantización: no se han publicado conversiones GGUF ni mediciones de calidad tras cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/nat-vla-450m-libero-spatial
- Modelo base: https://huggingface.co/ahad-j/nat-vla-450m
- Tokenizador de acciones: https://huggingface.co/ahad-j/nat-tokenizer-h32-l4-c6400
- Dataset: https://huggingface.co/datasets/lerobot/libero_spatial_image
- Megakernel / repositorio: https://github.com/changh95/tt-lerobot
- Checkpoint de kernel/base asociado: https://huggingface.co/changh95/nat-vla-base-p150
- Modelo de referencia de la familia: https://huggingface.co/LiquidAI/LFM2-VL-450M
