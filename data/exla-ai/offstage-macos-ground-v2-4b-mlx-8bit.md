# exla-ai/offstage-macos-ground-v2-4b-mlx-8bit

## Resumen

Offstage macOS Ground v2 es un modelo de visión-lenguaje (VLM) especializado en *grounding* visual para macOS: recibe una captura de pantalla y una instrucción en lenguaje natural y devuelve las coordenadas normalizadas del elemento de interfaz sobre el que hay que actuar (clic o movimiento de ratón). Lo desarrolla exla-ai (offstage cloud) partiendo del modelo base MIT mPLUG/GUI-Owl-1.5-4B-Instruct, de arquitectura qwen3_vl, y distribuyéndolo en formato MLX de 8 bits para Apple Silicon.

El modelo resuelve un problema muy concreto dentro de los agentes de *computer use*: la localización rápida y precisa de controles en pantallas macOS Retina. Con 4.437.815.808 parámetros totales y un peso de repositorio de unos 5,1 GB (4,8 GB según la model card, a 9,202 bits por peso), está diseñado como componente "System-1" de baja latencia que se combina con un planificador "System-2" de mayor tamaño en una arquitectura híbrida.

Su relevancia actual radica en que demuestra que un modelo de 4B puede superar en precisión de centrado a modelos de 9B y 27B en controles nativos de macOS, con latencias de 692-879 ms en la mayoría de benchmarks y de 2,5 s en el caso más exigente (ScreenSpot-Pro a 5K). La licencia MIT y el formato MLX facilitan su despliegue local en Macs de 36 GB junto a un planificador cuantizado a 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_vl (vision tower preservado en BF16), VLM image-text-to-text |
| Parámetros totales | 4.437.815.808 (4,4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits MLX (9,202 bits/peso); vision tower en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 8-bit |
| Modelo base | mPLUG/GUI-Owl-1.5-4B-Instruct |
| Librería | mlx (mlx-vlm >= 0.8.3) |
| Tamaño del repositorio | 5,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un VLM basado en la arquitectura qwen3_vl, con la torre de visión conservada en BF16 y el resto de pesos cuantizados a 8 bits en formato MLX. Sobre el modelo base GUI-Owl-1.5-4B-Instruct se aplicó un ajuste fino con LoRA en las 252 capas lineales, que posteriormente se fusionaron ("fused cleanly") en los pesos standalone de 8 bits. La salida es un *tool call* en XML con una acción (`mouse_move` o `left_click`) y coordenadas en espacio de pantalla normalizado 0..1000.

El entrenamiento se realizó sobre 2.354 ejemplos de *grounding* estrictamente sin fuga de datos ("zero-leakage"), que incluyen 450 aumentaciones sintéticas de tipo *coarse-to-fine zoom-crop* al 40%-55% sobre controles nativos de macOS 27 en pantallas Retina, además de datos limpios de interfaz de escritorio en inglés (sin volcados crudos de roles ARIA). La model card no detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO. Una innovación destacable es el enfoque de dos pasos para capturas 5K: mantener la captura a 2048 px y aplicar un recorte de zoom del 40% alrededor de la predicción gruesa para refinar la coordenada.

## Capacidades

- *Grounding* visual de controles de interfaz: devuelve coordenadas normalizadas 0..1000 para clic o movimiento de ratón sobre un elemento descrito en lenguaje natural.
- Soporte de *tool calling* / *function calling* mediante el esquema `computer_use` con acciones `mouse_move` y `left_click`.
- Razonamiento de un solo paso ("System-1"): diseñado para predicción directa sin cadena de pensamiento; el modo *thinking* degrada la precisión entre 13,5 y 15,9 puntos porcentuales y multiplica por 5 la latencia.
- Capacidad de refinamiento *coarse-to-fine* mediante recortes de zoom sucesivos sobre la predicción inicial.
- Procesamiento de imágenes de pantalla a resolución nativa y a 2048 px para capturas Retina 5K.
- Capacidades multilingües limitadas al inglés.
- No incluye visión general, audio ni generación de texto libre más allá de la salida estructurada de *tool call*.

## Casos de uso

- Automatización de flujos de trabajo en macOS: un agente recibe una instrucción ("pulsa Guardar en la hoja") y el modelo devuelve la coordenada exacta del botón, permitiendo a un orquestador ejecutar el clic mediante APIs de accesibilidad o eventos sintéticos.
- Arquitectura híbrida de agentes de escritorio: se despliega junto a un planificador System-2 (por ejemplo, un modelo de 27B en 4 bits) en una Mac de 36 GB; el planificador decide el siguiente paso y este modelo de 4,8 GB localiza el control con latencia inferior al segundo.
- Pruebas de interfaz automatizadas (UI testing): integrado en pipelines de CI/CD sobre runners macOS, localiza controles por descripción semántica en lugar de por selectores frágiles, tolerando cambios de layout.
- Asistentes de accesibilidad: traduce instrucciones verbales o de texto a coordenadas de clic para usuarios con dificultades motoras, con la ventaja de ejecutarse localmente sin enviar capturas de pantalla a la nube.
- Automatización de aplicaciones de terceros: los resultados en GUIrilla-Gold (83,33% sobre 150 apps reales distintas) lo hacen adecuado para flujos que operan sobre software no propio donde no hay acceso al árbol de accesibilidad.
- RPA de escritorio de bajo coste: sustituye o complementa a los grabadores de macros tradicionales interpretando capturas y descripciones en lenguaje natural, con un consumo de VRAM reducido que permite ejecutarlo en paralelo con otras herramientas.
- Refinamiento en pantallas de alta densidad: para capturas 5K Retina, el flujo de dos pasos (predicción gruesa más recorte de zoom del 40%) permite localizar controles pequeños con una precisión reportada del 62,50% en ScreenSpot-Pro macOS.

## Benchmarks y rendimiento

Resultados de la model card, verificados sin solapamiento con 586 ficheros de evaluación retenidos, medidos en Apple M5 Max. El error L2 medio se mide en espacio de pantalla normalizado 0..1000 (menor es mejor).

| Benchmark | offstage-macos-ground-v2 (4,4B) | offstage-macos-cua-v2 (8,8B) | qwen3.8-27b (27,8B) | UI-Venus-2-9B |
|---|---|---|---|---|
| Offstage macOS-Ground-27 (73 controles) | 97,26% (71/73), L2 4,45, 879 ms | 91,78% (67/73), L2 9,70, 1,39 s | 100,0% (73/73), L2 11,45, 2,79 s | 100,0% (73/73), L2 11,60 |
| ScreenSpot-v2 Desktop (150 ítems) | 91,33% (137/150), L2 36,96, 692 ms | 92,00% (138/150), L2 38,93, 1,12 s | no disponible | 97,33% (146/150), L2 33,69 |
| GUIrilla-Gold (150 apps) | 83,33% (125/150), L2 44,79, 876 ms | 87,33% (131/150), L2 29,17, 1,39 s | 88,00% (132/150), L2 32,40, 2,35 s | no disponible |
| ScreenSpot-Pro macOS (80 apps 5K) | 62,50% (50/80), L2 79,38, 2,50 s | 68,75% (55/80), L2 76,91, 3,96 s | 70,00% (56/80), L2 63,33, 8,71 s | 65,00% (52/80), L2 94,92 |

## Requisitos de hardware

- VRAM/unified memory estimada: unos 4,8 GB para los pesos en 8 bits MLX, más overhead de la torre de visión en BF16 y del contexto de imagen.
- Hardware objetivo: Apple Silicon con MLX; los benchmarks se midieron en un Apple M5 Max.
- Co-hospedaje: cabe junto a un planificador de 27B en 4 bits (unos 15 GB) en una Mac de 36 GB, con un consumo combinado aproximado de 20 GB.
- GPU NVIDIA: no se documenta soporte; el formato es MLX y la librería es mlx-vlm, por lo que no es desplegable directamente en vLLM, TGI o llama.cpp según la información disponible.
- Despliegue: `python -m mlx_vlm.server` con `mlx-vlm>=0.8.3`, exponiendo una API compatible con OpenAI en `/v1`.
- Advertencia de despliegue: fijar `--max-num-seqs 1` y `--vision-cache-size 0` para evitar la corrupción del *continuous batching* de qwen3_vl en mlx-vlm 0.8.3.
- Latencia reportada: 692 ms en ScreenSpot-v2 Desktop, 876-879 ms en GUIrilla-Gold y macOS-Ground-27, y 2,50 s en ScreenSpot-Pro 5K con dos pasos de zoom.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto | Precisión macOS nativo (L2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| offstage-macos-ground-v2 | 4,4B | 4,8 GB (8-bit MLX) | no disponible | 97,26%, L2 4,45 | MIT | Hugging Face |
| offstage-macos-cua-v2 | 8,8B | 9,2 GB | no disponible | 91,78%, L2 9,70 | MIT | Hugging Face |
| qwen3.8-27b | 27,8B | 15 GB (4-bit) | no disponible | 100,0%, L2 11,45 | Apache 2.0 | Hugging Face |
| UI-Venus-2-9B | 9B | no disponible | no disponible | 100,0%, L2 11,60 | sin licencia (referencia) | no disponible |

La comparativa muestra el compromiso central del modelo: menor cobertura bruta que los modelos grandes en algunos benchmarks, pero mejor precisión de centrado (L2) en controles nativos de macOS y latencias entre 1,6 y 3,5 veces menores.

## Limitaciones y advertencias

- No está pensado como agente visual autónomo: la model card desaconseja explícitamente usarlo solo para tareas de varios pasos, depuración de terminal o trabajo de escritorio de horizonte largo; debe combinarse con un planificador System-2.
- Solo inglés: no se documenta soporte de otros idiomas.
- Solo macOS: el ajuste se centra en controles de macOS 27 y pantallas Retina; el rendimiento en Windows, Linux o interfaces web no está validado.
- El modo *thinking* perjudica el rendimiento: activar razonamiento degrada la precisión entre 13,5 y 15,9 puntos porcentuales y multiplica por 5 la latencia; usar temperatura 0 y predicción directa.
- Riesgo de alucinación de coordenadas: como todo modelo generativo, puede devolver una posición plausible pero incorrecta, especialmente en pantallas 5K con controles pequeños (62,50% en ScreenSpot-Pro).
- Dependencia de la versión de mlx-vlm: la corrupción del *continuous batching* en 0.8.3 obliga a limitar la concurrencia a una secuencia, lo que restringe el throughput en producción.
- Sin datos publicados de sesgos, composición del dataset más allá de los 2.354 ejemplos y número de tokens de entrenamiento.
- Licencia MIT permisiva para uso comercial, pero el modelo base y los datos de terceros pueden imponer condiciones adicionales no detalladas.
- Cero descargas y cero likes en el momento de la ficha: ecosistema de validación comunitaria aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exla-ai/offstage-macos-ground-v2-4b-mlx-8bit
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct
- Sitio del autor: https://offstage.cloud
- Librería de inferencia: mlx-vlm (https://github.com/Blaizzy/mlx-vlm)
