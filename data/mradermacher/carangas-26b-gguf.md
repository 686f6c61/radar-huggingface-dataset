# mradermacher/Carangas-26B-GGUF

## Resumen

Carangas-26B-GGUF es la version cuantizada en formato GGUF del modelo Carangas-26B, desarrollado por Carangueijo-Labs y convertida por mradermacher. Se trata de un modelo de lenguaje de 26.070.385.152 parametros (aproximadamente 26B) orientado a conversacion, con soporte principal para portugues (incluida variante pt-br/brasil) e ingles, publicado bajo licencia Apache 2.0. El modelo base esta alojado en Hugging Face y esta etiquetado como compatible con endpoints y con arquitectura transformers.

La relevancia de esta ficha radica en que el formato GGUF permite ejecutar un modelo de 26B en hardware de consumo mediante cuantizacion, algo inviable con los pesos completos en precision nativa. Ademas, la licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales, lo que lo hace interesante para despliegues en produccion orientados a mercados lusofonos. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card del repositorio cuantizado es una plantilla generica de mradermacher que no detalla estas caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | pt (portugues, pt-br/brasil), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base en transformers/safetensors presumiblemente |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Carangas-26B: la model card del repositorio cuantizado no describe si se trata de un transformer denso, un MoE o una arquitectura hibrida. El unico dato estructural es el numero total de parametros (26.070.385.152) y la etiqueta de libreria `transformers`, que sugiere una implementacion estandar de transformers compatible con Hugging Face. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT.

La contribucion tecnica verificable de este repositorio es la cuantizacion en formato GGUF realizada por mradermacher, que genera versiones estaticas de distintos niveles de precision (desde Q2_K hasta Q8_0, mas variantes IQ4_XS y x-f16). La model card indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, y que el autor no ha planificado generarlas salvo peticion mediante discusion comunitaria. El repositorio incluye tambien ficheros mmproj (Q8_0 y f16), lo que sugiere que el modelo base podria tener capacidades multimodales, aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en portugues (pt-br/brasil) e ingles, segun las etiquetas del repositorio.
- Etiquetado como `conversational`, lo que indica orientacion a dialogo multi-turno.
- Posible soporte multimodal: el repositorio incluye ficheros `mmproj` (multi-modal supplement), aunque la model card no describe que modalidades cubre.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue mediante APIs compatibles con el ecosistema Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Capacidades de codigo, matematicas o vision: no disponibles explicitamente.

## Casos de uso

- Atencion al cliente en portugues de Brasil: el modelo esta etiquetado como conversacional y soporta pt-br, por lo que puede gestionar dialogos multi-turno con usuarios lusofonos. La longitud de contexto no esta documentada, por lo que el diseno de la ventana de conversacion debe validarse en pruebas previas.
- Asistentes de soporte tecnico bilingues (pt/en): la combinacion de idiomas portugues e ingles permite atender a usuarios en ambos idiomas con un unico modelo desplegado.
- Despliegue local en hardware de consumo: las cuantizaciones Q2_K (11,0 GB) y Q4_K_M permiten ejecutar el modelo en GPUs con 12-16 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos completos.
- Prototipado rapido de aplicaciones conversacionales: la licencia Apache 2.0 y el formato GGUF facilitan pruebas sin coste de licencia y con despliegue sencillo en entornos de desarrollo.
- Generacion de contenido en portugues: el modelo puede redactar textos, resumenes y respuestas en pt-br, aprovechando su orientacion al mercado brasileno.
- Integracion en pipelines con endpoints compatibles: la etiqueta `endpoints_compatible` permite exponer el modelo como servicio HTTP en infraestructura existente, aunque el rendimiento real debe medirse en produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece multiples niveles (Q2_K a Q8_0, IQ4_XS) para medir el compromiso entre tamano, calidad y latencia en un modelo de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para la cuantizacion Q2_K (11,0 GB de fichero) se requiere aproximadamente 12 GB de VRAM; para Q4_K_M se estima en torno a 15-17 GB; para Q8_0, alrededor de 28-30 GB. Estas cifras son estimaciones basadas en el tamano de los ficheros, no datos oficiales.
- GPU recomendadas: para cuantizaciones bajas (Q2_K, Q3_K_M), GPUs consumer como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4080 16 GB; para Q4_K_M, RTX 4090 24 GB o A6000 48 GB; para Q8_0, A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q4_K_M segun la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base (no cuantizado) puede servirse con vLLM o TGI si se dispone de hardware suficiente, aunque no se documenta compatibilidad explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de arquitectura detallada del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria. A modo orientativo, se comparan caracteristicas verificables con modelos de tamano similar:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF disponible |
|---|---|---|---|---|
| Carangas-26B-GGUF | ~26B | no disponible | Apache 2.0 | Si (multiples cuantizaciones) |
| Gemma 2 27B | 27B | 8K | Gemma Terms | Si (comunidad) |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Si (comunidad) |
| Qwen2.5 32B | 32B | 128K | Apache 2.0 (variantes) | Si (comunidad) |

La comparativa de rendimiento no esta disponible al no existir benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta la composicion del dataset de entrenamiento ni procesos de mitigacion de sesgos.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks ni evaluaciones publicadas, no es posible estimar la tasa de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. El soporte linguistico se limita a portugues (pt-br) e ingles; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; es una licencia permisiva, pero conviene revisar las obligaciones de notificacion.
- Caveats para produccion: la model card del repositorio cuantizado es una plantilla generica de mradermacher y no documenta el comportamiento del modelo, su tokenizador, su plantilla de chat ni su contexto maximo. Antes de usar en produccion es imprescindible consultar la model card del modelo base (Carangueijo-Labs/Carangas-26B) y validar el comportamiento real con pruebas propias.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; se recomienda Q4_K_M o superior para uso en produccion.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, lo que puede afectar la calidad de las cuantizaciones de baja precision.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.
- La fecha de creacion del repositorio (2026-12-20) es posterior a la fecha actual en algunos contextos; debe verificarse la vigencia de los datos.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Carangas-26B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-26B
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#Carangas-26B-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de ficheros GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
