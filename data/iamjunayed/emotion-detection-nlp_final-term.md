# iamjunayed/EMOTION-DETECTION-NLP_FINAL-TERM

## Resumen

EMOTION-DETECTION-NLP_FINAL-TERM es un clasificador de emociones en ingles obtenido mediante ajuste fino (fine-tuning) de DistilBERT base uncased sobre el conjunto de datos `dair-ai/emotion`. Lo desarrolla el usuario de Hugging Face `iamjunayed` como proyecto academico del curso CSC4233, con fines educativos e de investigacion. El modelo resuelve una tarea concreta de clasificacion de texto en seis categorias emocionales: sadness, joy, love, anger, fear y surprise.

La arquitectura subyacente es un transformer encoder DistilBERT, con 66.958.086 parametros totales (pesos completos segun los metadatos del Hub) y una ventana de contexto heredada del modelo base, de 512 tokens. El repositorio ocupa 0,3 GB y se distribuye en formato safetensors, compatible con la libreria `transformers` y con el pipeline `text-classification`.

Su relevancia es limitada y de ambito academico: no es un modelo de proposito general ni un sistema de diagnostico emocional, sino una demostracion reproducible de ajuste fino con protocolo de evaluacion documentado (semilla 42, seleccion por macro-F1 de validacion). Aun asi, resulta util como referencia para tareas de clasificacion de emociones en ingles dentro de proyectos docentes o prototipos de analisis de sentimiento fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base uncased) |
| Parametros totales | 66.958.086 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT base uncased; no se indica otro valor en la informacion disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible (la model card remite a revisar la licencia del checkpoint base y los terminos del dataset) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder destilado de BERT que conserva la mitad de las capas del original y reduce el numero de parametros manteniendo un rendimiento cercano en tareas de comprension del lenguaje. Sobre esa base se ha realizado un ajuste fino supervisado para clasificacion de secuencias con seis etiquetas: sadness, joy, love, anger, fear y surprise.

El entrenamiento se ejecuto con semilla 42 y una funcion de perdida uniforme, seleccionando el checkpoint exclusivamente por macro-F1 en validacion. El dataset empleado es `dair-ai/emotion` (Saravia et al., 2018), con revision registrada `cab853a1dbdf4c42c2b3ef2173804746df8825fe`. Tras deduplicacion solo de texto, el conjunto de test contiene 2000 filas. La model card indica que el repositorio excluye los textos crudos del dataset y remite a `manifest.json` para el protocolo exacto y la procedencia de las metricas agregadas. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de texto en ingles en seis emociones discretas: sadness, joy, love, anger, fear y surprise.
- Salida mediante el pipeline `text-classification` de `transformers` (etiqueta y puntuacion de confianza).
- Compatibilidad con `text-embeddings-inference` y con endpoints compatibles, segun los tags del Hub.
- Inferencia sobre secuencias de hasta 512 tokens, suficiente para frases, resenas y parrafos cortos.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no; el modelo esta entrenado y etiquetado unicamente para ingles.

## Casos de uso

- Analisis de resenas de producto: clasificar resenas cortas en ingles en las seis emociones para agregar distribuciones emocionales por producto o categoria, aprovechando la ventana de 512 tokens.
- Moderacion de comentarios en foros: detectar concentraciones de anger o fear en hilos de discusion para priorizar revision humana, usando la etiqueta y la puntuacion de confianza como senal de triaje.
- Proyectos docentes de PLN: servir como ejemplo reproducible de ajuste fino de DistilBERT con protocolo de evaluacion documentado (semilla fija, seleccion por macro-F1, deduplicacion de test).
- Analisis de encuestas abiertas: procesar respuestas textuales breves en ingles y agruparlas por emocion dominante para informes exploratorios.
- Etiquetado asistido de datasets: preanotar corpus en ingles con emociones basicas antes de una revision manual, reduciendo el coste de anotacion inicial.
- Investigacion sobre sesgos y robustez: emplear el modelo como linea base para estudiar el comportamiento en emociones mixtas, sarcasmo, dialectos o code-mixing, tal como advierte la propia model card.
- Clasificacion de tuits o mensajes cortos: al estar orientado a textos breves de redes sociales (origen del dataset), encaja en tareas de monitorizacion de opinion en ingles.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, medidos sobre 2000 filas de test tras deduplicacion solo de texto:

| Metrica | Valor |
|---|---|
| Exactitud (test, semilla primaria) | 0,921500 |
| Macro-F1 (test, semilla primaria) | 0,871339 |
| Macro-F1 medio en tres semillas | 0,869836 ± 0,002513 (desviacion tipica muestral) |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo de pesos (66,96 M de parametros), mas overhead de activaciones y runtime; en la practica cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- En fp16 o bf16 los pesos ocupan aproximadamente 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer sin problema, e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` (segun los tags del Hub), y exportacion a ONNX o quantizacion dinamica mediante herramientas estandar, aunque no se documentan recetas concretas en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMOTION-DETECTION-NLP_FINAL-TERM | 66,96 M | 512 tokens | Clasificacion de emociones (6 clases, ingles) | No disponible | Hugging Face (0 descargas, 0 likes) |
| distilbert-base-uncased-finetuned-emotion | No disponible en la informacion | 512 tokens | Clasificacion de emociones (6 clases, ingles) | No disponible en la informacion | Hugging Face (modelo de referencia habitual para esta tarea) |
| j-hartmann/emotion-english-distilroberta-base | No disponible en la informacion | 512 tokens | Clasificacion de emociones (7 clases, ingles) | No disponible en la informacion | Hugging Face |

La comparativa se limita a alternativas de la misma categoria (clasificadores de emociones en ingles basados en encoders). No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Uso declarado exclusivamente educativo y de investigacion; no es un sistema de diagnostico emocional ni de salud mental, ni debe usarse como sistema de decision automatizada.
- El rendimiento puede degradarse en emociones mixtas, dialectos, code-mixing, sarcasmo y dominios distintos al de entrenamiento, segun advierte la propia model card.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en textos ambiguos o fuera de dominio.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre un dataset de redes sociales en ingles, cabe esperar sesgo de dominio y de registro linguistico.
- Limitacion de idioma: solo ingles; no hay soporte multilingue.
- Limitacion de contexto: 512 tokens; textos mas largos requieren truncado o troceado.
- Restricciones de licencia: la licencia del modelo no esta disponible; la model card exige revisar la licencia del checkpoint base y los terminos del dataset `dair-ai/emotion` antes de cualquier reutilizacion.
- El repositorio excluye los textos crudos del dataset, lo que limita la reproducibilidad completa del entrenamiento sin descargar el dataset original.
- Modelo con 0 descargas y 0 likes en el Hub: no hay evidencia de uso en produccion ni mantenimiento continuado.
- El protocolo de evaluacion se describe en `manifest.json`; sin revisarlo, las metricas reportadas no son verificables de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamjunayed/EMOTION-DETECTION-NLP_FINAL-TERM
- Checkpoint base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Paper del dataset (Saravia et al., 2018): https://aclanthology.org/D18-1404/
