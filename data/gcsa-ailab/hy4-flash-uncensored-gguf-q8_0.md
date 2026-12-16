# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0

## Resumen
Hy4-Flash-Uncensored-GGUF-Q8_0 es una cuantizacion GGUF en formato Q8_0 del modelo Hy4-Flash-Uncensored, publicado por GCSA-AiLab. El modelo base deriva de Tencent Hy4 Flash, al que se le ha aplicado una tecnica de "abliteration" (eliminacion de comportamientos de rechazo) y se le ha fusionado un LoRA denominado ARA. El resultado es un modelo conversacional de gran tamano orientado a generacion de texto y, segun la model card, con soporte de entrada de imagen mediante un proyector multimodal (`mmproj`).

El repositorio contiene exclusivamente los pesos cuantizados en Q8_0, divididos en nueve partes GGUF con un total aproximado de 217,8 GiB en descarga. Los metadatos del Hub indican 218.938.353.741 parametros en los pesos completos. El modelo declara soporte para ingles y chino, y se distribuye bajo una licencia "other" que remite a la Tencent Hy License.

Su relevancia radica en que ofrece una variante sin filtros de rechazo de un modelo de escala grande (mas de 200.000 millones de parametros) en un formato cuantizado de alta precision (Q8_0) y con soporte multimodal, lo que permite desplegarlo en entornos locales o privados con backends compatibles con GGUF, siempre que se disponga de hardware de gama muy alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Tencent Hy4 Flash; se menciona soporte de "Engram" en runtime) |
| Parametros totales | 218.938.353.741 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica variante en este repositorio) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other (Tencent Hy License) |
| Formato de pesos | GGUF (9 partes, ~217,8 GiB) + proyector de vision `hy4_trial22_mmproj.gguf` |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo. La model card indica que el modelo deriva de Tencent Hy4 Flash y que requiere un runtime con soporte de "Hy4 Flash" y "Engram". Se trata, por tanto, de una arquitectura propietaria o especifica del ecosistema Tencent Hy, no descrita en detalle en los materiales proporcionados.

Respecto al entrenamiento, la model card unicamente senala que el LoRA "ARA" ya esta fusionado en Tencent Hy4 Flash y que se ha aplicado abliteration para modificar el comportamiento de rechazo. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion Q8_0 es el unico proceso de compresion documentado, y el proyector multimodal `mmproj` sugiere soporte de vision, aunque la model card advierte que la inferencia de imagen debe validarse por separado.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de entrada de imagen mediante el proyector `hy4_trial22_mmproj.gguf` (requiere validacion separada segun la model card).
- Comportamiento sin rechazos ("uncensored") gracias a la abliteration aplicada, lo que amplia el rango de respuestas pero debilita las salvaguardas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a en y zh segun los metadatos.
- Modo "thinking": no disponible.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con la version base, util para analizar como se degradan las salvaguardas.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o narrativa donde se requiere un tono sin filtros, aprovechando el comportamiento "uncensored".
- Analisis de imagenes en entornos privados: con el proyector `mmproj` se pueden procesar imagenes localmente, aunque la model card exige validar la inferencia de imagen por separado.
- Procesamiento de documentos en chino e ingles: tareas de resumen, extraccion y clasificacion en ambos idiomas gracias al soporte declarado.
- Despliegue en entornos aislados: al estar en formato GGUF y ser descargable, puede ejecutarse en infraestructura propia sin depender de APIs externas, adecuado para datos sensibles.
- Evaluacion de backends GGUF: sirve como caso de prueba de runtimes con soporte de Hy4 Flash y Engram, dado que la model card advierte que no cualquier backend puede ejecutarlo.
- Experimentacion con modelos de mas de 200.000 millones de parametros en cuantizacion Q8_0: util para medir latencia y throughput en hardware de gama alta antes de adoptar el modelo en produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 218.938.353.741 parametros en Q8_0 (aproximadamente 8 bits por peso), los pesos ocupan del orden de 218 GB, por lo que se requiere hardware con memoria muy superior a 200 GB para cargar el modelo completo en una sola GPU.
- GPU recomendadas: no disponible en la informacion. Por el tamano, solo aceleradores de gama muy alta (clase H100/H200 con 80-141 GB, o configuraciones multi-GPU) podrian albergar los pesos; se requiere verificar compatibilidad con el runtime.
- Cabe en GPU consumer: no. Ni siquiera una RTX 4090 (24 GB) puede cargar el modelo completo; seria necesario repartir entre varias GPU o usar memoria del sistema con backends que lo permitan.
- Opciones de despliegue: la model card menciona oMLX como backend de descarga y ejecucion, y advierte que se necesita un build con soporte de Hy4 Flash y Engram. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de rendimiento ni caracteristicas de modelos comparables de la misma categoria (mas de 200.000 millones de parametros en GGUF Q8_0 con abliteration).

## Limitaciones y advertencias
- La abliteration modifica el comportamiento de rechazo y puede debilitar las salvaguardas; la model card advierte explicitamente de revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no documentado, pero inherente a modelos de lenguaje de gran escala; no hay benchmarks que lo cuantifiquen.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay soporte confirmado para castellano ni otros idiomas.
- Restricciones de licencia: licencia "other" (Tencent Hy License); es necesario revisar los terminos upstream y las leyes aplicables antes de uso comercial, y conservar avisos de licencia, copyright y atribucion al redistribuir.
- Requisitos de runtime especificos: necesita un build con soporte de Hy4 Flash y Engram; la model card advierte que una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- Inferencia de imagen no validada: la model card indica que debe validarse por separado.
- Coste de hardware muy elevado: mas de 200 GB de pesos en Q8_0 implican infraestructura de gama muy alta, lo que limita su uso en produccion.
- No se documentan capacidades de tool calling, agentes ni contexto largo; su ausencia en la informacion debe tratarse como no confirmada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Guia original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/tree/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd
- Licencia (Tencent Hy License): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/pt.md
