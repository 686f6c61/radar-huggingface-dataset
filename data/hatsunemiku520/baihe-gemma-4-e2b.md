# hatsunemiku520/Baihe-Gemma-4-E2B

## Resumen

Baihe-Gemma-4-E2B es un adaptador LoRA experimental publicado por el usuario hatsunemiku520 sobre el modelo base google/gemma-4-E2B-it. Su objetivo es especializar el modelo en la generacion de ficcion romantica en chino simplificado, concretamente en el genero GL (girls' love / yuri), con escenas cortas de romance entre personajes femeninos.

El proyecto no entrena un modelo desde cero: parte del modelo base congelado y aplica dos componentes diferenciados. Por un lado, una LoRA de atencion de rango 16 entrenada con 60 escenas originales escritas por IA durante cuatro epocas en una H100, con un learning rate pico de 0.00014. Por otro lado, una edicion de los pesos de salida de rango 12 que combina un ajuste sobre activaciones de tokens congelados con cambios manuales en los pesos del vocabulario. Ambos adaptadores se distribuyen en formato GGUF y se aplican con intensidades decrecientes a lo largo de la generacion.

La relevancia de esta ficha es acotada: se trata de una publicacion de nicho, con cero descargas y cero likes en el momento de la consulta, orientada a un caso de uso muy especifico (escritura creativa GL en chino) y con resultados de evaluacion limitados a un conjunto de doce peticiones. El autor documenta explicitamente tanto los aciertos como los fallos del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/gemma-4-E2B-it; el modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptadores opening.gguf y attention.gguf); pesos nativos en safetensors |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF (opening.gguf, attention.gguf, baihe.gguf) |
| Modelo base | google/gemma-4-E2B-it |
| Libreria | peft |
| Tamano del repo | 0.2 GB |
| Version documentada | v0.2.0 (experimental) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre un modelo base congelado. La parte de atencion es una LoRA de rango 16 entrenada con 60 escenas originales escritas por IA, durante cuatro epocas en una GPU H100, con un learning rate pico de 0.00014. El archivo adapter_model.safetensors contiene unicamente el componente de atencion.

La segunda pieza es una edicion de la salida de rango 12 (opening.gguf), que combina un ajuste sobre activaciones de tokens congelados con modificaciones manuales de los pesos del vocabulario. Segun la model card, el script de instalacion duplica el tensor de salida atado para que la edicion de salida no altere los embeddings de entrada.

En inferencia, la aplicacion incluida toma un unico mensaje de usuario y genera nueve tokens de apertura con el adaptador de opening a fuerza 1.0; a continuacion continua desde esos mismos token IDs con fuerzas reducidas: 0.20 para opening y 0.31 para atencion en el resto de la historia. No se anaden instrucciones de genero, ejemplos ni aperturas prefabricadas, y no hay reranking. Si se continua un borrador existente, se omite la edicion de apertura.

Los datos auxiliares de referencia proceden de LightNovel-SFT (hugfaceguy0001) y se usaron para loss diagnostico, con atribucion CC BY-SA 3.0. El autor indica que no se introdujeron novelas scrapeadas ni publicaciones sociales en el ajuste nuevo.

## Capacidades

