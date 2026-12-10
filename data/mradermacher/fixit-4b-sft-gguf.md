# mradermacher/fixit-4b-sft-GGUF

## Resumen

fixit-4b-sft-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo fixit-4b-sft, publicado por el usuario mradermacher en Hugging Face. El repositorio no contiene un modelo original, sino una conversion y cuantizacion del checkpoint base alojado en SGIHACK/fixit-4b-sft, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

El modelo base tiene 4.000 millones de parametros (segun el nombre del repositorio y del checkpoint de origen) y fue sometido a un proceso de fine-tuning supervisado (SFT, por sus siglas en ingles). La model card del repositorio de cuantizaciones es puramente tecnica y no aporta informacion sobre arquitectura, datos de entrenamiento, idiomas, licencia ni capacidades, por lo que la mayoria de especificaciones quedan como no disponibles.

La relevancia de este repositorio es practica: ofrece variantes cuantizadas en multiples precisiones (desde Q2_K hasta F16, incluyendo IQ4_XS y Q8_0) que permiten desplegar el modelo en GPU de consumo o incluso en CPU, reduciendo el peso desde los aproximadamente 8 GB en F16 hasta cerca de 1,5-2 GB en las cuantizaciones mas agresivas. Es util para quien quiera evaluar el modelo base sin necesidad de infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (inferido del nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato Hugging Face (convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre del checkpoint de origen (fixit-4b-sft) indica un modelo de 4.000 millones de parametros que ha pasado por un proceso de fine-tuning supervisado (SFT), pero se desconoce la arquitectura concreta (transformer denso, MoE, hibrida, etc.), el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas posteriores de RLHF o DPO.

La unica informacion tecnica disponible proviene de los metadatos de la cuantizacion: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que la conversion se realizo con la herramienta de cuantizacion de llama.cpp a partir de pesos en formato Hugging Face, con cuantizacion de tensores de salida activada. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se detalla en la model card.
- Fine-tuning supervisado: el sufijo SFT sugiere ajuste para seguir instrucciones, si bien no se especifica el dominio ni el formato de las instrucciones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion local de modelos de 4B: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en una GPU de consumo con 8 GB de VRAM para probar su calidad frente a otros modelos del mismo tamano antes de comprometerse con un despliegue mayor.
- Prototipado rapido en portatil: la variante Q2_K o IQ4_XS permite cargar el modelo en CPU con llama.cpp o Ollama, ideal para experimentar con prompts y flujos de generacion sin infraestructura dedicada.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_S y Q4_K_S reducen el peso a aproximadamente 2-2,5 GB, lo que facilita su integracion en contenedores o dispositivos edge con recursos restringidos.
- Generacion de texto por lotes en CPU: al no requerir GPU, la variante Q8_0 puede usarse en servidores sin acelerador para tareas de generacion offline donde la latencia no es critica.
- Base para fine-tuning posterior: al estar disponible el checkpoint original en SGIHACK/fixit-4b-sft, se puede partir de el para ajustes especificos de dominio y luego cuantizar el resultado con el mismo pipeline.
- Comparativa de cuantizaciones: el repositorio incluye doce variantes, lo que permite medir el impacto de la cuantizacion en la calidad de salida para un mismo modelo y elegir el mejor compromiso tamano/calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun 4B parametros):
  - F16: ~8 GB
  - Q8_0: ~4,3 GB
  - Q6_K: ~3,3 GB
  - Q5_K_M: ~2,9 GB
  - Q4_K_M: ~2,5 GB
  - Q3_K_M: ~2,0 GB
  - Q2_K: ~1,6 GB
  - IQ4_XS: ~2,3 GB
- GPU recomendadas: RTX 3060 12 GB o superior para F16 y Q8_0; RTX 4060 8 GB o RTX 3060 para Q4_K_M y Q5_K_M; cualquier GPU con 4 GB o mas para cuantizaciones Q2_K y Q3_K.
- Cabe en GPU de consumo: si, en todas las cuantizaciones desde Q4_K_M hacia abajo con 8 GB de VRAM; las variantes Q2_K y Q3_K caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF (vLLM requiere conversion adicional a otro formato).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| fixit-4b-sft-GGUF | 4B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelos 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero todo modelo de lenguaje presenta riesgos de sesgo en funcion de sus datos de entrenamiento, que aqui se desconocen.
- Riesgo de alucinacion: inherente a los modelos generativos; no se ha publicado ninguna evaluacion de fidelidad factual para este checkpoint.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas cubiertos.
- Licencia no especificada: al no indicarse licencia, no se puede garantizar el uso comercial. Es imprescindible contactar con el autor del modelo base (SGIHACK) antes de cualquier despliegue en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de salida de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio no incluye informacion sobre el pipeline de la tarea ni sobre el tokenizador, lo que puede complicar la integracion en frameworks que esperan metadatos completos.
- El modelo base tiene solo 4B parametros, por lo que su capacidad de razonamiento complejo sera limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/fixit-4b-sft-GGUF
- Modelo base: https://huggingface.co/SGIHACK/fixit-4b-sft
