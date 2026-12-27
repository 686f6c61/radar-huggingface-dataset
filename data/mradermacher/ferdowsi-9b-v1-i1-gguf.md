# mradermacher/ferdowsi-9b-v1-i1-GGUF

## Resumen

`mradermacher/ferdowsi-9b-v1-i1-GGUF` es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo `ClueyLabs/ferdowsi-9b-v1`, un modelo bilingue persa-ingles de aproximadamente 9.197 millones de parametros (9,2B) etiquetado como "research-preview". El trabajo de cuantizacion lo publica mradermacher (nethype GmbH), y toma como base los pesos originales de ClueyLabs en formato safetensors.

El modelo base se presenta como derivado de la familia Qwen 3.5 (segun los tags `qwen3.5`, `persian`, `farsi`, `iran`, `bilingual`), con soporte declarado de tool calling y de modo de razonamiento (etiquetas think), orientado a usuarios persafonos que necesitan un asistente conversacional con herramientas a un tamano desplegable en una sola GPU. La contribucion practica de esta ficha concreta es ofrecer 27 variantes GGUF desde 3,1 GB (IQ1_S) hasta 7,7 GB (Q6_K), lo que permite ejecutar el modelo en GPUs de consumo de 8-12 GB con calidad controlada.

Su relevancia radica en la escasa oferta de modelos abiertos de ~9B con cobertura real de farsi y ingles y licencia Apache 2.0, lo que facilita su adopcion comercial sin restricciones de uso derivadas de licencias copyleft. Ademas, la disponibilidad simultanea de pesos safetensors (para vLLM/transformers) y GGUF (para llama.cpp/Ollama) cubre tanto despliegues de servidor como inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.5 (segun tags de la model card; detalles de capas y atencion no disponibles) |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien disponibles cuantizaciones estaticas en el repo `ferdowsi-9b-v1-GGUF` |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix/i1) en este repo; safetensors en el modelo base `ClueyLabs/ferdowsi-9b-v1` |

## Arquitectura y entrenamiento

La model card no proporciona detalles tecnicos de arquitectura mas alla del tag `qwen3.5`, que sugiere una arquitectura transformer derivada de la familia Qwen 3.5, con atencion estandar, tokenizer multilingue y soporte de tool calling. La ficha de cuantizacion tampoco documenta el proceso de entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset, ni si se aplicaron fases de RLHF, DPO o SFT posterior. El tag `research-preview` indica que el modelo base se distribuye como vista previa de investigacion y no como un lanzamiento estable.

La innovacion tecnica de esta publicacion concreta es el uso de cuantizacion imatrix (`i1`) con pesos calibrados para minimizar la degradacion de perplejidad a bajos bits, una tecnica que permite comprimir el modelo hasta 3,1 GB (IQ1_S) manteniendo coherencia razonable. La model card indica que el modelo base es multimodal (menciona archivos `mmproj` que, si existen, se alojan en el repositorio estatico `ferdowsi-9b-v1-GGUF`), aunque no se detallan capacidades de vision en los tags del repo principal.

## Capacidades

- Generacion de texto conversacional en persa y en ingles, con soporte declarado de codigo y matematicas derivado de la base Qwen 3.5 (no se aportan benchmarks).
- Tool calling / function calling: la model card lo incluye como tag (`tool-calling`), lo que indica soporte de llamadas a herramientas en el modelo base.
- Modo de razonamiento con etiquetas think (`thinking`), que permite separar la cadena de pensamiento de la respuesta final.
- Capacidad multimodal potencial: la model card describe el modelo como "vision model" y remite los archivos `mmproj` al repositorio estatico, aunque no se documenta que tareas visuales cubre.
- Conversacion multi-turno (`conversational`), con soporte de formatos de chat compatibles con endpoints (`endpoints_compatible`).
- Compatibilidad de despliegue con transformers, vLLM (en safetensors) y llama.cpp/Ollama (en GGUF).

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multi-turno en farsi con respuesta natural, y su tamano de 9B permite desplegarlo en una GPU de consumo o en una instancia economica de cloud, con licencia Apache 2.0 que no restringe el uso comercial.
- Asistente bilingue interno para equipos hispanohablantes con socios iranies: se usa como traductor y generador de borradores en farsi e ingles, con tool calling para consultar bases de datos o calendarios en ambos idiomas.
- Automatizacion de flujos con agentes: el soporte de tool calling y de etiquetas think permite construir agentes que planifican, invocan funciones y resumen resultados en un solo modelo pequeño, evitando API externas para datos sensibles.
- Desarrollo de aplicaciones de codigo para mercados persas: el modelo puede asistir en generacion de codigo y documentacion tecnica en ingles, con respuestas en persa cuando el usuario lo solicite, util para equipos locales que trabajan con documentacion internacional.
- Procesamiento de documentos legales o gubernamentales en persa: clasificacion, resumen y extraccion de entidades en un modelo local, sin enviar datos fuera de la organizacion, gracias a la disponibilidad de cuantizaciones GGUF para despliegue en infraestructura propia.
- Prototipado de investigación en PLN persa: el tag `research-preview` y los paquetes GGUF de distintos bits permiten ablar costes de evaluacion de calidad y sesgos en farsi frente a modelos multilingues mas grandes, usando una sola GPU de 8-12 GB.
- Educacion y tutoria en persa: el modelo puede explicar conceptos en farsi con modo think activado para mostrar el razonamiento paso a paso, util en plataformas de e-learning que necesitan privacidad y coste bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - IQ1_S / IQ1_M: ~3,5-4 GB de VRAM total, viable en GPUs de 6-8 GB.
  - Q2_K / IQ2_M: ~4,5-5 GB, viable en GPUs de 8 GB.
  - Q3_K_M / IQ3_M: ~5,5-6 GB, viable en GPUs de 8 GB.
  - Q4_K_M (recomendado): ~7-8 GB pesos, ~8-10 GB con contexto de 8K; cabe en RTX 4070 Super, 4080 o 4090.
  - Q5_K_M / Q6_K: ~8-10 GB y ~9-11 GB respectivamente; requiere GPU de 12-16 GB (RTX 4080/4090, A10, L4).
  - Peso en safetensors (fp16/bf16): ~18,4 GB, requiere GPU de 24 GB (RTX 4090, A6000, A100 40 GB) o carga en CPU con cuantizacion on-the-fly.
