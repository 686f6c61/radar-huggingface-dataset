# fengye404/FlashCUA-Qwen3.5-0.8B-GGUF

## Resumen
FlashCUA-Qwen3.5-0.8B-GGUF es un modelo visual-lenguaje de codigo abierto para control de interfaces graficas (computer use / GUI agent), derivado de Qwen/Qwen3.5-0.8B y afinado por fengye404. Su proposito es convertir capturas de pantalla en acciones de bajo nivel ejecutables sobre macOS, Windows y Linux, mediante un lenguaje reducido sin razonamiento explicito (Reduced Instruction Language, RIL) con coordenadas normalizadas de 0 a 999. El modelo cuenta con 752.393.024 parametros y se distribuye exclusivamente en GGUF en cuatro precisiones (F16, Q8_0, Q5_K_M y Q4_K_M), junto con un proyector visual F16 obligatorio.

La relevancia practica reside en su tamaño y latencia: con ~1 GB de memoria activa en 4 bits y unos 112 ms por paso, es viable como daemon local de "reflejo" de interfaz sin depender de API remotas. El post-entrenamiento se realizo sobre FlashCUA-GUI-RIL-Dataset, con 10.360 transiciones SFT auditadas visualmente a 1280x736 y 5.160 prompts de RL online verificables, procedentes de 9.479 capturas unicas.

El modelo es util como componente de automatizacion de escritorio, pero debe evaluarse con cautela: aunque su acierto de localizacion de un solo paso es alto (22/24, error mediano de 2,9 px), no completa episodios multi-paso en la configuracion medida (0/8) y falla en tareas web en vivo sin afinado adicional (0/7 hitos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje multimodal (base Qwen/Qwen3.5-0.8B) con torre visual y proyector multimodal (mmproj) |
| Parametros totales | 752.393.024 (pesos del backbone segun metadatos del Hub); parametros del proyector visual no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de inferencia usa -c 4096 |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (backbone) y proyector visual F16 obligatorio |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj-FlashCUA-Qwen3.5-0.8B-F16.gguf |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso multimodal de aproximadamente 752 millones de parametros. La variante GGUF conserva dos piezas separadas: el backbone de lenguaje cuantizado y un proyector de torre visual en F16 que el autor mantiene sin cuantizar de forma deliberada para preservar bordes finos de interfaz y texto de aproximadamente 11 px. El pipeline declarado es image-text-to-text y el modelo opera en "vision pura", es decir, sin accessibilidad ni arbol de elementos de interfaz como entrada.

El post-entrenamiento se estructura en dos fases: Stage 1 de SFT sobre 10.360 transiciones auditadas visualmente a 1280x736 y Stage 2 de RL online denominado DR-GRPO con 5.160 prompts verificables. El conjunto FlashCUA-GUI-RIL-Dataset procede de 9.479 capturas unicas, con coordenadas unificadas de 0 a 999 y sin solapamiento lexical ni de layout con el conjunto de evaluacion ni con 12306.cn. El autor indica que no existe holdout. La innovacion principal no es arquitectonica sino de representacion de salida: el modelo emite comandos RIL sin cadena de razonamiento (por ejemplo, click, type, noop y done con coordenadas normalizadas), lo que reduce la longitud generada y permite latencias de decenas o centenares de milisegundos. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO adicionales mas alla del stage de RL citado.

## Capacidades
- Generacion de imagenes a texto orientada a acciones: dada una captura, emite un comando RIL ejecutable.
- Localizacion de elementos de interfaz (UI grounding) con coordenadas normalizadas 0..999.
- Reflejo de un solo paso para clics, escritura de texto, no-op y finalizacion de tarea.
- Control multiplataforma orientado a macOS, Windows y Linux.
- Deteccion y correccion visual de errores en modelos superiores de la misma familia (el 4B declara autocorreccion visual).
- Soporte bilingue chino e ingles.
- Capacidad multimodal image-text-to-text mediante proyector visual separable.
- No se documenta soporte de tool calling generico, function calling, agentes multi-paso con planificacion explicita ni modo de razonamiento con etiquetas think.

## Casos de uso
- Automatizacion de tareas de escritorio repetitivas: el modelo recibe una captura y devuelve un comando de clic o escritura, integrable en un bucle de bajo coste con unos 112 ms por paso y ~1 GB de memoria activa en Q4_K_M.
- Asistente de accesibilidad por reflejo visual: para usuarios que necesitan ejecutar acciones concretas descritas en lenguaje natural, la localizacion de un paso alcanza 22/24 objetivos con 2,9 px de error mediano, evitando depender de arboles de accesibilidad.
- RPA de bajo recursos en equipos sin GPU dedicada: al ocupar alrededor de 0,53 GB el fichero Q4_K_M y unos 0,20 GB el proyector, es desplegable en CPUs con llama.cpp y en portatiles con 8 GB de RAM.
- Clasificacion y enrutado de acciones en pipelines de automatizacion: usar el modelo como capa de decision rapida que decide entre clic, escritura, noop o done antes de invocar un componente de mayor capacidad.
- Pruebas de humo de interfaz en CI: generar el siguiente paso candidato sobre capturas de una aplicacion y comparar con la accion esperada para detectar regresiones de layout que rompan el grounding.
- Prototipado de agentes de interfaz en investigacion: usar la salida RIL como etiqueta compacta y sin razonamiento, facilitando datos de supervision a bajo coste computacional.
- Filtrado previo para agentes web: descartar capturas o pasos no accionables con el modelo 0.8B antes de escalar a variantes de 2B o 4B, dado que su precision de un paso es superior a la de modelos base mas grandes sin post-entrenar.

## Benchmarks y rendimiento
Datos publicados por el autor para la familia, medidos con vision pura a 1280x736 en 4 bits sobre Apple M5 Max. La fila FlashCUA-0.8B corresponde a este tamano de modelo:

| Modelo | Memoria activa | Paso mediano | UI grounding (24) | Flujos de 5-8 pasos (8) | Aim a 10 objetivos | 12306.cn en vivo (zero-shot) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | no disponible | no disponible | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3 %) | 6/8 | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B (este modelo) | 0,99 GB | 112 ms | 22/24 (91,7 %) | 0/8 | 1,31 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 219 ms | 23/24 (95,8 %) | 4/8 | 2,31 s (10/10) | 3/7 |
| FlashCUA-4B | 3,03 GB | 319 ms | 24/24 (100 %) | 8/8 (100 %) | 3,35 s (10/10) | 3/7 (autocorreccion visual) |