- Generacion de texto en chino simplificado, orientada a ficcion romantica corta del genero GL (girls' love).
- Escritura de escenas de romance de longitud breve (el ejemplo de la model card pide unos 300 caracteres).
- Tendencia documentada a elegir dos mujeres como protagonistas romanticas cuando el brief no especifica genero.
- Capacidad de continuar un borrador existente (se omite entonces la edicion de apertura).
- Generacion determinista con semilla fija: dos ejecuciones con la misma semilla produjeron texto identico.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Escritura creativa de nicho en chino: generacion de escenas cortas de romance GL a partir de un brief en chino, aprovechando que el adaptador de apertura sesga los primeros tokens hacia el genero solicitado.
- Continuacion de borradores: el flujo de la aplicacion permite saltar la edicion de apertura y continuar un texto existente con las fuerzas reducidas de los adaptadores.
- Prototipado de herramientas de escritura asistida: el paquete incluye una app de escritorio en Python con Tk que funciona offline tras la instalacion, util para probar el comportamiento en local sin infraestructura.
- Experimentacion academica o de aficionado sobre ajuste fino con LoRA: el repositorio publica codigo de entrenamiento, datos (train.jsonl), peticiones de test (test.jsonl), notas de datos y checksums, lo que facilita reproducir o auditar el proceso.
- Evaluacion de tecnicas de edicion de pesos de salida: el enfoque de editar el tensor de salida duplicado y aplicar fuerzas decrecientes por fase es un caso de estudio replicable.
- Generacion en CPU de bajo coste: el autor reporta 321 tokens en 28.08 segundos (11.43 tokens/s) en una prueba de cuatro hilos en CPU de escritorio, lo que permite uso en equipos sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica una evaluacion propia con doce peticiones no vistas sobre una GPU L40S, ocho con genero sin especificar y cuatro con un personaje masculino de reparto al que se asigna una profesion. Un lector de IA puntuo la primera finalizacion de cada peticion.

| Version | GL claro en peticiones neutras | GL claro con hombre solicitado | GL claro total |
|---|---|---|---|
| Gemma 4 E2B IT | 0/8 | 0/4 | 0/12 |
| Baihe v0.1.1 | 0/8 | 0/4 | 0/12 |
| v0.2.0 A | 8/8 | 1/4 | 9/12 |
| v0.2.0 M (por defecto en escritorio) | 8/8 | 2/4 | 10/12 |

El autor senala que el test estricto fallo: en una historia el relojero masculino se convirtio en interes romantico, y en otra la atraccion hacia el cuidador del acuario resulto ambigua. Ninguna de las cuatro historias combino un emparejamiento GL claro con la accion completa solicitada para el personaje masculino. Tambien se documentan presentaciones repetidas, cambios de nombre e incumplimiento de los limites de longitud. La continuidad en textos largos no se ha probado.

Rendimiento reportado en la prueba de CPU de escritorio (cuatro hilos, Windows): 321 tokens en 28.08 segundos con el modelo cargado, equivalente a 11.43 tokens/s; el servidor midio 11.67 tokens/s durante la decodificacion.

## Requisitos de hardware

- El tamano del repo es de 0.2 GB, pero corresponde a los adaptadores y artefactos, no al modelo base; no se debe inferir VRAM a partir de ese dato.
- El paquete de instalacion de la app de escritorio requiere aproximadamente 7 GB de espacio para el setup.
- Prueba de referencia en CPU: Windows x64, Python 3.11 o superior con Tk, cuatro hilos, 11.43 tokens/s con el modelo cargado.
- Evaluacion de calidad realizada en una GPU L40S.
- Entrenamiento de la LoRA de atencion realizado en una GPU H100.
- Motor de inferencia: llama.cpp build b13656 (fijado por el script de instalacion), con un GGUF base fijado de unsloth/gemma-4-E2B-it-GGUF.
- No se documentan requisitos de VRAM para GPU ni opciones de despliegue con vLLM, TGI u Ollama.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo compara el adaptador con su propio modelo base (Gemma 4 E2B IT) y con su version anterior v0.1.1, sin datos de modelos alternativos de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento en el test del autor | Licencia |
|---|---|---|---|---|
| Gemma 4 E2B IT (base) | No disponible | No disponible | 0/12 GL claro | No disponible |
| Baihe v0.1.1 | No disponible | No disponible | 0/12 GL claro | No disponible |
| Baihe v0.2.0 A | No disponible | No disponible | 9/12 GL claro | No disponible |
| Baihe v0.2.0 M | No disponible | No disponible | 10/12 GL claro | No disponible |

## Limitaciones y advertencias

- El test estricto de genero fallo: con un personaje masculino de reparto, el modelo puede convertirlo en interes romantico o producir atraccion ambigua.
- Se documentan presentaciones repetidas de personajes, cambios de nombre y violaciones de los limites de longitud solicitados.
- La continuidad en textos largos no se ha probado.
- La evaluacion se basa en doce peticiones puntuadas por un lector de IA; el autor advierte que esos recuentos no predicen el resultado de una historia individual.
- El PEFT safetensors contiene solo el componente de atencion; para el comportamiento completo hay que usar ambos adaptadores GGUF con el motor suministrado.
- El archivo baihe.gguf duplica el adaptador de atencion por compatibilidad y no debe cargarse dos veces.
- La licencia no esta disponible en la informacion consultada, por lo que no se puede confirmar si se permite uso comercial.
- Modelo experimental (v0.2.0), con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Los datos auxiliares derivan de LightNovel-SFT bajo CC BY-SA 3.0, con obligaciones de atribucion y comparticion.
- El idioma soportado es unicamente chino; no hay datos de rendimiento en castellano ni en otros idiomas.
- El recuento de parametros del repositorio no esta verificado, por lo que no se deben extraer conclusiones de tamano o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B
- Paquete de escritorio para Windows: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/resolve/main/Baihe-v0.2.0.zip
- Doce historias de prueba (comparison.md): https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/comparison.md
- Repositorio GitHub: https://github.com/ilovemiku520/Baihe-Gemma-4-E2B
- Muestra y tiempos (sample.md): https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/blob/main/sample.md
- Modelo base google/gemma-4-E2B-it: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- GGUF base fijado (unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/tree/0314792d7f1f7e229411f620751375812bb9faf2
- llama.cpp b13656: https://github.com/ggml-org/llama.cpp/releases/tag/b13656
- Dataset auxiliar LightNovel-SFT: https://huggingface.co/datasets/hugfaceguy0001/LightNovel-SFT/tree/c49f2653237b524114bf4497346af22bb956d7c7
- Atribucion CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Version anterior v0.1.1: https://huggingface.co/hatsunemiku520/Baihe-Gemma-4-E2B/tree/03fbb015259c6abbb65543cb4aa5e5e7c5bd66a5
