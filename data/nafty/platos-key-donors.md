# Nafty/platos-key-donors

## Resumen

Plato's Key from Corpus Statistics es un artefacto de interpretabilidad publicado por Vladyslav Sapkovych (usuario Nafty en Hugging Face) que no constituye un modelo generativo al uso. Se trata de un conjunto de cinco tablas de consulta y 38 mapas ajustados que transforman vectores de sujeto (representaciones de entidades como "Canada" derivadas de estadísticas de corpus) en estados ocultos de reemplazo para capas concretas de modelos de lenguaje congelados. El repositorio contiene exclusivamente arrays NumPy, no pesos base, y su pipeline declarado es feature-extraction.

El objetivo del trabajo es estudiar hasta qué punto la información factual asociada a una entidad puede transferirse entre modelos mediante una intervención geométrica en el espacio residual. Los mapas se ajustan con Procrustes estático sobre activaciones cacheadas de tres modelos receptores de aproximadamente 3 mil millones de parámetros: Qwen2.5-3B, SmolLM3-3B-Base y Falcon3-3B-Base. La intervención sustituye el estado residual en el último token del sujeto tras un bloque especificado, manteniendo el prompt original que aporta la relación.

La relevancia es metodológica: ofrece un banco de pruebas reproducible (con dataset de benchmark propio) para investigar edición de representaciones, transferencia de conocimiento entre arquitecturas y localización de hechos en modelos congelados. No es un modelo para desplegar en producción ni para generar texto de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de interpretabilidad; mapas NumPy sobre modelos receptores transformer) |
| Parametros totales | No disponible (no contiene pesos; los receptores son de ~3B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (arrays NumPy en float64) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible en la ficha de Hugging Face; los materiales de origen tienen licencias propias (ver limitaciones) |
| Formato de pesos | NumPy `.npz` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo generativo. Genera vectores de sujeto a partir de estadísticas de corpus: PPMI sobre texto de Wikipedia en ingles (dump 20231101.en), enlaces de Wikipedia, declaraciones factorizadas de Wikidata y promedios de GloVe 6B. Cada vector de sujeto se transforma mediante un mapa afín (media de origen, media destino, rotacion y escala global) ajustado con Procrustes estatico en float64 sobre las particiones de entrenamiento guardadas y las activaciones originales cacheadas, seleccionando la configuracion por validacion.

La intervencion sustituye el estado residual en el ultimo token del sujeto, despues del bloque indicado (indexado desde uno), en un modelo receptor congelado. El prompt sigue aportando la relacion, por lo que el mapa solo reemplaza la representacion del sujeto, no la tarea. Los receptores son Qwen2.5-3B, SmolLM3-3B-Base y Falcon3-3B-Base; los mapas son ajustes separados a las activaciones de cada uno y no modifican los pesos originales. La release cubre unicamente los mapas Procrustes estaticos, no las lineas base de control ni las de LLM-a-LLM.

## Capacidades

- Extraccion de caracteristicas: proporciona vectores de sujeto de baja dimension a partir de cinco fuentes de corpus (text_ppmi, wiki_links, kb, kb_nobench, glove).
- Intervencion en el espacio residual: aplica mapas que sustituyen el estado oculto de una capa concreta para un sujeto dado en Qwen2.5-3B, SmolLM3-3B-Base o Falcon3-3B-Base.
- Transferencia de hechos: en el experimento principal con Qwen, el donante de texto de Wikipedia transfirio 544 de 921 intercambios, frente a 559 con claves de SmolLM3.
- Evaluacion de generalizacion: sobre respuestas ausentes del ajuste para esa relacion, el donante de texto transfirio solo el 19,6 %, frente al 29,8 % de SmolLM3.
- Reproducibilidad: digests SHA256 incluidos en `SHA256SUMS` para verificar integridad.
- No soporta generacion de texto, tool calling, agentes, vision ni audio por si mismo; depende enteramente del modelo receptor.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar los mapas para localizar donde reside un hecho sobre una entidad en las capas de Qwen2.5-3B y medir el efecto de sustituir el estado residual en el ultimo token del sujeto.
- Estudios de transferencia entre arquitecturas: comparar la tasa de transferencia de claves entre Qwen2.5, SmolLM3 y Falcon3 para evaluar si los espacios residuales comparten geometria subyacente.
- Validacion de tecnicas de edicion de representaciones: emplear el benchmark `Nafty/platos-key-benchmark` como referencia reproducible para contrastar nuevos metodos de intervencion frente a los mapas Procrustes estaticos.
- Analisis de robustez factual: medir la degradacion de la transferencia en respuestas no vistas durante el ajuste (19,6 % frente a 29,8 %) para caracterizar el sobreajuste de los mapas.
- Docencia en cursos de interpretabilidad: ilustrar con codigo minimo (carga de `.npz`, aplicacion de la transformacion afin) como se inyecta un estado oculto en una capa intermedia.
- Reproduccion de experimentos: reajustar los mapas en float64 sobre las particiones guardadas para verificar los resultados publicados en el paper.

## Benchmarks y rendimiento

| Metrica | Donante text_ppmi | Donante SmolLM3 keys |
|---|---|---|
| Intercambios transferidos (Qwen, 921 elegibles) | 544 | 559 |
| Transferencia en respuestas no vistas (misma relacion) | 19,6 % | 29,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas especificas del experimento de transferencia y no puntuaciones de question answering general.

## Requisitos de hardware

- Almacenamiento: 0,3 GB para el repositorio completo de arrays NumPy.
- Memoria: suficiente para cargar los `.npz` en float64; no requiere VRAM dedicada para los mapas en si.
- GPU: la inferencia depende del modelo receptor. Qwen2.5-3B, SmolLM3-3B-Base y Falcon3-3B-Base caben en GPUs de consumo (por ejemplo, RTX 4090 con cuantizacion de 8 bits o inferior) y en A100/H100 para precision completa.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI para este repositorio; la intervencion se integra en el codigo de inferencia del receptor (ver `src/lm.py` en el repositorio de GitHub).
- Latencia y throughput: no disponibles; dependen del receptor y del punto de intervencion.

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plato's Key (este repo) | Mapas de intervencion NumPy | No aplica | No disponible | No disponible | Hugging Face, 0 descargas |
| SAE / diccionarios dispersos tipicos | Artefactos de interpretabilidad | No aplica | No disponible | Variable | Variable |
| Activation patching (implementaciones) | Codigo de investigacion | No aplica | No disponible | Variable | Repositorios GitHub |

No se dispone de una comparativa cuantitativa con artefactos equivalentes en la informacion proporcionada; la comparacion con modelos generativos de 3B no es pertinente porque este repositorio no genera texto.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, generar codigo ni mantener conversaciones por si mismo.
- No codifica sujetos nuevos a partir de su ortografia; solo cubre los sujetos presentes en las tablas de consulta.
- La transferencia es limitada en generalizacion: 19,6 % en respuestas no vistas frente a 29,8 % con claves de SmolLM3.
- Solo incluye los mapas Procrustes estaticos; las lineas base de control y LLM-a-LLM no estan en la release.
- Licencia del repositorio no declarada en Hugging Face; los materiales de origen tienen licencias heterogeneas: Wikipedia CC BY-SA 4.0, Wikidata CC0, GloVe PDDL via Sentence Transformers Apache 2.0, Qwen Research License (solo investigacion y evaluacion no comercial), SmolLM3 Apache 2.0 y Falcon3 TII Falcon License con terminos de uso aceptable. El uso comercial requiere revision juridica caso por caso.
- Los receptores Qwen2.5-3B estan bajo licencia de investigacion no comercial, lo que condiciona cualquier aplicacion derivada.
- Riesgo de sobreajuste de los mapas a las particiones de ajuste, evidenciado por la caida de transferencia fuera de muestra.
- Idioma limitado al ingles.
- Sin mantenimiento ni comunidad: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Nafty/platos-key-donors
- Dataset de benchmark: https://huggingface.co/datasets/Nafty/platos-key-benchmark
- Paper (PDF): https://github.com/Nominy/platos-key-donors/blob/main/paper/main.pdf
- Codigo: https://github.com/Nominy/platos-key-donors
- Implementacion de la intervencion: https://github.com/Nominy/platos-key-donors/blob/main/src/lm.py
- Modelo receptor Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo receptor SmolLM3-3B-Base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Modelo receptor Falcon3-3B-Base: https://huggingface.co/tiiuae/Falcon3-3B-Base
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Wikidata: https://www.wikidata.org/
- GloVe: https://github.com/stanfordnlp/GloVe
