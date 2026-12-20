# mradermacher/voltron-1.4-mini-abliterated-i1-GGUF

## Resumen

Voltron 1.4 mini abliterated es un modelo de lenguaje de ~1.990 millones de parametros (aproximadamente 2 mil millones) derivado de la familia LFM3 de Liquid AI, en su variante "abliterated", una tecnica de edicion de pesos que elimina la direccion de rechazo del modelo para reducir sus negativas a responder. El modelo original ha sido publicado por el usuario strangehuman y esta cuantizacion en formato GGUF ha sido generada por mradermacher con el metodo i1 (imatrix), pensada para ejecucion local eficiente.

La ficha que nos ocupa corresponde a la version cuantizada en GGUF, con un repositorio de 24,3 GB que agrupa mas de veinte niveles de cuantizacion, desde IQ1_S (0,7 GB) hasta Q6_K (1,7 GB). El modelo esta etiquetado para generacion de texto, codigo y razonamiento, con soporte unicamente para ingles y una licencia lfm1.0 (marcada como "other" en el Hub). Su relevancia actual radica en que permite desplegar un modelo conversacional de ~2B en hardware de consumo muy modesto, incluyendo GPUs integradas o portatiles, con la flexibilidad de elegir el equilibrio tamano/calidad segun el presupuesto de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; detalles internos no disponibles) |
| Parametros totales | 1.990.945.600 (~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones i1); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI, etiquetada en el Hub con los tags "lfm3" y "liquid". No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion (lineal o completa), datos de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO. La variante "abliterated" implica una edicion de pesos orientada a suprimir la direccion de rechazo, lo que reduce la tendencia del modelo a negarse a responder peticiones, a costa de una posible perdida de alineamiento y de seguridad.

La cuantizacion ha sido realizada por mradermacher con el metodo i1 (imatrix), que utiliza una matriz de importancia generada a partir de datos de calibracion para minimizar el error de cuantizacion en pesos sensibles. Se ofrecen tanto cuantizaciones estaticas (repositorio hermano `voltron-1.4-mini-abliterated-GGUF`) como las i1 de este repositorio, con el archivo `imatrix.gguf` incluido para quien quiera generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multiturno (tag "conversational").
- Generacion de codigo (tag "code").
- Razonamiento (tag "reasoning"); no se especifica si existe un modo de pensamiento explicito ni etiquetas think.
- Compatible con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras tipo TGI o servidores compatibles con la API de OpenAI.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se mencionan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: con ~2B de parametros y cuantizaciones de 1,3 GB (Q4_K_M), el modelo puede ejecutarse en un portatil con GPU integrada o en una Raspberry Pi con suficiente RAM, ofreciendo respuestas en tiempo real sin conexion a la nube.
- Generacion de codigo en editores locales: la etiqueta "code" indica que el modelo esta orientado a completar y generar codigo; su tamano permite integrarlo en extensiones de VS Code o plugins de autocompletado que corren en la maquina del desarrollador.
- Prototipado rapido de aplicaciones de razonamiento: para pruebas de concepto que requieran cadenas de razonamiento sencillas, un modelo de 2B cuantizado a Q5_K_M (1,5 GB) permite iterar sin coste de API.
- Filtrado y clasificacion de texto en pipelines de datos: el modelo puede usarse para tareas de etiquetado o resumen de documentos en ingles dentro de un flujo batch, donde la latencia no es critica y el coste por token debe ser minimo.
- Educacion e investigacion sobre tecnicas de abliteration: al ser una variante abliterated, es un caso de estudio util para investigadores que quieran comparar el comportamiento de un modelo alineado frente a uno con la direccion de rechazo eliminada.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse completamente en local via llama.cpp u Ollama, permite procesar datos sensibles en ingles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,7 GB (IQ1_S) y 1,7 GB (Q6_K) solo para los pesos; anadir entre 0,5 y 1 GB adicional para la cache KV y el contexto, dependiendo de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien funciona en CPU con AVX2.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna, incluidas integradas con memoria compartida suficiente (Intel Iris Xe, Apple Silicon con 8 GB unificados).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python; tambien es compatible con endpoints (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de ~2B cuantizado a Q4_K_M en una RTX 4060 es razonable esperar decenas de tokens por segundo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Voltron 1.4 mini abliterated i1 GGUF | ~2B | no disponible | lfm1.0 | GGUF | Variante abliterated, solo ingles |
| Llama 3.2 1B Instruct | 1,2B | 128K | Llama 3.2 Community | GGUF, safetensors | Modelo oficial de Meta, multilingue |
| Qwen2.5 1.5B Instruct | 1,5B | 32K | Apache 2.0 | GGUF, safetensors | Multilingue, buena licencia |
| Gemma 2 2B IT | 2,6B | 8K | Gemma Terms | GGUF, safetensors | Modelo de Google, ingles y otros |

La comparativa se basa en datos publicos de los modelos alternativos; para Voltron no se dispone de contexto ni benchmarks, por lo que la comparacion en rendimiento no es posible.

## Limitaciones y advertencias

- La variante abliterated elimina la direccion de rechazo, lo que reduce el alineamiento de seguridad y puede producir respuestas inapropiadas o daninas; no es recomendable para aplicaciones orientadas al publico sin filtros adicionales.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a modelos de ~2B, especialmente en tareas de conocimiento factual o razonamiento complejo.
- La licencia lfm1.0 ("other") puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en produccion.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- El repositorio ocupa 24,3 GB en total; descargar solo el archivo de cuantizacion deseado para evitar consumo innecesario de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/voltron-1.4-mini-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/strangehuman/voltron-1.4-mini-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/voltron-1.4-mini-abliterated-GGUF
- Pagina de conveniencia del autor: https://hf.tst.eu/model#voltron-1.4-mini-abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
