# Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA

## Resumen

Qwen4-35B-A3B-langleak-fix-LoRA es un adaptador LoRA (PEFT) de pequeno tamano disenado para corregir el problema de mezcla de idiomas (language mixing, code-switching o language leak) del modelo base Qwen/Qwen4-35B-A3B. El modelo base, un MoE de Qwen con 35B parametros totales y 3B activos, tiende a insertar caracteres chinos o palabras en ingles dentro de respuestas en aleman, ruso, japones y otros idiomas. Este adaptador, cargado en llama.cpp sobre el modelo base cuantizado, reduce drasticamente ese fenomeno.

El adaptador lo desarrolla el autor independiente Baguvics y esta pensado como un parche ligero y desacoplado del modelo: pesa solo 44 MB en formato GGUF F16 y se aplica en tiempo de inferencia mediante el flag `--lora` de llama.cpp, sin necesidad de re-cuantizar el modelo base. Se complementa con otro LoRA publico de LPFchan, y ambos pueden apilarse para reducir aun mas las fugas de idioma.

Su relevancia actual radica en que ataca un defecto concreto y medible de un modelo multilingue grande, con una metodologia de evaluacion propia (langleak-bench) y resultados cuantificados sobre conjuntos de prueba sellados. No es un modelo completo, sino un artefacto de correccion que se suma al ecosistema de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 22.179.840 (adaptador LoRA) |
| Parametros activos | no disponible (depende del modelo base) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | F16 (GGUF), 32-bit float (PEFT safetensors) |
| Idiomas soportados | ru, uk, de, fr, es, hu, el, ar, he, hi, th, ko, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (F16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango, no de un modelo independiente. Los pesos se entrenaron con la libreria PEFT y se distribuyen tanto en formato safetensors (32-bit float, para reproduccion) como en un unico fichero GGUF F16 de 44 MB listo para cargar en llama.cpp. El entrenamiento empleo la tecnica ORPO (según la etiqueta `orpo` de la model card), orientada a preferencias sin fase de referencia separada. El autor incluye un fichero `frozen_tables.json` generado por Unsloth que documenta que tablas del modelo base permanecieron congeladas durante el ajuste.

El adaptador modifica un subconjunto de pesos del modelo base para penalizar la generacion de caracteres chinos y palabras en ingles en contextos de otros idiomas. La model card indica que este adaptador y el de LPFchan tocan pesos distintos y pueden apilarse. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del ajuste.

## Capacidades

- Correccion de mezcla de idiomas: reduce la insercion de caracteres chinos y palabras en ingles en respuestas generadas en 14 idiomas distintos del chino.
- Aplicacion en tiempo de inferencia: se carga como adaptador dinamico en llama.cpp sin re-cuantizar el modelo base.
- Compatibilidad con apilamiento: puede combinarse con el LoRA de LPFchan para reducir aun mas las fugas.
- Generacion de texto multilingue: hereda las capacidades del modelo base Qwen4-35B-A3B.
- Modo thinking: las mediciones se realizaron con thinking desactivado; no se documenta el comportamiento con thinking activo.
- No soporta vision ni audio por si mismo; depende del modelo base.

## Casos de uso

- Despliegue multilingue en produccion: cargar el adaptador sobre Qwen4-35B-A3B cuantizado en llama.cpp para servir respuestas en aleman, ruso, japones o arabe sin caracteres chinos espurios, mejorando la calidad percibida por el usuario final.
- Atencion al cliente automatizada: en entornos donde el modelo base mezcla idiomas, el adaptador reduce respuestas incoherentes en conversaciones multi-turno en idiomas no chinos.
- Generacion de contenido editorial: para redaccion en frances, espanol o coreano donde la presencia de caracteres chinos rompe la salida y requiere post-procesado.
- Traduccion automatica asistida: como capa de correccion sobre el modelo base al traducir entre idiomas europeos y asiaticos, evitando contaminacion cruzada de scripts.
- Investigacion sobre code-switching: permite comparar el comportamiento del modelo base con y sin el adaptador para estudiar el fenomeno de language leak de forma controlada.
- Integracion en pipelines de CI/CD de evaluacion: usar langleak-bench junto con el adaptador para validar regresiones de mezcla de idiomas antes de desplegar cambios en el modelo base.
- Ajuste fino de asistentes regionales: para productos dirigidos a mercados de Europa del Este o Asia no china donde el modelo base filtra terminos en chino.

## Benchmarks y rendimiento

Resultados medidos con langleak-bench 0.1.0, 15 idiomas, thinking desactivado. El conjunto sellado son 90 prompts con tres semillas (270 respuestas); el conjunto principal son 90 prompts con seis semillas (540 respuestas). Se cuenta el numero de respuestas con fuga.

| Configuracion cargada | Conjunto sellado (de 270) | Conjunto principal (de 540) |
|---|---:|---:|
| Nada (modelo sin cambios) | 123 (45,6 %) | 263 (48,7 %) |
| Solo LoRA de LPFchan | 68 (25,2 %) | 134 (24,8 %) |
| Solo este adaptador | 34 (12,6 %) | 75 (13,9 %) |
| Ambos adaptadores | 18 (6,7 %) | 21 (3,9 %) |

Mediciones realizadas con llama.cpp, cuantizacion Unsloth UD-IQ4_XS, LoRA de LPFchan v3.1, descarga del modelo de 2026-12-04 y tabla de n-gramas de la cuantizacion Q8_0. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen4-35B-A3B cuantizado; el adaptador anade solo 44 MB en F16 y no altera sustancialmente los requisitos.
- GPU recomendadas: las mismas que para el modelo base (A100, H100 para servicio; RTX 4090 o superiores para uso local con cuantizaciones agresivas).
- Cabe en GPU de consumo: si el modelo base cuantizado cabe; el adaptador no incrementa de forma relevante el uso de memoria.
- Opciones de despliegue: llama.cpp (build 13015 o posterior, sin parche) con `--lora`; para LM Studio, Ollama o Strata es necesario usar la build fusionada `Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF` o fusionar con `tools/merge_gguf.py`.
- Latencia y throughput: la model card indica que la pareja de adaptadores es "varios por ciento mas lenta"; no se proporcionan cifras concretas de latencia ni tokens por segundo.
- Mac: existe una build comunitaria MLX (`Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp`) no medida por el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Reduccion de fugas | Licencia |
|---|---|---|---|---|---|
| Este adaptador (Baguvics) | LoRA sobre Qwen4-35B-A3B | 22,2 M (adaptador) | no disponible | 45,6 % → 12,6 % (sellado) | Apache 2.0 |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | 45,6 % → 25,2 % (sellado) | no disponible |
| Ambos apilados | Dos LoRA | combinacion | no disponible | 45,6 % → 6,7 % (sellado) | Apache 2.0 + LPFchan |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El codigo solicitado en otro idioma aun puede romperse (defecto conocido declarado por el autor).
- Las respuestas en coreano de la pareja de adaptadores pueden reescribir nombres.
- La pareja de adaptadores es varios por ciento mas lenta que el modelo base sin adaptadores.
- Solo se probo con llama.cpp y la cuantizacion Unsloth UD-IQ4_XS; no se probaron LM Studio, Ollama, vLLM, MLX, otras cuantizaciones, imagenes ni la carga de los ficheros PEFT de este repositorio.
- Los ficheros GGUF se diferencian del fichero medido en una cadena de texto (segun la model card).
- Si la pareja de adaptadores empeora un caso concreto, el autor recomienda cargar solo este adaptador.
- El adaptador hereda los sesgos y riesgos de alucinacion del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del LoRA de LPFchan si se apilan.
- La model card no documenta el comportamiento con thinking activo ni con vision.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build fusionada GGUF: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-GGUF
- LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Build MLX comunitaria: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-oQ8e-mtp
- Repositorio langleak-bench: https://github.com/baguvics/langleak-bench
- Paquete PyPI: https://pypi.org/project/langleak-bench/
- Leaderboard: https://baguvics.github.io/langleak-bench/
- Repositorio del fix: https://github.com/baguvics/qwen4-langleak-fix
- DOI del benchmark: https://doi.org/10.5281/zenodo.25027455
- Issue de Qwen4 sobre mezcla de idiomas: https://github.com/QwenLM/Qwen4/issues/15
- Resultados de Qwen4 en langleak-bench: https://github.com/baguvics/langleak-bench/blob/main/results/qwen4-35b-a3b/README.md
