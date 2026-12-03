# antalvdb/olifant-igtree-gguf

## Resumen

Olifant IGTree GGUF es una coleccion de arboles de decision TiMBL (IGTree) convertidos al formato GGUF de llama.cpp, concebidos para actuar como modelo borrador (draft model) en decodificacion especulativa. No es una red neuronal ni un modelo de lenguaje autonomo: es un modelo basado en memoria que predice el siguiente token a partir de los cuatro tokens anteriores mediante busqueda directa en una estructura de arbol, sin inferencia neuronal. Lo desarrolla Antal van den Bosch y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el coste computacional de la decodificacion especulativa tradicional, que suele requerir un segundo modelo neuronal pequeno. Aqui el borrador es un arbol de busqueda de bajo coste que propone unos pocos tokens y el modelo grande (Mistral-7B-v0.1 o cualquier modelo que comparta su vocabulario) los verifica en una sola pasada. El metodo se describe en el articulo "Towards Green Text Generation: Memory-Based Speculative Decoding" (INLG 2026).

La relevancia practica es limitada y muy dependiente del dominio: sobre texto formulario similar al corpus de entrenamiento (legislacion de la UE) logra aceleraciones de 1,11x a 1,25x, mientras que en texto medico o general la ganancia es practicamente nula. Requiere aplicar un parche no oficial a llama.cpp, por lo que no funciona con la version estandar de la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision TiMBL IGTree (basado en memoria, sin red neuronal) |
| Parametros totales | 39.843.586 (recuento real reportado en safetensors; corresponde a nodos/estructura, no a pesos neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 tokens (ventana de los cuatro tokens anteriores) |
| Tipos de cuantizacion | no aplica; los ficheros GGUF varian en tamano segun corpus y presencia de recuentos (159 MB a 4,9 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (arboles IGTree convertidos); origen en `.ibase` de TiMBL |

Variantes incluidas en el repositorio:

| Fichero | Corpus de entrenamiento | Nodos | Tamano | Recuentos | Uso |
|---|---|---|---|---|---|
| `olifant-eurlex.gguf` | LexGLUE EurLex train | 13,3M | 266 MB | si | Texto legal de la UE |
| `olifant-eurlex-nodist.gguf` | LexGLUE EurLex train | 13,3M | 159 MB | no | Texto legal de la UE |
| `olifant-pubmed.gguf` | PubMed Summarization train | 109,3M | 2,2 GB | si | Texto medico |
| `olifant-pubmed-nodist.gguf` | PubMed Summarization train | 109,3M | 1,3 GB | no | Texto medico |
| `olifant-fineweb-small.gguf` | FineWeb-Edu, muestra pequena | 57,1M | 1,1 GB | si | Texto general |
| `olifant-fineweb-nodist.gguf` | FineWeb-Edu, 1 shard | 406,1M | 4,9 GB | no | Texto general |
| `olifant-wikitext-nodist.gguf` | WikiText-103 train | 51,1M | 614 MB | no | Texto enciclopedico |

## Arquitectura y entrenamiento

El modelo es un arbol de decision IGTree construido con TiMBL (Tilburg Memory-Based Learner), una implementacion clasica de aprendizaje basado en memoria e instancias. Cada prediccion del siguiente token se realiza por busqueda en el arbol usando como clave los cuatro tokens precedentes, sin matrices de pesos ni atencion. El vocabulario es el de `mistralai/Mistral-7B-v0.1`, y el borrador rechaza arrancar si el vocabulario del modelo grande difiere.

Los arboles se entrenan sobre distintos corpus segun la variante: LexGLUE EurLex (texto legal europeo), PubMed Summarization (texto biomedico), FineWeb-Edu y WikiText-103. La variante con recuentos (`+D` en TiMBL) almacena la frecuencia con la que se observo cada prediccion, lo que permite aplicar una compuerta (gate) que retiene el borrador salvo que la prediccion sea fiable. La innovacion clave es el uso de esta estructura de bajo coste como draft model en decodificacion especulativa, con umbrales configurables de probabilidad minima y recuento minimo.

## Capacidades

- Prediccion del siguiente token por busqueda en arbol sobre los cuatro tokens previos (no genera texto por si mismo).
- Actuacion como modelo borrador en decodificacion especulativa dentro de llama.cpp parcheado.
- Compuerta de fiabilidad basada en probabilidad minima (`--spec-igtree-p-min`, por defecto 0,8) y recuento minimo en entrenamiento (`--spec-igtree-min-count`, por defecto 2).
- Limitacion del numero de tokens borrador por paso (`--spec-igtree-n-max`, por defecto 5).
- Compatibilidad exclusiva con modelos que comparten el vocabulario de Mistral-7B-v0.1.
- Carga en memoria en aproximadamente un segundo para un fichero de 2 GB, sin Python ni TiMBL en tiempo de ejecucion.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Aceleracion de inferencia en texto legal de la UE: con `olifant-eurlex.gguf` como borrador sobre Mistral-7B-v0.1 cuantizado en Q4_K_M, se obtiene un 33% de tokens borrador aceptados y aceleraciones de 1,11x a 1,25x en CPU y GPU, adecuado para generar documentacion normativa formulario.
- Despliegue en CPU sin GPU dedicada: el borrador se carga en memoria y aporta pequenas ganancias en servidores x86 con 16 hilos (1,11x a 1,14x en legal), util en entornos donde no se dispone de acelerador.
- Reduccion de coste energetico en generacion de texto: el articulo plantea el enfoque como "green text generation"; en dominios formularios el ahorro de pasadas del modelo grande reduce consumo.
- Experimentacion en decodificacion especulativa: sirve como banco de pruebas para estudiar borradores no neuronales y el efecto de la compuerta de fiabilidad sobre la tasa de aceptacion.
- Generacion de resumenes medicos con `olifant-pubmed.gguf`: aunque la ganancia es marginal (1,00x a 1,03x), permite validar el flujo sobre texto biomedico sin penalizacion de velocidad.
- Investigacion academica en aprendizaje basado en memoria: los ficheros sin recuentos (`-nodist`) permiten reproducir experimentos sobre el comportamiento del borrador sin compuerta.
- Conversión de arboles TiMBL propios: el script `ibase_to_gguf.py` permite convertir un `.ibase` entrenado con `-a1` y `+D` al formato GGUF para integrarlo en el mismo flujo.

## Benchmarks y rendimiento

Medido con Mistral-7B-v0.1 en Q4_K_M, 100 prompts por dominio, 100 tokens nuevos, decodificacion greedy, maximo 5 tokens borrador y probabilidad minima 0,8. La velocidad es relativa al mismo servidor sin borrador.

| Texto (arbol) | Mac Studio CPU, 8 hilos | Mac Studio GPU | Servidor x86, 16 hilos | Proporcion de salida borrador |
|---|---|---|---|---|
| Legal (`olifant-eurlex`) | 1,17x a 1,25x | 1,14x | 1,11x a 1,14x | 33% |
| Medico (`olifant-pubmed`) | 1,03x | 1,02x | 1,00x a 1,03x | 11% |
| General (`olifant-fineweb-small`) | 1,02x | 1,00x | 1,01x a 1,02x | 3 a 4% |

Sin compuerta, la decodificacion corrio a 0,4x a 0,9x de la velocidad sin borrador. Con compuerta, la salida coincidio con la decodificacion greedy simple en 56 a 66 de 100 salidas legales, 80 a 92 de 100 medicas y 98 a 99 de 100 generales. La decodificacion simple vario entre 1 y 3% entre inicio y fin de ejecucion.

## Requisitos de hardware

- VRAM/RAM para el borrador: de 159 MB (`olifant-eurlex-nodist`) a 4,9 GB (`olifant-fineweb-nodist`); la variante recomendada `olifant-eurlex` ocupa 266 MB y `olifant-pubmed` 2,2 GB.
- El modelo grande (Mistral-7B-v0.1 en Q4_K_M) requiere el hardware habitual para un modelo de 7B: aproximadamente 4 a 5 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU capaz de ejecutar Mistral-7B en llama.cpp (RTX 4090, A100, H100); en los tests se uso un Mac Studio (CPU y GPU) y un servidor x86 de 16 hilos.
- Cabe en GPU de consumo: si, el borrador anade un consumo de memoria minimo sobre el modelo grande.
- Despliegue: exclusivamente llama.cpp v1.0.0 con el parche `llama.cpp-v1.0.0-igtree.patch` (o `llama.cpp-master-75bfc7d-igtree.patch` sobre el commit 75bfc7d), mediante `llama-server` con las opciones `--spec-igtree-model`, `--spec-igtree-n-max`, `--spec-igtree-p-min` y `--spec-igtree-min-count`. No funciona con llama.cpp estandar, vLLM, Ollama ni TGI.
- Latencia y throughput: la carga del arbol tarda aproximadamente un segundo para 2 GB; las ganancias de throughput se detallan en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olifant IGTree GGUF | Borrador por arbol de memoria | 39,8M nodos (estructura) | 4 tokens | apache-2.0 | GGUF + parche llama.cpp |
| Borrador neuronal pequeno (p. ej. variantes tipo 0,5B-1B) | Red neuronal transformer | cientos de millones a miles de millones | miles de tokens | variable | llama.cpp, vLLM, etc. |
| EAGLE / Medusa (cabezas especulativas) | Cabezas de decodificacion especulativa | no disponible | segun modelo base | variable | requiere integracion especifica |

No se han publicado en la informacion disponible comparaciones directas con estos metodos alternativos; los datos de rendimiento del repositorio solo comparan contra la decodificacion sin borrador.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: solo funciona como borrador y unicamente con el parche proporcionado; llama.cpp estandar no puede ejecutarlo.
- Dependencia estricta del vocabulario de Mistral-7B-v0.1; con otro vocabulario el borrador se niega a arrancar.
- Contexto de solo cuatro tokens, lo que limita la calidad de las predicciones en texto no formulario.
- Ganancia practica nula fuera de dominios formularios: en texto general la proporcion de tokens borrador es del 3 al 4%.
- Las variantes sin recuentos (`-nodist`) no tienen compuerta y resultaron mas lentas que no usar borrador (0,4x a 0,9x).
- La salida no es siempre identica a la decodificacion greedy simple: en legal solo 56 a 66 de cada 100 salidas coincidieron, por lo que no es apta para escenarios que exijan reproducibilidad exacta.
- Solo soporta ingles.
- Riesgo de alucinacion heredado del modelo grande; el borrador no lo mitiga.
- El parche no forma parte de llama.cpp y podria romperse con actualizaciones del proyecto; la compatibilidad esta fijada a v1.0.0 y al commit 75bfc7d.
- Uso comercial permitido por Apache 2.0, pero sujeto a la verificacion de que el modelo grande subyacente cumpla su propia licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antalvdb/olifant-igtree-gguf
- Modelos originales en Python/TiMBL: https://huggingface.co/antalvdb/olifant-speculative-ibases
- Articulo: Antal van den Bosch. 2026. "Towards Green Text Generation: Memory-Based Speculative Decoding". INLG 2026, paginas 472-482. https://arxiv.org/abs/2611.16714
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset PubMed Summarization: https://huggingface.co/datasets/ccdv/pubmed-summarization
- Dataset LexGLUE: https://huggingface.co/datasets/coastalcph/lex_glue
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Modelo base del vocabulario: https://huggingface.co/mistralai/Mistral-7B-v0.1
