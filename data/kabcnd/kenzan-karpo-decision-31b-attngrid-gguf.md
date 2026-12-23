# kabcnd/Kenzan-Karpo-Decision-31B-AttnGrid-GGUF

## Resumen

Kenzan-Karpo-Decision-31B-AttnGrid-GGUF es una cuantizacion GGUF en formato IQ2_XXS del modelo Karpo-Decision-31B de MachinePulseAI, a su vez derivado de google/gemma-4-31B-it. Lo publica el usuario kabcnd en Hugging Face y esta orientado a ejecucion local en Apple Silicon, concretamente a un Mac mini M6 con 16 GB de memoria unificada. El modelo se presenta como un "decision model" de tipo system-one, es decir, un modelo afinado para emitir decisiones o juicios rapidos y concisos en lugar de razonamiento extendido.

El repositorio pesa 13,0 GB y contiene pesos cuantizados a 2 bits (IQ2_XXS) con una matriz de importancia (imatrix) generada para preservar las capas mas sensibles a esa agresiva reduccion de precision. Los metadatos del Hub indican 30.697.345.596 parametros totales en el modelo original. La arquitectura subyacente es la de Gemma 4 31B en su variante instruct, de la que no se dispone de detalle tecnico en la informacion proporcionada.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de 31B en un equipo de 16 GB de RAM unificada, algo inviable con cuantizaciones de 4 o 5 bits. El acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: google/gemma-4-31B-it) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS (GGUF, con imatrix) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | mitnc-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 13,0 GB |
| Modelo base | MachinePulseAI/karpo-decision-31B, google/gemma-4-31B-it |
| Acceso | Restringido (gated) |
| Descargas | 1.092 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los datos disponibles. Los metadatos indican que deriva de google/gemma-4-31B-it a traves de MachinePulseAI/karpo-decision-31B, por lo que hereda la arquitectura de la familia Gemma 4, pero no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas de atencion o dimension de embeddings.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. El etiquetado "decision-model" y "system-one" sugiere un ajuste fino orientado a tareas de decision rapida, pero no se documenta el metodo. La cuantizacion IQ2_XXS se ha realizado con imatrix, una tecnica que pondera la importancia de cada tensor para minimizar la perdida de calidad a 2 bits. Los tags "attngrid" y "pingrid" apuntan a alguna forma de gestion de atencion o particionado de pesos especifica del autor, sin documentacion publica disponible.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Modelo de decision ("decision model", "system-one"): orientado a emitir juicios o respuestas concisas, no a cadenas de razonamiento largas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el enfoque system-one sugiere lo contrario.
- Capacidades multilingues: limitadas a ingles y ruso segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion en Apple Silicon con 16 GB de memoria unificada, segun los tags del repositorio.

## Casos de uso

- Clasificacion y enrutamiento de peticiones en local: el modelo puede actuar como clasificador de intenciones o router en un pipeline de agentes, emitiendo una etiqueta de decision por peticion. Su naturaleza system-one y su tamano reducido en disco (13 GB) lo hacen adecuado para un nodo de decision en un Mac mini.
- Filtrado previo de contenido en ingles y ruso: dado su perfil de decision rapida, puede usarse como primera capa de moderacion o triaje antes de pasar la peticion a un modelo mayor.
- Asistente conversacional offline en Apple Silicon: con 16 GB de memoria unificada el modelo cabe en un Mac mini M6, lo que permite un asistente local sin dependencia de la nube para conversaciones en ingles o ruso.
- Evaluacion de opciones en herramientas de soporte a la decision: el modelo puede recibir un conjunto de alternativas y emitir una recomendacion breve, integrado en un script o CLI.
- Prototipado de pipelines de generacion de texto en entornos con RAM limitada: sirve para validar prompts y flujos antes de migrar a una cuantizacion mayor o a un modelo en servidor.
- Generacion de respuestas cortas en sistemas embebidos o de borde: su baja huella en disco y el formato GGUF permiten desplegarlo con llama.cpp en equipos sin GPU dedicada.
- Experimentacion con cuantizacion IQ2_XXS e imatrix: util para investigadores que quieran evaluar la degradacion de calidad a 2 bits frente a cuantizaciones de 4 o 8 bits del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa 13,0 GB en disco; con la sobrecarga de contexto y buffers de llama.cpp se estima un uso de entre 14 y 16 GB de memoria, coherente con el tag "16gb" y "mac-mini-m6".
- GPU recomendadas: no se especifican. El modelo esta orientado a Apple Silicon (memoria unificada) y a CPU via llama.cpp.
- Cabe en GPU de consumo: con 16 GB de VRAM (por ejemplo, RTX 4080/4090 de 16-24 GB) es probable que quepa, aunque no hay confirmacion en la informacion proporcionada. En GPUs de 8-12 GB no cabe.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) son las opciones naturales para GGUF. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kenzan-Karpo-Decision-31B-AttnGrid-GGUF | 30,7B | No disponible | GGUF IQ2_XXS | mitnc-1.0 | Cuantizacion a 2 bits, acceso gated, en/ru |
| google/gemma-4-31B-it | 31B (aprox.) | No disponible | safetensors | Gemma Terms | Modelo base original, precision completa |
| MachinePulseAI/karpo-decision-31B | 30,7B | No disponible | safetensors | No disponible | Modelo intermedio antes de cuantizar |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 2 bits (IQ2_XXS) introduce una degradacion de calidad significativa frente al modelo en precision completa; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga, lo que puede limitar su uso automatizado en CI/CD.
- La licencia mitnc-1.0 (etiquetada como "other") no es una licencia estandar conocida; deben revisarse los terminos exactos antes de cualquier uso comercial. Ademas, al derivar de Gemma 4, pueden aplicar restricciones adicionales de la licencia de Google.
- Idiomas soportados limitados a ingles y ruso; no hay evidencia de buen rendimiento en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Los modelos de decision tienden a emitir respuestas seguras pero pueden fallar en tareas que requieren matiz.
- No hay documentacion sobre sesgos, contexto maximo ni comportamiento en produccion.
- El modelo tiene 0 likes y una documentacion minima; se recomienda validacion propia antes de usarlo en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Karpo-Decision-31B-AttnGrid-GGUF
- Modelo base intermedio: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
