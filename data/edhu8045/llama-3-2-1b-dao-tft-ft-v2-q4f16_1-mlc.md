# edhu8045/Llama-3.2-1B-dao-tft-ft-v2-q4f16_1-MLC

## Resumen
`edhu8045/Llama-3.2-1B-dao-tft-ft-v2-q4f16_1-MLC` es un ajuste fino mediante LoRA de `meta-llama/Llama-3.2-1B-Instruct`, desarrollado por el usuario `edhu8045`, orientado a una tarea muy concreta: convertir el mensaje en lenguaje natural de un jugador de Teamfight Tactics (TFT) en una actualizacion JSON para una aplicacion de seguimiento de partidas ("Dao TFT game tracker").

El modelo se ha entrenado con datos sinteticos (version 1 del dataset) usando el prompt propio de la aplicacion (prompt-v2) y se ha convertido a pesos MLC en cuantizacion `q4f16_1` para su ejecucion en navegador mediante WebLLM. No es un modelo de proposito general: su funcion es la traduccion de lenguaje natural a actualizaciones estructuradas, y la propia aplicacion valida cada salida antes de aplicarla.

Su relevancia es acotada pero ilustrativa: demuestra un flujo completo de especializacion de un modelo pequeno (1B parametros) para una tarea de extraccion estructurada, empaquetado en un formato cuantizado de 0,7 GB apto para inferencia local en el navegador. La configuracion y el tokenizer son los de `mlc-ai/Llama-3.2-1B-Instruct-q4f16_1-MLC`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct) |
| Parametros totales | 1B (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | q4f16_1 (MLC) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | MLC (compilado para MLC-LLM / WebLLM) |

## Arquitectura y entrenamiento
El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1.000 millones de parametros con atencion causal estandar y RoPE. Sobre esa base se ha aplicado un ajuste fino con LoRA (adaptadores de bajo rango) para la tarea de traduccion de mensajes de jugador a JSON de actualizacion del tracker.

Los datos de entrenamiento son sinteticos (data v1) y se generaron con el prompt de la aplicacion (prompt-v2). La model card indica que los ajustes de entrenamiento, la version del dataset y las perdidas estan en el archivo `dao-training.json`, pero no se proporcionan en la informacion disponible detalles sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tras el ajuste, los pesos se convirtieron a `q4f16_1` mediante el flujo de MLC-LLM para su uso con WebLLM. La configuracion y el tokenizer son los de `mlc-ai/Llama-3.2-1B-Instruct-q4f16_1-MLC`.

## Capacidades
- Generacion de texto y salida estructurada en JSON para actualizar un tracker de TFT.
- Traduccion de mensajes en lenguaje natural a actualizaciones de estado de partida (la aplicacion valida cada salida).
- Ejecucion en navegador mediante WebLLM (formato MLC `q4f16_1`).
- Capacidades heredadas del modelo base Llama 3.2 1B Instruct (generacion de texto, razonamiento basico, codigo), aunque el ajuste LoRA esta orientado a la tarea especifica.
- Soporte de tool calling / function calling: no disponible de forma especifica; el modelo produce JSON para la aplicacion, no herramientas generales.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Seguimiento de partidas de TFT en una aplicacion web: el modelo recibe el mensaje del jugador y devuelve un JSON con la actualizacion del tracker; al ejecutarse con WebLLM en el navegador, no requiere backend ni envio de datos a la nube.
- Extraccion de eventos de partida en tiempo real: el jugador describe compras, niveles o composiciones y el modelo los convierte en campos estructurados que la aplicacion valida antes de aplicar.
- Prototipado de asistentes de juego conversacionales con inferencia 100% local: el formato `q4f16_1` (0,7 GB) permite cargar el modelo en el navegador sin GPU dedicada.
- Demostracion de ajuste fino con LoRA sobre un modelo de 1B para tareas de extraccion estructurada: util como referencia para replicar el flujo (datos sinteticos + prompt propio + conversion MLC).
- Integracion en aplicaciones de analisis de partidas con validacion posterior: el modelo actua como capa de traduccion lenguaje natural a JSON y la logica de negocio valida y corrige.
- Educacion y experimentacion con WebLLM: ejemplo de como empaquetar un modelo cuantizado para inferencia en el cliente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 0,7 GB en cuantizacion `q4f16_1`, por lo que cabe en memoria de GPU consumer de gama baja (4-6 GB) y en memoria integrada de portatiles.
- GPU recomendadas: cualquier GPU con soporte WebGPU para WebLLM (integrada o dedicada); para servidor, GPU consumer tipo RTX 3060 o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con WebGPU; el modelo es de 1B en 4 bits.
- Opciones de despliegue: WebLLM (formato MLC), MLC-LLM; otros runtimes no estan documentados para este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| edhu8045/Llama-3.2-1B-dao-tft-ft-v2-q4f16_1-MLC | 1B | no disponible | llama3.2 | MLC q4f16_1 | Ajuste LoRA para tracker de TFT |
| meta-llama/Llama-3.2-1B-Instruct | 1B | no disponible | llama3.2 | safetensors | Modelo base generalista |
| mlc-ai/Llama-3.2-1B-Instruct-q4f16_1-MLC | 1B | no disponible | llama3.2 | MLC q4f16_1 | Version MLC del base, sin ajuste de tarea |
| Llama-3.2-3B-Instruct | 3B | no disponible | llama3.2 | safetensors | Alternativa mayor de la misma familia |

## Limitaciones y advertencias
- Modelo especializado: solo traduce mensajes de jugador a JSON para el tracker; no es una fuente de hechos sobre el juego y la aplicacion debe validar cada salida.
- Riesgo de alucinacion: al ser un ajuste sobre un modelo de 1B con datos sinteticos, puede generar campos o valores incorrectos en el JSON; la validacion en la aplicacion es imprescindible.
- Sesgos conocidos: no disponibles; hereda los del modelo base Llama 3.2 1B Instruct.
- Limitaciones de contexto o idioma: no documentadas en la informacion disponible; el entrenamiento se realizo con datos sinteticos y el prompt de la aplicacion, por lo que el rendimiento fuera de ese dominio no esta garantizado.
- Restricciones de licencia: Llama 3.2 Community License; el uso comercial esta sujeto a los terminos de dicha licencia (LICENSE.txt y USE_POLICY.md).
- Caveat para produccion: el repo no incluye pipeline declarado, no tiene descargas ni likes, y no se documentan evaluaciones; tratar como modelo experimental de nicho.
- El formato MLC `q4f16_1` esta pensado para WebLLM/MLC-LLM; no es directamente compatible con llama.cpp, vLLM u Ollama sin conversion.

## Enlaces
- Hugging Face: https://huggingface.co/edhu8045/Llama-3.2-1B-dao-tft-ft-v2-q4f16_1-MLC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Configuracion y tokenizer de referencia: https://huggingface.co/mlc-ai/Llama-3.2-1B-Instruct-q4f16_1-MLC
- Licencia Llama 3.2: LICENSE.txt y USE_POLICY.md en el repositorio del modelo base
- Archivo de entrenamiento citado en la model card: `dao-training.json` (en el repositorio del modelo)
