# fengye404/FlashCUA-Qwen3.5-2B-GGUF

## Resumen

FlashCUA-Qwen3.5-2B-GGUF es un modelo de lenguaje y vision especializado en control de interfaz grafica (GUI). Se trata de un post-entrenamiento de `Qwen/Qwen3.5-2B` realizado por el autor `fengye404` sobre el dataset `fengye404/FlashCUA-GUI-RIL-Dataset`, que contiene 16.879 transiciones SFT auditadas visualmente a 1280x736 y 8.706 prompts de RL online verificables, con 29.417 capturas de pantalla repartidas entre macOS, Windows, Linux y UIs web.

El modelo sigue el enfoque de un operador puro por vision: a partir de una captura de pantalla emite comandos de accion en el lenguaje reducido FlashCUA (click!, double!, right!, move!, drag!, scroll!, type!, key!, noop!, done!, fail!) en coordenadas unificadas de 0 a 999, sin cadena de razonamiento. Esto lo hace adecuado para bucles de control local con latencia de milisegundos a un paso, ejecutando directamente acciones sobre el sistema operativo.

Su relevancia actual radica en que ofrece un agente GUI local y compacto (modelo de 1.881.825.088 parametros) distribuido en GGUF multiplataforma para llama.cpp, LM Studio o el daemon flashcua, con licencia Apache 2.0 y soporte bilingue chino-ingles. Representa la variante de 2B de una matriz de tres tamanos (0.8B, 2B y 4B) publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (imagen-texto a texto), derivada de Qwen3.5-2B; incluye torre de vision (mmproj) separada e inyectada en llama.cpp |
| Parametros totales | 1.881.825.088 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.096 tokens en el ejemplo ofrecido con llama-mtmd-cli; la longitud maxima nominal no esta detallada, no disponible como dato oficial |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M y Q4_K_M para el backbone; el proyector `mmproj-FlashCUA-Qwen3.5-2B-F16.gguf` se distribuye solo en F16 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj separado para la torre de vision |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un modelo de lenguaje de arquitectura transformer, y le anade una torre de vision propia del pipeline multimodal de Qwen3.5 que se distribuye como archivo `mmproj` independiente en precision F16. En inferencia genera texto estructurado con comandos como `click!`, `type!"...">key!return`, `scroll!`, `done!` o `fail!`, empleando coordenadas normalizadas en el rango 0..999 para que el daemon mapee directamente sobre resoluciones como 1280x736. El autor describe el enfoque como "zero-CoT Reduced Instruction Language", es decir, sin traza de razonamiento intermedia, lo que minimiza tokens generados por paso.

El entrenamiento se realizo en dos fases sobre `fengye404/FlashCUA-GUI-RIL-Dataset`: 16.879 transiciones SFT auditadas visualmente a 1280x736 (sin solapamiento con el holdout) y 8.706 prompts de RL online verificables, cubriendo 29.417 capturas de pantalla y acciones RIL completas en macOS, Windows, Linux y UIs web. No se especifica en la model card el numero total de tokens de entrenamiento, ni si hubo fases adicionales de RLHF o DPO fuera del RL verificable mencionado. El proyector de vision se mantiene en F16 a proposito para no difuminar bordes finos de UI y texto de 11 px.

## Capacidades

- Generacion de texto multimodal: produce respuestas de texto (conversacional) a partir de una imagen de pantalla y una instruccion en lenguaje natural, en chino o en ingles.
- Control puro por vision de interfaces graficas: opera la pantalla emitiendo acciones `click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!` y `fail!` en coordenadas unificadas 0..999.
- Acciones compuestas: soporta cadenas como `type!"..."` seguido de `key!return`.
- Grounding de controles UI: identifica y localiza botones, campos e iconos; el autor reporta 24/24 objetivos resueltos con error mediano de 1,7 px en tareas de una sola accion.
- Flujos multi-paso en bucle cerrado: ejecuta secuencias de varios pasos con re-observacion de pantalla entre acciones.
- Clic continuo "Aim": responde a instrucciones repetidas de apuntado (10/10 objetivos en 2,34 s en Apple M5 Max).
- Soporte de function calling / tool calling: no se indica en la informacion disponible como capacidad generica; el mecanismo de accion es el lenguaje reducido propio del modelo.

## Casos de uso

- Automatizacion de escritorio local para usuarios finales: el daemon flashcua ejecuta tareas como rellenar formularios o pulsar botones concretos en Windows, Linux o macOS usando solo la captura de pantalla como entrada, adecuado gracias a la latencia de milisegundos por paso.
- RPA ligero sin APIs: cuando la aplicacion objetivo no expone API, el modelo identifica el control por vision y ejecuta click o type en un entorno aislado; el tamano de 2B permite ejecutarlo en el propio portatil.
- Bots de hojas de calculo o back-office: combinando `type!` y `key!return` sobre filas consecutivas, automatiza introduccion repetitiva de datos en el mismo formulario.
- Test de UIs propias en integracion continua: tras un despliegue en entorno de staging, un script lanza el modelo contra una captura 1280x736 para verificar que botones y etiquetas siguen en el sitio esperado (grounding 24/24 reportado en el conjunto de evaluacion del autor).
- Accesibilidad: permite a interfaces controladas por voz o por texto convertirse en acciones sobre el escritorio, usando prompts en ingles o chino y releyendo la pantalla tras cada paso.
- Agentes de navegacion web sencillos: se aplica a flujos con varios pasos en sitios concretos (el autor documenta una prueba zero-shot sobre kyfw.12306.cn con 2/7 hitos alcanzados), adecuado para demos o prototipos de agentes sobre sitios con UIs estables.
- Experimentacion en investigacion: base para estudiar VLM de 2B especializados en control de GUI, con licencia Apache 2.0 y pesos GGUF comparables en calidad y velocidad entre precisiones.

