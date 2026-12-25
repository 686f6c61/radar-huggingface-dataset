# agu18dec/olmo3-7b-sparsifier

## Resumen

El sparsifier de OLMo 3 7B es un artefacto de interpretabilidad y model-diffing desarrollado por el usuario agu18dec que, dado el cambio de pesos producido por un fine-tune de `allenai/Olmo-3-7B-Instruct`, asigna una puntuacion a cada uno de los 3.584 componentes en que descompone esa variacion (16 componentes por cada una de las 224 matrices de pesos del modelo base). Encender unicamente los 64 componentes mejor puntuados sobre el OLMo original recupera, en media sobre 490 fine-tunes no vistos durante el entrenamiento, el 84 % del cambio en las predicciones de siguiente token respecto al fine-tune completo.

El modelo no es un generador conversacional, sino un clasificador puntuador que opera sobre representaciones internas de OLMo 3 7B: se implementa como un LoRA de rango 16 (40,6 millones de parametros entrenados) acoplado al OLMo base congelado, con una nueva salida que sustituye a la salida de palabras. Es relevante porque propone una forma sistematica de atribuir el efecto de un fine-tune a un subconjunto pequeno de direcciones de lectura/escritura, lo que permite estudiar que aprende realmente un ajuste y reducir el coste de reproducir su comportamiento.

La ficha se basa en la model card publicada y en los metadatos de Hugging Face; el repositorio ocupa 0,2 GB y tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (OLMo 3 7B congelado) + LoRA de rango 16 y nueva cabeza de puntuacion sobre componentes |
| Parametros totales | No disponible (el repo declara 40,6 millones de numeros entrenados en el LoRA y la nueva salida) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es `allenai/Olmo-3-7B-Instruct`, revision `6e5971d9eba42665f5bd5a0fcf047f299ce1dccc`; la model card no indica ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (campo `language: en` de los metadatos) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`weights.safetensors`), configuracion en `config.json` |
| Tamano del repositorio | 0,2 GB |
| Entrada del sparsifier | 3.584 × (4.096 + 4.096 + 30) valores por componente: direccion de lectura, direccion de escritura y 30 hechos estaticos |
| Salida del sparsifier | Una puntuacion por componente y, por matriz, una tabla 16 × 16 de mezcla de sus componentes |
| Modelo base | allenai/Olmo-3-7B-Instruct |

## Arquitectura y entrenamiento

OLMo 3 7B tiene 32 capas y 7 matrices de pesos por capa (query, key, value, output y MLP gate, up, down), es decir, 224 matrices. El sparsifier corta el cambio de pesos de cada matriz en sus 16 componentes mas importantes; cada componente se describe con una direccion que la matriz lee en la entrada, una direccion que escribe en la salida y 30 hechos simples (tamano, posicion, intensidad de reaccion a texto ordinario y ajuste del cambio dentro del modelo). El modelo en si es el propio OLMo 3 7B con los pesos congelados, un LoRA de rango 16 y una cabeza nueva que reemplaza a la salida de palabras: lee un texto corto y dos posiciones por componente, con atencion completa entre todas las posiciones. Solo importa el orden de las puntuaciones: para usar los k mejores se encienden esos k componentes sobre el OLMo original y se dejan los demas apagados.

El entrenamiento no dispone de puntuaciones verdaderas; la perdida es una razon de KL: KL(fine-tune ‖ OLMo original + mejores k) / KL(fine-tune ‖ OLMo original), de modo que 1 significa seguir siendo el OLMo original y 0 significar igualar al fine-tune. En cada paso se puntuan los componentes de 16 fine-tunes, se elige un k aleatorio entre 2 y 1.024, se encienden los k mejores y se comparan sus predicciones de siguiente palabra con las del fine-tune sobre prompts cotidianos. Se entreno con 4.377 fine-tunes (2.273 LoRA de rango 8 a 512 y 2.104 full fine-tunes), que cubrian habitos ensenados, disparadores secretos, datasets publicos, textos web y preferencias, usando SFT, DPO, KTO y RL. El entrenamiento fueron 1.500 pasos, 3,2 horas en 4 GPUs.

