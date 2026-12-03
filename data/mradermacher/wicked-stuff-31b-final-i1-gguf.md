# mradermacher/Wicked-Stuff-31B-Final-i1-GGUF

## Resumen

Wicked-Stuff-31B-Final-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base ReadyArt/Wicked-Stuff-31B-Final, un modelo de lenguaje de aproximadamente 30.700 millones de parametros afinado para roleplay conversacional explicito y narrativa de terror y violencia. El autor de las cuantizaciones no es el desarrollador del modelo original; su aportacion consiste en producir versiones comprimidas con imatrix para facilitar el despliegue en hardware de consumo mediante llama.cpp y derivados.

El modelo esta etiquetado como no alineado (unaligned), NSFW y orientado a contenido adulto, con un enfoque claro en ERP (erotic roleplay), horror y violencia explicita. Se distribuye bajo licencia Apache 2.0 y solo declara soporte para ingles. La relevancia de esta ficha reside en que permite ejecutar localmente un modelo de 31B en GPUs de consumo mediante cuantizaciones que van desde 7,3 GB (IQ1_S) hasta 25,3 GB (Q6_K).

La coleccion incluye 24 variantes de cuantizacion, desde IQ1_S hasta Q6_K, ademas del fichero imatrix empleado para generarlas. El repositorio ocupa 334,8 GB en total y acumula mas de 10.600 descargas, lo que refleja un interes sostenido en la comunidad de roleplay local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado, transformer presumiblemente, sin confirmar) |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (formato i1/imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ReadyArt/Wicked-Stuff-31B-Final en la documentacion proporcionada. El recuento de parametros (30.697.345.596) es coherente con un transformer denso de aproximadamente 31B, pero no se confirma el tipo de atencion, el numero de capas ni la ventana de contexto nativa. Tampoco se documentan los datos de entrenamiento, el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado.

La innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: mradermacher emplea cuantizaciones de tipo i1 generadas con un fichero imatrix (importance matrix) especifico del modelo, lo que mejora la calidad respecto a las cuantizaciones estaticas de tamano equivalente. El autor mantiene ademas un repositorio paralelo con cuantizaciones estaticas (Wicked-Stuff-31B-Final-GGUF). La model card menciona que se trata de un modelo de vision y que los ficheros mmproj, si existen, se alojan en el repositorio estatico, aunque no se confirma que dichos ficheros esten presentes.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay.
- Roleplay explicito y contenido adulto (ERP), incluyendo narrativa erotica.
- Narrativa de terror y violencia explicita.
- Instruccion y seguimiento de conversacion (etiquetas instruct y conversational).
- Capacidad de vision declarada en la model card (sujeta a disponibilidad de ficheros mmproj en el repositorio estatico).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: no disponible.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener sesiones de rol multi-turno en ingles con personajes persistentes, aprovechando las cuantizaciones Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB) para equilibrar calidad y requisitos de VRAM en una unica GPU de consumo.
- Escritura creativa de ficcion adulta: adecuado para generar narrativa erotica o de terror con tono consistente, desplegado con llama.cpp u Ollama en un equipo con 24 GB de VRAM usando IQ4_XS (16,8 GB).
- Prototipado de experiencias interactivas para adultos: desarrolladores de videojuegos narrativos o plataformas de ficcion interactiva pueden integrar el modelo via API local compatible con endpoints de OpenAI para generar dialogos dinamicos.
- Investigacion sobre modelos no alineados: util para estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados, comparando respuestas entre cuantizaciones IQ y Q para medir el impacto de la compresion en la coherencia narrativa.
- Despliegue en hardware limitado: la cuantizacion IQ2_M (11,0 GB) permite ejecutar un modelo de 31B en GPUs de 12 GB como la RTX 3060 o la RTX 4070, a costa de una perdida notable de calidad.
- Generacion de dialogos para mods y contenido de comunidad: creadores de mods narrativos pueden usar el modelo en local para producir lineas de dialogo de personajes con tematica madura sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el fichero imatrix y 24 variantes, lo que lo convierte en un banco de pruebas para comparar perplejidad y coherencia entre tipos de cuantizacion en un modelo de 31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (el peso del fichero mas el overhead de contexto y KV cache):
  - IQ1_S: 7,3 GB (calidad muy degradada, solo para pruebas).
  - IQ2_M: 11,0 GB (viable en GPU de 12 GB).
  - IQ3_M: 14,5 GB (viable en GPU de 16 GB).
  - IQ4_XS: 16,8 GB (viable en GPU de 24 GB con contexto moderado).
  - Q4_K_M: 18,8 GB (recomendado por el autor; GPU de 24 GB).
  - Q5_K_M: 21,9 GB (GPU de 24 GB con contexto corto).
  - Q6_K: 25,3 GB (requiere 32 GB de VRAM o descarga parcial a CPU).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) como alternativa; A100 o H100 para Q6_K y contextos largos; RTX 4060 Ti 16 GB para IQ3_M; RTX 3060 12 GB para IQ2_M.
- Cabe en GPU de consumo: si, desde IQ2_M en adelante en tarjetas de 12 GB o mas; las cuantizaciones IQ1 requieren menos pero con calidad muy reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wicked-Stuff-31B-Final (i1 GGUF) | 30,7B | no disponible | Apache 2.0 | GGUF i1 | Enfoque NSFW/ERP, solo ingles, 24 cuantizaciones |
| Wicked-Stuff-31B-Final (GGUF estatico) | 30,7B | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo base, cuantizaciones sin imatrix |
| Modelos de roleplay de 30-34B de la comunidad | ~30-34B | variable | variable | GGUF | Categoria comparable, datos concretos no disponibles en esta busqueda |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito: el modelo esta disenado para generar contenido NSFW, violencia y terror; no es apto para entornos laborales, menores ni aplicaciones de cara al publico sin filtrado adicional.
- Modelo no alineado: no incorpora salvaguardas de seguridad, por lo que puede producir respuestas daninas o ilegales si se le solicita.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas, por lo que la calidad en espanol sera previsiblemente baja.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar hechos, nombres y detalles; en roleplay esto es menos critico, pero invalida su uso para tareas factuales.
- Sesgos: no documentados, pero al ser un modelo sin alineacion es probable que reproduzca sesgos de su dataset de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto; la responsabilidad recae en el desplegador.
- Cuantizaciones de baja calidad: IQ1_S, IQ1_M e IQ2_XXS degradan notablemente la coherencia; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- Vision no confirmada: la model card menciona que es un modelo de vision, pero no se garantiza la presencia de ficheros mmproj en este repositorio.
- Contexto desconocido: al no documentarse la longitud de contexto, el despliegue en produccion requiere pruebas empiricas para evitar desbordamientos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Wicked-Stuff-31B-Final-i1-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Wicked-Stuff-31B-Final
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Wicked-Stuff-31B-Final-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Wicked-Stuff-31B-Final-i1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
