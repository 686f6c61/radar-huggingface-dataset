# mradermacher/Mistral-7B-v0.3-3MPER0RR-abliterated-i1-GGUF

## Resumen

`mradermacher/Mistral-7B-v0.3-3MPER0RR-abliterated-i1-GGUF` es una colección de cuantizaciones GGUF (generadas con el método i1/imatrix) del modelo `3MPER0RR/Mistral-7B-v0.3-3MPER0RR-abliterated`, una variante "abliterated" (con las direcciones de rechazo suprimidas mediante edición de pesos) del Mistral-7B-v0.3 de Mistral AI. La distribución la mantiene el cuantizador mradermacher, conocido en el ecosistema local por publicar packs de cuantizaciones GGUF listos para usar con llama.cpp, Ollama y TGI.

El interés practico es doble: por un lado, hereda la base Mistral-7B-v0.3 (arquitectura transformer densa de ~7.248 millones de parametros, licencia Apache 2.0, idioma ingles); por otro, la variante abliterated elimina los mecanismos internos de rechazo del modelo original, lo que permite generar contenido que Mistral-7B rechazaria por defecto. Al estar disponible en cuantizaciones desde 1,7 GB (IQ1_S) hasta 5,2 GB (Q5_K_M) y superiores, se puede ejecutar en equipos muy modestos, incluidos portatiles sin GPU dedicada, lo que lo hace popular para prototipado local y experimentacion con modelos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (base Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la ficha (corresponde al de Mistral-7B-v0.3) |
| Tipos de cuantizacion | GGUF i1/imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M y superiores (tambien disponibles cuantizaciones estaticas en el repo hermano) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); repositorio de 81,8 GB con todos los ficheros |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer denso decoder-only de 7.248 millones de parametros con atencion grouped-query y ventana de contexto extendida respecto a versiones previas del Mistral-7B. Sobre ese checkpoint se ha aplicado la tecnica conocida como "abliteration": se identifican las direcciones en el espacio de activaciones responsables del comportamiento de rechazo y se eliminan mediante ediciones de pesos, sin reentrenamiento adicional supervisado. No consta en la informacion disponible datos sobre el proceso concreto de abliteracion (número de direcciones, capas intervenidas, evaluacion de deriva), ni sobre composicion exacta del dataset de entrenamiento original o uso de RLHF/DPO en la variante publicada.

La capa de cuantizacion es responsabilidad de mradermacher: usa el metodo i1, que implica cuantizacion ponderada con una matriz de importancia (imatrix) generada para reducir la perdida de calidad en cuantizaciones bajas. Se incluye fichero imatrix en el repo para quien quiera generar cuantizaciones propias.

## Capacidades

- Generacion de texto en ingles con estilo conversacional (tag `conversational`).
- Razonamiento general, codigo y matematicas basicas heredados de Mistral-7B-v0.3.
- Respuestas sin los mecanismos de rechazo tipicos del modelo base (por la abliteracion).
- Uso como modelo de chat multinjero con prompt templating tipo Mistral.
- Compatible con text-generation-inference y endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni agentes especificas en la informacion disponible.

## Casos de uso

- Prototipado local en portatiles: la cuantizacion IQ4_XS (4,0 GB) o Q4_K_S (4,2 GB) corre en llama.cpp con 8 GB de RAM, permitiendo experimentar con un modelo de 7B sin GPU dedicada ni latencia de API.
- Investigacion sobre abliteration: como referencia practica para estudiar el efecto de eliminar direcciones de rechazo, comparar respuestas frente al Mistral-7B-v0.3 original e.g. en tareas de evaluacion de seguridad.
- Generacion creativa sin filtros editoriales: narracion, guiones y ficcion donde el modelo base aplica rechazos por temas sensibles; la variante abliterated evita esas denegaciones en contextos controlados.
- Chat conversacional offline en entornos restringidos: con la cuantizacion Q4_K_M (4,5 GB) se despliega un asistente generalista en maquinas sin salida a internet, importante para entornos con requisitos de privacidad estrictos.
- Evaluacion de cuantizaciones: el pack de 30+ cuantizaciones permite a investigadores medir degradacion de calidad frente a tamano (IQ1_S a Q5_K_M) en benchmarks propios.
- Docencia y bases para fine-tuning: peso reducido y licencia Apache 2.0 facilitan su adopcion en cursos y en adaptaciones LoRA sobre modelos de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de las cuantizaciones en la ficha proporcionada; cualquier cifra seria especulativa.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: ~2 GB (IQ2_XXS), ~4 GB (Q4_K_S), ~4,5 GB (Q4_K_M), ~5,2 GB (Q5_K_M); segun metadatos, el pack cubre desde IQ1_S (1,7 GB) hasta Q5_K_M (5,2 GB) y superiores.
- Cabe en GPU de consumo: si. Con Q4_K_M cabe comodamente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 o integradas con 8 GB compartidos.
- GPU recomendadas para mayor rendimiento: A100, H100, RTX 4090, aunque el modelo es lo bastante pequeno para que cualquier GPU consumer reciente sea suficiente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), text-generation-inference (tag `text-generation-inference`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion. Se recomienda medir localmente; con Q4_K_M en GPU consumer es habitual obtener decenas de tokens por segundo, pero no se aportan datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3 (original) | ~7.248M | no disponible en la ficha | no disponible | Apache 2.0 | HF oficial |
| 3MPER0RR/Mistral-7B-v0.3-3MPER0RR-abliterated (base de esta cuantizacion) | ~7.248M | no disponible | no disponible | Apache 2.0 | HF |
| Este modelo (i1-GGUF) | ~7.248M (cuantizado) | no disponible | no disponible | Apache 2.0 | HF, 2313 descargas, 2 likes |

Alternativas de la misma categoria (7B ingles, uso local) como Llama-3-8B o Qwen2-7B no aparecen en la informacion proporcionada, por lo que no se compara el rendimiento.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del entrenamiento original en ingles; no hay evaluacion especifica en la informacion disponible.
- Alucinacion: un modelo de 7B tiene tendencia a inventar datos, y la abliteration no corrige ese comportamiento; puede ademas aumentar la confianza en afirmaciones erroneas al reducir la cautela.
- Restricciones de contenido: la abliteration elimina los rechazos por defecto, por lo que el modelo puede generar contenido inapropiado; el uso comercial queda bajo responsabilidad del integrador aunque la licencia sea Apache 2.0.
- Idioma: solo ingles; no hay soporte multilingue garantizado.
- Contexto: no se documenta el tamano exacto en la ficha; remitirse a la documentacion de Mistral-7B-v0.3.
- Cuantizaciones bajas (IQ1/IQ2) tienen degradacion notable (etiqueta "for the desperate", "very low quality" segun el propio autor); no uses esas variantes en produccion.
- Repositorio de 81,8 GB: descargar solo la cuantizacion necesaria; el repo contiene todas las variantes.

## Enlaces

- Repositorio HF: https://huggingface.co/mradermacher/Mistral-7B-v0.3-3MPER0RR-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Mistral-7B-v0.3-3MPER0RR-abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Mistral-7B-v0.3-3MPER0RR-abliterated-GGUF
- Pagina de vision general del pack: https://hf.tst.eu/model#Mistral-7B-v0.3-3MPER0RR-abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
