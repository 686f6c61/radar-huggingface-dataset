# MouseWurX/Qwen4-35B-A3B-WickTrim-work

## Resumen

Qwen4-35B-A3B-WickTrim-work es un repositorio de trabajo (workbench) publicado por el usuario MouseWurX que contiene cuantizaciones GGUF experimentales del modelo Qwen4-35B-A3B en su variante sin censura de OpenUncensored. El objetivo no es distribuir un modelo listo para producción, sino documentar y comparar la técnica de cuantización propuesta por el autor, denominada WickTrim, frente a las cuantizaciones estándar de llama.cpp con imatrix.

El modelo subyacente es un transformer de arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B, con la censura eliminada por OpenUncensored. El repositorio incluye cuatro ficheros GGUF (dos pares de comparación a 3 y 4 bits), sus checksums, estimaciones de coste por capa y datos de medición de divergencia KL frente al modelo BF16 de referencia.

Su relevancia radica en que propone una alternativa a las cuantizaciones mixtas convencionales que, según los datos del autor, reduce la divergencia KL entre un 31 % y un 39 % respecto a las cuantizaciones stock de llama.cpp al mismo tamaño de fichero, aunque con una penalización de velocidad en el caso de 4 bits. El repositorio está marcado explícitamente como trabajo en progreso y el propio autor remite a su página de release para los ficheros que respalda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B (nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ3_XXS, IQ4_XS, WICK-3-IQ3_XXS, WICK-4-IQ4_XS (cuantizacion mixta con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B del equipo Qwen, un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token. OpenUncensored publicó una edición del mismo con los rechazos eliminados (Qwen4-35B-A3B-Uncensored), que es el punto de partida de estas cuantizaciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de este repositorio es WickTrim, un método de cuantización mixta que asigna precisión por capa y por experto en lugar de aplicar una cuantización uniforme. Los ficheros se generan a partir de los mismos pesos BF16 y la misma matriz de importancia (imatrix) que los ficheros stock de llama.cpp, lo que permite una comparación controlada. El autor mide la divergencia KL de las probabilidades del siguiente token frente al modelo BF16 completo sobre wikitext-2, y también sobre las respuestas generadas por el propio modelo en tareas de uso de herramientas. Los ficheros WICK-3 y WICK-4 son GGUF planos; existe además una variante WICK-3-R con redondeo aprendido. En este repositorio no se elimina ningún experto (los datos de coste de corte de expertos se incluyen solo como referencia).

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con llama.cpp.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (capacidades especificas no detalladas en la informacion disponible).
- Soporte de tool calling y uso de herramientas: el autor evalua la divergencia KL especificamente sobre "tool work" (tareas de uso de herramientas), lo que indica que el modelo base maneja este tipo de interacciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo sin censura: los rechazos han sido eliminados por OpenUncensored, lo que amplia el rango de respuestas aceptadas.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: investigadores que comparan WickTrim frente a IQ3_XXS e IQ4_XS de llama.cpp pueden reproducir las mediciones de divergencia KL usando los ficheros y los datos por capa incluidos en `files/err-*.tsv`.
- Despliegue local en GPU de gama alta: los ficheros de 25,82 GB (3 bits) y 30,85 GB (4 bits) caben en tarjetas con 32-48 GB de VRAM, como L40S o A6000, para servir el modelo con llama.cpp en entornos de desarrollo.
- Experimentacion con modelos sin censura: el modelo base de OpenUncensored permite explorar respuestas sin rechazos en tareas creativas o de red teaming, con las advertencias de seguridad correspondientes.
- Integracion en pipelines de agentes con tool calling: el modelo base Qwen4-35B-A3B soporta uso de herramientas y el autor evalua el rendimiento de la cuantizacion especificamente en ese escenario, por lo que es adecuado para prototipos de agentes que invocan funciones.
- Servicio de inferencia con endpoints compatibles: la etiqueta endpoints_compatible indica que los GGUF pueden exponerse mediante servidores compatibles con la API de llama.cpp para integrarse en aplicaciones existentes.
- Referencia para desarrolladores de cuantizadores: el repositorio documenta el coste por capa y por experto de la cuantizacion, util para quien disene sus propias estrategias de precision mixta en modelos MoE.
- Benchmarking de velocidad en hardware propio: el autor publica velocidades de escritura (159-180 t/s en H200, 134-146 t/s en L40S) que sirven como referencia para validar despliegues en otras GPU.

## Benchmarks y rendimiento

Los datos publicados por el autor miden divergencia KL frente al modelo BF16 completo (menor es mejor; 0 es identico) y velocidad de generacion ("write speed"):

| Fichero | Tamano | KLD vs BF16 (wikitext-2) | KLD en respuestas propias | Velocidad | Resultado |
|---|---|---|---|---|---|
| STOCK-IQ3_XXS.gguf | 25,82 GB | 0,268 | 0,074 | 159,1 t/s | referencia |
| WICK-3-IQ3_XXS.gguf | 25,82 GB | 0,180 | 0,041 | 159,2 t/s | mejora: un tercio menos de deriva, mismo tamano y velocidad |
| STOCK-IQ4_XS.gguf | 30,85 GB | 0,096 | no disponible | 180,6 t/s | referencia |
| WICK-4-IQ4_XS.gguf | 30,85 GB | 0,066 | 0,015 | 172,5 t/s | un tercio menos de deriva, pero mas lento que stock |
| WICK-3-R (redondeo aprendido) | 25,82 GB | 0,162 | no disponible | no disponible | variante experimental |

Las velocidades se midieron en cuatro H200 alquiladas. El par de 4 bits se volvio a medir en una unica L40S: 134,7 t/s para WICK-4 frente a 146,1 t/s para stock, es decir, el 92 % de la velocidad, por debajo del umbral del 97 % que el propio autor exige. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 26 GB para los ficheros de 3 bits (25,82 GB de pesos) y 31 GB para los de 4 bits (30,85 GB), mas overhead de contexto y KV cache.
- GPU recomendadas: H200 y L40S son las usadas por el autor para las mediciones; cualquier GPU con 32 GB o mas de VRAM (A6000, A100 40 GB, L40S) puede cargar los ficheros de 4 bits con margen.
- GPU de consumo: los ficheros de 3 bits (25,82 GB) no caben en una RTX 4090 de 24 GB sin offload a CPU o sin reducir contexto; el autor indica que no ha probado tarjetas domesticas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), servidores compatibles con endpoints de llama.cpp, Ollama y cualquier runtime que soporte GGUF con cuantizacion mixta IQ3_XXS/IQ4_XS.
- Latencia y throughput: 159,1-159,2 t/s en H200 para el par de 3 bits; 172,5-180,6 t/s en H200 para el par de 4 bits; 134,7 t/s (WICK-4) y 146,1 t/s (stock) en una L40S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Uncensored (OpenUncensored) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (OpenUncensored/Qwen4-35B-A3B-Uncensored) |
| Qwen4-35B-A3B-WickTrim-work (este repo) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (MouseWurX/Qwen4-35B-A3B-WickTrim-work) |
| Qwen4-35B-A3B-Uncensored-WickTrim-GGUF (release) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF) |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de rendimiento de modelos de otros fabricantes en la informacion proporcionada. La diferencia entre este repositorio y el release oficial de WickTrim es que aqui se incluyen los ficheros de comparacion stock y los datos brutos de medicion, mientras que el release contiene solo los ficheros respaldados por el autor.

