# adambuttrick/ror-set-point-retriever-e5-base

## Resumen

ror-set-point-retriever-e5-base es un modelo de recuperacion (retriever) de frases basado en intfloat/multilingual-e5-base, afinado por adambuttrick para una tarea muy concreta: encontrar registros candidatos del Research Organization Registry (ROR) a partir de una cadena de afiliacion institucional. Dado un texto como "Dept. of Physics, University of Tokyo, Japan", el modelo genera un vector de consulta que se compara mediante producto escalar contra los vectores de los 143.284 registros ROR precalculados, devolviendo los 32 mejores candidatos.

El modelo forma parte de un pipeline de dos etapas: este retriever propone candidatos y un segundo modelo de conjunto (ror-set-point-set-model-mmbert-base-mask) decide que registros nombra realmente la cadena. La relevancia practica esta en la desambiguacion de afiliaciones en bases bibliograficas, un problema clasico de calidad de datos en bibliometria y ciencia abierta.

Tecnicamente es un encoder compartido XLM-RoBERTa-base (278 millones de parametros) con mean pooling y pesos en fp16, entrenado con perdida InfoNCE y negativos duros minados. La licencia MIT y su reducido tamano lo hacen desplegable en infraestructura modesta, aunque su ambito es estrecho: no es un modelo generativo ni de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base), mean pooling, encoder compartido para consulta y pasaje |
| Parametros totales | 278.043.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens para cadenas de afiliacion; 128 tokens para textos de registro (96 en entrenamiento para cadenas) |
| Tipos de cuantizacion | Pesos publicados en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible de forma explicita; hereda el multilingue de multilingual-e5-base, con datos sinteticos no latinos en el entrenamiento |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en intfloat/multilingual-e5-base (revision `d128750597153bb5987e10b1c3493a34e5a4502a`), con un unico encoder compartido para consultas y pasajes y mean pooling para producir los embeddings. Los vectores de salida tienen longitud 1 tras normalizacion y los pesos se publican en fp16. El entrenamiento usa perdida InfoNCE con temperatura 0,02 sobre todos los registros del lote, lotes de 128 cadenas (cada una con 1 positivo y 3 negativos duros), AdamW con learning rate 2e-5, weight decay 0,01, warm-up lineal del 5 % y decaimiento lineal, autocast bf16 y recorte de gradiente 1,0, durante 1 epoca (3.092 pasos).

El conjunto de entrenamiento suma 395.786 filas de tres fuentes: juicios del modelo profesor StartLux-Decision v1.1 27B Instant (188.415 filas, calibrados con Platt scaling sobre 615.010 pares etiquetados), datos etiquetados de `affiliations` y `openalex_sample` (67.194 filas, cada enlace usado 3 veces) y cadenas sinteticas no latinas (140.177 filas). Los negativos duros de las cadenas sinteticas se minaron con un primer retriever entrenado sin ellas, descartando etiquetas, registros relacionados (padre, hijo, relacionado, predecesor o sucesor), registros con el mismo nombre que la fuente y registros con puntuacion igual o superior a 0,95 veces la de la fuente. El pipeline elimina toda cadena de entrenamiento que coincida, tras normalizacion, con cadenas de validacion o test.

## Capacidades

- Generacion de embeddings de similitud semantica para cadenas de afiliacion y textos de registros ROR.
- Recuperacion de candidatos por producto escalar sobre un indice de 143.284 registros ROR.
- Soporte de prompts asimetricos: `"query: "` para cadenas y `"passage: "` para registros.
- Manejo de cadenas de afiliacion de hasta 512 tokens y textos de registro de hasta 128 tokens.
- Capacidad multilingue heredada de multilingual-e5-base, reforzada con datos sinteticos no latinos.
- Integracion con sentence-transformers y text-embeddings-inference; endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un encoder de recuperacion.

## Casos de uso

