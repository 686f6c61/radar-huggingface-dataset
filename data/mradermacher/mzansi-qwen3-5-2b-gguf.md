# mradermacher/Mzansi-Qwen3.5-2B-GGUF

## Resumen

Mzansi-Qwen3.5-2B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Mzansi-Qwen3.5-2B, publicado por el usuario mradermacher. El repositorio no contiene un modelo original, sino una conversion del modelo base alojado en mrDayz/Mzansi-Qwen3.5-2B, presumiblemente un ajuste fino (fine-tune) de la familia Qwen3.5 con aproximadamente 2.000 millones de parametros. El nombre "Mzansi" es el termino coloquial con el que se conoce Sudafrica en varias lenguas del pais, lo que sugiere una orientacion hacia ese contexto linguistico o cultural, aunque el autor no lo confirma en la informacion disponible.

La relevancia de esta publicacion es practica: las cuantizaciones GGUF permiten ejecutar el modelo en CPU o en GPU de consumo mediante motores como llama.cpp u Ollama, algo imposible con los pesos en precision completa para muchos equipos. El repositorio incluye una bateria amplia de niveles de cuantizacion, desde Q2_K hasta Q8_0, pasando por variantes IQ4_XS y F16, lo que cubre desde escenarios con memoria muy limitada hasta despliegues que priorizan fidelidad numerica.

No obstante, la informacion publica es muy escasa: no hay datos sobre arquitectura exacta, contexto, licencia, idiomas ni resultados de evaluacion. Todo lo que sigue se limita a lo que puede inferirse del identificador del modelo, del nombre del repositorio y de la lista de cuantizaciones, marcando explicitamente como "no disponible" cualquier dato que el autor no haya publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (presumiblemente transformer decoder-only de la familia Qwen3.5, sin confirmar) |
| Parametros totales | Aproximadamente 2.000 millones (inferido del identificador "2B"; no confirmado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base probablemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Mzansi-Qwen3.5-2B. El identificador sugiere una adaptacion de un modelo Qwen3.5 de 2B parametros, familia que en sus versiones publicas emplea transformers decoder-only con atencion por grupos de consultas (GQA) y, en algunos tamanos, modos de razonamiento con etiquetas think. Sin embargo, el autor no documenta ni la arquitectura, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO.

Respecto a esta publicacion concreta, el proceso es una cuantizacion estatica de los pesos originales, con metadatos que indican version 2 del cuantizador, salida tensor a tensor cuantizada y conversion de tipo "hf". No se ha incluido el proyector multimodal (skip_mmproj), lo que sugiere que el modelo base no incorpora vision o que esta se ha descartado en la conversion. No hay informacion sobre innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva, asumiendo el comportamiento estandar de un modelo de la familia Qwen3.5.
- Razonamiento y respuesta a instrucciones: no confirmado por el autor, pero plausible en un fine-tune de esta familia.
- Generacion de codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el nombre "Mzansi" podria indicar enfasis en lenguas sudafricanas, sin confirmar.
- Modo de razonamiento explicito con etiquetas think: no disponible para este fine-tune concreto.
- Vision o audio: no disponible; el metadato skip_mmproj sugiere ausencia de proyector multimodal.

## Casos de uso

- Despliegue en portatiles y equipos sin GPU dedicada: las cuantizaciones Q4_K_M o Q3_K_M permiten ejecutar un modelo de 2B en CPU con llama.cpp u Ollama, ocupando del orden de 1,5 a 2 GB de RAM, adecuado para prototipos locales y pruebas offline.
- Generacion de texto asistida en aplicaciones de escritorio: al ser un modelo pequeno y cuantizado, puede integrarse en herramientas de edicion o correo para autocompletar y resumir sin depender de la nube.
- Filtrado y clasificacion de textos: un modelo de 2B cuantizado a Q4 o Q5 puede etiquetar grandes volumenes de documentos en lotes nocturnos sobre CPU, con coste marginal bajo.
- Chatbot de soporte en entornos con recursos limitados: si el fine-tune conserva las capacidades conversacionales de la familia base, podria gestionar dialogos multi-turno en un servidor pequeno, aunque la ventana de contexto no esta documentada.
- Educacion y experimentacion: util para investigadores que quieran estudiar el efecto de la cuantizacion en un fine-tune concreto comparando los distintos niveles publicados (Q2_K frente a Q8_0) sobre las mismas entradas.
- Traduccion o asistencia linguistica en contextos sudafricanos: si el fine-tune se ha entrenado con datos de lenguas locales, podria emplearse para tareas de normalizacion o generacion de texto en esos idiomas, aunque la ausencia de evaluacion publica obliga a validar antes de usarlo en produccion.
- Prototipado rapido de pipelines RAG: un modelo de 2B cuantizado puede servir como generador de respuestas en un sistema de recuperacion durante la fase de desarrollo, antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: F16 en torno a 4 GB; Q8_0 en torno a 2,2 GB; Q5_K_M en torno a 1,5 GB; Q4_K_M en torno a 1,3 GB; Q3_K_M en torno a 1,1 GB; Q2_K en torno a 0,9 GB. Estas cifras son estimaciones basadas en el tamano de 2B y deben confirmarse con el tamano real de los ficheros del repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16; para Q4_K_M basta con 2 GB, por lo que cabe en GTX 1650, RTX 3050, RTX 4060 y superiores. En A100 o H100 el modelo queda sobredimensionado y solo tiene sentido en despliegues masivos con muchas instancias.
- Cabe en GPU de consumo: si, practicamente en todas las GPU dedicadas modernas, incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no son la via natural para GGUF, aunque existen soportes parciales.
- Latencia y throughput: no disponibles; dependen del hardware y del nivel de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mzansi-Qwen3.5-2B-GGUF | ~2B (inferido) | No disponible | No disponible | GGUF | Fine-tune comunitario con cuantizaciones estaticas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo oficial de Alibaba, ampliamente evaluado |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Modelo oficial de Meta, con licencia restrictiva para grandes despliegues |
| Gemma 2 2B | 2,6B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Modelo oficial de Google, con restricciones de uso |

La comparativa es orientativa: no hay datos publicos de rendimiento del modelo Mzansi que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card sustantiva, ni ficha de licencia, ni evaluacion. Cualquier uso en produccion requiere auditoria previa.
- Licencia desconocida: al no indicarse la licencia del modelo base ni del fine-tune, no puede asumirse permiso para uso comercial. Es imprescindible contactar con el autor o consultar el repositorio original.
- Riesgo de alucinacion: inherente a los modelos de 2B parametros, especialmente en tareas de conocimiento factual y razonamiento largo.
- Contexto desconocido: sin ventana documentada, no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Idiomas no confirmados: el nombre sugiere un enfoque sudafricano, pero no hay evidencia de cobertura linguistica; el rendimiento en castellano es incierto.
- Cuantizaciones agresivas: Q2_K y Q3_K_S degradan notablemente la calidad en modelos pequenos; para uso real conviene Q4_K_M o superior.
- Fine-tune comunitario sin evaluacion: no hay garantia de que conserve las capacidades del modelo base ni de que haya sido alineado con RLHF.
- Sin soporte multimodal: el metadato skip_mmproj indica que no se ha incluido proyector de vision.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mzansi-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
