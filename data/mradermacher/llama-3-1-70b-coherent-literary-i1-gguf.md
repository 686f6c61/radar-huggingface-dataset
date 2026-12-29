# mradermacher/Llama-3.1-70B-Coherent-Literary-i1-GGUF

## Resumen

Llama-3.1-70B-Coherent-Literary-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base sylvestris/Llama-3.1-70B-Coherent-Literary, un ajuste fino de Llama 3.1 70B orientado a la generacion de ficcion literaria y narrativa de largo alcance. El modelo original se entrena con tecnicas de unlikelihood training y esta disenado para mantener coherencia narrativa en contextos extensos, una tarea en la que los modelos base suelen degradarse.

El paquete ofrece cuantizaciones con imatrix (calibradas con pesos de importancia) en un rango muy amplio de precisiones, desde IQ1_S (15,4 GB) hasta Q6_K (58,0 GB), lo que permite ejecutar un modelo de 70.553.706.560 parametros en hardware muy diverso, incluido un unico equipo con GPUs de consumo en los formatos de 2 a 4 bits. El repositorio ocupa 753,2 GB y acumula 9.637 descargas desde su publicacion el 26 de diciembre de 2026.

Su relevancia practica es doble: por un lado, permite experimentar con un modelo de 70B especializado en generacion literaria sin necesidad de infraestructura de datacenter; por otro, es un ejemplo claro de como las cuantizaciones i1 con imatrix de mradermacher facilitan el despliegue local de modelos especializados mediante llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1, decodificador denso); detalles de capas y cabezas no disponibles |
| Parametros totales | 70.553.706.560 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha; el modelo base Llama 3.1 soporta hasta 128.000 tokens y el ajuste esta orientado a long-context |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, ademas de archivo imatrix (0,2 GB) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo subyacente es sylvestris/Llama-3.1-70B-Coherent-Literary, derivado de Llama 3.1 70B mediante ajuste fino con entrenamiento de unlikelihood (penalizacion de continuaciones improbables o incoherentes) y el framework `loom` citado en las etiquetas. La arquitectura es la del transformer denso de Llama 3.1: 70.553.706.560 parametros, atencion estandar con RoPE y soporte nativo de contexto largo en la familia Llama 3.1. No se dispone de informacion detallada sobre el corpus de ajuste, el numero de tokens empleados, ni si hubo fases de RLHF o DPO adicionales. El objetivo declarado del ajuste es la ficcion literaria y la generacion narrativa coherente (`literary-fiction`, `long-context`, `narrative-generation`).

Las cuantizaciones de mradermacher con prefijo i1 se generan con calibracion por imatrix (archivo incluido en el repo de 0,2 GB), que estima la importancia de cada tensor para preservar mejor la calidad en precisiones bajas. El autor indica que las cuantizaciones IQ suelen ser preferibles a las cuantizaciones no-IQ de tamano similar, y sugiere i1-Q4_K_M (42,6 GB, "fast, recommended") como opcion equilibrada, con i1-Q4_K_S (40,4 GB) como "optimal size/speed/quality" y i1-Q6_K (58,0 GB) como practicamente equivalente a un Q6_K estatico.

## Capacidades

- Generacion de texto en ingles con enfasis en ficcion literaria, narrativa de largo alcance y coherencia de trama y personajes.
- Manejo de contextos extensos (herencia de Llama 3.1), adecuado para capitulos completos o continuaciones de historia.
- Modelo base, no instruct: no se documenta entrenamiento de seguir instrucciones ni modo conversacional.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma de la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento ("thinking").

## Casos de uso

