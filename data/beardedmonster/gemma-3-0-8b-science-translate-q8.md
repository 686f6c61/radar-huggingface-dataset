# BeardedMonster/gemma-3-0.8b-science-translate-Q8

## Resumen

Gemma-3-0.8b-science-translate-Q8 es una compilacion GGUF cuantizada en Q8_0 (8 bits) del modelo BeardedMonster/gemma-3-1b-science-translate-best, un ajuste fino de Gemma 3 orientado a la traduccion de ingles a 125 lenguas africanas en el dominio cientifico. Lo desarrolla BeardedMonster (Aletheia AI) y esta pensado para traducir articulos, resumenes y parrafos tecnicos del ingles a lenguas africanas de forma local y ligera.

El modelo parte de la familia Gemma 3 de Google, con 826.880.896 parametros totales (0,83B) y una ventana de contexto no declarada explicitamente en la informacion disponible. La innovacion principal de esta build es la poda del vocabulario original de 262.144 tokens a 111.966, eliminando piezas raras, secuencias largas de espacios y tokens de etiquetas HTML, junto con sus filas de embedding. El resultado es un GGUF autocontenido de 2,9 GB que conserva las 125 etiquetas de idioma y todos los tokens especiales.

Es relevante porque ofrece traduccion cientifica de alta calidad hacia lenguas africanas de bajos recursos en un paquete que cabe en hardware modesto, con licencia de uso comercial bajo atribucion. El modelo fuente se entreno con GRPO y esta disenado para traduccion de documento largo, aunque el uso recomendado es frase a frase o parrafo corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3), cuantizado GGUF |
| Parametros totales | 826.880.896 (0,83B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits); el repo solo publica esta build |
| Idiomas soportados | Ingles (origen) y 125 lenguas africanas (yor, hau, ibo, pcm, swh, zul, xho, afr, amh, som, etc.) |
| Licencia | other (uso comercial con atribucion a "Translation models by Aletheia AI"; aplican ademas los terminos de uso de Gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma 3, ajustado para traduccion. El modelo fuente (gemma-3-1b-science-translate-best) se entreno con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, segun indican las etiquetas del repositorio. La build Q8_0 se genero con llama.cpp tras podar el vocabulario de 262.144 a 111.966 tokens, conservando las 125 etiquetas de idioma y todos los tokens especiales (bos, eos, pad, unk, mask, multimodal, start_of_turn, end_of_turn, start_of_image, end_of_image).

La poda elimina tokens que el texto de entrenamiento y evaluacion nunca usaron, junto con sus filas de embedding. Como consecuencia, los ids de token no coinciden con los originales de Gemma y el tokenizador dentro del GGUF es autocontenido. El autor verifico sobre 16 prompts de prueba (8 idiomas, modelo general y cientifico) que la version podada produce exactamente la misma traduccion que el GGUF de vocabulario completo con los mismos pesos. El formato de prompt es una unica vuelta de usuario con la plantilla de chat de Gemma y la instruccion "Translate the text to {Language name}:  {English text}" (dos espacios tras los dos puntos).

## Capacidades

- Traduccion de ingles a 125 lenguas africanas, con enfasis en texto cientifico y tecnico.
- Traduccion de frases, parrafos cortos y documentos completos (articulos), con salida marcada por una etiqueta de idioma de tres letras.
- Salida determinista con decodificacion greedy (temperature=0).
- Manejo de texto cientifico: el modelo fuente obtiene mejores resultados en el benchmark AfriScience-MT que el modelo general de referencia.
- Soporte de plantilla de chat de Gemma en el propio GGUF, de modo que llama-cli aplica la plantilla automaticamente.
- No soporta tool calling, function calling, agentes ni vision funcional en esta build, pese a conservar los tokens multimodales.
- Capacidad multilingue limitada a la direccion ingles a lengua africana; no se declara traduccion inversa ni entre lenguas africanas.

## Casos de uso

- Traduccion de resumenes cientificos: introducir el abstract en ingles y obtener la version en yoruba, hausa o swahili para difusion en comunidades locales, aprovechando el ajuste especifico al dominio cientifico.
- Localizacion de material divulgativo: traducir guias de salud, agricultura o educacion frase a frase, dividiendo el texto para maximizar la calidad.
- Traduccion de articulos completos en lote: enviar el texto entero en una sola vuelta con max_new_tokens ajustado a 1,2 veces la longitud en tokens del original, revisando que la salida cierre con end_of_turn.
- Despliegue en hardware modesto: al ser un GGUF de 2,9 GB en Q8_0, puede ejecutarse en portatiles o servidores sin GPU dedicada mediante llama.cpp, util para ONGs y proyectos de bajo presupuesto.
- Generacion de corpus paralelos: producir traducciones de referencia para entrenar o evaluar otros sistemas de traduccion automatica en lenguas africanas de bajos recursos.
- Integracion en pipelines de publicacion cientifica: automatizar la traduccion de notas de prensa o comunicados de instituciones de investigacion a varias lenguas africanas dentro de un flujo con llama-cpp-python.
- Traduccion de documentacion tecnica y manuales: procesar manuales de producto o documentacion de software en ingles y obtener versiones en swahili, zulu o amharico para mercados locales.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fuente de precision completa (gemma-3-1b-science-translate-best), no a esta build Q8_0. El autor indica que la version podada produce las mismas traducciones que la de vocabulario completo en las pruebas realizadas.

| Benchmark | Modelo cientifico (fuente) | Modelo general (referencia) |
|---|---|---|
| AfriScience-MT test, chrF por frase (media 6 idiomas) | 53,11 | 50,76 |
| AfriScience-MT, articulos completos (chrF, 96% finalizados) | 54,70 | 44,81 |
| FLORES+ devtest chrF++ | 35,15 | 35,28 |
| NTREX chrF++ | 40,09 | no disponible |
| MAFAND chrF++ | 44,45 | no disponible |

Tasa de finalizacion en articulos completos del modelo fuente: 96% (amh 0,93, yor 0,89 en test). No se han publicado resultados de benchmarks especificos de la build Q8_0 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en Q8_0 (tamano del archivo 2,9 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente. Con -ngl 99 se descargan todas las capas a GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo y en muchas integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-completion, llama-cli), llama-cpp-python; el repositorio esta etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 0,83B en 8 bits, se espera baja latencia en GPU y ejecucion viable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-0.8b-science-translate-Q8 | 0,83B | no disponible | Traduccion en a africanas, dominio cientifico | other (comercial con atribucion) | GGUF en HF |
| gemma-3-1b-science-translate-best (modelo fuente) | 1B aprox. | no disponible | Igual, precision completa | other (comercial con atribucion) | HF |
| Modelo general de referencia del autor | no disponible | no disponible | Traduccion general en a africanas | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce de ingles a lenguas africanas; no soporta la direccion inversa ni traduccion entre lenguas africanas.
- No se declara la longitud de contexto; para documentos largos hay que mantener el contexto por encima de la suma de entrada y salida y vigilar la finalizacion.
- En la evaluacion del modelo fuente, el 4% de los articulos completos no finalizaron (amh 0,93, yor 0,89); conviene comprobar la presencia de end_of_turn y recurrir a traduccion frase a frase.
- Riesgo de alucinacion y de traducciones imprecisas en terminologia cientifica muy especializada o en lenguas con pocos datos.
- La poda del vocabulario altera los ids de token respecto a Gemma original; no es intercambiable con herramientas que asuman el tokenizador estandar.
- Licencia "other": el uso comercial exige atribucion a "Translation models by Aletheia AI" y citar el paper asociado; ademas aplican los terminos de uso y la politica de uso prohibido de Gemma.
- Al derivar de Gemma 3, hereda los sesgos y limitaciones del modelo base de Google.
- No soporta tool calling ni agentes; su uso esta acotado a traduccion.
- El repositorio tiene pocas descargas (227) y cero likes, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/BeardedMonster/gemma-3-0.8b-science-translate-Q8
- Modelo fuente: https://huggingface.co/BeardedMonster/gemma-3-1b-science-translate-best
- Terminos de uso de Gemma: no disponible en la informacion proporcionada
- Paper asociado: no disponible en la informacion proporcionada
