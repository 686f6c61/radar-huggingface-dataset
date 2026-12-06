# metalloidlabs/gulliver-1.0

## Resumen

gulliver-1.0 es un adaptador LoRA de estilo literario desarrollado por Metalloid Labs sobre el modelo base Qwen3.8-27B. No se trata de un checkpoint independiente de 27B, sino de un adaptador PEFT de rango 8 entrenado mediante QLoRA que se carga sobre el modelo base para condicionar la generacion de prosa literaria segun el autor seleccionado. El objetivo declarado es la prediccion del siguiente token condicionada por etiqueta de autor sobre un corpus de prosa literaria en ingles, no el ajuste por instrucciones.

El adaptador cubre 21 autores de la literatura anglosajona del siglo XIX y principios del XX, desde Jane Austen y Charles Dickens hasta Herman Melville, Arthur Conan Doyle o H. G. Wells. El corpus de entrenamiento procede exclusivamente de la porcion de libros de AllenAI Dolma v1_7, con 38.349.312 tokens de entrenamiento repartidos en 357 registros fuente y 5.868.066 tokens de evaluacion en 48 registros. La revision del checkpoint publicado corresponde al paso 1.183, tras una epoca completa de entrenamiento sobre cuatro GPU NVIDIA L40S.

El modelo es relevante como experimento de adaptacion de estilo sobre un modelo grande contemporaneo, pero conviene subrayar que sus capacidades de asistente de escritura no estan establecidas: el autor lo describe explicitamente como un experimento de preentrenamiento continuado y adaptacion de estilo, no como un asistente afinado por instrucciones. La originalidad y la fidelidad al estilo de cada autor no han sido verificadas mediante evaluacion sistematica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.8-27B; rango 8, QLoRA |
| Parametros totales | No disponible para el adaptador (el base Qwen3.8-27B tiene 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3.8-27B) |
| Tipos de cuantizacion | QLoRA durante entrenamiento; cuantizaciones del base no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA de rango 8 sobre Qwen3.8-27B, con la revision del tokenizer y del base fijada en `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. El objetivo es prediccion del siguiente token condicionada por etiqueta de autor: cada ejemplo antepone un prefijo de autor (219.835 tokens enmascarados en total) seguido del texto de prosa, con 357 objetivos EOS. Los totales de tokens se calculan con el tokenizer de Qwen fijado y `add_special_tokens=False`, y los 44.217.378 tokens de contenido excluyen el sobrecoste de prefijos y EOS.

El corpus procede exclusivamente de los shards `books-0000`, `books-0001` y `books-0002` de Dolma v1_7 (revision `7f48140530a023e9ea4c5cfb141160922727d4d3`). El proceso de seleccion partio de 55.434 identificadores unicos, exigio evidencia de catalogo/titulo, byline de apertura explicito y concordancia entre titulo del texto y atribucion propuesta; se auditaron 507 candidatos y se retuvieron 475 registros atribuidos tras poner en cuarentena 32 por problemas de atribucion o integridad. Se excluyeron 70 registros con limites editoriales inciertos, quedando 405 registros que cubren los 21 autores. Tras agrupar titulos y volumenes relacionados y detectar pasajes compartidos, se generaron 376 grupos de split y se aplico un split agrupado y estratificado por autor: 357 registros de entrenamiento y 48 de evaluacion. La limpieza fue determinista y conservadora: se eliminaron envoltorios de Gutenberg y artefactos de produccion, se normalizaron finales de linea y se reparo el ajuste duro de linea dentro de parrafo, preservando ortografia, puntuacion, dialogos y formato. No hubo reescritura ni modernizacion por LLM.

## Capacidades

- Continuacion de prosa literaria en ingles condicionada por etiqueta de autor entre 21 voces disponibles.
- Generacion de texto de estilo decimonono y de principios del siglo XX (novela, relato, ensayo y prosa breve).
- Adaptacion de estilo mediante preentrenamiento continuado, no ajuste por instrucciones.
- Etiquetas de autor soportadas: Jane Austen, George Eliot, Charles Dickens, Anthony Trollope, Thomas Hardy, Charlotte Bronte, Emily Bronte, Anne Bronte, Henry James, Edith Wharton, Mark Twain, Herman Melville, Nathaniel Hawthorne, Edgar Allan Poe, Arthur Conan Doyle, Robert Louis Stevenson, H. G. Wells, Joseph Conrad, Jack London, Oscar Wilde y Jonathan Swift.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de prosa de estilo victoriano para talleres literarios: el adaptador permite continuar un fragmento con la etiqueta del autor deseado, de modo que un taller pueda comparar variantes de estilo sobre un mismo pasaje de partida.
- Prototipado de ficcion historica ambientada en el siglo XIX: escritores que necesiten calibrar registro, ritmo y sintaxis de la epoca pueden usar el adaptador para producir borradores y luego reescribir manualmente.
- Experimentacion academica en adaptacion de estilo: investigadores que estudien transferencia de estilo autoral pueden comparar el comportamiento del adaptador entre los 21 autores y analizar hasta que punto la etiqueta condiciona la salida.
- Generacion de dialogos de epoca para guiones o narrativa interactiva: la preservacion de dialogo y puntuacion en el corpus permite obtener intercambios con registro coherente con la etiqueta de autor seleccionada.
- Creacion de material de lectura sintetico para evaluacion de modelos de estilo: el adaptador puede generar pasajes etiquetados por autor que sirvan como conjunto de prueba controlado en estudios de deteccion de estilo.
- Ejercicios de pastiche controlado en docencia literaria: profesores pueden generar continuaciones etiquetadas y pedir al alumnado que identifique rasgos estilisticos, usando el adaptador como generador de ejemplos.
- Exploracion de corpus y aumentacion de datos: equipos que necesiten ampliar un corpus de prosa de una determinada voz pueden generar fragmentos etiquetados y filtrarlos posteriormente con criterios humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB en el repositorio; el coste real lo determina el modelo base Qwen3.8-27B.
- VRAM estimada para inferencia del base en BF16: en torno a 54 GB solo para pesos, mas overhead de activaciones y cache KV; no disponible una cifra oficial del autor.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o varias L40S (el entrenamiento se hizo en cuatro L40S).
- En GPU de consumo: el base de 27B no cabe en BF16 en tarjetas de 24 GB; requeriria cuantizacion agresiva (por ejemplo, 4 bits) y aun asi el margen es ajustado. No disponible confirmacion del autor sobre cuantizaciones soportadas del adaptador.
- Opciones de despliegue: carga del adaptador con PEFT sobre el base; el base puede servirse con vLLM, TGI o llama.cpp si se convierte a los formatos correspondientes, aunque la informacion no confirma compatibilidad del adaptador con esos runners.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gulliver-1.0 | Adaptador LoRA sobre 27B | No disponible | Prosa literaria condicionada por autor (21 voces) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Adaptadores LoRA de estilo genericos | Variable | Heredado del base | Estilo sin condicionamiento por autor | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre gulliver-1.0 y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente de escritura afinado por instrucciones; el modo de uso previsto es la continuacion condicionada por autor, no el dialogo instruccional.
- La originalidad y la fidelidad al estilo de cada autor no han sido establecidas mediante evaluacion sistematica; el propio autor lo advierte.
- Solo se declara soporte de ingles; no hay evidencia de comportamiento en otros idiomas.
- Anne y Emily Bronte cuentan con un unico registro aceptado cada una y solo en entrenamiento, por lo que no existe evaluacion independiente de esas voces.
- El agrupamiento reduce el riesgo de fuga, pero no es una deduplicacion difusa exhaustiva; no se han eliminado todos los pasajes solapados dentro del split de entrenamiento.
- Pese al nombre, *Gulliver's Travels* no forma parte del corpus aceptado; los cuatro registros de Swift son *A Modest Proposal*, *A Tale of a Tub*, *Three Prayers and Sermons* y *The Battle of the Books, and other Short Pieces*.
- Riesgo de alucinacion y de deriva estilistica fuera de la ventana de contexto del base; no disponible una evaluacion cuantitativa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado antes de un despliegue en produccion.
- No se incluyen corpus de entrenamiento, estado del optimizador ni registros operativos privados, lo que limita la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metalloidlabs/gulliver-1.0
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion Metalloid Labs: https://huggingface.co/metalloidlabs
- Dataset AllenAI Dolma: https://huggingface.co/datasets/allenai/dolma
- Distribucion de datos Dolma v1_7 (shards books): https://olmo-data.org/dolma-v1_7/books/
