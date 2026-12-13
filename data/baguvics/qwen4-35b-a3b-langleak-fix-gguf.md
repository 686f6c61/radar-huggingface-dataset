# Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF

## Resumen

Qwen4-35B-A3B-langleak-fix-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba (Qwen) en la que el autor independiente Baguvics ha fusionado su adaptador LoRA `langleak-fix`, disenado para reducir la mezcla de idiomas (language mixing, language leak o code-switching) que afecta al modelo base. El problema es conocido: Qwen4 tiende a insertar caracteres chinos aleatorios o palabras en ingles en respuestas generadas en aleman, ruso o japones, lo que rompe la salida en produccion. El repositorio no introduce un modelo nuevo, sino que ahorra al usuario el paso de fusionar el adaptador manualmente, algo necesario en programas que no soportan cargar LoRA en tiempo de ejecucion, como LM Studio, Ollama o Strata.

El modelo base es un transformer con arquitectura MoE (mezcla de expertos) de 56.376.690.560 parametros totales, con 35B de parametros activos segun la nomenclatura del nombre, y esta pensado para generacion de texto conversacional multilingue. La cuantizacion de partida es UD-IQ4_XS de Unsloth, sobre la que se han fusionado los 130 tensores que toca el adaptador; el resto se copia byte a byte. El resultado se distribuye en dos carpetas (`F16/` y `Q8_0/`), cada una con dos ficheros: el primero contiene el modelo fusionado y el segundo es la tabla de n-gramas, identica en ambas carpetas.

La relevancia actual es doble: por un lado, documenta y mitiga un fallo concreto de un modelo reciente de la familia Qwen4; por otro, introduce una metodologia de medicion reproducible mediante el benchmark `langleak-bench`, publicado con DOI y con leaderboard publico, lo que permite verificar la mejora con cifras en lugar de impresiones subjetivas. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4B) |
| Parametros activos | 35B (segun nomenclatura del modelo base, no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base UD-IQ4_XS; tensores fusionados en F16 o Q8_0 segun carpeta |
| Idiomas soportados | ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros por carpeta, split 00001/00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), con 56,4B de parametros totales y aproximadamente 35B activos por token, segun la nomenclatura del propio nombre del modelo. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de atencion o decodificacion del modelo base.

La contribucion de este repositorio es un adaptador LoRA de bajo rango, denominado `langleak-fix` (version 1.0), entrenado por Baguvics para corregir la fuga de idioma. El adaptador toca unicamente 130 tensores del modelo; el proceso de fusion se realiza con `tools/merge_gguf.py` del repositorio `qwen4-langleak-fix`, que permite elegir el tipo de almacenamiento de los tensores modificados (`F16` o `q8_0`). Cada fichero fusionado registra el sha256 del adaptador y la escala de fusion en el metadato `general.merged_lora_adapters`. La cuantizacion base procede de Unsloth (UD-IQ4_XS, revision `85a51187d937` del 4 de diciembre de 2026), y el segundo fichero (tabla de n-gramas) se toma de la cuantizacion Q8_0 del mismo repositorio de Unsloth.

## Capacidades

- Generacion de texto conversacional multilingue en 14 idiomas declarados: ruso, ucraniano, aleman, frances, espanol, hungaro, griego, arabe, hebreo, hindi, tailandes, coreano, japones y chino.
- Reduccion medible de la mezcla de idiomas: de 89 respuestas con fuga sobre 180 en el modelo sin tocar a 27 con el fichero `F16/` fusionado en llama.cpp, y de 94 a 35 en Strata con el fichero `Q8_0/`.
- Generacion de codigo y texto tecnico (heredada del modelo base, no medida en la informacion disponible).
- Soporte de razonamiento con modo thinking desactivable; las mediciones del benchmark se hicieron con thinking off.
- Compatibilidad con llama.cpp, LM Studio, Ollama y Strata.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en aleman, ruso o japones: el adaptador reduce la aparicion de caracteres chinos y palabras en ingles en respuestas que deberian ser monolingues, lo que evita salidas incoherentes en un canal de soporte donde el usuario no domina esos idiomas.
- Generacion de contenido editorial multilingue: para redactores que producen articulos en espanol, frances o hungaro, el modelo fusionado mantiene la coherencia de idioma a lo largo de parrafos largos, algo critico cuando la salida se publica sin revision humana linea a linea.
- Traduccion asistida y postedicion: el modelo puede usarse como motor de traduccion en pares de idiomas europeos y asiaticos, y la reduccion de code-switching disminuye el ruido que el traductor humano debe corregir despues.
- Despliegue en local con LM Studio u Ollama: al estar ya fusionado el adaptador, usuarios que no pueden cargar LoRA en tiempo de ejecucion obtienen la mejora simplemente descargando el GGUF, sin pipeline adicional.
- Integracion en pipelines de llama.cpp con servidor HTTP: el repositorio documenta la verificacion mediante `uvx langleak-bench --base-url http://127.0.0.1:8080 --tier ranked --name merged`, lo que permite validar la calidad de idioma en cada despliegue.
- Investigacion sobre fuga de idioma: el benchmark `langleak-bench` y su leaderboard publico permiten comparar este modelo con otras alternativas y reproducir las mediciones con dos semillas y 90 prompts en 15 idiomas.
- Aplicaciones de asistencia en escritura para hablantes de lenguas minorizadas (ucraniano, hungaro, griego): el modelo cubre idiomas que muchos modelos grandes tratan de forma marginal, y la correccion de fuga mejora la utilidad en esos contextos.