## Capacidades

- Puntuacion de los 3.584 componentes de un cambio de pesos de un fine-tune de OLMo 3 7B Instruct.
- Ranking de componentes: permite encender los k mejores y medir cuanto se recupera del comportamiento del fine-tune.
- Mezcla de componentes dentro de cada matriz mediante tablas 16 × 16 (lectura y escritura).
- Extraccion de los 30 hechos estaticos por componente (tamano, posicion, respuesta a texto ordinario, ajuste del delta).
- Funciona indistintamente sobre cambios de tipo LoRA y full fine-tune.
- No realiza generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio: es una herramienta de analisis, no un asistente.
- Solo cubre el ingles, conforme al campo `language: en`.
- No soporta agentes ni uso conversacional.

## Casos de uso

- Auditoria de fine-tunes de OLMo 3 7B: dado un adaptador o un fine-tune completo, ejecutar el sparsifier, k=64, y comprobar cuanto del cambio de comportamiento se reproduce con un 1,8 % de los componentes (64 de 3.584), lo que permite saber si el ajuste esta dominado por unos pocos mecanismos.
- Model-diffing entre checkpoints: comparar dos fine-tunes del mismo OLMo 3 7B en terminos de que componentes son los mejor puntuados, para detectar si convergen a mecanismos de lectura/escritura parecidos aunque se entrenaron con objetivos distintos (SFT frente a DPO/KTO).
- Deteccion de backdoors y disparadores secretos: con el modelo activado y k variable, se comprueba cuanto del comportamiento oculto sobrevive al apagado de componentes; la model card reporta 44 % en disparadores secretos dentro de datos de entrenamiento normales con todos los pesos entrenados, frente al 24 % de la mejor lista simple.
- Analisis de seguridad para AuditBench: se evalua si comportamientos ocultos sin palabra de disparo se atribuyen a componentes concretos (42 % en full fine-tunes y 43 % en LoRA en la evaluacion del autor).
- Seleccion rapida de adaptadores para despliegue: si un fine-tune solo se va a distribuir en su parte pertinente, se puede comprobar que k componentes bastan para acercarse al fine-tune antes de consolidar pesos.
- Investigacion de mecanismos en capas concretas: la puntuacion por matriz de las 32 capas y las tablas de mezcla 16 × 16 permiten estudiar que capas concentran el efecto de un fine-tune.
- Reproduccion barata de experimentos: sobre 245 LoRA no vistos, los 64 componentes del sparsifier recuperan el 90 % frente al 73 % de los 64 mas grandes y el 5 % de 64 aleatorios, lo que sirve como referencia para diseños experimentales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre fine-tunes no vistos en entrenamiento. Porcentaje = cuanto del comportamiento del fine-tune se recupera con 64 de 3.584 componentes (100 % = fine-tune, 0 % = OLMo original), medido sobre los diez primeros tokens de las respuestas del fine-tune a 256 prompts cotidianos.

| Test fine-tunes | 64 al azar | Los 64 mayores | Una lista fija para todos | Los 64 del sparsifier |
|---|---|---|---|---|
| Todos (490) | 4 % | 59 % | 63 % | 84 % (rango del 95 %: 83 a 85) |
| 245 LoRA | 5 % | 73 % | 75 % | 90 % |
| 245 full fine-tunes | 4 % | 45 % | 55 % | 78 % |

Ademas, la model card reporta por separado el comportamiento de los casos dificiles:

| Escenario | Resultado con los 64 del sparsifier | Mejor lista simple |
|---|---|---|
| Comportamientos ocultos sin palabra de disparo (12 de AuditBench, en chats completos), LoRA | 43 % | 55 % (los 64 mayores) |
| Comportamientos ocultos sin palabra de disparo (12 de AuditBench, en chats completos), full fine-tunes | 42 % | 20 % |
| Disparadores secretos en datos de entrenamiento normales, todos los pesos entrenados | 44 % | 24 % |

