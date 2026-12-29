# fengye404/FlashCUA-Qwen3.5-0.8B-GGUF

## Resumen

FlashCUA-Qwen3.5-0.8B-GGUF es un modelo de vision-lenguaje compacto orientado a la operacion de interfaces graficas (computer use / GUI agent), desarrollado por el usuario fengye404 y publicado en diciembre de 2026. Se obtiene por post-entrenamiento (SFT y RL en linea) del modelo base Qwen/Qwen3.5-0.8B sobre el dataset propio fengye404/FlashCUA-GUI-RIL-Dataset, que contiene 16.879 transiciones SFT auditadas visualmente a 1280x736 y 8.706 prompts de RL verificables, cubriendo macOS, Windows, Linux e interfaces web.

Su propuesta diferencial es el "zero-CoT Reduced Instruction Language" (RIL): el modelo no genera cadenas de razonamiento en texto intermedio, sino acciones atomicas como `click!`, `type!`, `key!`, `scroll!`, `done!` o `fail!` en coordenadas unificadas 0..999 sobre la pantalla. Esto reduce la latencia a nivel de milisegundos y permite ejecutar agentes de escritorio en local sin dependencia de APIs externas.

La relevancia practica esta en la distribucion en GGUF multprecision (Q4_K_M, Q5_K_M, Q8_0, F16) junto con un proyector visual separado (mmproj en F16), lo que hace viable el despliegue con llama.cpp, LM Studio o el daemon flashcua en equipos modestos, incluidos portatiles Apple Silicon y GPUs de consumo. El autor mantiene una matriz de tres escalas (0.8B, 2B, 4B) con la misma metodologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-0.8B + torre de vision con proyector mmproj) |
| Parametros totales | 752.393.024 (metadatos del Hub para el backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de CLI usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (0,53 GB), Q5_K_M (0,58 GB), Q8_0 (0,81 GB), F16 (1,52 GB) + mmproj F16 (0,20 GB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multimodelo con mmproj separado en F16); repo de 7,3 GB con todos los archivos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B como backbone de lenguaje e incorpora una torre de vision cuyo proyector se distribuye sin cuantizar (mmproj-F16.gguf), de forma que la inferencia multimodal combine el backbone cuantizado con un encoder visual a 16 bits. La salida se canaliza a traves del lenguaje de instrucciones reducidas de FlashCUA, en el que cada paso es una accion cerrada con parametros en coordenadas normalizadas 0..999, incluyendo compuestos como `type!"...">key!return`, y los marcadores de fin `done!` y `fail!`. No se emplean etiquetas think: el diseno es explicitamente zero-CoT.

El entrenamiento combina 16.879 transiciones SFT auditadas visualmente a resolucion 1280x736 con 8.706 prompts de RL en linea verificables, procedentes de 29.417 capturas repartidas entre macOS, Windows, Linux y UIs web, todas en el mismo sistema de coordenadas 0..999 y sin solapamiento con el conjunto holdout. El autor declara una medicion de rendimiento realizada en Apple M5 Max con vision pura a 1280x736, tanto para el modelo de 0.8B como para las variantes de 2B y 4B.

## Capacidades

- Grounding visual de UI: localizacion de botones, iconos y campos de texto a partir de una captura de pantalla en coordenadas 0..999.
- Ejecucion cerrada de acciones de raton y teclado: `click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, ademas de compuestos y `noop!`.
- Control de flujo del agente mediante `done!`/`fail!` y encadenamiento de varios pasos en bucle cerrado.
- Operacion por vision pura (sin DOM ni arbol de accesibilidad), lo que le permite actuar sobre escritorio nativo y paginas web indistintamente.
- Salida zero-CoT orientada a baja latencia (mediana de 111 ms por paso en 0.8B Q4 sobre Apple M5 Max).
- Razonamiento multi-paso en formularios y tareas de escritorio y web, con autocorreccion visual observada en la variante 4B.
- Multilenguaje en idioma de entrada/salida: chino e ingles.
- Compatibilidad anunciada con puntos de conexion compatibles y formatos conversacionales de llama.cpp; no se documenta tool calling generico ni function calling fuera del esquema RIL propio.

## Casos de uso

- Automatizacion de escritorio local en equipos sin GPU dedicada: con Q4_K_M (0,53 GB) y mmproj F16 el agente cabe en cualquier portatil; las acciones RIL de baja latencia permiten bucles de control directo sobre la interfaz del sistema sin servidor externo.
- Agentes GUI para tareas web repetitivas: introduccion de datos en formularios, navegacion entre pestanas y clics en controles a partir de capturas 1280x736, aprovechando la precision de grounding medida (24/24 objetivos con 2,3 px de error mediano).
- Automatizacion de QA de interfaces: el modelo puede recorrer flujos y registrar cada accion en RIL como traza reproducible, lo que sirve como script de regresion visual en pipelines de CI.
- Operacion asistida de aplicaciones de escritorio en macOS, Windows y Linux: la misma politika de acciones sirve para los tres sistemas porque el modelo no depende de conjuntos de selectores propios de cada plataforma.
- Prototipado rapido de agentes de computer use en investigacion: al ser un modelo pequeno y de licencia Apache-2.0, es una opcion para experimentar con politicas de RL y evaluacion en benchmarks GUI sin coste de API.
- Agente de accesibilidad o automatizacion industrial en puestos con perfil bajo de memoria: la variante de 0.99 GB de memoria activa permite ejecutar en hardware embebido o de borde, y la salida restringida reduce el riesgo de acciones no reconocidas.
- Relleno asistido de formularios transaccionales en entornos controlados: el esquema `type!..."">key!return` y `done!` encaja en flujos deterministas donde no se desea texto libre intermedio.

## Benchmarks y rendimiento

Mediciones del autor con vision pura a 1280x736 y cuantizacion de 4 bits sobre Apple M5 Max:

| Modelo | Memoria activa | Mediana de paso | UI grounding (24) | Flujos de formulario (8) | Escritorio full-action (24) | Aim 10 objetivos | Live 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenamiento) | 34,71 GB | 690 ms | no disponible | no disponible | no disponible | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenamiento) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B (post-entrenado) | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B (post-entrenado) | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B (post-entrenado) | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 (autocorreccion visual) |

Datos adicionales del autor para la variante de 0.8B: 24/24 en grounding de botones con error mediano de 2,3 px y 60,8% de progreso en hitos en los 8 episodios de formularios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,73 GB y 2,0 GB segun la combinacion, contando backbone y proyector; Q4_K_M + mmproj F16 ocupa aproximadamente 0,73 GB en disco, y F16 + mmproj F16 unos 1,72 GB. El autor reporta 0,99 GB de memoria activa en Apple M5 Max con cuantizacion de 4 bits.
- GPUs recomendadas: no se especifican modelos concretos; por tamano es ejecutable en cualquier GPU de consumo contemporanea (8 GB o mas son holgados) y en iGPU/NPU con backend compatible con llama.cpp.
- Cabe en GPU de consumo: si, con amplio margen, incluso en equipos sin GPU dedicada al usar residencia en CPU o Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), LM Studio y el daemon `flashcua` (instalado desde github.com/fengye404/flashcua-mlx) que levanta un servidor multimodal en caliente; el repositorio tambien ofrece variantes MLX 4-bit para Apple Silicon.
- Latencia y throughput: mediana de paso de 111 ms para 0.8B, 218 ms para 2B y 322 ms para 4B en Apple M5 Max a 4 bits; el daemon declara acciones atomicas de aproximadamente 150-350 ms sobre GGUF. No se documenta throughput de tokens por segundo.
- Nota de precision: el proyector visual debe mantenerse en F16 para no degradar bordes finos de UI ni texto de 11 px.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-0.8B-GGUF (este) | 752 M | no disponible | 24/24 grounding, 58,3% full-action | Apache-2.0 | GGUF, BF16, MLX 4-bit |
| FlashCUA-Qwen3.5-2B-GGUF | no disponible | no disponible | 24/24 grounding, 83,3% full-action | Apache-2.0 | GGUF, BF16, MLX 4-bit |
| FlashCUA-Qwen3.5-4B-GGUF | no disponible | no disponible | 24/24 grounding, 87,5% full-action | Apache-2.0 | GGUF, BF16, MLX 4-bit |
| Qwen3.5-4B (base sin post-entrenar) | 4 B | no disponible | 58,3% grounding, 37,5% full-action | Apache-2.0 (modelo base) | disponible en Hugging Face |
| Qwen4-35B-A3B (base sin post-entrenar) | no disponible (MoE) | no disponible | requiere 34,71 GB activos; 7/7 en la tarea web live | no disponible | disponible en Hugging Face |

Las variantes de mayor tamano del mismo autor mejoran los flujos de formulario (8/8 en 4B frente a 2/8 en 0.8B) y la tarea web en vivo (5/7 frente a 0/7 en 0.8B), a cambio de 3 veces mas memoria activa y practicamente el triple de latencia por paso. Frente a modelos base sin post-entrenar, el 0.8B obtiene mejor grounding (24/24 frente a 14/24 de Qwen3.5-4B) y mejor resultado full-action (14/24 frente a 9/24) pese a ser cuatro veces menor.

## Limitaciones y advertencias

- Grounding muy fuerte en un solo paso pero debil en tareas largas y abiertas: 2/8 flujos de formulario y 0/7 hitos en la consulta zero-shot a kyfw.12306.cn; para tareas de varios pasos se recomienda la variante 2B o 4B.
- Riesgo de accion erronea sobre la interfaz: el modelo emite clics, arrastres y teclas sobre la pantalla real; en produccion debe envolverse con validacion de estado y un bucle de verificacion posterior, dado que no hay traza de razonamiento que auditar.
- Sesgo de resolucion y de coordenadas: el entrenamiento se hizo a 1280x736 con coordenadas 0..999; otras resoluciones o densidades de pantalla requieren reescalado y pueden degradar la precision.
- Cobertura linguistica limitada a chino e ingles; el resto de idiomas no esta declarado ni evaluado.
- El modelo base Qwen3.5-0.8B incluye etiquetas think en su comportamiento generativo; la post-adaptacion busca eliminarlas, pero el autor no documenta una evaluacion sistematica de fugas de ese formato en produccion.
- Datos no disponibles: contexto maximo documentado, evaluacion de sesgos, tasas de alucinacion en lenguaje natural y throughput. El modelo esta disenado para accion y no para dialogo abierto de alta fidelidad.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y conservacion de avisos; la responsabilidad sobre acciones ejecutadas sobre sistemas reales recae en quien integra el agente.
- El repositorio ocupa 7,3 GB por incluir todas las cuantizaciones; para despliegue en produccion conviene descargar solo el par backbone + mmproj elegido.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante 0.8B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante 0.8B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante 2B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Variante 2B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 4B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante 4B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variante 4B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Repositorio del daemon flashcua: https://github.com/fengye404/flashcua-mlx
