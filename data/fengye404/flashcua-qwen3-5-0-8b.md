# fengye404/FlashCUA-Qwen3.5-0.8B

## Resumen

FlashCUA-Qwen3.5-0.8B es un modelo vision-language compacto (873,4 millones de parametros) orientado a operar interfaces graficas de escritorio mediante vision pura, desarrollado por el usuario fengye404 como un post-entrenamiento de Qwen/Qwen3.5-0.8B. Resuelve un problema muy concreto: convertir una captura de pantalla en una accion de raton o teclado ejecutable, sin cadena de razonamiento intermedia, mediante el lenguaje reducido propietario FlashCUA (RIL) con comandos como `«click!X,Y»`, `«type!"..."»`, `«noop!»` o `«done!"..."»` y coordenadas normalizadas en el rango 0..999.

El modelo se ha ajustado sobre el dataset fengye404/FlashCUA-GUI-RIL-Dataset, compuesto por 10.360 transiciones SFT de 1280x736 auditadas visualmente y 5.160 prompts de RL en linea verificables, repartidos sobre 9.479 capturas unicas. Su relevancia actual esta en que demuestra que un modelo sub-1B puede alcanzar un 91,7% de acierto en localizacion de elementos de interfaz (22/24 objetivos, error mediano de 1,5 px) con una latencia de 112 ms por paso en Apple M5 Max con cuantizacion de 4 bits, lo que abre la puerta a agentes GUI locales y de bajo coste en macOS, Windows y Linux.

La ficha se publica el 26 de diciembre de 2026, con licencia Apache 2.0, pesos en safetensors bfloat16 y soporte de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer multimodal (Qwen3.5, clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; versiones GGUF Q4_K_M, Q5_K_M, Q8_0 y F16 con mmproj; MLX 4-bit en repositorio separado |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), preservando pesos nativos `mtp.*` |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de 873 millones de parametros que recibe imagen y texto y genera texto. El ajuste se realiza en dos fases segun la model card: una primera fase de SFT sobre 10.360 transiciones auditadas visualmente a resolucion 1280x736, y una segunda fase de RL en linea denominada DR-GRPO con 5.160 prompts verificables. Todo el conjunto se normaliza al 100% en coordenadas 0..999, sin solapamiento lexical ni de layout con el conjunto de evaluacion (incluido `12306.cn`).

La innovacion tecnica principal es el uso de un lenguaje reducido (Reduced Instruction Language, RIL) con CoT cero: el asistente se prellena en inferencia con etiquetas think vacias seguidas de `«` y se detiene al emitir `»`, de modo que no produce razonamiento intermedio y devuelve una unica instruccion ejecutable. La model card senala explicitamente que mezclar coordenadas normalizadas 0..999 con coordenadas de pixel brutas 0..1279x735 en un modelo sub-1B provoca interferencia de escala entre variantes de prompt, por lo que se unifico todo el pipeline (grounding de un paso, Aim Arena y flujos multi-turno con estado) a la escala normalizada.

## Capacidades

- Generacion de acciones GUI en un solo paso a partir de una captura de pantalla: clic, escritura de texto, no-op y finalizacion.
- Localizacion precisa de elementos de interfaz (grounding) con coordenadas normalizadas 0..999 y error mediano de 1,5 px en la evaluacion del autor.
- Flujos GUI de multiples pasos en bucle cerrado con 5 a 8 etapas, con autocorreccion visual en la variante de 4B.
- Clic reflexivo continuo sobre 10 objetivos (Aim Arena) en 1,81 s con 8/10 aciertos en la variante de 0.8B.
- Vision pura: no depende de arbol de accesibilidad ni de DOM, solo de la imagen de pantalla.
- Multilingue limitado a chino e ingles, tanto en instrucciones como en texto tecleado.
- Salida restringida a comandos RIL, sin cadena de razonamiento (se fuerzan etiquetas think vacias y se corta en `»`).
- Integracion con `transformers` mediante `AutoProcessor` y `Qwen3_5ForConditionalGeneration`.

## Casos de uso

- Automatizacion de escritorio multiplataforma: el modelo recibe una captura 1280x736 y devuelve un comando `«click!X,Y»` o `«type!"..."»` ejecutable por un driver de raton y teclado; su latencia de 112 ms por paso lo hace viable para bucles de control en tiempo real en macOS, Windows y Linux.
- Agentes GUI locales con requisitos de privacidad: al ejecutarse integramente en el equipo (aproximadamente 1 GB en 4 bits) no envia capturas de pantalla a servicios externos, lo que resulta adecuado en entornos con datos sensibles.
- Rellenado de formularios y tareas administrativas repetitivas: el modelo localiza campos y botones por vision y emite la secuencia de clics y tecleo, evitando depender de selectores DOM o APIs de accesibilidad fragiles.
- Pruebas de regresion de interfaces: en un pipeline de CI/CD, un script puede capturar la ventana de la aplicacion y pedir al modelo el siguiente clic o la confirmacion de un dialogo, con coste de inferencia minimo en hardware consumer.
- Automatizacion de tareas sobre paginas web en chino: el modelo se ha entrenado sin solapamiento con `12306.cn` y en la evaluacion zero-shot alcanza 1/7 hitos en 12 pasos, por lo que sirve como base para experimentar con sitios de alta densidad de texto en chino.
- Orquestacion jerarquica con un modelo mayor: la variante de 0.8B puede actuar como ejecutor de bajo coste que traduce instrucciones en un solo comando RIL emitidas por un modelo mas grande, reduciendo el tiempo y el consumo del bucle de control.
- Investigacion en RL para agentes GUI: los pesos post-entrenados y el lanzamiento de prompts de RL verificables permiten comparar SFT frente a DR-GRPO en tareas de grounding y flujos multi-paso con una linea base reproducible.