## Benchmarks y rendimiento

Los datos reportados por el autor corresponden a vision pura a 1280x736 y 4-bit en Apple M5 Max, sobre el conjunto de evaluacion propio. La fila de este modelo es `FlashCUA-2B`.

| Modelo | Memoria activa | Mediana por paso | Grounding UI (24) | Flujos de formulario (8) | Escritorio full-action (24) | Aim 10 objetivos | 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | — | — | — | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B (este modelo) | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 (auto-correccion visual) |

Notas: la fila de 2B presenta el dato "24/24, 1,7 px de error mediano" en la seccion de rendimiento del autor; los flujos de formulario de 2B (2/8, 50,0% de progreso por hitos) son iguales a los de 0.8B y muy inferiores a 4B (8/8). No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- Tamanos de archivo del repo GGUF de 2B: Q4_K_M 1,29 GB, Q5_K_M 1,42 GB, Q8_0 2,01 GB, F16 3,78 GB, mas `mmproj-FlashCUA-Qwen3.5-2B-F16.gguf` de 0,67 GB obligatorio.
- VRAM/RAM estimada en inferencia: unos 2,45 GB activos con cuantizacion 4-bit segun la medicion del autor en Apple M5 Max; aproximadamente 3 a 4 GB con Q8_0 o F16 y el proyector incluidos.
- Cabe en GPU de consumo: si; por tamano encaja en tarjetas de 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090 sobran recursos). Tambien funciona en CPU (llama.cpp) y en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), LM Studio y el daemon flashcua instalable con `pip install git+https://github.com/fengye404/flashcua-mlx.git`.
- Latencia y throughput: 219 ms por paso en Apple M5 Max con 4-bit; la flecha "~150-350 ms" se indica para una accion atomica en el daemon. No hay datos de vLLM o TGI (el formato GGUF no es compatible con vLLM con esta arquitectura multimodal tal como se describe).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Rendimiento (según autor) | Licencia |
|---|---|---|---|---|---|
| FlashCUA-2B (este) | 1,88 B | 4.096 en ejemplo | VLM GUI RIL zero-CoT | 20/24 escritorio; 24/24 grounding | Apache 2.0 |
| FlashCUA-0.8B | no disponible en detalle | no disponible | Igual familia | 14/24 escritorio; 24/24 grounding | Apache 2.0 |
| FlashCUA-4B | no disponible en detalle | no disponible | Igual familia | 21/24 escritorio; flujos 8/8 | Apache 2.0 |
| Qwen3.5-4B (base sin post-entrenar) | no disponible en detalle | no disponible | VLM generalista | 9/24 escritorio; 14/24 grounding | Apache 2.0 (segun base) |
| Qwen4-35B-A3B (sin post-entrenar) | MoE (activos no disponibles) | no disponible | VLM generalista | 7/7 en 12306.cn; ~690 ms/paso | no disponible |

La comparativa interna de la familia FlashCUA muestra que 2B es el punto medio: igual grounding que 0.8B y mejor escritorio (20/24 frente a 14/24), pero peor que 4B en flujos multi-paso (2/8 frente a 8/8) y en auto-correccion zero-shot.

## Limitaciones y advertencias

- Orientado a un lenguaje de accion especifico (RIL FlashCUA); las respuestas fuera de las acciones esperadas pueden degradarse o ser invalidas para el daemon.
- Coordenadas unificadas 0..999: la precision depende de la resolucion de captura; el autor destaca solo 1280x736, y se recomienda mantener el proyector en F16 para no perder texto de 11 px.
- Rendimiento flojo en flujos multi-paso: 2/8 en formularios y 2/7 en la prueba live 12306.cn, por lo que no es adecuado para automatizaciones largas sin supervision.
- Idiomas limitados a chino e ingles; prompts en castellano no estan soportados oficialmente.
- Riesgo de alucinacion de controles y de acciones erróneas sobre el escritorio: no hay proteccion integrada, conviene ejecutarlo en entornos aislados o con confirmacion humana en acciones irreversibles (type!, key!).
- Riesgo de prompt injection desde contenido visible en pantalla (paginas web, correos), que el modelo puede interpretar como instrucciones; no indica defensas en la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero se respeta la obligacion de atribucion; el dataset de entrenamiento se rige por su propia licencia, no detallada en la informacion proporcionada.
- La evaluacion procede del propio autor y de un conjunto reducido (24 tareas); no equivalen a benchmarks independientes.
- Fecha del repo y posible falta de madurez: creado el 26 de diciembre de 2026, con 0 likes y solo 1.934 descargas, y sin revisiones comunitarias.

## Enlaces

- Repo GGUF (este modelo): https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Version 2B BF16: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Version 2B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Version 0.8B (BF16, MLX, GGUF): https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Version 4B (BF16, MLX, GGUF): https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit , https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Daemon flashcua: https://github.com/fengye404/flashcua-mlx
