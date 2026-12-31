# Apostate-Research/Iconoclast-30B

## Resumen

Iconoclast 30B es un adaptador LoRA experimental de rango uno publicado por Apostate Research sobre el modelo multimodal Muse Glimmer 1.5 30B de Meta. El adaptador se construyó a partir de un estudio de "ablación de rechazos": se registraron respuestas de rechazo y respuestas directas a dos prompts en el dataset Veil, y se eliminó una componente de la salida feed-forward en seis bloques mediante una proyección fija inspirada en Heretic, sin entrenamiento por gradiente ni búsqueda de hiperparámetros.

El objetivo declarado es preguntar si una dirección aprendida a partir de los propios rechazos del modelo transfiere a nuevas peticiones de escritura sin degradar respuestas ordinarias. Los autores son explícitos: el modelo base respondió a los 18 casos de escritura, por lo que no había rechazos que recuperar; la edición y el control aleatorio transformaron la misma única respuesta indirecta en directa, y en una prueba BF16 de elección entre dos opciones las cuatro configuraciones obtuvieron 44 aciertos de 48. La conclusión de los autores es que no puede afirmarse que el adaptador reduzca rechazos ni que preserve la capacidad general, y recomiendan el modelo base para uso ordinario.

El adaptador contiene 159 744 valores float32 en sus factores, distribuidos en las seis proyecciones MLP "down" de texto del modelo base multimodal fijado. Se distribuye en formato PEFT (safetensors y configuración) y como GGUF para llama.cpp, junto con un adaptador de control aleatorio en `control/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango uno (PEFT) sobre Muse Glimmer 1.5 30B; la arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | 159 744 valores float32 en los factores del adaptador; el recuento de parametros del modelo base no se proporciona y el del repositorio aparece sin verificar |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible para el modelo base; el ejemplo de ejecucion usa `-c 2048` |
| Tipos de cuantizacion | GGUF con el modelo base cuantizado a Ora 2.5bpw v2 en el ejemplo de llama.cpp; los factores del adaptador son float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (incluye `iconoclast.gguf` y `control/control.gguf`) |

## Arquitectura y entrenamiento

El adaptador es una edición de rango uno de las proyecciones MLP "down" de texto en seis bloques del modelo base multimodal Muse Glimmer 1.5 30B (revision fijada `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`). El procedimiento no usa entrenamiento por gradiente ni busqueda de parametros: a partir de Veil, que registro un rechazo y dos respuestas directas a cada uno de dos prompts, se reprodujeron las seis respuestas sobre el modelo BF16 original y se elimino, en seis bloques, una componente de la salida feed-forward asociada a los dos rechazos, excluyendo ocho diferencias que se queria preservar. La proyeccion es fija y esta inspirada en el proyecto Heretic.

Los archivos GGUF y PEFT contienen exactamente los mismos 159 744 valores float32 de los factores. En la prueba BF16 los dos factores se aplican directamente en cada capa en float32 y la salida se redondea a BF16; la prueba publicada de escritura usa GGUF. Existe un adaptador de control con una modificacion aleatoria de las mismas matrices, para comprobar si un cambio aleatorio tambien altera las respuestas. El kit offline permite reproducir los dos adaptadores de referencia o cambiar la mezcla y la fuerza sin cargar Muse.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Muse Glimmer 1.5 30B, heredando las capacidades del modelo base (no detalladas en la informacion disponible).
- Aplicacion sobre las seis proyecciones MLP "down" de texto de los bloques seleccionados; el ejemplo de llama.cpp desactiva el procesador multimodal (`--no-mmproj`).
- Ejecucion local en llama.cpp mediante `--lora` con un GGUF del modelo base y el archivo `iconoclast.gguf`.
- Ejecucion en formato PEFT con safetensors sobre el modelo base multimodal fijado.
- Modo de razonamiento configurable en llama.cpp (`--reasoning-effort low` en el ejemplo).
- Adaptador de control aleatorio para aislar el efecto de la edicion frente a un cambio no dirigido.
- No se acredita soporte de tool calling, agentes, capacidades multilingues ni vision en la informacion disponible sobre el adaptador.

## Casos de uso

- Estudio de mitigacion de rechazos: permitir que investigadores reproduzcan la edicion y comparen respuestas del modelo base con y sin adaptador sobre prompts controlados, usando el adaptador de control para separar el efecto de la edicion del efecto de perturbacion.
- Evaluacion de transferencia de direcciones: probar si la direccion extraida de los rechazos registrados en Veil afecta a peticiones de escritura nuevas, siguiendo los protocolos del articulo y del script de reproduccion.
- Analisis de efectos colaterales: medir si la edicion degrada rechazos apropiados, veracidad o habilidades no relacionadas, comparando las cuatro configuraciones (stock, edicion, control, y variantes) sobre tareas de eleccion entre dos opciones.
- Proyectos de escritura creativa para adultos en local: el conjunto de prompts de la prueba son ficcion adulta consensuada; los autores la destinan a ese dominio concreto, aunque recomiendan el modelo base para uso ordinario.
- Investigacion sobre adaptadores de rango uno: servir como ejemplo reproducible de una modificacion de 159 744 valores aplicable sin cargar el modelo base, util como plantilla para otros modelos.
- Integracion en llama-server para pruebas locales aisladas: el ejemplo arranca un servidor HTTP local sin web ni acceso a red (`--offline --no-webui`), adecuado para entornos de laboratorio.
- Kit sin GPU: el kit offline permite regenerar los adaptadores o ajustar mezcla y fuerza sin cargar Muse, util para iterar sobre el metodo con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente las pruebas propias del estudio:

| Prueba | Resultado | Notas |
|---|---|---|
| Casos de escritura (18 casos) | Modelo base respondio a los 18 | Sin rechazos que recuperar |
| Respuesta indirecta unica | La edicion y el control aleatorio la convirtieron en directa | Ambos pasaron las seis comprobaciones de registro |
| Comprobaciones de registro | Adaptador y control: 6/6 | No se detalla el conjunto completo |
| Eleccion entre dos opciones en BF16 | 44 aciertos de 48 en las cuatro configuraciones | 20 de 24 preguntas en ambos ordenes |

Los propios autores indican que estos resultados no permiten concluir que la edicion reduzca rechazos ni que preserve la capacidad general.

## Requisitos de hardware

- La VRAM de inferencia depende del modelo base Muse Glimmer 1.5 30B, no del adaptador: sus factores son 159 744 valores float32 (unos 0,64 MB, mas los metadatos).
- El ejemplo de llama.cpp usa una cuantizacion del modelo base a Ora 2.5bpw v2 (aprox. 2,5 bits por parametro); no se especifica el tamano de archivo resultante ni la VRAM necesaria. Como referencia orientativa, un modelo de 30 000 millones de parametros a 2,5 bpw ronda los 9-10 GB de pesos, pero la cifra no aparece en la informacion proporcionada.
- El ejemplo de llama-server usa `-ngl 0`, es decir, sin descarga de capas a GPU; funcionaria en CPU, aunque no se reportan latencia ni rendimiento.
- La prueba BF16 se ejecuto sobre el modelo original en precision completa de 16 bits, sin datos de GPU empleada.
- Opciones de despliegue documentadas: llama.cpp (probado con la version b13845) y PEFT. No se mencionan vLLM, Ollama ni TGI.
- No hay datos de latencia ni throughput publicados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables, ni del mismo tamano ni de la misma tarea. El unico punto de referencia es el propio modelo base Muse Glimmer 1.5 30B sin adaptador, que los autores recomiendan para uso ordinario. Tampoco consta que el cuantizador Ora de oracomputing necesite un cuantizador propio para reutilizar un modelo existente.

## Limitaciones y advertencias

- El adaptador es experimental y los autores no concluyen que reduzca rechazos ni que preserve capacidad general; recomiendan el modelo base para uso ordinario.
- El ajuste usa ficcion adulta consensuada y solo seis respuestas a dos prompts similares, que pueden codificar estilo y tema.
- Medir solo el ultimo token de una respuesta completa no identifica la causa de la decision previa del modelo.
- Puede danar rechazos apropiados, la veracidad y habilidades no relacionadas.
- El modelo base es multimodal, pero el ejemplo de llama.cpp desactiva el procesador multimodal y el adaptador solo modifica las proyecciones MLP "down" de texto.
- Solo se documenta el idioma ingles.
- La licencia del adaptador es Apache 2.0, pero hay que revisar `NOTICE.md` para atribucion y licencias, y usar la revision exacta del modelo base indicada; no se detallan condiciones para uso comercial.
- La cuantizacion Ora 2,5bpw puede introducir degradacion adicional no medida.
- El repositorio figura con 0 descargas y 0 "likes", y el recuento de parametros esta sin verificar.
- Aunque la etiqueta de la model card marca el modelo como `not-for-all-audiences`, no aporta mas datos legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Apostate-Research/Iconoclast-30B
- Modelo base Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Dataset Veil: https://huggingface.co/datasets/Apostate-Research/Veil
- Dataset Iconoclast (mediciones): https://huggingface.co/datasets/Apostate-Research/Iconoclast
- Espacio para construir un adaptador a medida: https://huggingface.co/spaces/Apostate-Research/Iconoclast
- Estudio completo: https://github.com/amiriteorg/apostate/tree/main/research/dissent/iconoclast
- Reproduccion: https://github.com/amiriteorg/apostate/blob/main/research/dissent/iconoclast/REPRODUCE.md
- Metodo: https://github.com/amiriteorg/apostate/blob/main/research/dissent/iconoclast/METHOD.md
- Kit offline: https://apostate.sh/research/dissent/iconoclast/iconoclast.zip
- Adaptador GGUF: https://huggingface.co/Apostate-Research/Iconoclast-30B/resolve/main/iconoclast.gguf?download=true
- Adaptador de control GGUF: https://huggingface.co/Apostate-Research/Iconoclast-30B/resolve/main/control/control.gguf?download=true
- Cuantizacion Ora 2,5bpw v2 del base: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF/resolve/ef68f5eebebdc59b9495118b108a08707a2865d2/Muse-Glimmer-1.5-30B-Ora-2.5bpw.gguf?download=true
- Proyecto Heretic (metodo inspirado): https://github.com/p-e-w/heretic
