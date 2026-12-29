# JeanBean1916/sheikhgpt-12b-en5k

## Resumen

SheikhGPT 12B (variante "en5k") es un ajuste fino completo del modelo instruction-tuned Gemma 4 12B, publicado por el usuario JeanBean1916 en Hugging Face. Segun la propia model card, no es un modelo final: es una prueba de una receta de entrenamiento concreta (planificacion libre en ingles, mayor peso de libros fuente y tasa de aprendizaje ajustada pasada a pasada) sobre 5.000 fatuas del conjunto de datos Absurd-Moo/Islamic-fatwa-db. El modelo responde en arabe y genera sus "etiquetas think" de razonamiento en ingles.

La relevancia radica en que documenta una metodologia poco comun: el detector de planificacion de razonamiento en un idioma distinto al de la respuesta, con datos de hibridos (fatuas, paginas de libros fuente clasicos del islam y ejemplos de busqueda con herramienta) y un calendario de learning rate controlado por la mejora de tres perdidas independientes. El autor advierte explicitamente de que se trata de un modelo de prueba y no debe usarse para obtener dictamenes religiosos.

El repositorio ocupa 24,0 GB, la licencia declarada es Apache 2.0 y los idiomas declarados son arabe e ingles. No consta pipeline asignado ni descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), 48 capas decoder |
| Parametros totales | no disponible (el nombre sugiere 12B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe y ingles (respuestas en arabe; razonamiento en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de arquitectura: gemma4_unified) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y aplica un ajuste fino completo: se entrenan las 48 capas decoder y se congelan los embeddings, sin LoRA. Los datos de entrenamiento son 41.664 filas por pasada, siempre las mismas pero barajadas en cada pasada: 5.000 fatuas (islamweb 2.480, consultas islamweb 1.585, islamqa 476, binbaz 368, dar-alifta 91), cada una representada en cinco filas (tres con razonamiento activado en tres formulaciones distintas, una con razonamiento desactivado y una de busqueda con herramienta); 16.580 paginas de libros fuente (Coran, tafsir de al-Sa'di y al-Muyassar, al-Bukhari, Muslim, Abu Dawud, al-Tirmidhi, al-Nasa'i, Ibn Majah, Muwatta de Malik y las primeras 56 paginas de Ibn Kathir) con la pagina anterior como contexto no entrenado; y 84 filas "new-case" por pasada, tomadas de 1.008 fatuas ajenas al conjunto, cada una vista una sola vez. El 15 % de las filas de chat no llevan system prompt. Las preguntas reformuladas y los pensamientos de planificacion fueron generados por Gemma 4 31B abierto; las respuestas de fatua son textos originales.

El entrenamiento uso 8-bit AdamW (betas 0.9 y 0.95), clipping de gradiente 1.0 y lotes de 32 con paginas de libros y filas de busqueda en cada actualizacion. El learning rate arranca en un warm-up de 0 a 3e-5 durante toda la primera pasada (1.302 actualizaciones) y despues se dirige automaticamente: la mayor mejora entre tres perdidas (fatuas, busqueda y libros) fija la tasa de la siguiente pasada (una mejora del n % con n menor que 100 multiplica la tasa por n/100; 100 % o mas la mantiene; menos de un 5 % encadena una ultima pasada hasta 0; suelo de 3e-6), con cambios manuales marcados. Se ejecutaron 12 pasadas (15.624 actualizaciones), el maximo fijado, en una NVIDIA B200 durante unas 23 horas. Dos warm-ups mas cortos (50 y 300 actualizaciones) se descartaron por saltos en la perdida (de 1,3 a 5,5 en el primero). La perdida media de los libros bajo de 0,8222 a 0,0071 entre la primera y la ultima pasada, y la de filas new-case oscilo entre 0,750 y 0,999.

## Capacidades

- Generacion de texto en arabe con planificacion previa en ingles (modo con razonamiento activado), controlable en ambos modos.
- Recuperacion de respuestas tipo fatua: reproduce dictamenes de su conjunto de entrenamiento con alta fidelidad en formulaciones vistas y bastante en formulaciones nuevas.
- Uso de herramienta de busqueda en los ejemplos de entrenamiento: el modelo aprende a consultar fuentes antes de responder.
- Contexto de libros fuente: incorpora paginas de Coran, hadices y tafsir como material de referencia.
- Modo de razonamiento desactivable; el bloque de pensamiento vacio no se entrena en ese modo.
- Bilinguismo asimetrico: arabe para la respuesta, ingles para el razonamiento.
- No consta tool calling generico ni capacidades multimodales, de audio ni vision en la informacion disponible.

## Casos de uso

Conviene recordar que el autor lo declara modelo de prueba y prohibe su uso para emitir dictamenes religiosos; los casos que siguen son aplicaciones tecnicas derivadas de su comportamiento medido.

- Investigacion de metodologias de razonamiento multilingue: sirve para estudiar el entrenamiento de etiquetas think en un idioma distinto al de la salida, comparando el rendimiento en modo con y sin razonamiento (99,8 % frente a 67,2 % en recuperacion de fatuas vistas).
- Evaluacion de recetas de learning rate: el modelo documenta perdidas pasada a pasada y permite reproducir la regla de ajuste basada en la mejora de tres perdidas independientes.
- Pruebas de deteccion de fuga de datos en ajustes finos: la proporcion de filas new-case (84 por pasada, sin repeticion) da una medida controlada de generalizacion ante formulaciones no vistas (94,8 % de acierto con ambos modos).
- Prototipado de asistentes con busqueda documental: los ejemplos de busqueda con herramienta permiten probar flujos de recuperacion previa a la respuesta sobre textos fuente en arabe.
- Estudio de contaminacion de escritura: el modelo es un caso documentado de aparicion de letras latinas y otros alfabetos en respuestas con razonamiento desactivado (19,1 % y 12,1 % respectivamente) y de mitigacion mediante mascaras de logits (0 % con mascara dura).
- Banco de pruebas de deduplicacion de corpus: el autor eliminó 1.294 lineas con palabras latinas sueltas en 257 fatuas; util para replicar pipelines de limpieza de datos arabe.
- Experimentacion sobre control de longitud generativa: el 26 % de las respuestas sin razonamiento alcanzan el limite de generacion frente al 0,1 % con razonamiento activado, lo que permite evaluar estrategias de corte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta una prueba propia de recuperacion de fatuas tras la pasada 12, con 2.424 preguntas sobre 558 fatuas entrenadas (2.232 en formulaciones vistas y 192 en formulacion nueva), decodificacion voraz:

| Formulacion | Con razonamiento | Sin razonamiento | Ambos |
|---|---|---|---|
| Pregunta original | 99,9 % | 72,0 % | 99,9 % |
| Titulo como pregunta | 99,9 % | 58,1 % | 99,9 % |
| Reformulada (vista) | 99,7 % | 71,1 % | 99,7 % |
| Reformulada (nueva) | 88,0 % | 62,0 % | 94,8 % |
| Todas las vistas | 99,8 % | 67,2 % | 99,8 % |

Efecto de la mascara de tokens no arabes en la respuesta (mismas 2.424 preguntas):

| Metrica | Sin mascara | Mascara suave (4) | Mascara dura |
|---|---|---|---|
| Recuperacion, vistas (ambos) | 99,8 % | 99,8 % | 99,8 % |
| Recuperacion, reformulada nueva (ambos) | 94,8 % | 94,8 % | 95,3 % |
| Respuestas sin razonamiento con latin suelto | 19,1 % | 2,6 % | 0,0 % |
| Respuestas sin razonamiento con otros alfabetos | 12,1 % | 0,9 % | 0,0 % |
| Respuestas con razonamiento con latin suelto | 0,3 % | 0,04 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: no disponible; el recuento de parametros no esta verificado y el repositorio ocupa 24,0 GB en safetensors, lo que orienta sobre el espacio en disco pero no sobre la VRAM exacta.
- GPU recomendadas: no disponible en la informacion; el entrenamiento se realizo en una NVIDIA B200 durante unas 23 horas.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; solo consta el formato safetensors con arquitectura gemma4_unified.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SheikhGPT 12B (en5k) | no verificado (nombre: 12B) | no disponible | Recuperacion de fatuas: 99,8 % vistas, 94,8 % nouvelle (ambos modos) | Apache 2.0 | Hugging Face, repo de 24,0 GB |
| google/gemma-4-12B-it | no disponible | no disponible | No medido con este protocolo | Segun la del modelo base (no consta en la informacion) | Modelo base en Hugging Face |
| Gemma 4 31B abierto | no disponible | no disponible | No medido con este protocolo; usado para generar preguntas y pensamientos | Segun su model card (no consta) | Abierto |
| Alternativas arabe-juridicas del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de prueba, no un asistente de fatuas; el autor prohibe explicitamente usarlo para obtener dictamenes religiosos.
- Tiene una tendencia declarada a reproducir las resoluciones de las fatuas con las que se entreno, con riesgo de fuga de contenido mas que de alucinacion generica.
- Con razonamiento desactivado aparecen letras latinas u otros alfabetos en un 19,1 % y un 12,1 % de las respuestas; se recomienda mascara dura o suave en tokens no arabes y limite de longitud, pues el 26 % de las respuestas sin razonamiento agotan el limite de generacion.
- El razonamiento se emite en ingles aunque la respuesta sea en arabe; util para investigacion, poco deseable para despliegues de cara al usuario final.
- Falta de datos verificados de parametros, contexto, cuantizaciones y pipelines de despliegue.
- Posibles sesgos derivados de las fuentes (islamweb, islamqa, binbaz, dar-alifta) y de las reformulaciones y pensamientos generados por Gemma 4 31B, aunque las citas arabes se verificaron contra las fatuas y la biblioteca fuente.
- Licencia Apache 2.0 declarada, pero al derivar de Gemma 4 conviene revisar las condiciones del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en la consulta; sin comunidad que valide su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JeanBean1916/sheikhgpt-12b-en5k
- Conjunto de datos: https://huggingface.co/datasets/Absurd-Moo/Islamic-fatwa-db
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
