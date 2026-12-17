# ExclusiveMovies/Phi-3-mini-4k-instruct

## Resumen

Phi-3-mini-4k-instruct es un modelo de lenguaje de 3.800 millones de parametros (3,8B) desarrollado por Microsoft, perteneciente a la familia Phi-3. Se trata de un modelo de tipo transformer denso, disenado para escenarios con restricciones de memoria y computo, y para aplicaciones sensibles a la latencia. El modelo fue entrenado con los datasets de Phi-3, que combinan datos sinteticos y datos filtrados de sitios web publicos, con enfasis en alta calidad y densidad de razonamiento.

La version 4K soporta una longitud de contexto de 4.096 tokens (frente a la variante de 128K de la misma familia). Tras el entrenamiento base, el modelo paso por un proceso de post-entrenamiento que incluye ajuste fino supervisado (SFT) y optimizacion de preferencias directa (DPO) para mejorar el seguimiento de instrucciones y las medidas de seguridad. La ficha corresponde a una copia subida por el usuario ExclusiveMovies, no al repositorio oficial de Microsoft, por lo que conviene verificar la integridad de los pesos antes de usarla en produccion.

Este modelo es relevante porque ofrece un rendimiento competitivo en tareas de sentido comun, comprension del lenguaje, matematicas, codigo y razonamiento logico dentro de la categoria de modelos por debajo de 13.000 millones de parametros, con un peso lo suficientemente reducido como para ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3) |
| Parametros totales | 3.821.079.552 (aproximadamente 3,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (variante 4K) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existe version GGUF en el repositorio oficial de Microsoft) |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,6 GB) |

## Arquitectura y entrenamiento

Phi-3-mini-4k-instruct es un transformer denso de 3,8B parametros. El modelo fue entrenado con los datasets de Phi-3, que incluyen datos sinteticos y datos filtrados de sitios web publicos, con un enfoque en propiedades de alta calidad y densidad de razonamiento. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion detallada del dataset.

El post-entrenamiento incorpora ajuste fino supervisado (SFT) y optimizacion de preferencias directa (DPO) para mejorar el seguimiento de instrucciones y la seguridad. La actualizacion de junio de 2024 anadio datos de post-entrenamiento adicionales que mejoraron sustancialmente el seguimiento de instrucciones, la salida estructurada y la calidad de las conversaciones multiturno, ademas de soportar explicitamente la etiqueta de sistema. El modelo requiere `transformers` version 4.41.2 o superior y utiliza codigo personalizado (`custom_code` en los tags del Hub).

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento matematico y logico, con enfasis declarado en escenarios de razonamiento denso.
- Generacion de codigo (el modelo incluye la etiqueta `code`).
- Seguimiento de instrucciones mejorado, con soporte explicito de la etiqueta de sistema.
- Salida estructurada en formatos JSON y XML (mejorada notablemente en la actualizacion de junio de 2024).
- Conversaciones multiturno con calidad mejorada tras la actualizacion.
- Capacidad multilingue limitada a ingles y frances segun los metadatos.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con un contexto de 4.096 tokens, suficiente para intercambios breves con historial reciente, y su licencia MIT facilita el despliegue comercial.
- Generacion de codigo en pipelines de desarrollo: con la etiqueta `code` y buen rendimiento en tareas de programacion, puede integrarse como asistente de autocompletado o generacion de fragmentos en entornos de desarrollo.
- Extraccion de datos estructurados: la mejora en salida JSON y XML (del 11,5 al 52,3 en JSON y del 14,4 al 49,8 en XML segun la model card) lo hace adecuado para tareas de parseo y transformacion de informacion en pipelines de datos.
- Razonamiento matematico en entornos educativos o de analisis: el modelo esta disenado para escenarios de razonamiento denso en matematicas y logica, por lo que puede emplearse en tutores automaticos o resolucion de problemas paso a paso.
- Despliegue en entornos con recursos limitados: con 3,8B parametros y cuantizacion adecuada, puede ejecutarse en GPU de consumo o incluso en CPU, lo que lo hace viable para aplicaciones edge o prototipos con presupuesto reducido.
- Clasificacion y resumen de documentos breves: su ventana de 4.096 tokens permite procesar articulos, correos o informes cortos para tareas de resumen y clasificacion en ingles o frances.
- Generacion de respuestas en aplicaciones sensibles a la latencia: el modelo esta explicitamente disenado para escenarios con restricciones de latencia, por lo que es adecuado para chatbots en tiempo real.

