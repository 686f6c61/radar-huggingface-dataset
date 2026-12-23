# dendriteholdings/Ingot-IX-Affine-9B

## Resumen

Ingot-IX-Affine-9B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia cuantizada que mas se aproxima a el. El modelo deriva de dendriteholdings/Affine-9B-head (relacion: quantized) y fue enviado por el minero con hotkey 5CyM51fQtj2Qyqxwyi2iZbdcTHctVwJiWQ5SZg6fGQrFeLrr (uid 175), a partir de la submission d9efa423-22cd-4258-8b2f-44d642b09733. Los pesos son exactamente los subidos por el minero, byte a byte.

El modelo cuenta con 8.953.803.264 parametros segun los metadatos del Hub y un repositorio de 4,1 GB, lo que corresponde a una cuantizacion de aproximadamente 4 bits por peso. Su metrica principal es la divergencia KL por token de respuesta frente al profesor en BF16: 0,06739 en la evaluacion ganadora, frente a 0,07089 del "king" al que supero en la misma evaluacion (menor es mejor).

Su relevancia es doble: por un lado, es un ejemplo de cuantizacion optimizada mediante un mecanismo de competicion descentralizada; por otro, requiere un fork especifico de llama.cpp (DendriteLabs/llama.cpp, commit 40e2018) porque el layout y el tokenizador no son compatibles con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: dendriteholdings/Affine-9B-head) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (tamano de repo 4,1 GB, aproximadamente 4 bits por peso); esquema exacto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Ingot-IX-Affine-9B.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base dendriteholdings/Affine-9B-head: la model card no detalla si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se documentan los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO).

Lo que si se documenta es el proceso de cuantizacion: el modelo es el resultado de una submission de mineria en el subnet Ingot de Bittensor, donde el objetivo es producir una copia cuantizada del profesor que minimice la divergencia KL de las distribuciones de siguiente token respecto al profesor en BF16, ponderando los dominios por su proporcion de muestras. El modelo ganador obtuvo KL 0,06739 frente a 0,07089 del modelo reinante anterior. El layout y el tokenizador son los de dendriteholdings/Ingot-genesis-Affine-9B-4GB, pero los pesos son los del minero.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Compatible con endpoints (tag endpoints_compatible).
- Capacidad de razonamiento, codigo, matematicas, vision o audio: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de pensamiento (etiquetas think): no disponible.
- Ejecucion mediante llama-server del fork de Dendrite con flags -ngl 99 -fa on --jinja.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como referencia empirica de cuantizacion a ~4 bits con KL 0,06739 frente al profesor BF16, util para comparar metodos de cuantizacion en pipelines de investigacion.
- Despliegue local en GPU de consumo: con 4,1 GB de pesos GGUF, cabe en GPUs de 8 GB o superiores (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070) usando el fork de Dendrite de llama.cpp con descarga completa en GPU (-ngl 99).
- Servidor de inferencia conversacional: llama-server con --jinja permite exponer una API compatible con OpenAI para prototipos de chat multi-turno, siempre que se acepte la dependencia del fork.
- Reproduccion de resultados de Bittensor: investigadores del subnet Ingot pueden reproducir la evaluacion ganadora usando el commit 40e2018 del fork, que es el que se uso para puntuar el modelo.
- Base para fine-tuning o destilacion posterior: al ser un GGUF derivado de Affine-9B-head, puede servir como punto de partida para experimentos de recuperacion de calidad tras cuantizacion.
- Comparacion de fidelidad profesor-alumno: el par profesor (Affine-9B-head en BF16) y este alumno cuantizado permite medir degradacion por dominio en tareas de generacion de texto.

## Benchmarks y rendimiento

| Metrica | Ingot-IX-Affine-9B | King anterior |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, en la evaluacion ganadora | 0,06739 | 0,07089 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB para los pesos GGUF, mas overhead de contexto KV; en la practica, entre 5 y 6 GB para contextos moderados (estimacion, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el autor usa -ngl 99 (todas las capas en GPU) y -fa on (flash attention).
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 o superiores. No se recomienda en GPUs de 4 GB por el overhead de contexto.
- Opciones de despliegue: llama-server del fork DendriteLabs/llama.cpp en el commit 40e2018. llama.cpp estandar no ejecuta este modelo. vLLM, TGI, Ollama y otros backends: no disponible / no compatibles segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-IX-Affine-9B | 8,95 B | no disponible | KL 0,06739 frente a profesor BF16 | no disponible | GGUF, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | no disponible | no disponible | GGUF, mismo layout y tokenizador |
| Affine-9B-head (modelo base) | no disponible | no disponible | no disponible | no disponible | pesos base del que deriva |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera de la familia Affine/Ingot.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial; debe contactarse con el autor antes de usarlo en produccion.
- Compatibilidad restringida: no funciona con llama.cpp estandar; requiere el fork DendriteLabs/llama.cpp en el commit 40e2018, lo que anade riesgo de mantenimiento y de seguridad de la cadena de suministro.
- Idiomas no declarados: no se puede asumir soporte multilingue.
- Contexto desconocido: no se documenta la longitud de contexto, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion: inherente a cualquier modelo de generacion de texto; no hay evaluaciones de fidelidad factual publicadas.
- Sesgos: no se documentan sesgos conocidos, pero al ser una cuantizacion de un modelo base no identificado, hereda los sesgos del profesor.
- Es un artefacto de competicion: su proposito original es maximizar fidelidad al profesor en una metrica KL, no rendimiento en tareas agente o tool calling; no hay evidencia de que sea adecuado para esas tareas.
- Sin likes ni evaluaciones de la comunidad: el modelo tiene 3066 descargas y 0 likes, lo que limita la validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IX-Affine-9B
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit concreto usado en la evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
