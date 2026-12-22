# assetsart/lokal-n1-granite-3.0-1b-a400m

## Resumen

lokal-n1 Granite es un modelo de investigacion derivado de IBM Granite 3.0 1B A400M Base mediante compresion de expertos de bajo rango. Lo desarrolla AssetsArt Research como caso de estudio de su articulo *Low-Rank Expert Compression for Mixture-of-Experts Language Models*. El modelo conserva los 768 expertos del Granite original y aplica correcciones de bajo rango sobre 172 proyecciones, ademas de dos scorers de decision entrenados para tareas de opcion multiple.

El objetivo es reducir la huella de memoria en inferencia manteniendo el rendimiento en generacion de texto y en decisiones de opcion multiple. Segun las mediciones publicadas en una GPU L4, el consumo de memoria en una completacion corta baja de 2,899 GB (Granite Base) a 0,970 GB, mientras que la latencia de cuatro opciones con 32 tokens se reduce de 58,4 ms a 32,5 ms. El modelo tiene 126.702.592 parametros de pesos completos, una longitud de contexto de 4.096 tokens y se distribuye bajo licencia Apache 2.0.

Es relevante porque propone una alternativa practica a la cuantizacion clasica para modelos MoE: en lugar de comprimir todos los pesos por igual, combina pesos de baja precision con correcciones de bajo rango especificas por experto. El coste es una degradacion de la perplejidad en ingles y tailandes (de 8,430 a 11,271) y un rendimiento inferior al modelo base cuando se evalua con probabilidad de verosimilitud pura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (GraniteMoE) con compresion de expertos de bajo rango |
| Parametros totales | 126.702.592 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos de baja precision con correcciones de bajo rango; cuantizacion FP16 y FP32 para KV cache (dinamica) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lokal) |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite 3.0 1B A400M Base, una arquitectura Mixture-of-Experts con 768 expertos. lokal-n1 conserva todos esos expertos y aplica dos tecnicas principales: pesos de baja precision en el archivo de expertos (300 MB) y correcciones de bajo rango para 172 proyecciones, junto con las puertas de enrutamiento y dos scorers de decision. Las 12 capas centrales se ejecutan tres veces con pesos compartidos. El paquete completo de descarga ocupa 809 MB e incluye el resto de pesos y el tokenizador.

El entrenamiento se realiza como fine-tuning sobre el modelo base (relacion `finetune`), utilizando los datasets Rowan/hellaswag, allenai/ai2_arc, allenai/openbookqa y tau/commonsense_qa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO. La innovacion tecnica destacable es el esquema de compresion de expertos de bajo rango, que permite reducir la memoria en inferencia sin eliminar expertos, y la incorporacion de scorers entrenados especificamente para tareas de opcion multiple (denominadas System One).

## Capacidades

- Generacion de texto autoregresiva mediante un endpoint compatible con OpenAI (`/v1/completions`).
- Decisiones de opcion multiple mediante el endpoint `/v1/systemone`, con soporte para preguntas de si o no y puntuaciones ordenadas.
- Scorers entrenados que mejoran la precision en seleccion de opciones frente al uso de verosimilitud pura.
- Soporte de KV cache dinamica en FP16 para texto y chat, y en FP32 para System One.
- Capacidad multilingue limitada: el modelo declara solo ingles, aunque las mediciones de perplejidad incluyen tailandes.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion y seleccion de opciones en pipelines de evaluacion: el modelo puede utilizarse para elegir entre etiquetas predefinidas en tareas de sentido comun o razonamiento, aprovechando los scorers entrenados que elevan la precision de 61,6% a 71,6% en HellaSwag con 1.000 ejemplos.
- Completacion de texto en entornos con memoria muy limitada: con 0,970 GB de pico en una L4 para completaciones cortas, es adecuado para servicios desplegados en GPUs de gama media o compartidas.
- Prototipado de investigacion sobre compresion MoE: sirve como referencia reproducible para estudiar el equilibrio entre precision, memoria y latencia en modelos de expertos comprimidos.
- Sistemas de decision de baja latencia: la seleccion entre cuatro opciones con 32 tokens se resuelve en 32,5 ms, lo que permite integrarlo en flujos interactivos donde la latencia es critica.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo incluye un documento de evaluacion y un script de referencia en Python, util para replicar mediciones de perplejidad y precision.
- Filtrado o enrutamiento de consultas: el endpoint System One puede usarse para asignar una consulta a una categoria o material concreto, aunque con las advertencias de calibracion indicadas por el autor.

## Benchmarks y rendimiento