- Continuacion de novelas y relatos largos: el modelo puede continuar capitulos extensos manteniendo coherencia de estilo y personajes gracias al contexto largo heredado de Llama 3.1 y al ajuste con unlikelihood training.
- Generacion de ficcion asistida por autor: un escritor puede usar i1-Q4_K_M (42,6 GB) en un servidor local para explorar variantes de escenas, dialogos y descripciones sin depender de APIs.
- Prototipado creativo en grupos de investigacion: validar tecnicas de ajuste por unlikelihood y su efecto en coherencia narrativa sobre un modelo Llama 3.1 70B.
- Evaluacion de cuantizaciones: comparar la degradacion de calidad narrativa entre IQ1_S (15,4 GB), IQ2_M (24,2 GB), Q4_K_M (42,6 GB) y Q6_K (58,0 GB) para cuantificar el coste de la cuantizacion en tareas literarias.
- Investigacion de texto sintetico: generar corpus narrativos en ingles para experimentos de modelado de historias, deteccion de autorias o analisis estilistico.
- Despliegue local en una estacion de trabajo con una unica RTX 4090: las cuantizaciones de 2 a 3 bits (19,2 a 37,2 GB) permiten cargar el modelo en 24 a 48 GB de VRAM para generacion de texto interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion: aproximadamente igual al tamano del archivo mas margen para el contexto KV. Ejemplos: i1-IQ1_S (15,4 GB), i1-IQ2_M (24,2 GB), i1-Q3_K_M (34,4 GB), i1-Q4_K_M (42,6 GB), i1-Q5_K_M (50,0 GB), i1-Q6_K (58,0 GB). Para long-context, anadir almacenamiento de KV cache proporcional a la longitud activa.
- GPU recomendadas: dos A100 40 GB o una H100 80 GB para Q4_K_M a Q6_K; dos RTX 4090 (48 GB en total) para IQ3_M a Q4_K_M; una RTX 4090 (24 GB) solo admite cuantizaciones IQ1 o IQ2 con contexto limitado; GPU de 16 GB no son suficientes para este modelo.
- Cabe en GPU de consumo: si, pero solo en configuraciones multi-GPU o en las cuantizaciones mas agresivas (IQ1/IQ2) de una unica GPU de 24 GB, con calidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores GGUF compatibles. No es un formato adecuado para vLLM o TGI (el repo no incluye pesos safetensors; el modelo base sylvestris/Llama-3.1-70B-Coherent-Literary si esta en transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Llama-3.1-70B-Coherent-Literary-i1-GGUF (analizado) | 70,5 B | Hasta 128K en la familia (no confirmado en la ficha) | llama3.1 | GGUF i1 con imatrix | Hugging Face, 9.637 descargas |
| sylvestris/Llama-3.1-70B-Coherent-Literary | 70,5 B | No disponible | llama3.1 | Safetensors (transformers) | Hugging Face (base del analizado) |
| mradermacher/Llama-3.1-70B-Coherent-Literary-GGUF (quants estaticos) | 70,5 B | No disponible | llama3.1 | GGUF estatico | Hugging Face (mismo autor) |
| Meta Llama 3.1 70B | 70,5 B | 128K | llama3.1 (con condiciones) | Safetensors y multiples GGUF | Amplia disponibilidad |

## Limitaciones y advertencias

- Modelo base: no esta entrenado para seguir instrucciones, por lo que puede no responder correctamente a prompts de tipo "haz X"; requiere formatos de completado de texto.
- Riesgo de alucinacion en contenidos factologicos; el ajuste prioriza coherencia narrativa sobre precision verificable.
- Idiomas: solo ingles documentado; no se recomienda su uso en castellano u otros idiomas.
- Licencia llama3.1: uso comercial permitido bajo la Llama 3.1 Community License, con requisitos de atribucion, politicas de uso aceptable y umbral de usuarios mensuales activos (700 millones) que obliga a solicitar licencia a Meta; revisar el texto completo de la licencia antes de desplegar en produccion.
- Repositorio pesado: 753,2 GB totales; descargar solo los archivos de la cuantizacion deseada.
- Las cuantizaciones por debajo de 3 bits (IQ1, IQ2, Q2_K) pueden degradar notablemente la coherencia narrativa; el autor marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality".
- Modelos GGUF de 70B requieren planificacion cuidadosa de la VRAM y del tamano de contexto para evitar OOM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.1-70B-Coherent-Literary-i1-GGUF
- Modelo base: https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent-Literary
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Llama-3.1-70B-Coherent-Literary-GGUF
- Pagina de resumen de descargas del autor: https://hf.tst.eu/model#Llama-3.1-70B-Coherent-Literary-i1-GGUF
- Ejemplo de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones citada en la model card: https://www.nethype.de/huggi