## Benchmarks y rendimiento

Resultados de `langleak-bench` 0.3.0 (90 prompts en 15 idiomas, dos semillas, 180 respuestas, thinking off):

| Ejecucion | Respuestas con fuga (de 180) | Controles superados (de 62) |
|---|---:|---:|
| llama.cpp, modelo sin tocar | 89 | 61 |
| llama.cpp, modelo sin tocar + adaptador con `--lora` | 32 | no contabilizado |
| llama.cpp, fichero `F16/` fusionado | 27 | 62 |
| Strata, modelo sin tocar | 94 | 62 |
| Strata, fichero `Q8_0/` fusionado | 35 | 62 |

El autor advierte que dos semillas dan una cifra aproximada, con rangos de aproximadamente ±7 puntos porcentuales, y que la medicion completa del adaptador (seis semillas y conjunto de test sellado) esta en la pagina del adaptador. El adaptador se selecciono sobre este mismo conjunto de prompts. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el fichero `F16/` fusionado necesita aproximadamente 1,4 GB mas de VRAM que el modelo sin tocar. No se da la cifra absoluta de VRAM en la informacion disponible.
- Almacenamiento: cada carpeta ocupa unos 43,8 GB (22,0 + 21,8 GB en `F16/`; 20,8 + 21,8 GB en `Q8_0/`). El repositorio completo son 64,6 GB.
- Disco: se recomienda SSD; desde disco duro el modelo resulto aproximadamente 12 veces mas lento en las pruebas del autor, porque los expertos se leen del disco mientras se escribe.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Despliegue: llama.cpp (con `--lora` si se usa el adaptador por separado, o directamente el GGUF fusionado), LM Studio, Ollama y Strata. LM Studio y Ollama no fueron probados por el autor.
- Latencia: el fichero `F16/` fusionado es aproximadamente un 20 % mas lento que el modelo sin tocar en llama.cpp, segun el autor. No se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fuga de idioma (langleak-bench) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (sin tocar) | 56,4B totales / 35B activos | no disponible | 89 de 180 (llama.cpp) | Apache-2.0 | safetensors, GGUF |
| Qwen4-35B-A3B + adaptador via `--lora` | 56,4B totales / 35B activos | no disponible | 32 de 180 | Apache-2.0 | GGUF + LoRA |
| Este repositorio (`F16/` fusionado) | 56,4B totales / 35B activos | no disponible | 27 de 180 | Apache-2.0 | GGUF |
| Este repositorio (`Q8_0/` fusionado, Strata) | 56,4B totales / 35B activos | no disponible | 35 de 180 | Apache-2.0 | GGUF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; el leaderboard publico de `langleak-bench` es la referencia indicada por el autor para comparaciones con terceros.

## Limitaciones y advertencias

- La mejora se ha medido con dos semillas y un conjunto de prompts sobre el que se selecciono el adaptador; el margen de error es de aproximadamente ±7 puntos porcentuales. Los resultados en un conjunto sellado estan en la pagina del adaptador, no en este repositorio.
- LM Studio y Ollama no fueron probados por el autor; solo llama.cpp y Strata.
- El fichero `F16/` fusionado no produce salidas identicas token a token a las del modelo con `--lora`: almacenar los tensores en F16 cambia la aritmetica, igual que una fusion con escala 0 difiere del modelo sin tocar.
- El fichero `Q8_0/` solo conserva aproximadamente el 87 % del cambio del adaptador y esta pensado para Strata, que lee los pesos de atencion unicamente en tipos cuantizados.
- Requiere SSD; en disco duro el rendimiento cae drasticamente (unas 12 veces mas lento en las pruebas del autor).
- El modelo base puede seguir presentando sesgos y alucinaciones propios de un modelo de lenguaje; el adaptador no aborda esos problemas, solo la mezcla de idiomas.
- La longitud de contexto no se documenta en la informacion disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion; conviene validar con `langleak-bench` en el propio despliegue.
- El repositorio depende de una revision concreta de la cuantizacion de Unsloth que fue reemplazada posteriormente en su repositorio de origen; los sha256 estan fijados en la model card para garantizar reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF
- Adaptador LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
- Paquete PyPI: https://pypi.org/project/langleak-bench/
- Leaderboard: https://baguvics.github.io/langleak-bench/
- Repositorio de la correccion: https://github.com/baguvics/qwen4-langleak-fix
- DOI del benchmark: https://doi.org/10.5281/zenodo.25027455
- Issue de Qwen4 sobre mezcla de idiomas: https://github.com/QwenLM/Qwen4/issues/15
