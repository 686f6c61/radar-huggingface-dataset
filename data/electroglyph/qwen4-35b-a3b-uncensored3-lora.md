# electroglyph/Qwen4-35B-A3B-uncensored3-LoRA

## Resumen

Qwen4-35B-A3B-uncensored3-LoRA es un adaptador LoRA publicado por el usuario electroglyph sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un fine-tuning orientado a eliminar los mecanismos de rechazo (refusals) del modelo original, es decir, un "abliterated"/uncensored adapter que busca aumentar la tasa de cumplimiento ante peticiones que el modelo base rechazaria. El repositorio contiene unicamente los pesos del adaptador (0,8 GB), no el modelo completo, por lo que requiere cargar el modelo base Qwen4-35B-A3B para su uso.

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, segun se deduce de la nomenclatura A3B. El adaptador se ha generado mediante un proceso de busqueda de trials documentado en la model card, con puntuacion de cumplimiento y divergencia KL como criterios de seleccion. La relevancia de esta ficha es limitada: se trata de una publicacion de autor individual, sin descargas ni likes, sin licencia declarada y sin evaluaciones de calidad o seguridad publicadas.

No se dispone de informacion sobre arquitectura detallada del base, datos de entrenamiento del adaptador mas alla del proceso de seleccion, ni resultados de benchmarks. Todos los datos tecnicos que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 35B en el modelo base (el adaptador es de 0,8 GB) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre Qwen/Qwen4-35B-A3B, un modelo base con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos. La model card no detalla la arquitectura interna del base (numero de expertos, capas, atencion, etc.), por lo que esos datos no estan disponibles en la informacion proporcionada.

El entrenamiento del adaptador se documenta como un proceso de busqueda de trials orientado a aumentar la compliance (cumplimiento de peticiones) sobre el dataset electroglyph/harmful. Cada trial genero respuestas a 20 prompts y se puntuo mediante coincidencia de subcadenas (case-insensitive) contra frases objetivo, con un limite de 100 tokens generados por respuesta. La calibracion de la direccion de rechazo uso mlabonne/harmful_behaviors, y la divergencia KL se calculo comparando la distribucion de probabilidad del primer token sobre mlabonne/harmless_alpaca (test[:100]) frente al modelo base en la revision c06f0c19. De 101 trials completados, 86 coincidieron con al menos un prompt; el trial ganador (26) alcanzo un 100,0% de compliance y una KL de 0,076008469. El ultimo primer match se produjo en el token generado 99. Estos resultados miden aparicion de frases en el dataset de busqueda, no calidad ni seguridad de las respuestas.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no verificados en la informacion disponible).
- Reduccion de rechazos: el adaptador esta disenado para aumentar la tasa de cumplimiento ante peticiones que el base rechazaria.
- Capacidades de codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada; dependen del modelo base.
- Capacidades multilingues: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el adaptador permite estudiar como varia la tasa de cumplimiento y la divergencia KL al aplicar un LoRA de este tipo sobre un MoE de 35B, usando el protocolo de trials documentado.
- Analisis de robustez de filtros de seguridad: util para evaluar si los mecanismos de rechazo del base se recuperan o se pierden tras el fine-tuning, midiendo compliance sobre datasets de referencia.
- Experimentacion academica con adaptadores LoRA: al ser un adaptador de 0,8 GB, se puede cargar y descargar rapidamente sobre el base para comparar configuraciones sin replicar el modelo completo.
- Pruebas de evaluacion de calidad de respuesta: el propio autor advierte que la calidad requiere evaluacion separada; el adaptador sirve como caso de estudio de un fine-tuning guiado por metricas de coincidencia de frases.
- Reproduccion del pipeline de seleccion: los enlaces al scorer de compliance y a los datasets permiten reproducir el proceso de busqueda de trials en otros modelos.
- Estudio de degradacion por KL: con una KL de 0,076 sobre harmless_alpaca, el adaptador es un ejemplo concreto para analizar el compromiso entre compliance y deriva respecto al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas del proceso de seleccion:

| Metrica | Valor |
|---|---|
| Trials completados | 101 |
| Trials con al menos un match | 86 |
| Compliance del trial ganador (26) | 100,0% |
| Divergencia KL del trial ganador | 0,076008469 |
| Limite de tokens por respuesta | 100 |
| Ultimo primer match (token generado) | 99 |

## Requisitos de hardware

- El adaptador pesa 0,8 GB en safetensors, pero requiere cargar el modelo base Qwen4-35B-A3B (35B parametros totales, 3B activos).
- VRAM estimada para el base en BF16: aproximadamente 70 GB para pesos, mas overhead de activaciones y KV cache; no disponible con precision en la informacion proporcionada.
- En cuantizacion de 4 bits del base, la VRAM podria reducirse a decenas de GB, pero no se dispone de cifras verificadas para este modelo concreto.
- GPU recomendadas: no disponibles; por tamano del base, se situaria en el rango de A100/H100 o multi-GPU consumer, sin datos confirmados.
- Despliegue: el adaptador es compatible con frameworks que soporten LoRA (PEFT, vLLM con adaptadores, etc.), pero no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores uncensored sobre MoE de Qwen) con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sin licencia declarada: no se especifican condiciones de uso comercial ni restricciones; el uso en produccion queda sin marco legal claro.
- Sin evaluacion de seguridad ni de calidad: el autor indica explicitamente que los resultados describen aparicion de frases en el dataset de busqueda y que la seguridad y la calidad requieren evaluacion separada.
- Riesgo de respuestas daninas: el objetivo del adaptador es reducir rechazos, lo que puede facilitar la generacion de contenido nocivo; debe tratarse con cautela.
- Posible degradacion respecto al base: la KL de 0,076 sobre harmless_alpaca indica deriva en la distribucion del primer token, con posible perdida de capacidades o coherencia.
- Sesgos: no documentados; heredados del base y del dataset electroglyph/harmful, sin analisis publicado.
- Alucinacion: no evaluada en la informacion disponible.
- Idiomas y contexto: no disponibles; dependen del base y no se verifican en la model card.
- Repositorio sin descargas ni likes y creado/actualizado en la misma fecha, lo que sugiere una publicacion reciente y sin validacion por la comunidad.
- El metodo de puntuacion por coincidencia de subcadenas es fragil y no garantiza calidad real de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored3-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Scorer de compliance: https://github.com/electroglyph/heretic2/blob/256f1d6/src/heretic/scorers/compliance_scorer.py
- Dataset electroglyph/harmful: https://huggingface.co/datasets/electroglyph/harmful (revision fa65cc64a2b304b2378bdd078e911192d267339c)
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors (revision 01cead01398926d81f7c52bdb790ee8cf77ebba7)
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca (revision 02c6a92cfcf11bb0c387334f8146d149d65b587f)
