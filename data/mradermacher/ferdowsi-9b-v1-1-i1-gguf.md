# mradermacher/ferdowsi-9b-v1.1-i1-GGUF

## Resumen

Ferdowsi 9B v1.1 es un modelo de lenguaje bilingue persa-ingles desarrollado por ClueyLabs y distribuido por mradermacher en formato GGUF con cuantizacion basada en imatrix. Con 9.197.093.888 parametros (aproximadamente 9,2 mil millones), esta disenado especificamente para cubrir el persa/farsi (codigo `fa`) junto con el ingles (`en`), un nicho con escasa representacion en los modelos abiertos mainstream. La ficha corresponde a la variante cuantizada `i1-GGUF`, que ofrece un amplio abanico de niveles de cuantizacion (desde Q2_K hasta Q6_K, pasando por IQ1, IQ2, IQ3, IQ4 y Q5) para adaptarse a distintos presupuestos de memoria.

El modelo se apoya en la arquitectura Qwen3.5, segun las etiquetas del repositorio, y esta orientado a tareas conversacionales con soporte de tool calling y modo de razonamiento (etiquetas think). Su relevancia actual radica en que combina una licencia permisiva Apache 2.0 con capacidades de agentes e integracion con vLLM y transformers, lo que facilita su despliegue en produccion para aplicaciones dirigidas al mercado irani o a usuarios persa-parlantes.

El repositorio ocupa 58,2 GB e incluye el archivo imatrix para generar cuantizaciones personalizadas. La model card indica que el modelo base puede ser de vision, aunque los archivos mmproj se alojan en el repositorio estatico separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (segun etiquetas del repositorio) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, small-IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, imatrix |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se basa en la familia Qwen3.5, lo que apunta a una arquitectura transformer con atencion estandar y posiblemente mejoras propias de esa generacion. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas mencionan soporte de tool calling y modo de razonamiento (etiquetas think), lo que sugiere un ajuste posterior orientado a agentes y razonamiento multi-paso.

La cuantizacion i1-GGUF emplea un archivo imatrix (matriz de importancia) para ponderar los tensores durante el proceso de cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas a igual tamano. La model card incluye referencias a la grafica de perplejidad de ikawrakow y al analisis de Artefact2 sobre tipos de cuantizacion, recomendando IQ-quants sobre cuantizaciones no-IQ de tamano similar. No se dispone de informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en persa y ingles.
- Razonamiento con modo de pensamiento (etiquetas think).
- Soporte de tool calling / function calling, segun las etiquetas del repositorio.
- Capacidades de agente y razonamiento multi-paso.
- Bilingue persa-ingles, orientado al mercado irani.
- Posible soporte de vision (la model card indica "This is a vision model", aunque los archivos mmproj estan en el repositorio estatico).

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multi-turno con usuarios persa-parlantes, aprovechando su entrenamiento bilingue y su soporte de tool calling para consultar bases de datos o sistemas de tickets.
- Asistentes de codigo en ingles con interfaz persa: desarrolladores iranies pueden interactuar en persa mientras el modelo genera codigo en ingles, integrándose en pipelines de CI/CD mediante function calling.
- Traduccion y localizacion persa-ingles: generacion de contenido bilingue para sitios web, documentacion tecnica o materiales de marketing dirigidos a audiencias persa-parlantes.
- Agentes autonomos con razonamiento multi-paso: el modo think permite descomponer tareas complejas en pasos, adecuado para automatizacion de flujos de trabajo con llamadas a herramientas.
- Chatbots de soporte tecnico en produccion: desplegable con vLLM para servir peticiones concurrentes con cuantizaciones Q4_K_M o Q5_K_M que equilibran calidad y VRAM.
- Analisis de documentos en persa: extraccion de informacion y resumen de textos en farsi, aprovechando la ventana de contexto (longitud no especificada) para documentos extensos.
- Educacion y tutoria: asistente conversacional en persa para explicar conceptos tecnicos o academicos, con capacidad de razonamiento paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~9,2B en GGUF, las cuantizaciones Q4_K_M rondarian los 5-6 GB y Q6_K los 7-8 GB, pero estos valores son estimaciones basadas en el tamano del modelo, no datos proporcionados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; por tamano, las cuantizaciones Q4 y Q5 serian candidatas para GPUs de consumo con 8-12 GB de VRAM, pero no se aporta confirmacion.
- Opciones de despliegue: vLLM (etiqueta `vllm`), transformers (libreria declarada), llama.cpp/Ollama por el formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparativas con modelos alternativos de la misma categoria (modelos bilingues persa-ingles de ~9B).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como todo modelo generativo, existe riesgo, especialmente en dominios no cubiertos por el entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; el soporte multilingue se limita a persa e ingles, sin cobertura documentada de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que sugiere escasa validacion comunitaria; no hay benchmarks publicados que respalden el rendimiento; la model card menciona que es un modelo de vision pero los archivos mmproj estan en un repositorio separado, lo que requiere verificacion adicional para despliegues multimodales.

## Enlaces

- Repositorio Hugging Face (cuantizado i1-GGUF): https://huggingface.co/mradermacher/ferdowsi-9b-v1.1-i1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/ferdowsi-9b-v1.1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#ferdowsi-9b-v1.1-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
