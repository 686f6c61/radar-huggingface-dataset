# mradermacher/Nanbeige4.3-3B-CuteHuman-GGUF

## Resumen

Nanbeige4.3-3B-CuteHuman-GGUF es una cuantizacion estatica del modelo Nanbeige4.3-3B-CuteHuman, publicada por el usuario mradermacher en Hugging Face. Se trata de un derivado del modelo base Nanbeige4.3-3B (familia Nanbeige, de 3.000 millones de parametros) sobre el que se ha aplicado un ajuste fino con la variante CuteHuman, presumiblemente orientada a conversacion. El repositorio no contiene la model card original del modelo base, sino unicamente los metadatos del proceso de cuantizacion.

El interes de esta publicacion es practico: ofrece los pesos del modelo en formato GGUF con multiples niveles de cuantizacion, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y herramientas compatibles. Sin embargo, la informacion disponible en el repositorio es minima: no se declara licencia, idiomas, pipeline ni detalles de entrenamiento, por lo que cualquier evaluacion rigurosa requiere consultar el repositorio del modelo original.

La ficha que sigue refleja exclusivamente lo que puede verificarse a partir de los datos del repositorio y de la informacion publica del modelo base; los campos no confirmados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia del modelo base Nanbeige4.3-3B; detalles no disponibles) |
| Parametros totales | 3.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio es una conversion a GGUF del modelo wesjos/Nanbeige4.3-3B-CuteHuman, que a su vez parte de Nanbeige4.3-3B. Los metadatos de la conversion indican `convert_type: hf` y `quantize_version: 2`, lo que confirma que los pesos se obtuvieron a partir de un checkpoint en formato Hugging Face y se cuantizaron con la herramienta de conversion de llama.cpp. No se especifica si el modelo base emplea atencion completa, atencion lineal u otra variante, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO.

El sufijo CuteHuman sugiere un ajuste fino orientado a conversacion, pero el repositorio no incluye la model card del ajuste ni detalles sobre el dataset utilizado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido. Toda la informacion sobre arquitectura y entrenamiento debe obtenerse del repositorio del modelo original, no de esta cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Nanbeige4.3-3B y del ajuste CuteHuman (sin confirmacion documental en este repositorio).
- Razonamiento y respuesta a instrucciones: presumible por el ajuste conversacional, aunque no verificado en la informacion disponible.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en equipos de sobremesa: al estar en formato GGUF con cuantizaciones desde Q2_K hasta Q8_0, el modelo puede ejecutarse con llama.cpp u Ollama en GPUs de consumo o incluso en CPU, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Experimentacion con ajustes finos conversacionales: el modelo CuteHuman permite evaluar el comportamiento de un ajuste orientado a dialogo sobre una base de 3.000 millones de parametros, comparandolo con el modelo base sin ajustar.
- Prototipado de asistentes conversacionales: con una cuantizacion Q4_K_M, el modelo cabe en GPUs de 8 GB y permite iterar rapidamente en el diseno de prompts y flujos de dialogo antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: la version Q2_K o Q3_K_S reduce el peso a unos pocos gigabytes, adecuada para portatiles sin GPU dedicada que necesiten generacion de texto offline.
- Educacion e investigacion: sirve como caso de estudio de cuantizacion estatica y de como distintos niveles de compresion afectan a la calidad de un modelo de 3B en tareas de conversacion.
- Integracion en pipelines de llama.cpp: la disponibilidad de multiples cuantizaciones permite seleccionar el equilibrio entre calidad y memoria segun el hardware, integrándose en scripts de evaluacion automatizada o en servidores ligeros compatibles con la API de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 en torno a 3,5-4 GB; Q6_K en torno a 3 GB; Q5_K_M en torno a 2,5-3 GB; Q4_K_M en torno a 2-2,5 GB; Q3_K_M en torno a 1,8-2 GB; Q2_K en torno a 1,2-1,5 GB. Estas cifras son estimaciones basadas en el tamano de 3B y no estan confirmadas en el repositorio.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4 y superiores; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 pueden ejecutarlo con holgura, aunque para un modelo de 3B el hardware de datacenter es sobredimensionado.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4-8 GB de VRAM para cuantizaciones Q4_K_M o inferiores; las cuantizaciones Q2 y Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (llama-cpp-python, text-generation-webui). vLLM y TGI no son compatibles directamente con GGUF sin conversion adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-CuteHuman-GGUF (este) | ~3B | no disponible | no disponible | GGUF | Hugging Face |
| Nanbeige4.3-3B (base) | ~3B | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (modelo base Qwen2.5) | Apache 2.0 (Qwen2.5) | safetensors, GGUF | Hugging Face |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparativa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct se ofrece como referencia de categoria (modelos de ~3B orientados a instrucciones), pero no se dispone de datos de rendimiento del modelo Nanbeige en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de licencia declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base Nanbeige4.3-3B y del ajuste CuteHuman antes de cualquier uso en produccion.
- Informacion documental minima: no se declaran idiomas, contexto, pipeline ni detalles de entrenamiento, lo que dificulta evaluar su idoneidad para tareas concretas.
- Riesgo de alucinacion: inherente a los modelos de 3.000 millones de parametros, especialmente en tareas de razonamiento complejo o conocimiento factual; no hay evaluaciones publicadas que lo cuantifiquen.
- Perdida de calidad por cuantizacion: las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la coherencia y la calidad del texto; se recomienda Q4_K_M o superior para uso conversacional.
- Sesgos: no documentados en la informacion disponible; el modelo base y el ajuste CuteHuman no publican analisis de sesgos en este repositorio.
- Limitaciones de idioma: al no declararse idiomas soportados, no puede garantizarse un rendimiento adecuado en castellano ni en otros idiomas distintos del que se uso en el ajuste.
- Naturaleza derivada: esta publicacion es una cuantizacion, no un modelo original; los errores o carencias del modelo base se heredan integramente.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/mradermacher/Nanbeige4.3-3B-CuteHuman-GGUF
- Modelo original cuantizado: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman
- Modelo base Nanbeige4.3-3B: no disponible en la informacion proporcionada
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
