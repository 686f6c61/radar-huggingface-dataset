# naiss-se/hemma-inkling-2-mini-v0.6

## Resumen

Hemma Inkling 2 Mini v0.6 es un checkpoint intermedio de ajuste por refuerzo (RL) derivado de Thinking Machines/Inkling-2-Mini, desarrollado por el proyecto Hemma con NAISS y Renaissance Labs. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE y un bucle de tres pasadas fijas (inkling2_loop), especializado en sueco (sv) e ingles (en) mediante post-entrenamiento en el supercomputador Berzelius de la Universidad de Linkoping.

El modelo publica el paso 160 de una configuracion RL de 240 pasos, fusionado sobre el modelo v0.6 DPO. No es un entrenamiento completo ni una version v0.7 (cuyo intento agoto la memoria de GPU antes del primer checkpoint). La evaluacion esta pendiente: no se reclama ninguna mejora de rendimiento ni puntuacion de benchmarks para esta version, y los resultados de v0.5 no deben atribuirse a ella. Su relevancia radica en ser un ejemplo abierto de post-entrenamiento RL (GRPO) sobre un MoE multimodal con expertos cuantizados en NVFP4/MXFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle de tres pasadas fijas (inkling2_loop), transformer multimodal image-text-to-text |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion de servicio probada en vLLM) |
| Tipos de cuantizacion | NVFP4/MXFP8 en expertos congelados; 8-bit (modelopt); exportacion de servicio con pesos no-expertos en dtypes nativos |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo deriva de Thinking Machines/Inkling-2-Mini, una arquitectura MoE multimodal con un bucle fijo de tres pasadas y pesos MTP (multi-token prediction) que se conservan sin cambios. El post-entrenamiento se realizo con adaptadores LoRA solo en atencion (attention-only LoRA) y RL con GRPO, partiendo de un modelo v0.6 DPO. El checkpoint corresponde al paso 160 de 240 pasos configurados.

La exportacion de servicio conserva los expertos MoE congelados en su representacion original NVFP4/MXFP8 y copia los valores de los tensores no-expertos del export fusionado del paso 160 a sus dtypes de servicio originales. En concreto, se copiaron 1.068 tensores no-expertos (incluidos 96 tensores de proyeccion de atencion entrenados), se retuvieron 176 tensores de expertos congelados y se convirtieron 208 tensores no-expertos a dtypes nativos de servicio. No se realizo una nueva cuantizacion de los pesos de atencion entrenados. El archivo `checkpoint_provenance.json` registra los nombres de esos tensores. El export de entrenamiento completo uso BF16/FP32; esta es una exportacion de servicio, no una copia byte a byte del export BF16.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Entrada de imagen (pipeline image-text-to-text), aunque la calificacion de las salidas y de las entradas de imagen esta pendiente para esta version.
- Razonamiento con parser especifico (`--reasoning-parser inkling` en vLLM).
- Decodificacion especulativa mediante pesos MTP conservados del modelo base (no cualificada aun para esta version).
- Post-entrenamiento orientado a preferencias (DPO + RL/GRPO).
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional en sueco: el modelo esta post-entrenado especificamente para sueco y soporta conversaciones multi-turno con hasta 8192 tokens de contexto, adecuado para atencion al cliente o asistentes internos en organizaciones suecas.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede emplearse para extraccion de informacion de capturas, formularios o graficos, aunque conviene validar las salidas antes de produccion dado que la evaluacion esta pendiente.
- Investigacion en post-entrenamiento RL: sirve como referencia reproducible de un flujo GRPO con LoRA solo en atencion sobre un MoE multimodal, con procedencia de tensores documentada.
- Experimentacion con cuantizacion NVFP4/MXFP8: el export mantiene expertos en precision reducida, util para estudiar el impacto de la cuantizacion de expertos en calidad y latencia.
- Despliegue en vLLM: la configuracion de carga probada (`vllm serve ... --reasoning-parser inkling --max-model-len 8192`) permite integrarlo en infraestructura de inferencia existente sin cambios de codigo.
- Evaluacion comparativa de checkpoints intermedios: util para equipos que quieran medir la evolucion entre pasos RL (v0.5, v0.6) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion esta pendiente y que no se reclama ninguna puntuacion ni mejora para esta version; los resultados de v0.5 no deben atribuirse a este checkpoint.

## Requisitos de hardware

- Tamano del repositorio: 20.2 GB, lo que da una cota inferior del almacenamiento necesario para los pesos en el formato de servicio.
- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del repo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible. El entrenamiento se realizo en el supercomputador Berzelius (NAISS); el intento v0.7 agoto memoria de GPU antes del primer checkpoint, lo que sugiere requisitos de memoria elevados en entrenamiento.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.35.0rc1.dev292+ge7aed8301, con configuracion de carga probada (`--reasoning-parser inkling --max-model-len 8192`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hemma Inkling 2 Mini v0.6 | no disponible | 8192 | Apache 2.0 | Hugging Face (naiss-se) | Checkpoint RL intermedio, evaluacion pendiente |
| Thinking Machines Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | Hugging Face (thinkingmachines) | Modelo base original; arquitectura y limitaciones en su card |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

## Limitaciones y advertencias

- Checkpoint intermedio: paso 160 de 240 pasos RL configurados; no es un modelo finalizado ni una version v0.7.
- Evaluacion pendiente: la carga correcta en vLLM solo demuestra capacidad de carga, no calidad; las salidas generadas, las entradas de imagen y la decodificacion especulativa no estan cualificadas.
- No atribuir resultados de v0.5 a esta version.
- Exportacion de servicio no byte a byte: la restauracion de expertos cuantizados y la conversion de dtypes implican diferencias respecto al export BF16 de entrenamiento.
- Cobertura linguistica limitada a sueco e ingles.
- Contexto maximo probado de 8192 tokens.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a modelos de lenguaje sin evaluacion publicada.
- Licencia Apache 2.0, compatible con uso comercial, sujeta a la licencia del modelo base upstream.
- No se documenta soporte de tool calling ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