Resumen para el 0.8B: 22 de 24 objetivos de clic con error mediano de 2,9 px, 0 de 8 episodios de flujo cerrado con un 44,4 % de progreso por hitos, 1,31 s en diez clics de reflejo y 0 de 7 hitos en consulta web en vivo de 12 pasos. No se publican MMLU, HumanEval, GSM8K ni resultados textuales equivalentes.

## Requisitos de hardware
- Ficheros de pesos: Q4_K_M 0,53 GB, Q5_K_M 0,58 GB, Q8_0 0,81 GB y F16 1,52 GB; mas 0,20 GB del proyector visual F16.
- VRAM o memoria activa en inferencia: aproximadamente 0,99 GB en configuracion 4 bits segun la medicion del autor (incluye proyector); el repositorio completo ocupa 3,6 GB.
- GPU: no se publican requisitos especificos; cualquier GPU con al menos 2 GB de memoria libre por encima del modelo y del proyector es suficiente. Una RTX 4090, A100 o H100 ejecutaria la variante F16 con gran margen.
- Consumer GPU: cabe holgadamente en GPUs integradas y en modelos de gama baja con 4-8 GB de VRAM; en CPU es viable con cuantizacion Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server), LM Studio y el daemon propio flashcua con backend gguf; tambien existen variantes BF16 para Hugging Face y MLX 4 bits para Apple Silicon.
- Latencia y throughput: 112 ms por paso mediano en 4 bits sobre Apple M5 Max con vision pura a 1280x736; la documentacion de arranque cita entre 150 y 350 ms por reflejo de un solo paso en el daemon local. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding UI (24) | Flujos 5-8 pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-0.8B (este) | 752 M | no disponible (ejemplo con 4096) | 22/24 (91,7 %) | 0/8 | Apache 2.0 | GGUF, BF16 y MLX 4 bits |
| FlashCUA-Qwen3.5-2B | no disponible | no disponible | 23/24 (95,8 %) | 4/8 | no disponible | GGUF, BF16 y MLX 4 bits |
| FlashCUA-Qwen3.5-4B | no disponible | no disponible | 24/24 (100 %) | 8/8 | no disponible | GGUF, BF16 y MLX 4 bits |
| Qwen3.5-4B sin post-entrenar | no disponible | no disponible | 14/24 (58,3 %) | 6/8 | no disponible | Hugging Face |
| Qwen4-35B-A3B sin post-entrenar | MoE, activos no disponibles | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa relevante es dentro de la propia familia: el 0.8B supera en grounding de un paso al base de 4B sin post-entrenar (91,7 % frente a 58,3 %) con un octavo de la memoria activa, pero el 4B afinado es el unico que completa flujos multi-paso (8/8). El 2B es el punto intermedio. Para tareas web en vivo, incluso el 4B solo alcanza 3/7 hitos, muy por debajo del modelo MoE de 35B con 7/7.

## Limitaciones y advertencias
- Flujos multi-paso: en las mediciones del autor, este tamano completa 0 de 8 episodios de 5-8 pasos, con solo 44,4 % de progreso por hitos; no es adecuado como controlador autonomo de cadenas largas.
- Web en vivo: 0 de 7 hitos en la consulta zero-shot a 12306.cn, lo que indica un riesgo alto de alucinacion de coordenadas o de elementos inexistentes fuera de la distribucion de entrenamiento.
- Salida restringida: emite solo comandos RIL en coordenadas 0..999; no sirve para texto libre, codigo ni razonamiento general. Cualquier cambio de formato de salida exige post-procesado estricto.
- Dependencia de resolucion: el entrenamiento se realizo a 1280x736; el rendimiento a otras resoluciones o escalas de pantalla no esta documentado y puede degradar el error de grounding.
- Sin holdout: el autor declara un dataset sin conjunto de retencion, por lo que las metricas de UI grounding pueden estar optimistamente sesgadas.
- Idiomas: solo chino e ingles; el rendimiento en espanol u otras lenguas no esta soportado ni medido.
- Cuantizacion del proyector: degradar el mmproj a formatos por debajo de F16 o omitirlo reduce la lectura de etiquetas pequenas y bordes de interfaz.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso; conviene verificar la licencia del modelo base Qwen3.5-0.8B por si impone condiciones adicionales.
- Seguridad operativa del agente: un agente que emite clics reales sobre el escritorio debe ejecutarse con sandbox, confirmacion humana o limitacion de acciones para evitar efectos irreversibles.
- Riesgo de sobreajuste al dominio del dataset (9.479 capturas) y de falta de robustez ante ventanas superpuestas, animaciones, desplazamientos y temas visuales no vistos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de post-entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante BF16 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante MLX 4 bits 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 4B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Repositorio del daemon flashcua: https://github.com/fengye404/flashcua-mlx
- Paper, blog o demo: no disponibles en la informacion proporcionada.
