# mradermacher/ngo-nepali-llm-4b-GGUF

## Resumen

NGO Nepali LLM 4B es un modelo de lenguaje publicado originalmente por el usuario nepalgetonline bajo el identificador `nepalgetonline/ngo-nepali-llm-4b`, y redistribuido en formato GGUF por mradermacher bajo el nombre `mradermacher/ngo-nepali-llm-4b-GGUF`. Por su denominacion esta orientado al idioma nepalí, aunque la informacion disponible en el repositorio no confirma idiomas soportados ni composicion del corpus de entrenamiento. El repositorio redistribuido contiene unicamente cuantizaciones estaticas del modelo original, no los pesos en precision completa.

El dato mas relevante y a la vez contradictorio es el recuento de parametros: la metadata de safetensors indica 478.088.384 parametros, es decir, aproximadamente 0,48 mil millones, muy lejos de los 4 mil millones que sugiere el nombre del modelo. Esta discrepancia puede deberse a que el repositorio GGUF solo incluya un subconjunto de tensores o a un error de publicacion; conviene verificarlo antes de cualquier uso en produccion. El tamano del repositorio es de 1,6 GB.

La relevancia practica es limitada: cero descargas y cero likes en el momento de la consulta, licencia no declarada y ausencia de model card detallada. Se trata de un artefacto de cuantizacion derivado, no de un modelo con documentacion tecnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only) |
| Parametros totales | 478.088.384 segun metadata safetensors; el nombre indica 4B (discrepancia sin resolver) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible (el nombre sugiere nepalí) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con llama.cpp) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo original `nepalgetonline/ngo-nepali-llm-4b`: ni tipo de transformer, ni numero de capas, ni dimension de atencion, ni mecanismo de atencion. Tampoco se documenta el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento.

Lo unico verificable es el proceso de cuantizacion aplicado por mradermacher, que sigue su flujo habitual con llama.cpp: version de cuantizacion 2, tensor de salida cuantizado, conversion desde formato Hugging Face y generacion de un conjunto estandar de cuantizaciones K-quant e i-quant (IQ4_XS). No se incluye informacion sobre decodificacion especulativa, atencion lineal ni ninguna innovacion tecnica.

## Capacidades

- Generacion de texto autoregresiva basica, asumiendo un transformer decoder-only estandar.
- Capacidad multilingue: no confirmada; el nombre apunta a nepalí, pero no hay evaluacion publicada.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Modo thinking, vision o audio: no disponible.
- Codigo y matematicas: no evaluado en la informacion disponible.

## Casos de uso

- Prototipado de procesamiento de texto en nepalí: util como punto de partida para experimentar con generacion de texto en ese idioma en entornos con recursos muy limitados, dado el reducido tamano de los pesos.
- Inferencia en CPU o GPU de gama baja: al ocupar pocos cientos de MB en cuantizaciones Q4, permite desplegar un chatbot sencillo en hardware modesto con llama.cpp u Ollama.
- Pruebas de pipelines de cuantizacion: sirve como caso de estudio para validar el flujo de conversion HF a GGUF y comparar calidad entre Q2_K, Q4_K_M y Q8_0.
- Filtrado o clasificacion de texto a pequena escala: con ajuste fino ligero podria adaptarse a tareas de etiquetado simple, siempre que se valide antes la calidad real del modelo base.
- Educacion y demostraciones: adecuado para talleres donde se explique el ciclo completo de publicacion de un modelo en Hugging Face y su cuantizacion.
- Generacion de texto offline en dispositivos embebidos: el formato GGUF y el tamano reducido permiten ejecucion local sin conexion, aunque la calidad no esta garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3-0,5 GB en Q4_K_M para el recuento de 478 M de parametros; en torno a 1 GB en x-f16. Si el modelo real fuese de 4B, las cifras subirian a 2,5-3 GB en Q4_K_M y unos 8 GB en f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente para el escenario de 478 M; para un hipotetico 4B bastaria una RTX 3060 de 12 GB.
- Cabe en GPU consumer: si, con margen amplio en el escenario de 478 M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no aceptan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NGO Nepali LLM 4B (este) | 478 M segun metadata / 4B nominal | no disponible | no disponible | GGUF | Sin benchmarks ni model card detallada |
| Qwen2.5-0.5B-Instruct | 0,49 B | 32 768 | Apache 2.0 | safetensors, GGUF | Multilingue, benchmarks publicados |
| Gemma 2 2B | 2,6 B | 8 192 | Gemma Terms | safetensors, GGUF | Buen rendimiento en tareas generales |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 192 | Apache 2.0 | safetensors, GGUF | Enfocado a eficiencia en dispositivo |

La comparacion es orientativa: no existen datos de rendimiento del modelo evaluado que permitan una confrontacion cuantitativa.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre (4B) y los parametros declarados en safetensors (478 M); hay que verificar que el repositorio contiene el modelo completo.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Ausencia total de model card, benchmarks e idiomas declarados en el repositorio redistribuido.
- Riesgo elevado de alucinacion y baja calidad esperable en un modelo de este tamano sin documentacion de alineamiento.
- Sesgos desconocidos: sin informacion sobre el corpus de entrenamiento no es posible evaluar sesgos de genero, etnicos o politicos.
- Cero descargas y cero likes: no hay validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-09) en la metadata, lo que sugiere posibles inconsistencias en el registro del repositorio.
- No apto para produccion sin una evaluacion previa exhaustiva en la tarea objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ngo-nepali-llm-4b-GGUF
- Modelo original: https://huggingface.co/nepalgetonline/ngo-nepali-llm-4b
- Referencia de cuantizaciones de mradermacher (resultado de busqueda, no verificado): http://go/v1/AdnoGmfm3hF4axmOsAERsZ3U-YTQH7akMYzypp9Qg6wJ9pYh3vSFK0dk69Vxd0hQhGiIf5ObRbEg7VQNOUIDLVF3RcIBjP-vnINcOnCPzWMbTLCZc7Ny6NajjOu1HthoGq1FjDxsYtpviR0o8NoABiWozWRBE65_sblpDVJPHk3pRfpe0AY_dAk8SZHhLXwdf1J34oJhUksSkoh4CI10Bm1WfVN4_nmobamxvhWeSXvJAQ