| Medicion | IBM Granite Base | lokal-n1 Granite |
|---|---:|---:|
| Completacion corta, memoria GPU | 2,899 GB | 0,970 GB |
| Cache de texto completa, memoria GPU | 3,094 GB | 1,360 GB |
| Cache de decision completa, memoria GPU | 3,296 GB | 1,763 GB |
| Generacion, 64 entrada y 32 salida | 247,0 tok/s | 247,6 tok/s |
| Cuatro opciones, 32 tokens | 58,4 ms | 32,5 ms |
| Cuatro opciones, 512 tokens | 423,1 ms | 384,5 ms |
| Cuatro opciones, 4.096 tokens | 4.451,4 ms | 4.069,8 ms |
| Perplejidad ingles y tailandes (menor es mejor) | 8,430 | 11,271 |

| Regla de puntuacion | HellaSwag (1.000) | Razonamiento (512) |
|---|---:|---:|
| IBM Granite Base, verosimilitud | 64,7% | 48,0% |
| lokal-n1 Granite, verosimilitud | 61,6% | 40,6% |
| lokal-n1 Granite, scorers entrenados | 71,6% | 55,3% |

Las medianas de generacion se obtienen con siete ejecuciones, 100 peticiones cortas o cinco peticiones por longitud sintetica. Los scorers entrenados solo eligen entre opciones suministradas y no modifican el texto generado. Los resultados con scorers entrenados proceden de una ejecucion diagnostica previa en FP32.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,970 GB para completaciones cortas, 1,360 GB con cache de texto completa y 1,763 GB con cache de decision completa en una GPU L4 (pico muestreado sobre el estado inactivo).
- GPU recomendadas: NVIDIA L4 es la plataforma de referencia en las mediciones publicadas; el autor indica que se requiere Linux x86-64 con GPU NVIDIA.
- Cabe en GPU de consumo: no se han publicado mediciones en GPUs de consumo; el consumo inferior a 2 GB sugiere compatibilidad con GPUs consumer con al menos 2-3 GB de VRAM, pero no hay datos confirmados.
- Opciones de despliegue: servidor lokal v0.4.2 con endpoints `/v1/completions` y `/v1/systemone`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 247,6 tok/s en generacion con 64 tokens de entrada y 32 de salida; 32,5 ms para cuatro opciones con 32 tokens y 4.069,8 ms con 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lokal-n1 Granite | 126.702.592 | 4.096 | HellaSwag 71,6% con scorers; 61,6% con verosimilitud | Apache 2.0 | Hugging Face |
| IBM Granite 3.0 1B A400M Base | No disponible | No disponible | HellaSwag 64,7% con verosimilitud | Apache 2.0 | Hugging Face |
| Inkling 2 Mini (variante experimental del paper) | No disponible | No disponible | No disponible | No disponible | Pesos privados |

La comparativa directa con otros modelos MoE comprimidos de tamano similar no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base IBM Granite 3.0 1B A400M Base, que obtiene mejor perplejidad y mejor precision con verosimilitud pura, pero peor memoria y latencia en decisiones de opcion multiple.

## Limitaciones y advertencias

- El modelo es de investigacion y no esta pensado para produccion directa; la model card lo califica como "research model".
- Puede repetirse en la generacion de texto, segun advierte el autor.
- Las puntuaciones de System One no estan calibradas y cambian con la redaccion de la pregunta: sustituir la descripcion de un circuito por una lista JSON de materiales cambio la respuesta de `copper` a `rubber`.
- La perplejidad empeora respecto al modelo base (11,271 frente a 8,430), lo que indica una perdida de calidad en generacion libre.
- Con verosimilitud pura, el rendimiento en HellaSwag y razonamiento es inferior al del modelo base (61,6% frente a 64,7% y 40,6% frente a 48,0%).
- El modelo solo declara soporte de ingles; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental y las limitaciones de calibracion desaconsejan su uso en sistemas criticos sin evaluacion adicional.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assetsart/lokal-n1-granite-3.0-1b-a400m
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-1b-a400m-base
- Articulo de investigacion (PDF): https://huggingface.co/assetsart/lokal-n1-granite-3.0-1b-a400m/resolve/main/lokal-n1-moe.pdf
- Evaluacion: https://huggingface.co/assetsart/lokal-n1-granite-3.0-1b-a400m/blob/main/EVALUATION.md
- Licencia: https://huggingface.co/assetsart/lokal-n1-granite-3.0-1b-a400m/blob/main/LICENSE
- Aviso legal: https://huggingface.co/assetsart/lokal-n1-granite-3.0-1b-a400m/blob/main/NOTICE
- Checksums: https://huggingface.co/assetsart/lokal-n1-granite-3.0-1b-a400m/blob/main/SHA256SUMS
- Repositorio lokal: https://github.com/AssetsArt/lokal
- Release lokal v0.4.2: https://github.com/AssetsArt/lokal/releases/tag/v0.4.2
- Guia de instalacion: https://github.com/AssetsArt/lokal/blob/main/docs/guide.md#install-the-linux-binary
- Documentacion de System One: https://github.com/AssetsArt/lokal/blob/main/docs/guide.md#system-one-for-text-and-json
- Ajustes de cache KV: https://github.com/AssetsArt/lokal/blob/v0.4.2/docs/guide.md#granite-kv-memory
