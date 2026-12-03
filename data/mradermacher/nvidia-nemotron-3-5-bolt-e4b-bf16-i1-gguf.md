# mradermacher/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-i1-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-i1-GGUF es una cuantizacion GGUF del modelo NVIDIA Nemotron-3.5-Bolt-E4B, publicada por el usuario mradermacher. El modelo original lo desarrolla NVIDIA y forma parte de la familia Nemotron, orientada a tareas conversacionales, razonamiento y generacion de codigo. Esta version concreta emplea cuantizacion con fichero imatrix (i1) para preservar la calidad en tamanos reducidos, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp u otros runners compatibles con GGUF.

El modelo base, segun los metadatos disponibles, cuenta con aproximadamente 7.518 millones de parametros totales en formato safetensors y esta disenado para conversacion multilingue. La model card del cuantizador indica explicitamente que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico asociado. El repositorio incluye una amplia gama de cuantizaciones que van desde Q2_K hasta Q6_K, cubriendo desde 4,5 GB hasta 6,3 GB, lo que facilita el despliegue en distintos niveles de hardware.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo Nemotron de NVIDIA en entornos locales con recursos limitados, manteniendo el soporte para 34 idiomas y capacidades conversacionales. La licencia openmdw-1.1 y la compatibilidad con endpoints lo convierten en una opcion a considerar para prototipado e integracion en pipelines de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; familia Nemotron 3.5) |
| Parametros totales | 7.518.069.290 (aprox. 7,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizado con imatrix); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos indican que el modelo original se distribuye en formato transformers con pesos PyTorch y que pertenece a la familia Nemotron 3.5 de NVIDIA. El nombre "E4B" sugiere una variante concreta dentro de esa familia, pero no se confirma en la informacion disponible si se trata de un transformer denso, un MoE o una arquitectura hibrida.

En cuanto al entrenamiento, la model card cita los datasets nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3, lo que indica que el modelo paso por fases de preentrenamiento y postentrenamiento (probablemente con tecnicas de alineacion como RLHF o DPO, aunque no se especifica). No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. La cuantizacion i1 emplea un fichero imatrix para ponderar la importancia de los tensores durante la compresion, una tecnica que mejora la calidad respecto a cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas en 34 idiomas, incluido el espanol.
- Capacidades de vision (la model card indica explicitamente que es un modelo de vision; los ficheros mmproj estan en el repositorio estatico).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues amplias (34 idiomas listados).
- Modo thinking o razonamiento extendido: no disponible.

## Casos de uso

- Atencion al cliente automatizada en multiples idiomas: el modelo cubre 34 idiomas, lo que permite desplegar un unico modelo para soporte en espanol, ingles, aleman, frances, etc., reduciendo la complejidad operativa.
- Asistente conversacional local en estaciones de trabajo: con cuantizaciones de 5,3-5,4 GB (Q4_K_S/Q4_K_M) puede ejecutarse en GPUs de consumo, ideal para prototipos y demos sin depender de la nube.
- Procesamiento de documentos con componente visual: al ser un modelo de vision, puede emplearse para tareas de comprension de imagenes o documentos escaneados, cargando el mmproj correspondiente desde el repositorio estatico.
- Generacion de contenido multilingue: redaccion y traduccion asistida entre los 34 idiomas soportados, con especial utilidad para equipos que trabajan en mercados internacionales.
- Chatbot embebido en aplicaciones de escritorio o moviles: el formato GGUF y los tamanos reducidos permiten integrar el modelo en aplicaciones locales mediante llama.cpp u Ollama.
- Investigacion y evaluacion de modelos: la disponibilidad de multiples cuantizaciones (desde Q2_K hasta Q6_K) permite estudiar el impacto de la compresion en la calidad de las respuestas.
- Filtrado y clasificacion de texto: el modelo puede emplearse para tareas de moderacion o etiquetado semantico en pipelines de datos, aunque no se confirma soporte especifico de function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - i1-Q2_K: ~4,5 GB de pesos; ~5-6 GB de VRAM con contexto moderado.
  - i1-Q4_K_M (recomendada): ~5,4 GB de pesos; ~6-7 GB de VRAM.
  - i1-Q6_K: ~6,3 GB de pesos; ~7-8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; para entornos profesionales, A100 o H100 si se requiere mayor throughput.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs con 8 GB o mas de VRAM; las de menor tamano pueden ejecutarse incluso en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runner compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B (este, cuantizado) | ~7,5 B | no disponible | openmdw-1.1 | GGUF | Hugging Face (mradermacher) |
| Modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | ~7,5 B | no disponible | openmdw-1.1 | safetensors (BF16) | Hugging Face (NVIDIA) |
| Alternativas de ~7-8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables concretos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad respecto al modelo original en BF16; las cuantizaciones Q2_K y Q3 son especialmente agresivas y pueden degradar el razonamiento y la coherencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad para esta version cuantizada.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento en dominios sensibles.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar el rendimiento en conversaciones o documentos largos.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se confirma en la informacion disponible si permite uso comercial sin restricciones.
- El modelo es de vision, pero los ficheros mmproj no estan en este repositorio, sino en el repositorio estatico; es necesario descargarlos por separado para tareas multimodales.
- El rendimiento en espanol no esta validado con benchmarks especificos, aunque el idioma figura entre los soportados.
- El repositorio tiene un tamano de 77,4 GB, lo que implica descargas considerables si se quieren multiples cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-i1-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-i1-GGUF
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
