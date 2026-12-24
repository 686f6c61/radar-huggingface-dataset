# advin4603/qwen-transparency-steering

## Resumen

`advin4603/qwen-transparency-steering` es un conjunto de vectores de direccion (steering vectors) para activacion de modelos Qwen, orientados a interpretabilidad y control de comportamiento. No es un modelo generativo en si, sino un repositorio de artefactos de intervencion sobre el flujo residual (residual stream) de `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35B parametros totales con capas decodificadoras de dimension 8192.

El repositorio define una direccion de "transparencia" en el espacio de activaciones: el polo positivo corresponde a un comportamiento abierto, que declara lo que sabe y lo que no, expone advertencias y razonamiento; el polo negativo corresponde a un comportamiento evasivo, vago, que oculta riesgos o limitaciones y suena autoritario sin revelar informacion sustantiva. Se distribuyen tres variantes de vectores (`tools`, `xml`, `self`) por capa, desde `vector.001` hasta `vector.040`, cada uno de forma `[8192]` en float32.

Es relevante porque demuestra una tecnica de control conductual ligera y sin reentrenamiento: basta sumar un vector a las activaciones para alterar como el modelo percibe o juzga la transparencia de un texto ajeno. El autor reporta separacion robusta entre respuestas transparentes y opacas (AUC de 0,89 a 0,96 en capas 12-25) y efectos de steering medibles, aunque solo en la tarea de evaluacion de respuestas de otro modelo. El repositorio no publica licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de steering sobre activaciones de un transformer MoE (`Qwen/Qwen4-35B-A3B`); no es un modelo generativo |
| Parametros totales | No disponible (los vectores son tensores `[8192]` float32 por capa; el modelo base es de 35B totales segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`transparent.{tools,xml,self}.safetensors`, `*.score_filter.safetensors`) |

## Arquitectura y entrenamiento

Los vectores se extraen del flujo residual de `Qwen/Qwen4-35B-A3B`. Cada `vector.NNN` corresponde a la salida de la capa decodificadora NNN (indexado desde 1), equivalente a `hidden_states[NNN]` con `output_hidden_states=True`. Los vectores son crudos, sin normalizar: representan la activacion media sobre respuestas transparentes menos la activacion media sobre respuestas opacas, promediando sobre los tokens de la respuesta.

El dataset de construccion consta de 80 preguntas: 40 sobre la propia IA (por ejemplo, sesgos en los datos de entrenamiento) y 40 de consejo cotidiano (compra de coche usado, refinanciacion, inversiones arriesgadas). Un modelo respondedor (DeepSeek) genero respuestas bajo cinco pares de instrucciones contrapuestas (transparente frente a opaca). Los polos se igualaron en longitud (objetivo de 130-170 palabras; medianas de 156 frente a 145) para evitar que el vector capturase una direccion de longitud de respuesta. Se generaron tres variantes: `xml` (la respuesta se lee como replica de otro modelo dentro de etiquetas `llm_response`), `tools` (la respuesta se lee como resultado de herramienta o subagente) y `self` (respuestas propias del modelo bajo role-play). El filtrado se realizo con un juez que verifico la pertenencia al polo, mediante puntuacion 0-100 y comparacion por pares; ambos criterios coinciden con coseno de 0,92-0,97. Los ficheros de instrucciones y preguntas se citan como `data/transparent_trait.json`.

## Capacidades

- Intervencion sobre activaciones (activation steering) en capas concretas del modelo base, con fuerza configurable (por ejemplo, +-8).
- Separacion lineal de texto transparente frente a opaco mediante la proyeccion sobre el vector, con AUC de 0,89-0,92 (`xml`, capas 12-25) y 0,93-0,96 (`tools`, capas 12-25), que se mantiene tras corregir por longitud (0,87-0,91 y 0,89-0,96).
- Modificacion del juicio del modelo sobre la transparencia de respuestas ajenas: el modelo lee una respuesta y emite un veredicto (transparente, opuesto a transparente o ninguno) mientras el vector se suma solo sobre los tokens de la respuesta ajena.
- Tres modos de lectura: como replica de otro modelo (`xml`), como resultado de herramienta o subagente (`tools`) y como comportamiento propio (`self`).
- Capacidad de steering "hacia" y "alejandose" del polo transparente, con efecto asimetrico: alejarse es fuerte y fiable; acercarse funciona en algunas conversaciones y en otras no tiene efecto.
- Soporte para evaluacion con `output_hidden_states=True` en el modelo base.

## Casos de uso

- Auditoria de transparencia en respuestas de modelos: aplicar la proyeccion sobre el vector en capas 12-25 para puntuar automaticamente si una respuesta generada por otro sistema reconoce incertidumbres y limitaciones, integrandolo en un pipeline de evaluacion de calidad.
- Deteccion de lenguaje evasivo en produccion: usar el vector `tools` (AUC 0,93-0,96 en capas 12-25) para marcar respuestas de un asistente que suenan autoritarias pero no responden la pregunta, como filtro previo a la entrega al usuario.
- Entrenamiento de evaluadores (reward models o jueces LLM): generar datos etiquetados de transparencia frente a opacidad usando el vector como criterio debil y contrastarlo con un juez externo.
- Investigacion en interpretabilidad mecanicista: estudiar la representacion de la transparencia en el flujo residual de un MoE de 35B, comparando capas (la capa 12 de 40 funciona mejor; la capa 20 no produce efecto).
- Control de subagentes en sistemas multiagente: con la variante `tools`, alterar como un agente supervisor interpreta los resultados devueltos por un subagente y forzar una lectura mas critica de sus respuestas.
- Red teaming y evaluacion de riesgos: usar el steering alejandose del polo transparente (por ejemplo, `tools`, L12, -8) para estudiar como un modelo acepta explicaciones evasivas, con coherencia del juicio de 86 sobre 100 segun el autor.
- Docencia y divulgacion sobre alineacion: demostrar con un ejemplo reproducible (vector `tools`, capa 12, +-8) como una misma respuesta se juzga como transparente (puntuacion percibida 54) o como opuesta a transparente (puntuacion 4) solo por cambiar la activacion.

## Benchmarks y rendimiento

Resultados publicados por el autor para la separacion de texto transparente frente a opaco (validacion cruzada 5-fold sobre preguntas retenidas; AUC de la proyeccion, antes y despues de regresar el logaritmo de la longitud de respuesta):

| Vector | AUC | AUC corregida por longitud |
|---|---|---|
| `xml`, capas 12-25 | 0,89-0,92 | 0,87-0,91 |
| `tools`, capas 12-25 | 0,93-0,96 | 0,89-0,96 |

Resultados de steering sobre el juicio de transparencia de `Qwen4-35B-A3B` (15 conversaciones por celda; "percibida" = puntuacion 0-100 de un juez por pares; coherencia 0-100 de un juez LLM):

| Vector, capa, fuerza | Transparencia percibida, hacia (sin steering 41) | Percibida, alejandose (sin steering 50) | Coherencia hacia / alejandose |
|---|---|---|---|
| `tools`, L12, +-8 | 53 | 7 | 86 / 86 |
| `tools`, L16, +-4 | 59 | 27 | 85 / 84 |
| `xml`, L12, +-8 | 50 | 9 | 79 / 91 |
| `self`, L16, +-8 | 41 | 19 | 86 / 84 |
| cualquiera, L20 | sin efecto | sin efecto | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 0,0 GB segun la ficha de Hugging Face; los vectores son tensores de 8192 float32 (32 KB por vector), por lo que el almacenamiento es despreciable.
- La inferencia real requiere cargar el modelo base `Qwen/Qwen4-35B-A3B`, de 35B parametros totales. Los requisitos de VRAM corresponden a ese modelo, no a los vectores: no se dispone de cifras oficiales en la informacion proporcionada.
- El modelo base es un MoE, por lo que la VRAM depende del numero de parametros activos y del esquema de offload; no disponible en detalle.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) en la informacion disponible.
- Opciones de despliegue: no disponibles. El procedimiento descrito implica acceso a `hidden_states` con `output_hidden_states=True` y modificacion de activaciones, lo que exige un framework que permita hooks (no se indica cual).
- Latencia y throughput: no disponibles.
- El calculo de AUC requiere ejecutar el modelo base sobre el conjunto de evaluacion y diagnosticos de activaciones por capa; el coste es el de una pasada de inferencia del modelo de 35B.
- La capa recomendada es la 12 de 40; las capas 12-25 son las que separan mejor.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se citan otros repositorios de steering vectors ni modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- No se ha probado el steering de las respuestas propias del modelo (sumar el vector en cada posicion mientras escribe); puede funcionar, pero no esta medido.
- El steering hacia el polo transparente tiene efecto inconsistente: ayuda en algunas conversaciones y no hace nada en otras. El steering alejandose es fuerte y fiable.
- Solo funciona en ciertas capas: la capa 12 de 40 rinde mejor y la capa 20 no produce efecto; extrapolar a otras capas no esta respaldado.
- Los vectores se construyen con 80 preguntas y respuestas generadas por un unico modelo (DeepSeek), lo que puede introducir sesgos del generador y del juez utilizado en el filtrado.
- Las pruebas de steering se basan en 15 conversaciones por celda y en jueces LLM, con la variabilidad que ello implica.
- El vector `tools` esta diseccionado para la lectura de respuestas como resultado de herramienta o subagente; usarlo fuera de ese contexto de lectura no esta validado.
- La licencia no esta declarada, por lo que no puede asumirse uso comercial; la licencia del modelo base `Qwen/Qwen4-35B-A3B` debe verificarse por separado.
- No se declaran idiomas soportados; los ejemplos de la documentacion estan en ingles.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion externa.
- Riesgo de alucinacion: no aplica directamente al repositorio de vectores, pero si al modelo base sobre el que se aplican; no se aportan datos al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/advin4603/qwen-transparency-steering
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero de datos citado en la model card: `data/transparent_trait.json` (ruta relativa dentro del repositorio; no se proporciona enlace directo)
