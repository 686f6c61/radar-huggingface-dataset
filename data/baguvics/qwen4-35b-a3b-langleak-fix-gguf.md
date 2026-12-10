# Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF

## Resumen

Qwen4-35B-A3B-langleak-fix-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Baguvics. Su particularidad es que incorpora fusionado (merged) un adaptador LoRA llamado langleak-fix v1.0, disenado para reducir el fenomeno de "language leak" o filtracion de idioma: la aparicion de caracteres chinos o palabras en ingles dentro de respuestas redactadas en otra lengua, un problema documentado en el repositorio oficial del modelo base (QwenLM/Qwen4, issue 15). La relevancia de esta publicacion es practica: permite a programas que no pueden cargar un LoRA por separado (LM Studio, Ollama, Strata) beneficiarse de la correccion sin necesidad de gestionar el adaptador.

El modelo base es un Mixture of Experts (MoE) de Qwen con 35B parametros de nomenclatura A3B (aproximadamente 3B activos por token), aunque el recuento real de parametros en safetensors asciende a 56.376.690.560, es decir, unos 56,4B totales. Esta distribucion GGUF se construye sobre la cuantizacion UD-IQ4_XS de Unsloth y se ofrece en dos variantes: F16 (para llama.cpp, LM Studio y Ollama) y Q8_0 (para Strata, que solo lee los pesos de atencion en tipos cuantizados).

El repositorio tiene un tamano de 64,6 GB y se distribuye en dos carpetas, cada una con dos archivos (el primero contiene los pesos y el segundo es una tabla de n-gramas identica en ambas carpetas). La licencia es Apache-2.0, la misma del modelo base. En el momento de la consulta el repositorio no registra descargas ni likes, y no se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (unos 56,4B, segun safetensors del modelo base) |
| Parametros activos | A3B en la nomenclatura del modelo base (aproximadamente 3B activos por token); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS (base), con tensores modificados almacenados en F16 o en Q8_0 segun la carpeta |
| Idiomas soportados | no disponible en los metadatos; el benchmark del adaptador cubre 15 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos por carpeta |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de un total de unos 56,4B parametros, solo una fraccion (denominada A3B, en torno a 3B) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion de esta publicacion no reside en el entrenamiento del modelo base, sino en la fusion de un adaptador LoRA (langleak-fix v1.0) sobre los pesos cuantizados. El proceso se realiza con el script `tools/merge_gguf.py` del repositorio qwen4-langleak-fix, que modifica unicamente los 130 tensores que toca el adaptador y copia el resto byte a byte. Cada archivo fusionado registra el sha256 y la escala del adaptador en el metadato `general.merged_lora_adapters`. La carpeta F16 almacena el cambio completo del adaptador en F16; la carpeta Q8_0 lo almacena en Q8_0, conservando aproximadamente el 87% del cambio. El segundo archivo de cada carpeta es la tabla de n-gramas de la cuantizacion Q8_0 de Unsloth, reutilizada bajo el nombre UD-IQ4_XS porque todas las mediciones del autor se hicieron con ella.

## Capacidades

- Generacion de texto conversacional en multiples idiomas, con especial atencion a la coherencia de idioma gracias al adaptador langleak-fix.
- Reduccion del language leak: menor probabilidad de insertar caracteres chinos o palabras en ingles en respuestas redactadas en otra lengua.
- Soporte de code-switching y entornos multilingues, segun las etiquetas del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Capacidades del modelo base (razonamiento, codigo, matematicas, tool calling, agentes) no detalladas en la informacion proporcionada.
- Modo thinking desactivable: las mediciones del benchmark se realizaron con thinking off.

## Casos de uso

- Asistentes multilingues en produccion: el adaptador reduce la filtracion de caracteres chinos o palabras en ingles en respuestas en castellano, frances o aleman, lo que disminuye las revisiones manuales de calidad linguistica.
- Despliegue en LM Studio u Ollama: al estar el LoRA fusionado en los pesos, estos programas pueden usar el modelo corregido sin soporte para cargar adaptadores por separado.
- Sustitucion directa en llama.cpp: para quienes prefieren cargar el adaptador con `--lora` sobre su propio archivo, esta publicacion sirve como referencia de merge reproducible con los sha256 documentados.
- Evaluacion de la correccion de idioma: el repositorio incluye resultados de langleak-bench 0.3.0 (90 prompts en 15 idiomas, dos semillas), util para comparar el comportamiento antes y despues del merge.
- Entornos con GPU de gama alta o servidores con VRAM suficiente: al ser una cuantizacion IQ4_XS con tensores modificados en F16, permite ejecutar un MoE de unos 56B totales en hardware mas modesto que la version completa.
- Investigacion sobre fusion de LoRA en GGUF: el script y los metadatos de trazabilidad (sha256, escala) sirven como caso de estudio para replicar el proceso con otras cuantizaciones.

