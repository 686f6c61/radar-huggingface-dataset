# antalvdb/olifant-igtree-gguf

## Resumen

Olifant IGTree es un modelo de lenguaje basado en memoria que sustituye la red neuronal por un arbol de decision TiMBL IGTree, el cual predice el siguiente token mediante busqueda directa sobre los ultimos cuatro tokens de contexto. Lo desarrolla Antal van den Bosch y se distribuye en este repositorio en formato GGUF, junto con un parche que permite a llama.cpp emplearlo como modelo borrador dentro de decodificacion especulativa: el arbol propone unos pocos tokens y el modelo grande los verifica en una sola pasada.

El modelo no es un generador autonomo: es un borrador (drafter) que solo funciona con el parche incluido y emparejado con Mistral-7B-v0.1 o cualquier modelo que comparta su vocabulario. Su relevancia radica en la eficiencia energetica: al no requerir red neuronal ni GPU para el borrador, reduce el coste computacional de la decodificacion especulativa en CPU. El trabajo se describe en el articulo "Towards Green Text Generation: Memory-Based Speculative Decoding" (INLG 2026).

Los arboles tienen un contexto fijo de cuatro tokens y se ofrecen en varias variantes segun el corpus de entrenamiento (legal, medico, general y enciclopedico), con tamanos que van de 159 MB a 4,9 GB. La licencia es Apache 2.0 y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision TiMBL IGTree (memory-based, sin red neuronal) |
| Parametros totales | 39.843.586 (dato de safetensors; los arboles GGUF se miden en nodos, no en parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 tokens |
| Tipos de cuantizacion | no aplica (arbol de busqueda, no pesos neuronales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arboles convertidos con `ibase_to_gguf.py`) |

## Arquitectura y entrenamiento

El modelo es un IGTree de TiMBL, un arbol de decision basado en memoria que predice el siguiente token consultando los ultimos cuatro tokens. No contiene capas neuronales ni atencion; cada nodo almacena una prediccion y, opcionalmente, el numero de veces que se observo en entrenamiento (campo counts). Los arboles se entrenan con TiMBL (`-a1`, y `+D` para incluir counts) sobre distintos corpus y se convierten a GGUF mediante el script `ibase_to_gguf.py`, que requiere numpy y transformers.

Los corpus de entrenamiento son LexGLUE EurLex (texto legal de la UE), PubMed Summarization (texto medico), FineWeb-Edu (muestra pequena o un shard completo) y WikiText-103 (texto enciclopedico). El vocabulario es el de `mistralai/Mistral-7B-v0.1` y el borrador rechaza arrancar si el vocabulario del modelo grande difiere. La innovacion tecnica es el uso del arbol como drafter en decodificacion especulativa con una compuerta (gate) basada en probabilidad minima y frecuencia minima de aparicion, que evita borradores poco fiables.

## Capacidades

- Prediccion del siguiente token por busqueda en arbol sobre contexto de cuatro tokens.
- Actua como modelo borrador en decodificacion especulativa dentro de llama.cpp (con el parche del repositorio).
- Compuerta configurable: `--spec-igtree-p-min` (probabilidad minima) y `--spec-igtree-min-count` (frecuencia minima en entrenamiento).
- Control del numero maximo de tokens borrador por paso (`--spec-igtree-n-max`, por defecto 5).
- Carga en memoria en aproximadamente un segundo para un archivo de 2 GB, sin Python ni TiMBL en tiempo de ejecucion.
- No soporta tool calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Aceleracion de inferencia en CPU para texto legal: con `olifant-eurlex.gguf` se obtiene un 11 a 25 % mas de velocidad sobre Mistral-7B-v0.1 Q4_K_M en texto de legislacion de la UE, gracias a que un tercio de la salida es borrador aceptado.
- Despliegue en servidores x86 sin GPU: el borrador corre en CPU con 16 hilos y aporta ganancias medibles (1,11x a 1,14x) sin necesidad de hardware acelerador adicional.
- Generacion de texto medico con `olifant-pubmed.gguf`: util en entornos donde el texto es formulaico y se busca un ligero ahorro energetico, aunque la ganancia medida es de solo 1,02x a 1,03x.
- Investigacion en decodificacion especulativa: permite experimentar con drafters no neuronales y comparar compuertas de fiabilidad sin entrenar modelos.
- Reduccion de huella energetica en generacion de texto: el articulo plantea el enfoque como "green text generation", adecuado para pipelines de bajo consumo.
- Procesamiento de texto enciclopedico con `olifant-wikitext-nodist.gguf`: escenario de pruebas y experimentos, si bien sin counts no hay compuerta y el borrador puede ralentizar la decodificacion.
- Conversion de arboles TiMBL propios: el script `ibase_to_gguf.py` permite adaptar corpus especificos y generar nuevos drafters GGUF.

## Benchmarks y rendimiento

Medido con Mistral-7B-v0.1 en Q4_K_M, 100 prompts por dominio, 100 tokens nuevos, decodificacion greedy, maximo 5 tokens borrador y probabilidad minima 0,8. La velocidad es relativa al mismo servidor sin borrador.

| Texto (arbol) | Mac Studio CPU, 8 hilos | Mac Studio GPU | Servidor x86, 16 hilos | Proporcion de salida borrador |
|---|---|---|---|---|
| Legal (`olifant-eurlex`) | 1,17x a 1,25x | 1,14x | 1,11x a 1,14x | 33 % |
| Medico (`olifant-pubmed`) | 1,03x | 1,02x | 1,00x a 1,03x | 11 % |
| General (`olifant-fineweb-small`) | 1,02x | 1,00x | 1,01x a 1,02x | 3 a 4 % |

Con la compuerta activada, el borrador no ralentizo la decodificacion en ninguna prueba; sin compuerta, la velocidad cayo a 0,4x-0,9x. La salida coincide con la decodificacion greedy simple en 56-66 de 100 casos legales, 80-92 de 100 medicos y 98-99 de 100 generales.

## Requisitos de hardware

- VRAM: no requiere GPU para el borrador; el arbol se carga en RAM (de 159 MB a 4,9 GB segun variante).
- GPU recomendadas: no aplica al borrador; el modelo grande (Mistral-7B-v0.1 Q4_K_M) puede correr en GPU o CPU.
- Cabe en GPU de consumo: el borrador no consume VRAM; el modelo grande en Q4_K_M ocupa aproximadamente 4-5 GB.
- Opciones de despliegue: llama.cpp v1.0.0 con el parche `llama.cpp-v1.0.0-igtree.patch` (o `llama.cpp-master-309dc34-igtree.patch` para la version de desarrollo), ejecutando `llama-server`.
- Latencia y throughput: ganancia de 1,11x a 1,25x en texto legal; sin ganancia medible en texto general o medico. Carga del arbol en memoria en aproximadamente un segundo para 2 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Olifant IGTree | Arbol TiMBL (drafter) | 4 tokens | Apache 2.0 | GGUF en HF, requiere parche |
| Modelos EAGLE / Medusa | Drafters neuronales | variable | variable | integrados en frameworks |
| n-gram lookup drafters | Tabla de n-gramas | n fijo | variable | implementaciones en llama.cpp |

No se dispone de datos de benchmark comparativos directos con otros drafters en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador con el parche incluido, que no forma parte de llama.cpp upstream.
- Contexto fijo de cuatro tokens, insuficiente para dependencias largas.
- Solo ingles y vocabulario de Mistral-7B-v0.1; rechaza arrancar con vocabularios distintos.
- Sin counts no hay compuerta y la decodificacion se ralentiza (0,4x-0,9x).
- La salida no siempre coincide con la decodificacion greedy simple (56-66 % en legal).
- Ganancia practica limitada a texto formulaico similar al corpus de entrenamiento.
- Riesgo de alucinacion no aplica al borrador, pero el modelo grande puede desviarse en empates cercanos.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del parche y de llama.cpp v1.0.0 condiciona el mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/antalvdb/olifant-igtree-gguf
- Modelos originales TiMBL: https://huggingface.co/antalvdb/olifant-speculative-ibases
- Articulo: https://arxiv.org/abs/2611.16714
- llama.cpp: https://github.com/ggml-org/llama.cpp
