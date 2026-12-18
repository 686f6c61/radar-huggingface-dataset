# cuongdk253/icd-search

## Resumen

ICD Search es un sistema de recuperacion semantica para mapear diagnosticos medicos en vietnamita a codigos ICD-10. Lo desarrolla el usuario cuongdk253 y se publica en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje generativo, sino un pipeline completo de embeddings: un SentenceTransformer afinado a partir de Qwen/Qwen3-Embedding-0.6B, un indice FAISS con 15.867 vectores de nombres de codigos ICD y un fichero de metadatos que mapea cada fila del indice a su codigo y nombre.

El problema que resuelve es el de la codificacion clinica automatica: dado un texto de diagnostico libre en vietnamita, devolver el codigo ICD-10 correspondiente. Es relevante porque la codificacion manual es lenta y propensa a errores, y este tipo de pipeline ligero (0,6B parametros) puede desplegarse en infraestructura modesta. El modelo base es Qwen3-Embedding-0.6B, afinado especificamente para la tarea de texto a codigo (s2c), con un Recall@1 del 57,4% en el conjunto de validacion de diagnosticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (SentenceTransformer sobre Qwen3-Embedding-0.6B) |
| Parametros totales | 0,6B (modelo base Qwen3-Embedding-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | vietnamita (etiqueta `vietnamese`); el modelo base Qwen3-Embedding soporta multiples idiomas, pero el afinado es para vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo) + FAISS IndexFlatIP (indice) + JSON (metadatos) |

## Arquitectura y entrenamiento

El componente de embeddings es un SentenceTransformer afinado desde Qwen/Qwen3-Embedding-0.6B. El pipeline incluye un indice FAISS de tipo IndexFlatIP con 15.867 vectores correspondientes a nombres de codigos ICD, junto con un fichero `index_meta.json` que mapea cada fila a `{code, name}` y un `corpus_primary.json` con el diccionario `{code: ten_vi}`. La instruccion recomendada para la consulta es `Represent this medical diagnosis for searching the corresponding ICD-10 code: `.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se emplearon tecnicas de RLHF o DPO. El dato de rendimiento proporcionado por el autor es un Recall@1 del 57,4% en el conjunto de validacion de diagnosticos (`dx_val`) para la tarea s2c (texto a codigo). El sistema define umbrales de puntuacion: `score >= 0.836` se considera alta confianza, `0.70-0.836` requiere revision y `< 0.70` se descarta.

## Capacidades

- Recuperacion semantica de codigos ICD-10 a partir de diagnosticos en vietnamita.
- Generacion de embeddings de texto mediante SentenceTransformer.
- Busqueda vectorial por similitud coseno (producto interno) sobre 15.867 entradas ICD.
- Clasificacion en tres niveles de confianza mediante umbrales de puntuacion (alta, revision, descarte).
- No es un modelo generativo: no produce texto, codigo ni razonamiento libre.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento.
- Capacidad multilingue limitada al vietnamita en el afinado; el modelo base Qwen3-Embedding es multilingue pero el ajuste es especifico para vietnamita.

## Casos de uso

- Codificacion clinica automatica en historiales electronicos: dado un diagnostico escrito por un medico en vietnamita, el sistema recupera el codigo ICD-10 candidato y lo marca como alta confianza, revision o descarte segun el umbral, reduciendo el tiempo de codificacion manual.
- Triage de registros medicos a gran escala: procesar lotes de diagnosticos para asignar codigos preliminares y derivar solo los casos con score entre 0,70 y 0,836 a revision humana.
- Normalizacion de terminologia en bases de datos de salud: mapear variantes de nombres de enfermedades a un codigo ICD canonico para unificar registros heterogeneos.
- Sistemas de busqueda dentro de aplicaciones clinicas: permitir que un profesional escriba un diagnostico y obtenga el codigo y nombre oficial del ICD-10 correspondiente.
- Auditoria y facturacion sanitaria: verificar que los codigos facturados coinciden con el diagnostico textual registrado, usando la puntuacion de similitud como indicador de consistencia.
- Investigacion epidemiologica: clasificar grandes volumenes de notas clinicas en categorias ICD-10 para analisis de prevalencia y tendencias.
- Asistencia en codificacion para paises con terminologia vietnamita: el pipeline esta adaptado al idioma y al corpus de nombres ICD en vietnamita, lo que lo hace adecuado para entornos locales.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Recall@1 (s2c) | 57,4% | dx_val |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-2,5 GB para el modelo de 0,6B en precision FP16/BF16; el indice FAISS de 15.867 vectores de 0,6B ocupa espacio adicional en RAM/VRAM segun la dimension del embedding.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: SentenceTransformer en Python, FAISS para la busqueda vectorial; compatible con entornos de inferencia estandar de embeddings (no aplica vLLM ni llama.cpp para el componente de embeddings, aunque el modelo base Qwen3-Embedding puede servirse con TGI o similares).
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de 0,6B y un indice plano de 15.867 vectores, la latencia por consulta es baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cuongdk253/icd-search | 0,6B | no disponible | Embedding ICD-10 vietnamita | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | no disponible | Embedding multilingue general | Apache 2.0 | Hugging Face |
| Modelos de embedding medicos genericos | no disponible | no disponible | Embedding medico | variable | variable |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre alternativas especificas de embedding ICD-10 en vietnamita.

## Limitaciones y advertencias

- El Recall@1 del 57,4% implica que casi la mitad de las consultas no recuperan el codigo correcto en primera posicion; el sistema depende de los umbrales de revision para mitigar errores.
- El afinado es especifico para vietnamita; el rendimiento en otros idiomas no esta garantizado.
- No es un modelo generativo: no puede explicar ni justificar la codificacion, solo devolver candidatos por similitud.
- Riesgo de alucinacion bajo en el sentido generativo, pero riesgo de recuperacion incorrecta (falso positivo) cuando la similitud supera el umbral sin corresponder al codigo correcto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B tiene sus propios terminos que deben verificarse.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion en dominios clinicos fuera del conjunto de validacion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- El tamano del repo (4,9 GB) es superior al esperado para un modelo de 0,6B, probablemente por los ficheros del indice y corpus; conviene revisar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cuongdk253/icd-search
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
