# arsentev-ai/t5-alternative-grammar-correction

## Resumen

t5-alternative-grammar-correction es un modelo de corrección gramatical del inglés (grammatical error correction, GEC) desarrollado por arsentev-ai y publicado en Hugging Face. Se construye mediante ajuste fino supervisado del modelo base google/flan-t5-large, una arquitectura transformer encoder-decoder de tipo T5, y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones. El problema que aborda es la corrección automática de errores gramaticales, ortográficos y de estilo en textos en inglés, un caso de uso con demanda constante en herramientas de escritura, edición y moderación de contenido.

Su relevancia principal es práctica: se posiciona como alternativa de licencia permisiva a modelos como vennify/t5-base-grammar-correction (CC BY-NC-SA 4.0) y grammarly/coedit-large (CC BY-NC 4.0), ambos con restricciones de uso comercial. Mantiene el mismo prefijo de entrada `grammar: ` que vennify, de modo que puede sustituirlo sin cambios de código. Con 783 millones de parámetros, entra en el rango de modelos desplegables en GPU de consumo y ofrece 0.506 de ERRANT F0.5 en CoNLL-2014, por encima de vennify y de CoEdIT-large según los datos declarados por el autor.

El modelo está entrenado y evaluado únicamente en inglés, con contexto de entrada de 128 tokens y generación de hasta 128 tokens. No es un modelo de propósito general: no soporta tool calling, agentes, visión ni razonamiento multi-paso, y su uso previsto es la reescritura de frases cortas con errores gramaticales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (fine-tune de google/flan-t5-large) |
| Parametros totales | 783.150.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens de entrada y 128 tokens de generacion (limite configurado en el ejemplo de uso de la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3.1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/flan-t5-large, que sigue la arquitectura T5: un transformer encoder-decoder con atención completa, entrenado originalmente por Google con el objetivo de text-to-text y posteriormente afinado con instrucciones (FLAN). El ajuste fino específico se orienta a la tarea de corrección gramatical, con el formato de entrada `grammar: <texto>` y salida de texto corregido. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

La innovación destacable no es arquitectónica sino de procedimiento: el pipeline de inferencia recomendado aplica varias pasadas de corrección (por defecto 3), realimentando la salida como entrada en cada iteración. Los resultados publicados (0.506 F0.5 en CoNLL-2014 y 0.595 GLEU en JFLEG) corresponden a ese esquema de 3 pasadas, no a una sola. La decodificación usa búsqueda por haces con `num_beams=4`. El modelo conserva la compatibilidad con el prefijo de vennify y con la librería Happy Transformer, lo que facilita la migración desde ese modelo.

## Capacidades

- Corrección gramatical en inglés: concordancia sujeto-verbo, tiempos verbales, artículos, preposiciones y plurales.
- Corrección ortográfica y de palabras mal escritas.
- Reescritura de estructuras coloquiales o erróneas (por ejemplo, "would of" por "would have", "their/there").
- Normalización de puntuación y mayúsculas en nombres propios y días de la semana.
- Corrección de errores de formación de palabras y de contabilidad de sustantivos ("informations" por "information").
- Generación de texto de tipo text2text con el prefijo `grammar: `.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso más allá de las pasadas iterativas de corrección.
- Sin capacidades de visión, audio ni thinking mode.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Corrección en editores de texto y correctores integrados: el modelo recibe la frase del usuario con el prefijo `grammar: ` y devuelve la versión corregida, con latencia baja por su tamaño de 783M y contexto de 128 tokens, adecuado para frases y párrafos cortos.
- Preprocesado de datos para entrenamiento de modelos: limpieza gramatical de corpus en inglés antes de usarlos en pipelines de NLP, aprovechando la licencia MIT para uso comercial y la posibilidad de ejecutarlo en lote.
- Moderación y normalización de contenido generado por usuarios: corrección de comentarios, reseñas o mensajes antes de publicarlos o de analizarlos, reduciendo ruido en tareas posteriores de clasificación o búsqueda.
- Herramientas de aprendizaje de inglés: corrección de redacciones de estudiantes con explicaciones derivadas del diff entre entrada y salida, desplegable en infraestructura propia sin coste de licencia.
- Sustitución directa de vennify/t5-base-grammar-correction en productos existentes: al mantener el prefijo `grammar: ` y ser compatible con Happy Transformer, se cambia solo el nombre del modelo y se elimina la restricción no comercial de la licencia CC BY-NC-SA.
- Generación de pares error-corrección para aumento de datos: el modelo puede producir versiones corregidas de texto ruidoso y, combinado con perturbaciones, ayudar a construir datasets de GEC con licencia permisiva.
- Integración en pipelines de publicación editorial: corrección automática de borradores en inglés antes de la revisión humana, con varias pasadas para capturar errores residuales.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Licencia | Uso comercial | Parametros | CoNLL-2014 test, ERRANT F0.5 | JFLEG test, GLEU |
|---|---|---|---|---|---|
| t5-alternative-grammar-correction | MIT | si | 783M | 0.506 | 0.595 |
| vennify/t5-base-grammar-correction | CC BY-NC-SA 4.0 | no | 223M | 0.495 | 0.660 (entrenado en JFLEG) |
| grammarly/coedit-large | CC BY-NC 4.0 | no | 783M | 0.480 | 0.587 |
| Unbabel/gec-t5_small | Apache-2.0 | si | 61M | 0.540 | 0.591 |

Nota: la puntuación de vennify en JFLEG no es comparable de forma justa porque ese modelo fue entrenado con JFLEG. Los resultados de este modelo corresponden a 3 pasadas de corrección; la model card indica que una sola pasada obtiene puntuaciones inferiores, aunque no detalla el valor exacto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 783M de parámetros ocupan aproximadamente 3,1 GB de pesos; en fp16, unos 1,6 GB. Con overhead de activaciones y búsqueda por haces, se recomienda al menos 4-6 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU con 8 GB o más, como RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100. Para despliegue en servidor, L4 o A10 ofrecen buen equilibrio coste/rendimiento.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores, incluso en fp32 con margen.
- Opciones de despliegue: transformers con PyTorch (ruta documentada), text-generation-inference (etiqueta endpoints_compatible), y potencialmente vLLM o TGI para servir el modelo; llama.cpp u Ollama requerirían conversión a GGUF, no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El esquema de 3 pasadas multiplica por tres el coste de inferencia respecto a una sola llamada a `generate` con `num_beams=4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoNLL-2014 F0.5 | JFLEG GLEU | Licencia | Uso comercial |
|---|---|---|---|---|---|---|
| t5-alternative-grammar-correction | 783M | 128 tokens | 0.506 | 0.595 | MIT | si |
| vennify/t5-base-grammar-correction | 223M | 128 tokens (T5 base) | 0.495 | 0.660 | CC BY-NC-SA 4.0 | no |
| grammarly/coedit-large | 783M | 128 tokens (T5 large) | 0.480 | 0.587 | CC BY-NC 4.0 | no |
| Unbabel/gec-t5_small | 61M | 128 tokens (T5 small) | 0.540 | 0.591 | Apache-2.0 | si |

La comparativa muestra que el modelo de arsentev-ai lidera en CoNLL-2014 entre las alternativas con licencia permisiva o no comercial evaluadas, y queda por detrás de Unbabel en esa métrica, aunque Unbabel es mucho más pequeño (61M). En JFLEG, vennify obtiene el mejor GLEU, pero con la advertencia de que fue entrenado en ese conjunto.

## Limitaciones y advertencias

- Solo inglés: no corrige ni procesa otros idiomas; el campo de idiomas de la model card declara únicamente `en`.
- Contexto limitado a 128 tokens de entrada y salida: no es adecuado para documentos largos sin troceado previo.
- Los resultados publicados usan 3 pasadas; una sola pasada rinde peor, y el coste de inferencia se triplica.
- Riesgo de alucinación y de sobrerreescritura: al ser un modelo generativo, puede alterar el significado o introducir cambios no solicitados en frases ambiguas.
- Los benchmarks son datos declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Sin datos publicados sobre sesgos; al entrenarse sobre corpus en inglés, puede heredar sesgos de esos datos.
- No soporta tool calling, agentes ni razonamiento multi-paso; no debe usarse como modelo de propósito general.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base google/flan-t5-large (Apache-2.0) en la cadena de derivación.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/t5-alternative-grammar-correction
- Repositorio de código y evaluación: https://github.com/arsentev-ai/t5-alternative-grammar-correction
- DOI Zenodo: https://doi.org/10.5281/zenodo.25154444
- Modelo base: https://huggingface.co/google/flan-t5-large
- Alternativa con la que se compara: https://huggingface.co/vennify/t5-base-grammar-correction
- Alternativa con la que se compara: https://huggingface.co/grammarly/coedit-large
- Alternativa con la que se compara: https://huggingface.co/Unbabel/gec-t5_small
- Librería Happy Transformer: https://github.com/EricFillion/happy-transformer