- GPU recomendadas: RTX 4090 24 GB para Q6_K y para el modelo base en bf16; RTX 4080 16 GB para Q5_K_M; RTX 4070 12 GB para Q4_K_M; A100 40/80 GB o H100 para despliegue con vLLM y batching concurrente.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q4_K_M, o una RTX 4060 Ti 8 GB con Q3_K_M/IQ3_M; tambien en placas de 8 GB con Q4_K_S/IQ4_XS en escenarios de contexto corto.
- Opciones de despliegue: llama.cpp en local (archivos GGUF), Ollama y LM Studio (GGUF), vLLM (safetensors del modelo base), transformers + bitsandbytes (base cuantizado), TGI si se soporta el chat template de Qwen 3.5.
- Latencia y throughput: no disponibles. A modo de referencia cualitativa, los tamaños de fichero indicados en la model card (de 3,1 a 7,7 GB) permiten estimar que Q4_K_M ejecuta en una RTX 4090 con decenas de tokens por segundo en contexto corto, y en CPU con significativamente menos rendimiento; no obstante, no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ferdowsi-9b-v1-i1-GGUF (este) | 9,2B | no disponible | fa, en | Apache 2.0 | GGUF (i1 imatrix) y safetensors (base) | Orientado a persa; research-preview; tool calling y modo think |
| Qwen 2.5 7B Instruct (cuantizaciones GGUF) | 7,6B | 128K | multilingue (no persa nativo garantizado) | Apache 2.0 | GGUF y safetensors | Referencia generalista; no optimizado para farsi |
| Llama 3.1 8B Instruct (cuantizaciones GGUF) | 8B | 128K | ingles y otros; persa limitado | Llama 3.1 Community License | GGUF y safetensors | Licencia con restricciones de uso; persa debil |
| Gemma 2 9B (cuantizaciones GGUF) | 9,2B | 8K | multilingue; persa limitado | Gemma Terms of Use | GGUF y safetensors | Contexto corto y terminos comerciales restrictivos |

La comparativa con modelos de la misma categoria muestra que ferdowsi-9b-v1 se posiciona por su cobertura de farsi y su licencia permisiva Apache 2.0, frente a alternativas mas conocidas como Llama 3.1 8B o Gemma 2 9B, cuyas licencias incluyen clausulas de uso aceptable que pueden ser problematicas en produccion comercial. No obstante, la ausencia de benchmarks publicados impide afirmar superioridad en calidad multilingue.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo ni analisis de calidad por idioma; el origen del dataset y su composicion no estan disponibles, por lo que la presencia de estereotipos o errores en contextos persas no puede descartarse sin evaluacion propia.
- Riesgo de alucinacion: como modelo de 9B sin benchmarks publicados, cabe esperar alucinaciones en tareas factuales, matematicas y de codigo; se recomienda usar temperatura moderada y verificar salidas en produccion.
- Limitaciones de idioma: solo se declara soporte de persa e ingles; el rendimiento en otros idiomas no esta garantizado y puede degradarse respecto a modelos multilingues mas grandes.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible; conviene verificar la model card del modelo base `ClueyLabs/ferdowsi-9b-v1` antes de asumir ventanas de 32K o superiores.
- Estado de investigacion: el tag `research-preview` indica que el modelo base no es un lanzamiento estable; su API y su calidad pueden cambiar o quedar sin mantenimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones de copyleft, pero requiere atribucion e incluir el texto de la licencia y el aviso de cambios en las distribuciones del modelo.
- Caveats de cuantizacion: las cuantizaciones IQ1_S, IQ1_M y Q2_K_S tienen calidad baja o "para casos desesperados" segun la propia model card, y no son recomendables para produccion; Q4_K_M o superiores son la opcion segura para uso real.
- Caveat multimodal: aunque la model card describe el modelo base como vision, no se detallan tareas visuales ni se incluyen `mmproj` en este repo; cualquier evaluacion de vision debe hacerse sobre el repositorio estatico `ferdowsi-9b-v1-GGUF`.
- Compatibilidad de endpoints: el tag `endpoints_compatible` sugiere compatibilidad con API estilo OpenAI, pero no se documenta el chat template exacto; conviene validar en el despliegue.

## Enlaces

- Repo GGUF (esta publicacion): https://huggingface.co/mradermacher/ferdowsi-9b-v1-i1-GGUF
- Repo de cuantizaciones estaticas: https://huggingface.co/mradermacher/ferdowsi-9b-v1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Pagina de la model card del quantizador: https://hf.tst.eu/model#ferdowsi-9b-v1-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Sitio de nethype GmbH: https://www.nethype.de/