## Benchmarks y rendimiento

La model card proporciona resultados de la actualizacion de junio de 2024 comparados con la version original:

| Benchmark | Original | Actualizacion junio 2024 |
|---|---|---|
| Instruction Extra Hard | 5,7 | 6,0 |
| Instruction Hard | 4,9 | 5,1 |
| Instructions Challenge | 24,6 | 42,3 |
| JSON Structure Output | 11,5 | 52,3 |
| XML Structure Output | 14,4 | 49,8 |
| GPQA | 23,7 | 30,6 |
| MMLU | 68,8 | 70,9 |
| Promedio | 21,9 | 36,7 |

No se han publicado en la informacion disponible resultados de benchmarks como HumanEval o GSM8K para esta copia concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,6 GB en precision completa (fp16/bf16, segun el tamano del repo de 7,6 GB); alrededor de 4 GB con cuantizacion de 8 bits; aproximadamente 2-3 GB con cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 o GPU de datacenter para despliegues de alto throughput; RTX 4090, RTX 3090 o similares para inferencia local en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas con 4 GB o mas usando cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (version 4.41.2 o superior), llama.cpp y Ollama mediante la version GGUF del repositorio oficial de Microsoft, vLLM y TGI (no confirmado en la informacion proporcionada para esta copia).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-3-mini-4k-instruct (esta copia) | 3,8B | 4.096 | MIT | Hub de Hugging Face (copia de ExclusiveMovies) |
| Phi-3-mini-128k-instruct | 3,8B | 128.000 | MIT | Repositorio oficial de Microsoft |
| Phi-3.5-mini-instruct | 3,8B | no disponible | MIT | Repositorio oficial de Microsoft |
| Phi-3-small-8k-instruct | no disponible | 8.192 | MIT | Repositorio oficial de Microsoft |

La variante de 128K ofrece una ventana de contexto 32 veces mayor con el mismo numero de parametros, lo que la hace preferible para tareas que requieran contexto largo. La version Phi-3.5-mini-instruct es una evolucion posterior de la familia. No se dispone en la informacion proporcionada de datos de benchmarks comparativos con modelos de otros fabricantes.

## Limitaciones y advertencias

- La ventana de contexto de 4.096 tokens limita el procesamiento de documentos largos y conversaciones extensas; para esos casos conviene usar la variante de 128K.
- El soporte multilingue se limita a ingles y frances segun los metadatos; no se garantiza un rendimiento adecuado en otros idiomas, incluido el espanol.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card advierte que el modelo no esta disenado ni evaluado para todos los propositos downstream y que los desarrolladores deben evaluar y mitigar precision, seguridad y equidad antes de usarlo en escenarios de alto riesgo.
- Esta ficha corresponde a una copia subida por un tercero (ExclusiveMovies) con 0 descargas y 0 likes; no es el repositorio oficial de Microsoft, por lo que se recomienda verificar la integridad de los pesos y comparar con el repositorio original antes de usarla en produccion.
- La licencia MIT permite uso comercial, pero la model card recuerda que los desarrolladores deben cumplir las leyes y regulaciones aplicables (privacidad, cumplimiento comercial, etc.).
- El modelo requiere codigo personalizado (`custom_code`) y una version especifica de `transformers` (4.41.2 o superior), lo que puede complicar la integracion en entornos con versiones antiguas.
- No se menciona soporte de tool calling ni de agentes multi-paso en la informacion disponible, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face (esta copia): https://huggingface.co/ExclusiveMovies/Phi-3-mini-4k-instruct
- Repositorio oficial de Microsoft: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Version GGUF oficial: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf
- Version ONNX oficial: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-onnx
- Variante 128K: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Phi-3.5-mini-instruct: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Phi-3.5-MoE-instruct: https://huggingface.co/microsoft/Phi-3.5-MoE-instruct
- Phi-3.5-vision-instruct: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- Portal de Phi-3: https://azure.microsoft.com/en-us/products/phi-3
- Blog de Microsoft sobre Phi-3: https://aka.ms/Phi-3Build2024
- Informe tecnico de Phi-3: https://aka.ms/phi3-tech-report
- Phi-3 en Azure AI Studio: https://aka.ms/phi3-azure-ai
- Phi-3 Cookbook: https://github.com/microsoft/Phi-3CookBook
- Demo: https://aka.ms/try-phi3
- Licencia: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/resolve/main/LICENSE
