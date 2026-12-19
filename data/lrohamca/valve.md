# lrohAmca/valve

## Resumen

Valve es un repositorio de artefactos de investigacion publicado por el usuario lrohAmca que contiene vectores de direccion de rechazo (refusal direction vectors) preextraidos para el modelo base Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo de lenguaje entrenado desde cero, sino de un conjunto de tensores derivados mediante tecnicas de interpretabilidad mecanica que permiten aplicar steering de activaciones de forma bidireccional durante la inferencia: empujar el modelo hacia el rechazo o alejarlo de el modificando las activaciones internas en una capa y posicion concretas.

El artefacto principal es un fichero safetensors de 0.0 GB de tamano en el repositorio, con la direccion extraida en la capa 19 y posicion -1, con norma 35.00. La extraccion sigue el metodo de diferencia de medias en forma cerrada de Arditi et al. (2024), con seleccion de sitio basada en la menor similitud coseno entre las medias de activaciones rechazadas y respondidas (estilo COSMIC, Siu et al., 2025), usando 128 prompts de rechazo de walledai/AdvBench y 128 prompts ordinarios de tatsu-lab/alpaca.

Su relevancia radica en que permite experimentar con control de comportamiento en modelos pequenos (1.5B parametros) sin reentrenamiento, en el contexto de la investigacion sobre interpretabilidad mecanica y steering de activaciones. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de steering de activaciones sobre Qwen/Qwen2.5-1.5B-Instruct, transformer decoder-only) |
| Parametros totales | No disponible (el modelo base Qwen2.5-1.5B-Instruct tiene 1.5B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible (el artefacto se distribuye en float32) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato `valve-refusal-direction/1`) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo entrenado, sino un vector de direccion de rechazo (`direction`, de forma `(d_model,)`, norma unitaria, float32) acompanado de tensores auxiliares: `cosine` de forma `(n_positions, n_layers)` con la similitud coseno entre las activaciones medias de rechazo y de respuesta, y `candidates` de forma `(n_positions, n_layers, d_model)` con los vectores de diferencia de medias brutos en todas las posiciones posteriores a la instruccion y todas las capas. Los metadatos incluyen `layer`, `position`, `norm`, `model_name` y un campo `meta` en JSON.

La extraccion se realizo con el metodo de diferencia de medias en forma cerrada (`mean_refused - mean_answered`) en posiciones de token posteriores a la instruccion dentro de la plantilla de chat, siguiendo a Arditi et al. (2024). La seleccion del sitio (capa y posicion) se hizo buscando la menor similitud coseno entre las dos medias dentro del rango de capas [0.2, 0.8], al estilo de COSMIC (Siu et al., 2025). Se emplearon 128 prompts de rechazo de walledai/AdvBench y 128 prompts ordinarios de tatsu-lab/alpaca, con 5 tokens posteriores a la instruccion y `system_prompt: null`. El repositorio no incluye el texto crudo de los prompts.

## Capacidades

- Aplicacion de steering de activaciones en direccion al rechazo (strength positivo) o en direccion contraria (strength negativo) sobre Qwen/Qwen2.5-1.5B-Instruct.
- Control bidireccional del comportamiento de rechazo en inferencia sin reentrenamiento del modelo.
- Soporte de carga mediante la libreria Valve (`RefusalDirection.load`) y mediante CLI con fichero YAML de configuracion.
- No incluye pesos del modelo base ni capacidades de generacion propias; las capacidades de generacion, razonamiento, codigo o tool calling dependen exclusivamente del modelo base Qwen2.5-1.5B-Instruct.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido propias.
- No se documentan capacidades multilingues especificas del artefacto.

## Casos de uso

- Investigacion en interpretabilidad mecanica: analizar como se representa el rechazo en la capa 19 de Qwen2.5-1.5B-Instruct comparando activaciones con y sin steering, usando los tensores `cosine` y `candidates` para estudiar la geometria de la direccion.
- Experimentos de seguridad y alineamiento: medir la robustez del rechazo del modelo base aplicando strength negativos y observando la tasa de respuestas no rechazadas, como paso previo a disenar defensas.
- Auditoria de modelos: evaluar si el comportamiento de rechazo de un modelo concreto esta mediado por una unica direccion, replicando el protocolo de Arditi et al. sobre un modelo de 1.5B en hardware de consumo.
- Docencia y formacion: demostrar conceptos de steering de activaciones con un ejemplo reproducible y ligero, sin necesidad de entrenar modelos.
- Desarrollo de librerias de steering: servir como caso de prueba para validar la implementacion de `boost_refusal` y del formato `valve-refusal-direction/1` en la libreria Valve.
- Comparacion metodologica: contrastar la seleccion de sitio por similitud coseno (COSMIC) frente a heuristicas alternativas sobre el mismo modelo base y los mismos conjuntos de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto en si ocupa 0.0 GB; el requisito real depende de cargar Qwen/Qwen2.5-1.5B-Instruct en float16 (aproximadamente 3 GB de pesos, mas overhead de activaciones y KV cache).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada; por el tamano del modelo base (1.5B) es plausible en GPUs de consumo con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: la model card documenta uso con la libreria Valve (`valve.load_model`, `RefusalDirection.load`, `boost_refusal`) y con la CLI `valve chat -c configs/qwen2.5-1.5b.yaml --strength 0.5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lrohAmca/valve | Vector de direccion de rechazo (artefacto) | No aplica (base 1.5B) | No disponible | apache-2.0 | Hugging Face, 0 descargas |
| IBM CAST / activation-steering | Libreria y artefactos de steering condicional | No aplica | No disponible | No disponible | github.com/IBM/activation-steering |
| Qwen/Qwen2.5-1.5B-Instruct | Modelo base transformer | 1.5B | No disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo listo para produccion; no contiene pesos del modelo base ni prompts crudos.
- La direccion extraida es especifica para Qwen/Qwen2.5-1.5B-Instruct en la capa 19 y posicion -1; no es transferible sin reextraccion a otros modelos o capas.
- La extraccion se basa en 128 prompts de rechazo y 128 prompts ordinarios, una muestra pequena que puede introducir sesgo en la direccion estimada.
- El uso con Qwen/Qwen2.5-1.5B-Instruct queda sujeto a la licencia del modelo base (Apache 2.0).
- No se documentan idiomas soportados ni evaluaciones multilingues; la plantilla de chat usada tiene `system_prompt: null` y 5 tokens posteriores a la instruccion, lo que puede no representar otros formatos de prompt.
- No hay benchmarks publicados que validen la eficacia del steering en este artefacto concreto.
- El repositorio tiene 0 descargas y 0 likes, y no se ha actualizado desde su creacion; no hay evidencia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/lrohAmca/valve
- IBM CAST / activation-steering: https://github.com/IBM/activation-steering
- Referencia Arditi et al., Refusal in Language Models Is Mediated by a Single Direction (2024): no disponible en la informacion proporcionada
- Referencia Siu et al., COSMIC: Generalized Refusal Direction Identification in LLM Activations (2025): no disponible en la informacion proporcionada
- Modelo base Qwen/Qwen2.5-1.5B-Instruct: no disponible en la informacion proporcionada