## Benchmarks y rendimiento

Evaluacion publicada por el autor, vision pura a 1280x736, cuantizacion de 4 bits, en Apple M5 Max:

| Modelo | Memoria activa | Paso mediano | Grounding UI (24) | Flujos 5-8 pasos (8) | Aim 10 objetivos | Live 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | no disponible | no disponible | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B (este modelo) | 0,99 GB | 112 ms | 22/24 (91,7%) | 0/8 | 1,31 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 219 ms | 23/24 (95,8%) | 4/8 | 2,31 s (10/10) | 3/7 |
| FlashCUA-4B | 3,03 GB | 319 ms | 24/24 (100%) | 8/8 (100%) | 3,35 s (10/10) | 3/7 |

Cifras adicionales informadas en texto por el autor: en la variante de 0.8B, error mediano de 1,5 px en el grounding de 24 objetivos; 4/8 episodios completados con un 74,6% de progreso en hitos en flujos cerrados de multiples pasos; y 1,81 s en el clic reflexivo continuo sobre 10 objetivos (8/10). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks academicos de proposito general en la informacion disponible. Todos los numeros provienen de la model card del autor y no de una evaluacion independiente.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,0 GB en cuantizacion de 4 bits (0,99 GB activos medidos en Apple M5 Max); el repositorio BF16 ocupa 1,8 GB en disco, lo que sugiere del orden de 2 a 2,5 GB de memoria en BF16 para pesos y activaciones.
- GPU recomendadas: funciona en Apple Silicon (medicion oficial en Apple M5 Max); en NVIDIA, cualquier GPU con al menos 2 GB de VRAM para BF16 o 1 GB para GGUF Q4 cubre la inferencia; no se han publicado mediciones especificas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en tarjetas de gama baja y media (GTX 1660, RTX 3050 o superiores) y en portatiles con GPU integrada o memoria unificada.
- Opciones de despliegue: `transformers` con BF16 safetensors (segun el quickstart); GGUF en repositorio separado fengye404/FlashCUA-Qwen3.5-0.8B-GGUF con cuantizaciones Q4_K_M, Q5_K_M, Q8_0 y F16 junto a `mmproj`, compatible con llama.cpp; MLX 4-bit en fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit para Apple Silicon. No se menciona vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 112 ms por paso como mediana en 4 bits sobre Apple M5 Max; no se han publicado cifras de tokens por segundo ni de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding UI (24) | Memoria activa (4-bit) | Paso mediano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| FlashCUA-Qwen3.5-0.8B (este) | 873,4 M | no disponible | 22/24 (91,7%) | 0,99 GB | 112 ms | Apache 2.0 | HF (BF16, GGUF, MLX 4-bit) |
| FlashCUA-Qwen3.5-2B | no disponible | no disponible | 23/24 (95,8%) | 2,45 GB | 219 ms | no disponible | HF (BF16, GGUF, MLX 4-bit) |
| FlashCUA-Qwen3.5-4B | no disponible | no disponible | 24/24 (100%) | 3,03 GB | 319 ms | no disponible | HF (BF16, GGUF, MLX 4-bit) |
| Qwen3.5-4B (base sin post-entrenar) | no disponible | no disponible | 14/24 (58,3%) | 3,03 GB | 388 ms | no disponible | HF |
| Qwen4-35B-A3B (sin post-entrenar) | no disponible | no disponible | no disponible | 34,71 GB | 690 ms | no disponible | HF |

La comparativa muestra que la variante de 0.8B supera en grounding UI a un modelo base de 4B sin post-entrenar (91,7% frente a 58,3%) con un tercio de la memoria activa y una latencia tres veces menor. La contrapartida es que no completa ningun flujo multi-paso (0/8) ni resuelve la tarea zero-shot en `12306.cn`, donde la variante de 4B obtiene 8/8 y 3/7 respectivamente. Las licencias de los modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad multi-paso muy limitada en la variante de 0.8B: 0/8 en flujos de 5 a 8 pasos; para tareas encadenadas conviene usar las variantes de 2B o 4B.
- Resolucion restringida a capturas de 1280x736 y coordenadas normalizadas 0..999; mezclar escalas de coordenadas en el prompt degrada el rendimiento segun la propia model card.
- Cero razonamiento: el modelo emite un unico comando RIL y se corta en `»`; no sirve para tareas que requieran planificacion explicita ni para dialogos generales.
- Rendimiento zero-shot pobre en sitios web reales: 0/7 hitos en `12306.cn`, por lo que su uso en produccion requiere fine-tuning con datos del dominio objetivo.
- Idiomas limitados a chino e ingles; no se ha validado el comportamiento en castellano.
- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinacion en coordenadas y en el texto tecleado: un clic mal localizado puede ejecutar acciones destructivas, por lo que se recomienda validacion humana o limites de accion antes de operar en entornos de produccion.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no se detalla el licenciamiento de los datos de entrenamiento ni de las capturas de pantalla procedentes de sitios de terceros, lo que conviene revisar antes de desplegar.
- Modelo recien publicado (26 de diciembre de 2026), con 0 descargas y 0 likes en el Hub y sin evaluacion independiente; todas las metricas provienen del autor.
- La model card menciona un estado de evaluacion parcial en su ultima nota tecnica sobre unificacion de escala de coordenadas, por lo que la metodologia completa puede no estar documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante 2B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Variante 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Repositorio GGUF de 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