## Benchmarks y rendimiento

Resultados de langleak-bench 0.3.0 (90 prompts en 15 idiomas, dos semillas, 180 respuestas, thinking off). "Respuestas con fuga" cuenta respuestas con alguna palabra en escritura incorrecta o palabra extranjera; "controles superados" de 62.

| Ejecucion | Respuestas con fuga (de 180) | Controles superados (de 62) |
|---|---:|---:|
| llama.cpp, modelo sin cambios | 89 | 61 |
| llama.cpp, modelo sin cambios + adaptador con `--lora` | 32 | no contabilizado |
| llama.cpp, archivo fusionado `F16/` | 27 | 62 |
| Strata, modelo sin cambios | 94 | 62 |
| Strata, archivo fusionado `Q8_0/` | 35 | 62 |

El autor advierte que dos semillas dan una cifra aproximada (rango de unos ±7 puntos porcentuales) y que la medicion completa del adaptador (seis semillas, conjunto de test sellado) esta en la pagina del adaptador. El archivo F16 fusionado es aproximadamente un 20% mas lento que el modelo sin cambios en llama.cpp y necesita unos 1,4 GB mas de VRAM. Las respuestas no son identicas token a token a las de `--lora`, porque almacenar los tensores en F16 altera la aritmetica.

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 64,6 GB y el autor indica que el archivo F16 fusionado necesita unos 1,4 GB mas de VRAM que el modelo sin cambios.
- Almacenamiento: los archivos deben residir en SSD. Desde disco duro el modelo resulto unas 12 veces mas lento en la prueba del autor, porque los expertos se leen del disco durante la escritura.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano (dos archivos de unos 22 GB y 21,8 GB por carpeta) no cabe en GPUs de consumo de 8-12 GB sin offloading; requiere hardware de gama alta o configuracion con descarga parcial a RAM.
- Cabe en consumer GPU: no disponible; probablemente solo en GPUs de 24 GB o mas con offloading parcial, dato no confirmado.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (carpeta F16) y Strata (carpeta Q8_0). vLLM y TGI no se mencionan.
- Latencia y throughput: solo se documenta que el archivo F16 fusionado es aproximadamente un 20% mas lento que el modelo sin cambios en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | no disponible | Apache-2.0 | Modelo original sin correccion de language leak |
| Qwen4-35B-A3B + LoRA langleak-fix (via `--lora`) | 56,4B totales, ~3B activos | no disponible | Apache-2.0 | 32/180 respuestas con fuga en llama.cpp; requiere cargar el adaptador |
| Esta publicacion (GGUF fusionado) | 56,4B totales, ~3B activos | no disponible | Apache-2.0 | 27/180 (F16) y 35/180 (Q8_0) respuestas con fuga; sin necesidad de cargar LoRA |

No se dispone de datos sobre otros modelos MoE comparables (por ejemplo, alternativas de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador reduce el language leak pero no lo elimina: quedan 27 de 180 respuestas con fuga en la variante F16 y 35 de 180 en Q8_0.
- Las mediciones con dos semillas tienen un margen de unos ±7 puntos porcentuales; la cifra definitiva esta en la pagina del adaptador.
- El archivo F16 fusionado es aproximadamente un 20% mas lento y consume unos 1,4 GB mas de VRAM que el modelo sin cambios.
- Las respuestas del archivo fusionado no coinciden token a token con las de `--lora`; el autor advierte que un merge a escala 0 tambien difiere del modelo sin cambios.
- El rendimiento se degrada drasticamente (unas 12 veces mas lento) si los archivos se almacenan en disco duro en lugar de SSD.
- El segundo archivo de cada carpeta es una tabla de n-gramas tomada de la cuantizacion Q8_0 de Unsloth y reutilizada bajo el nombre UD-IQ4_XS; debe mantenerse junto al primer archivo con su nombre original.
- No se declaran idiomas soportados en los metadatos ni se detallan sesgos conocidos del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la cuantizacion de Unsloth.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF
- Adaptador LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Issue de language leak en Qwen4: https://github.com/QwenLM/Qwen4/issues/15
- Benchmark langleak-bench: https://github.com/baguvics/langleak-bench
- Herramientas de merge: https://github.com/baguvics/qwen4-langleak-fix