## Limitaciones y advertencias

- Repositorio de trabajo en progreso: el propio autor advierte que estos ficheros son un banco de pruebas y remite a su pagina de release para los artefactos que respalda; no deben usarse en produccion sin validacion propia.
- El fichero WICK-4-IQ4_XS no cumple el criterio de velocidad del autor (92 % frente al umbral del 97 % en L40S), por lo que su uso en entornos sensibles a latencia no esta recomendado.
- Las velocidades publicadas se midieron en H200 y L40S alquiladas; el rendimiento en GPU domesticas no ha sido probado y puede diferir sustancialmente.
- Modelo sin censura: la eliminacion de rechazos por parte de OpenUncensored implica un mayor riesgo de generar contenido inapropiado o danino; requiere filtros y politicas de uso adicionales en cualquier despliegue.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad o tasas de alucinacion.
- Los recuentos de parametros (35B totales, 3B activos) proceden de la nomenclatura del modelo base y estan marcados como sin verificar en la informacion disponible.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni composicion del entrenamiento, lo que limita la evaluacion de idoneidad para tareas multilingues o de contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la edicion sin censura pueden tener condiciones adicionales no detalladas en este repositorio; conviene revisar las fichas de Qwen y OpenUncensored antes de desplegar.
- El repositorio ocupa 113,4 GB, lo que incluye copias de los ficheros, checksums y datos auxiliares; la descarga completa puede no ser necesaria si solo se requieren los GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-WickTrim-work
- Pagina de release de WickTrim: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Uncensored-WickTrim-GGUF
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion sin censura de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Grafica de divergencia KL en wikitext-2: https://mousewurx-wicktrim-paper.static.hf.space/graphs/qwen4-uncensored-wikitext.svg
- Grafica de divergencia KL en respuestas propias: https://mousewurx-wicktrim-paper.static.hf.space/graphs/qwen4-uncensored-answers.svg