- Desambiguacion de afiliaciones en bases bibliograficas: el modelo convierte cada cadena de afiliacion en un vector y recupera los 32 registros ROR mas probables, que un matcher posterior filtra; es adecuado porque el indice completo cabe en memoria y la busqueda es un producto matricial.
- Enriquecimiento de metadatos en repositorios institucionales: permite mapear afiliaciones de articulos a identificadores ROR estables para agregaciones por institucion.
- Analisis bibliometrico y rankings: al normalizar afiliaciones a ROR se evitan duplicados por variantes de nombre (por ejemplo, traducciones o abreviaturas), mejorando el recuento de publicaciones por organizacion.
- Deduplicacion de registros de autoría en pipelines ETL: integrado como etapa de recuperacion previa a la decision del set model, reduce falsos positivos frente a coincidencia lexica pura.
- Indexacion de datos de financiacion y proyectos: las cadenas de entidades financiadoras pueden resolverse contra ROR para cruzar convocatorias con instituciones.
- Construccion de un indice vectorial propio: con 278 millones de parametros y fp16, se puede servir desde una unica GPU consumer para consultas de baja latencia en lotes.
- Investigacion sobre entity linking: sirve como componente reproducible (MIT, codigo en GitHub) para experimentar con matchers o estrategias de negativos duros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 para los pesos (278 millones de parametros), mas memoria para el indice de 143.284 vectores (unos 0,3 GB en fp16) y el estado de activaciones durante el encoding.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L4 para encoding por lotes a gran escala.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (el modelo declara compatibilidad con endpoints), y frameworks de embeddings sobre transformers; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el encoding de registros se hace con `max_seq_length` 128 y lotes de 256 en el ejemplo del autor, y el de cadenas con 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ror-set-point-retriever-e5-base | 278 M | 512 tokens (consulta) / 128 (pasaje) | Recuperacion de registros ROR | MIT | Hugging Face |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | Embeddings multilingues de proposito general | MIT | Hugging Face |
| ror-set-point-retriever-e5-base-openalex-jev-distill | No disponible | No disponible | Recuperacion de registros ROR (variante con juicios de Jev) | No disponible | Hugging Face |
| ror-set-point-set-model-mmbert-base-mask | No disponible | No disponible | Seleccion final de registros (matcher) | No disponible | Hugging Face |

La comparacion con multilingual-e5-base es la mas directa: mismo backbone y tamano, pero el modelo afinado esta especializado en el dominio ROR y no debe usarse como embedder general. Las otras dos filas son componentes del mismo pipeline, no alternativas equivalentes.

## Limitaciones y advertencias

- Ambito muy restringido: solo produce embeddings utiles para cadenas de afiliacion y textos de registros ROR; no es un modelo generativo ni un embedder de proposito general.
- Dependencia del pipeline: el retriever solo propone candidatos; la decision final recae en ror-set-point-set-model-mmbert-base-mask, por lo que su calidad aislada no garantiza el resultado del sistema completo.
- Riesgo de sesgo heredado del modelo profesor: los juicios de StartLux-Decision v1.1 27B Instant determinan parcialmente las etiquetas, y sus errores pueden propagarse.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si de falsos candidatos: el top 32 puede contener registros incorrectos que el matcher debe descartar.
- Cobertura limitada a las 143.284 entradas del indice ROR usado; instituciones nuevas o no registradas no se recuperaran.
- Cadenas de afiliacion de mas de 512 tokens se truncan; textos de registro de mas de 128 tokens tambien.
- El soporte multilingue no se documenta formalmente y depende del backbone; los datos sinteticos no latinos mitigan pero no garantizan cobertura.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias de exactitud; conviene validar en el dominio propio antes de produccion.
- Descargas y adopcion muy bajas (264 descargas, 0 likes en el momento de la consulta), lo que implica escasa validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/ror-set-point-retriever-e5-base
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Matcher del pipeline: https://huggingface.co/adambuttrick/ror-set-point-set-model-mmbert-base-mask
- Variante anterior: https://huggingface.co/adambuttrick/ror-set-point-retriever-e5-base-openalex-jev-distill
- Coleccion ROR set point matching: https://huggingface.co/collections/adambuttrick/ror-set-point-matching-6ada8733c9e6fb018f382d0b
- Dataset de entrenamiento: https://huggingface.co/datasets/adambuttrick/ror-set-point-matching-train-validation-test
- Codigo en GitHub: https://github.com/adambuttrick/ror-set-point-matching
- Modelo profesor: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
