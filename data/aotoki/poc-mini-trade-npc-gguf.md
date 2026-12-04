# aotoki/poc-mini-trade-npc-GGUF

## Resumen

PoC Mini Trade NPC es un modelo de lenguaje especializado en dar voz a un NPC mercader dentro de un videojuego de comercio. Lo desarrolla el usuario aotoki como prueba de concepto y parte de un ajuste fino (LoRA) sobre `google/gemma-3-270m-it`, el modelo instructivo de 270 millones de parámetros de la familia Gemma 3 de Google. Su función no es decidir nada del juego, sino interpretar lo que dice el jugador en chino tradicional (zh-TW) y redactar la respuesta del mercader con los datos que el motor del juego le entrega.

La relevancia del modelo está en su planteamiento arquitectónico: separa la lógica del juego del lenguaje natural. En cada turno el modelo hace dos llamadas, una de extracción (intención, actitud, oferta, tema y sujeto de la conversación) y otra de redacción (frase final con huecos para precios, objetos y nombres). El juego resuelve precios, amistad y acciones; el modelo solo pone las palabras y tiene prohibido escribir cifras o monedas por su cuenta.

Con 268 millones de parámetros y una ventana de contexto de 512 tokens durante el entrenamiento, es un modelo pensado para ejecutarse en CPU o directamente en el navegador mediante wllama. Se distribuye en GGUF Q8_0 (1,2 GB de repositorio) bajo licencia Gemma, lo que lo convierte en una pieza viable para prototipos de NPC conversacionales sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3 270M instruct) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `poc-mini-trade-npc.Q8_0.gguf`) |
| Idiomas soportados | Chino tradicional (zh-TW) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |
| Metodo de ajuste | LoRA r16, alpha 32, dropout 0, sobre todas las proyecciones de atencion y MLP, fusionado en el modelo base |
| Dataset de entrenamiento | aotoki/poc-mini-trade-game-dataset (split train: 3.232 turnos rebalanceados a 5.662 ejemplos) |
| Hardware de entrenamiento | Google Colab, NVIDIA T4, unos 11 minutos |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Gemma 3 270M en su variante instructiva. El ajuste se realizo con LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP, con dropout 0, y posteriormente se fusiono en los pesos base. El entrenamiento se hizo en Unsloth (version 2026.11.13) con Transformers 5.17.0, TRL 1.15.0 y PEFT 0.21.2, sobre PyTorch 2.14.1 con CUDA 13.0 y Python 3.13.

Los datos proceden del split `train` del dataset `aotoki/poc-mini-trade-game-dataset`: 3.232 turnos rebalanceados a 5.662 ejemplos (2.929 de extraccion y 2.733 de redaccion). Un detalle metodologico destacable es que las monedas de los prompts de entrenamiento son 10 distintas, mientras que validacion y test usan 3 monedas que el modelo nunca ve, lo que prueba la generalizacion del esquema de huecos. La programacion fue de 3 epocas, batch 8, learning rate 2e-4 con coseno y 5% de warmup, AdamW de 8 bits, weight decay 0.001, semilla 3407 y longitud maxima 512. La perdida se calculo solo sobre el turno del modelo (`train_on_responses_only`). La seleccion de checkpoint se hizo puntuando las epocas 1 a 3 sobre validacion con metricas de extraccion y una comprobacion ciega de coherencia de las respuestas, y se exporto la epoca 3, fusionada y convertida a GGUF Q8_0 con llama.cpp (build 12722).

## Capacidades

- Extraccion estructurada de intencion del jugador: devuelve JSON con `intent`, `attitude`, `offer`, `topic`, `subject` y una nota breve.
- Redaccion de respuestas de NPC con huecos (`{price}`, `{offer}`, `{currency}`, `{item}`, `{person1}`, `{place1}`) que el motor del juego rellena despues.
- Salida JSON validada por esquema por turno, generado con `lib/npc_schema.rb` y pasado como `response_format`.
- Restriccion de escritura: el esquema de redaccion solo admite ideogramas CJK, puntuacion china, los huecos del turno y un espacio junto a un hueco numerico, de modo que el modelo no puede escribir cifras ni caracteres de otros alfabetos.
- Conversacion multi-turno con historial corto construido a partir de las notas de turnos anteriores.
- Reutilizacion de cache KV: ambos prompts comparten las secciones `# World` y `# NPC`.
- Ejecucion en CPU o en navegador (wllama), sin GPU.
- Capacidades de razonamiento general, codigo o vision: no disponibles en este ajuste; el modelo esta especializado exclusivamente en el rol de mercader.

## Casos de uso

