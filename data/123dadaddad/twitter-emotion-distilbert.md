# 123dadaddad/twitter-emotion-distilbert

## Resumen

El modelo `123dadaddad/twitter-emotion-distilbert` es un clasificador de texto basado en DistilBERT, fine-tuneado para reconocer seis emociones en textos cortos en ingles procedentes de Twitter: tristeza, alegria, amor, ira, miedo y sorpresa. Lo publica el usuario `123dadaddad` en Hugging Face bajo la libreria transformers, y ocupa 0,1 GB en el repositorio con 66.958.086 parametros en sus pesos.

Con 0 descargas y 0 likes, no es un modelo de uso extendido. Su interes practico es acotado: sirve como punto de partida para tareas de clasificacion emocional de texto breve en ingles. Los valores declarados por el autor son 0,9380 de exactitud en validacion y 0,9210 en test, junto con un F1 ponderado de 0,9215 y un F1 macro de 0,8805.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) para clasificacion de secuencias |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura DistilBERT como encoder y una cabeza de clasificacion de secuencias con seis etiquetas (sadness, joy, love, anger, fear y surprise). No es un modelo generativo: produce una distribucion de probabilidad sobre las seis clases para un texto de entrada.

Los datos de entrenamiento, el numero de tokens y la composicion del dataset no se detallan en la model card mas alla de la referencia a "local Emotion split". No se indica el uso de tecnicas como RLHF o DPO. La evaluacion reportada por el autor es de 0,9210 de exactitud en test y un F1 macro de 0,8805.

## Capacidades

- Clasificacion de texto en seis emociones: sadness, joy, love, anger, fear y surprise.
- Inferencia sobre textos cortos en ingles, adecuada a frases de Twitter.
- Integracion con transformers mediante `AutoModelForSequenceClassification` y `pipeline`.
- Compatible con text-embeddings-inference y con endpoints compatibles (segun los tags del Hub).
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales.
- No ofrece modo de razonamiento ni capacidad multilingue mas alla del ingles.

## Casos de uso

- Analisis de sentimiento y emociones en redes sociales: el modelo clasifica tuits o comentarios cortos en ingles en una de las seis categorias para tableros de monitorizacion de marca.
- Investigacion academica sobre emociones en texto: util como linea base para experimentos educativos con DistilBERT en corpus cortos en ingles.
- Filtrar y priorizar quejas de usuarios en ingles: se puede aplicar sobre mensajes de soporte o reviews breves para detectar ira o tristeza y escalar tickets.
- Clasificacion en lote de comentarios en ingles: con 66,9 M de parametros, el modelo es ligero y puede procesar grandes volumenes en CPU o GPU pequena.
- Etiquetado asistido de datasets: generar etiquetas preliminares por emocion sobre corpus de texto corto en ingles para revision humana posterior.
- Componente de investigacion en proyectos educativos: ejemplo practico de fine-tuning de DistilBERT para clasificacion multiclase exportado en safetensors.

## Benchmarks y rendimiento

Los unicos resultados publicados son los declarados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Exactitud en validacion | 0,9380 |
| Exactitud en test | 0,9210 |
| F1 ponderado en test | 0,9215 |
| F1 macro en test | 0,8805 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 66,9 M de parametros en precision FP32 el modelo ocupa aproximadamente 270 MB, y en FP16 o cuantizado baja de unos 140 MB, por lo que cabe en cualquier GPU consumer actual.
- GPUs recomendadas: no se indican en la informacion; por tamano es compatible con RTX 3060, RTX 4090, A100, H100 y similares, aunque no necesita ninguna de alta gama.
- Inferencia en CPU: viable para este tamano y para clasificacion de texto; no se reportan valores de latencia ni throughput.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference y endpoints compatibles segun los tags del Hub; no se confirman otros entornos como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `123dadaddad/twitter-emotion-distilbert` | 66.958.086 | no disponible | Exactitud test 0,9210; F1 macro 0,8805 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas de clasificacion emocional en ingles (p. ej. otros DistilBERT emotion) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion de datos verificados sobre modelos comparables concretos.

## Limitaciones y advertencias

- Sesgos potenciales: el autor advierte de sensibilidad al sarcasmo, la negacion, las emociones mixtas y el desequilibrio de clases.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir etiquetas incorrectas en frases ambiguas o con negaciones.
- Idioma: solo ingles; no hay soporte declarado para castellano ni otros idiomas.
- Licencia apache-2.0 permite uso comercial con las condiciones de la licencia, pero el autor no garantiza idoneidad para produccion.
- Uso en decisiones de alto riesgo: la model card advierte explicitamente de que no debe usarse como unica base de decisiones criticas.
- Popularidad y soporte: 0 descargas y 0 likes; sin mantenimiento conocido ni comunidad que respalde el modelo.
- Datos de entrenamiento no disponibles: no se conoce el dataset de origen ni su composicion, lo que limita su reproducibilidad y la evaluacion del sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/123dadaddad/twitter-emotion-distilbert
