# jungwook2358/HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V2-Base

## Resumen

HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V2-Base es un fine-tuning supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358. Su tarea concreta es generar codigo de control a partir de observaciones del entorno HexaShell, un formato de observacion orientado a robotica y manipulacion, entrenado sobre 1.000 demostraciones exitosas del benchmark LIBERO-PRO. El modelo conserva la arquitectura y el procesador multimodal del Qwen3.5-4B original, con 4.539.265.536 parametros totales y pesos en safetensors (BF16).

El ajuste se realizo sobre los parametros de lenguaje, manteniendo congelados el codificador de vision y el merger, con un unico epoch, 298 pasos de optimizador, batch global de 32, AdamW, learning rate pico de 1e-5, warmup del 5%, decaimiento coseno y semilla 42. El dataset de entrenamiento contiene 9.515 ejemplos derivados de las 1.000 demostraciones, con etiquetas de codigo "Canonical V2" y entropia cruzada calculada sobre la respuesta del asistente y su token de fin.

Es relevante porque ilustra un patron creciente: adaptar modelos multimodales generalistas de ~4B a tareas de robotica mediante SFT ligero sobre datos de simulacion, con licencia Apache 2.0 y despliegue sencillo con Transformers. No obstante, es un checkpoint de evaluacion sin metricas publicadas y con muy poca traccion en el Hub (16 descargas, 0 likes), por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, vision encoder + merger + LLM); detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text con codificador de vision, modulo merger y un LLM de ~4.500 millones de parametros. El fine-tuning afecta unicamente a los parametros de lenguaje: el vision encoder y el merger permanecen congelados. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

El entrenamiento se realizo con el dataset jungwook2358/hexashell-gpt-1k-canonical-v2-sft, compuesto por 1.000 demostraciones exitosas de LIBERO-PRO y 9.515 ejemplos de entrenamiento con etiquetas de codigo Canonical V2. La funcion de perdida es entropia cruzada sobre la respuesta del asistente y su token de fin. Hiperparametros: 1 epoch, 298 pasos de optimizador, batch global de 32, AdamW, learning rate pico 1e-5, warmup 5%, decaimiento coseno y semilla 42. La model card indica que se debe cargar la revision concreta de pesos BF16 y procesador multimodal con Transformers 5.4.0, usar el formato de observacion HexaShell y desactivar el modo de razonamiento (etiquetas think).

## Capacidades

- Generacion de codigo de control a partir de observaciones multimodales (imagen + texto) en el formato HexaShell.
- Interpretacion de observaciones visuales del entorno gracias al codificador de vision heredado de Qwen3.5-4B.
- Razonamiento multimodal de tipo image-text-to-text (pipeline declarado en el Hub).
- Conversacion en formato chat (tag "conversational"), con el modo de razonamiento desactivado segun indicaciones del autor.
- Capacidades generales heredadas del modelo base (lenguaje, codigo, matematicas) no estan documentadas especificamente para este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de politicas de manipulacion en simulacion: dado un frame de observacion y el estado del entorno en formato HexaShell, el modelo emite el codigo de accion correspondiente; es adecuado porque fue entrenado especificamente sobre demostraciones exitosas de LIBERO-PRO.
- Evaluacion de politicas en bucle cerrado dentro de un simulador aislado: el autor recomienda ejecutar el codigo generado en un simulador aislado, lo que encaja con pipelines de evaluacion de robotica donde la seguridad del codigo no esta garantizada.
- Investigacion en imitacion de comportamiento (behavior cloning) sobre tareas de LIBERO-PRO: el checkpoint sirve como linea base para comparar variantes de SFT o de representacion de observaciones.
- Prototipado de interfaces vision-lenguaje-accion: util para validar rapidamente el formato de observacion HexaShell antes de escalar a datasets mayores o modelos de mas parametros.
- Generacion de datos sinteticos de acciones: el modelo puede proponer secuencias de codigo que, filtradas en simulador, alimenten iteraciones posteriores de entrenamiento.
- Estudio de fine-tuning eficiente de modelos multimodales: al congelar vision encoder y merger y ajustar solo el LLM, sirve como referencia metodologica para adaptar modelos de ~4B a dominios de robotica con presupuesto de computo reducido.
- Despliegue experimental con Transformers 5.4.0 en entornos de investigacion: gracias a la licencia Apache 2.0 y al formato safetensors, se puede integrar en notebooks y servidores de evaluacion sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este lanzamiento contiene el checkpoint final para evaluacion y que no se reportan puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4.539.265.536 parametros x 2 bytes), mas overhead de activaciones, KV cache y procesador multimodal; en la practica se recomienda al menos 16-24 GB para contexto moderado.
- En cuantizacion de 8 bits: ~5 GB de pesos; en 4 bits: ~2,5-3 GB de pesos. No obstante, la model card solo documenta pesos BF16 y no se han publicado recetas de cuantizacion para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen; RTX 3090 (24 GB) tambien viable.
- GPU de consumo: cabe en RTX 4090/3090 en BF16 con contexto corto; en GPUs de 12-16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: Transformers 5.4.0 (requisito explicito del autor); vLLM, TGI, llama.cpp u Ollama no estan confirmados para este checkpoint multimodal y revision concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V2-Base | 4.539.265.536 | no disponible | SFT multimodal para generacion de codigo en robotica (LIBERO-PRO) | apache-2.0 | Hugging Face, 16 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B (no confirmado en detalle) | no disponible | Modelo multimodal generalista image-text-to-text | no disponible en la informacion proporcionada | Hugging Face |
| Otros SFT de robotica basados en LLM/VLM de ~4B | no disponible | no disponible | Generacion de acciones / codigo para manipulacion | variable | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base Qwen3.5-4B, del que este checkpoint hereda arquitectura, procesador multimodal y licencia Apache 2.0.

## Limitaciones y advertencias

- No se publican metricas de evaluacion: el autor indica que el checkpoint es para evaluacion y que no reporta puntuaciones, por lo que su rendimiento real es desconocido.
- El codigo generado debe tratarse como no confiable y ejecutarse en un simulador aislado; no es seguro ejecutarlo en un robot real sin validacion previa.
- Entrenado con solo 1.000 demostraciones y 9.515 ejemplos de un unico benchmark (LIBERO-PRO) y un unico epoch: riesgo alto de sobreajuste al dominio y baja generalizacion fuera de HexaShell/LIBERO-PRO.
- La model card exige desactivar el modo de razonamiento (etiquetas think) y usar el formato de observacion HexaShell; usarlo de otra forma puede degradar la calidad de las salidas.
- Dependencia de una revision concreta del modelo base y de Transformers 5.4.0; otras versiones pueden no cargar correctamente pesos y procesador.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, es razonable esperar los sesgos tipicos de Qwen3.5-4B, aunque no estan documentados aqui.
- Riesgo de alucinacion en la generacion de codigo: no hay mecanismo de verificacion integrado; se recomienda validacion en simulador.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y el dominio tan especifico desaconsejan su uso en produccion sin validacion adicional.
- Traccion minima en el Hub (16 descargas, 0 likes) y fecha de creacion reciente: no hay evidencia de comunidad ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-GPT-1K-Canonical-V2-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-gpt-1k-canonical-v2-sft/tree/5dafc7df0721c3a82ecc48a146e9372b25f0bccc
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
