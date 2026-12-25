# jamescaden/DudZ-Qwen4-Pocket-Lean-Experimental

## Resumen

DudZ-Qwen4-Pocket-Lean-Experimental es un repositorio de cuantizacion experimental publicado por el usuario jamescaden (marca DudZ) que contiene dos conversiones GGUF independientes de Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del modelo base. La variante "Pocket" parte del checkpoint oficial de Qwen (GGUF de texto de 19,039 GB) y la variante "Lean Uncensored" parte de la derivacion comunitaria OpenUncensored del mismo modelo (GGUF de texto de 21,920 GB).

El objetivo declarado es explorar configuraciones de cuantizacion de precision mixta para reducir el peso en disco y mejorar la velocidad de decodificacion en GPU de consumo, en concreto una RTX 5090. El autor presenta una comparativa local sobre 200 preguntas diagnosticas (100 originales mas 100 adicionales) donde la variante Pocket obtiene 97 puntos frente a 94 del baseline Q4 y 99 del BF16 de Qwen.

Su relevancia es limitada y de caracter investigador: se trata de conversiones con perdida, probadas con un unico slot, decodificacion greedy, contexto de 4096 tokens y modo de razonamiento desactivado, sin resultados publicados de benchmarks estandar ni compatibilidad verificada con telefonos. Los archivos requieren una build de llama.cpp que soporte la arquitectura qwen4exp y los tipos de cuantizacion empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4 (arquitectura qwen4exp en llama.cpp segun el autor) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura del modelo base indica 35B totales A3B |
| Parametros activos | 3B segun la nomenclatura A3B del modelo base |
| Longitud de contexto | No disponible oficialmente; en la evaluacion del autor se uso una ventana de 4096 tokens |
| Tipos de cuantizacion | Precision mixta en formato GGUF (configuracion no detallada; el autor indica que requiere una build de llama.cpp que soporte los tipos usados) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos de texto) mas proyector de vision GGUF opcional de 0,899 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, lo que permite una decodificacion rapida al activar solo una fraccion de la red por token. El repositorio no documenta el proceso de entrenamiento del modelo base original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio es exclusivamente la cuantizacion. El autor convirtio cada checkpoint por separado y selecciono una configuracion GGUF de precision mixta para cada fuente, sin mezclar pesos entre modelos. Ambas variantes incluyen un proyector de vision opcional independiente. El autor advierte que son conversiones con perdida y de caracter experimental, y que ni Qwen ni OpenUncensored produjeron estas conversiones. La variante Lean Uncensored se basa en un derivado comunitario sin censura, de ahi su denominacion.

## Capacidades

- Generacion de texto conversacional en un pipeline de text-generation.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque no hay evaluaciones publicadas en este repositorio.
- Capacidad multimodal limitada: ambas variantes incluyen un proyector de vision opcional de 0,899 GB; el autor solo verifico la carga con una imagen de un cuadrado azul, sin medir precision visual amplia.
- Modo de razonamiento (etiquetas think) presente en el modelo base, desactivado durante la evaluacion del autor.
- La variante Lean Uncensored elimina o reduce los filtros de contenido del modelo original, segun su designacion upstream.
- No se documenta soporte de tool calling, function calling, agentes, audio ni otros idiomas distintos de los del modelo base (que no se especifican).

## Casos de uso

- Evaluacion local de configuraciones de cuantizacion: investigadores que quieran comparar precision mixta GGUF frente a baselines Q4 sobre un MoE de 35B activando solo 3B parametros, usando el harness de 200 preguntas del autor como referencia.
- Despliegue en GPU de consumo: la variante Pocket (19,039 GB de pesos de texto) permite cargar un MoE de 35B en una RTX 5090 con cuantizacion agresiva, con velocidades de decodificacion medidas de 205,12 tokens/s en el entorno del autor.
- Pruebas de pipelines de vision-lenguaje basicos: para prototipos que solo necesiten describir imagenes sencillas, se puede cargar el proyector opcional de 0,899 GB junto con los pesos de texto; no es adecuado para tareas de vision fina sin validacion adicional.
- Investigacion sobre derivaciones sin censura: la variante Lean Uncensored permite estudiar el comportamiento de un modelo comunitario sin filtros en entornos controlados de investigacion, asumiendo el riesgo de contenido sensible.
- Integracion en llama.cpp para experimentacion offline: el formato GGUF y la arquitectura qwen4exp permiten ejecutar el modelo en builds especificas de llama.cpp para pruebas de inferencia local sin infraestructura cloud.
- Comparativa de rendimiento BF16 frente a cuantizado: los datos del autor (8,83 tokens/s en BF16 frente a 205,12 tokens/s en Pocket) sirven como referencia para decidir el trade-off entre precision y velocidad en hardware consumer.
- Banco de pruebas de seguridad: la diferencia de 99/200 (Qwen BF16) frente a 80/200 (Community BF16) en el diagnostico del autor puede usarse para analizar como el ajuste sin censura afecta a la calidad de respuestas factuales.

## Benchmarks y rendimiento

El autor publica una comparativa local en inferencia con un solo slot, decodificacion greedy, contexto de 4096 tokens y razonamiento desactivado, sobre 200 preguntas diagnosticas (100 originales mas 100 adicionales). No son benchmarks estandarizados.