- Prototipo de NPC mercader en un juego de comercio: el modelo interpreta la frase del jugador y redacta la respuesta del tendero, mientras el motor decide precios y amistad. Es adecuado porque su tamano permite iterar rapido y su contrato JSON evita que invente cifras.
- Demo jugable en navegador: al ejecutarse con wllama sobre el GGUF Q8_0, permite distribuir una prueba del NPC sin backend ni GPU, util para validar el diseno de dialogo con usuarios.
- Generacion de variantes de dialogo en pruebas de localizacion: el modelo produce frases con huecos que el equipo puede rellenar con distintas monedas e items para comprobar como suena el texto en zh-TW.
- Extraccion de intencion para telemetria de juego: las llamadas de extraccion devuelven un JSON con intencion, actitud y oferta que se puede registrar para analizar como negocian los jugadores.
- Base para ajustes finos de otros NPC: el esquema de dos llamadas (extraer y redactar) y el codigo de `lib/npc_schema.rb` sirven de plantilla para personajes con otras reglas, reentrenando sobre un dataset propio.
- Pruebas de integracion de llama.cpp en pipelines de CI: al ser un GGUF pequeno con `--jinja`, se puede levantar un `llama-server` en un contenedor ligero para tests de contrato de la API del juego.
- Evaluacion de robustez de esquemas JSON: el modelo sirve como banco de pruebas para verificar que un `response_format` estricto impide fugas de formato en modelos pequenos.

## Benchmarks y rendimiento

Evaluacion sobre el split `test` (405 turnos), con monedas no vistas en entrenamiento y respuestas restringidas por los esquemas por turno. Los intervalos entre corchetes son intervalos de Wilson al 95%.

| Llamada | Metrica | Resultado |
|---|---|---|
| Extract | JSON valido | 405/405 |
| Extract | Intencion, actitud y oferta coinciden | 0,938 [0,910, 0,958] |
| Extract | Intencion / actitud / oferta | no disponible (la informacion proporcionada corta la tabla) |
| Render | Metricas de coherencia y formato | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este ajuste.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa aproximadamente 1,2 GB, por lo que cabe en cualquier GPU consumer con al menos 2 GB libres; tambien funciona en CPU.
- GPU recomendadas: no requiere GPU. Para entrenamiento se uso una NVIDIA T4 en Google Colab (unos 11 minutos). Para inferencia basta CPU moderna o una GPU integrada.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (RTX 3050, GTX 1650, integradas con suficiente memoria compartida).
- Despliegue: llama.cpp con `llama-server -m poc-mini-trade-npc.Q8_0.gguf --port 8080 --jinja`; tambien wllama para navegador. Otros runners compatibles con GGUF (Ollama, llama-cpp-python) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| PoC Mini Trade NPC | 268 M | 512 (entrenamiento) | zh-TW | Gemma Terms of Use | GGUF Q8_0 | NPC mercader con extraccion y redaccion JSON |
| google/gemma-3-270m-it | 270 M | no disponible | multilingue | Gemma Terms of Use | safetensors, GGUF | Modelo instructivo general |
| Modelos de NPC especializados comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros ajustes de NPC en la informacion proporcionada.

## Limitaciones y advertencias

- Es una prueba de concepto: el autor la presenta explicitamente como PoC, no como modelo listo para produccion.
- Solo entiende y genera chino tradicional (zh-TW); no hay soporte documentado de otros idiomas.
- La longitud de contexto de entrenamiento es de 512 tokens, lo que limita el historial y los prompts largos.
- El modelo no debe decidir acciones, precios ni cambios de amistad: cualquier uso que le delegue esas decisiones rompe el contrato de diseno.
- Riesgo de alucinacion mitigado por el esquema, pero no eliminado: si el esquema se relaja, el modelo puede escribir cifras o nombres no registrados.
- Dependencia de la version: la release mantiene prompts y formato de la version del 2026-11-30; un juego construido para la version del 2026-11-26 solo funciona fijado a la revision `337abc0`.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a esas condiciones, que deben revisarse antes de integrar el modelo en un producto.
- No se han publicado datos de sesgos, latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aotoki/poc-mini-trade-npc-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Pesos base usados para el ajuste: https://huggingface.co/unsloth/gemma-3-270m-it
- Dataset de entrenamiento: https://huggingface.co/datasets/aotoki/poc-mini-trade-game-dataset
- Contrato de llamadas del NPC: https://github.com/elct9620/poc-mini-trade-game-dataset/blob/main/docs/features/npc-calls.md
- Esquemas de respuesta: https://github.com/elct9620/poc-mini-trade-game-dataset/blob/main/lib/npc_schema.rb
- wllama (ejecucion en navegador): https://github.com/ngxson/wllama
- Licencia Gemma: https://ai.google.dev/gemma/terms