## Requisitos de hardware

- El sparsifier se ejecuta sobre el OLMo 3 7B Instruct completo mas un LoRA de rango 16 (40,6 millones de numeros entrenados), por lo que el requisito dominante es el del modelo base de 7B de parametros.
- VRAM estimada: no disponible en la model card; a partir del tamano del repositorio (0,2 GB) y del modelo base, el requisito practico sera el del OLMo 3 7B en el formato de precision elegido.
- GPU recomendadas: no disponible. El entrenamiento se hizo en 4 GPUs sin especificar modelo; inferencia por encima de 24 GB es probable que quepa en una consumer GPU de gama alta (RTX 4090), aunque no hay datos del autor que lo confirmen.
- Opciones de despliegue: no disponible; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y el artefacto es un puntuador sobre representaciones internas, no un generador, por lo que su ejecucion depende del codigo de corte y ejecucion no incluido en el repositorio.
- Latencia y throughput: no disponible; el unico dato de tiempo es el entrenamiento (1.500 pasos, 3,2 horas en 4 GPUs).
- Repositorio de 0,2 GB, lo que reduce el almacenamiento necesario para los pesos del sparsifier.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este sparsifier (agu18dec/olmo3-7b-sparsifier) | No disponible (40,6 millones entrenados sobre OLMo 3 7B congelado) | No disponible | Recupera 84 % del efecto de un fine-tune con 64 de 3.584 componentes | No disponible | Hugging Face, 0 descargas, 1 like |
| Los 64 componentes mayores del propio delta | No aplica | No disponible | 59 % en todos los fine-tunes; 73 % en LoRA; 45 % en full fine-tunes | No aplica | Trivial, sin modelo |
| Una lista fija aprendida para todos los fine-tunes | No aplica | No disponible | 63 % en todos; 75 % en LoRA; 55 % en full fine-tunes | No aplica | Linea base del autor |
| Fine-tune completo de OLMo 3 7B Instruct | 7B | No disponible | 100 % por definicion | Segun el modelo base | Requiere subir el fine-tune |

No se indican en la model card otros modelos comparables de model-diffing o sparsification; cualquier comparativa adicional con tecnicas de atribucion de comportamiento no estaria respaldada por la informacion disponible.

## Limitaciones y advertencias

- Entrenado solo con los diez primeros tokens de las respuestas a prompts cotidianos: lo que aparece mas adelante en la respuesta o solo en conversaciones especiales se recupera peor.
- Los comportamientos ocultos sin palabra de disparo se recuperan por debajo de la linea base en LoRA (43 % frente al 55 % de los 64 componentes mayores), segun los datos del autor.
- Degradacion fuerte en full fine-tunes: 78 % global frente al 90 % en LoRA, y 45 % para los 64 componentes mayores.
- Solo funciona para `allenai/Olmo-3-7B-Instruct` en la revision `6e5971d9eba42665f5bd5a0fcf047f299ce1dccc`; no es portable a otros modelos.
- Los full fine-tunes usados en el trabajo del autor solo conservaban los 64 componentes mayores de cada matriz, lo que sesga lo aprendido.
- Licencia no disponible: no se puede asumir uso comercial permitido.
- No cubre idiomas distintos del ingles.
- El repositorio no incluye los fine-tunes ni el codigo que corta el cambio de pesos en componentes y ejecuta el sparsifier, por lo que la reproducibilidad completa no esta garantizada solo con los archivos publicados.
- El repositorio tiene 0 descargas y 1 like, y el pipeline no esta declarado: es un artefacto de investigacion sin validacion por terceros conocida.
- Riesgo de alucinacion no aplicable en el sentido habitual: el modelo no genera texto, pero las puntuaciones no son una explicacion causal completa del fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/olmo3-7b-sparsifier
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Revision del modelo base citada: `6e5971d9eba42665f5bd5a0fcf047f299ce1dccc`
- Grafico de perdida de entrenamiento incluido en el repo: `training-loss.png`
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