| Fuente y conversion | Puntuacion estricta /200 | Conservadas de BF16 | Perdidas | Ganadas | Tokens/s | Listo (segundos) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen BF16 | 99 | 99 | 0 | 0 | 8,83 | 20,39 |
| Qwen Q4 baseline | 94 | 86 | 13 | 8 | 220,90 | 12,21 |
| DudZ Pocket | 97 | 87 | 12 | 10 | 205,12 | 10,74 |
| Community BF16 | 80 | 80 | 0 | 0 | 8,81 | 19,80 |
| Community Q4 baseline | 78 | 68 | 12 | 10 | 221,34 | 11,81 |
| DudZ Lean Uncensored | 84 | 70 | 10 | 14 | 205,27 | 12,10 |

El autor senala que las conversiones BF16 requirieron offload parcial, por lo que sus tiempos combinan efectos de precision y de colocacion en memoria. Respecto a sus controles Q4, ambas variantes DudZ puntuan mejor en el diagnostico pero decodifican mas lento (205 frente a 220-221 tokens/s). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos de texto ocupan 19,039 GB (Pocket) y 21,920 GB (Lean Uncensored); el proyector de vision opcional anade 0,899 GB. No se detallan requisitos de VRAM para contexto adicional ni para KV cache.
- GPU recomendadas: el autor solo valido el modelo en una RTX 5090 de escritorio; no hay datos de otras GPU.
- GPU de consumo: cabe en tarjetas con 24 GB o mas de VRAM si se cargan los pesos en GPU completa; con tarjetas de 16 GB requeriria offload parcial o cuantizaciones adicionales no documentadas.
- Compatibilidad movil: el autor indica explicitamente que la compatibilidad con telefonos no ha sido establecida, pese al nombre "Pocket".
- Opciones de despliegue: llama.cpp en una build que soporte la arquitectura qwen4exp y los tipos de cuantizacion del repositorio. No se documenta soporte en vLLM, Ollama, TGI ni otros runners.
- Rendimiento medido: 205,12 tokens/s en Pocket y 205,27 tokens/s en Lean Uncensored (un slot, greedy, 4096 tokens de contexto, RTX 5090); tiempos de carga de 10,74 y 12,10 segundos respectivamente. No hay datos de latencia en otros contextos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el diagnostico del autor | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DudZ Qwen4 Pocket | 35B A3B (56,4B en metadatos del Hub) | 4096 tokens probados | 97/200 | GGUF | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B BF16 (base oficial) | 35B A3B | No disponible | 99/200 en BF16 segun el autor | BF16 | Apache-2.0 (heredada) | Hugging Face, repo oficial Qwen |
| Qwen4-35B-A3B Q4 baseline | 35B A3B | 4096 tokens probados | 94/200 | GGUF | Apache-2.0 | Conversion del autor, archivo mayor omitido |
| OpenUncensored Qwen4-35B-A3B-Uncensored BF16 | 35B A3B | No disponible | 80/200 | BF16 | No disponible | Hugging Face, derivado comunitario |

Los datos de parametros y contexto de los modelos comparables provienen solo de la informacion del repositorio; no hay informacion adicional sobre alternativas publicas de la misma categoria.

## Limitaciones y advertencias

- Conversiones con perdida: el autor las describe como estudios de cuantizacion de caracter experimental; se pierden respuestas correctas respecto al BF16 (12 y 10 preguntas perdidas en el diagnostico local).
- Evaluacion muy limitada: 200 preguntas en un unico entorno, un slot, decodificacion greedy, contexto de 4096 tokens y razonamiento desactivado; no hay benchmarks estandar ni pruebas multilingues.
- Vision no validada: solo se comprobo la carga del proyector con un cuadrado azul; no hay medicion de precision visual, por lo que no debe usarse para tareas de vision sin evaluacion propia.
- Variante Lean Uncensored: proviene de un derivado comunitario sin censura que, segun el autor, puede producir contenido sensible o inapropiado; ademas obtiene 80/200 en BF16 frente a 99/200 del original oficial, lo que indica una degradacion apreciable de calidad.
- Dependencia de una build concreta: requiere llama.cpp con soporte para qwen4exp y los tipos de cuantizacion usados, lo que reduce la portabilidad a runners estandar.
- Licencia Apache-2.0 declarada en el repositorio, pero no se documenta el cumplimiento de licencias upstream ni restricciones adicionales del derivado comunitario; conviene revisar NOTICE y LICENSE antes de uso comercial.
- Sin adopcion ni validacion externa: 0 descargas y 0 likes en el Hub, sin publicacion asociada ni revisiones de terceros.
- No se especifican idiomas soportados ni longitud de contexto oficial; no debe asumirse mas de 4096 tokens sin pruebas propias.
- Riesgo de alucinacion inherente al modelo base, no evaluado en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jamescaden/DudZ-Qwen4-Pocket-Lean-Experimental
- Modelo base oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Derivado comunitario sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Archivos de referencia del repositorio: NOTICE, LICENSE y SHA256SUMS.txt (en la raiz del repositorio)
