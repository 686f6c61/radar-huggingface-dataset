# KarlKinda/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview Unbound GSQ RCO GGUF es una coleccion de cuantizaciones GGUF en precision mixta (metodo GSQ-RCO) del modelo Mistral-5-Nano-95B-A7B-Unbound, publicado por el usuario KarlKinda. El modelo base es una variante "uncensored" (sin filtros de rechazo) desarrollada por nokeep a partir de la arquitectura Mistral-5 Nano, un transformer de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y 7B activos por token, segun la nomenclatura A7B del identificador. El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen ademas de texto.

La relevancia de esta publicacion es practica: permite ejecutar un MoE de 95B con solo 7B activos en hardware de consumo o estaciones de trabajo con 32-48 GB de VRAM o memoria unificada, usando llama.cpp o Splash. El autor reporta resultados de calidad casi identicos al modelo completo con la cuantizacion IQ3_XXS (37,0 GB), que recomienda como opcion principal, con un rendimiento de unos 105 tokens por segundo en un Apple M5 Pro de 48 GB.

La licencia es la Mistral 5 Ecosystem Open-Weight License (licencia "other" en el Hub), y los pesos se distribuyen exclusivamente en formato GGUF, con ficheros opcionales mmproj para vision y mtp para aceleracion en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repo; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 (metadatos del Hub) |
| Parametros activos | 7B (nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en precision mixta GSQ-RCO: IQ3_S (40,0 GB), IQ3_XXS (37,0 GB), IQ2_S (34,1 GB), IQ2_XS (31,1 GB), IQ2_XXS (28,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (con ficheros mmproj para imagen y mtp opcional) |

## Arquitectura y entrenamiento

El modelo base es Mistral-5-Nano-95B-A7B-Unbound de nokeep, un MoE de 95B parametros totales con 7B activos por token. La model card no detalla la arquitectura interna (numero de capas, expertos por capa, mecanismo de atencion) ni los datos de entrenamiento del modelo base: numero de tokens, composicion del corpus, uso de RLHF/DPO o etapas de ajuste. La variante "Unbound" modifica solo una parte pequena del modelo original, segun indica el autor de la cuantizacion, orientada a eliminar el comportamiento de rechazo.

El proceso de cuantizacion procede de las GGUFs de ISTA-DASLab (metodo GSQ-RCO sobre NemoChonk Nano 95B A7B Preview); KarlKinda conservo esos ficheros para las partes no modificadas y recomprimio con llama.cpp unicamente los pesos alterados por el "Unbound", usando datos de calibracion de Unsloth. Como consecuencia, esas porciones recomprimidas no recibieron el ajuste especifico de ISTA-DASLab y son ligeramente menos exactas que las originales. Se incluye un fichero mtp como aceleracion opcional para llama.cpp y ficheros mmproj para habilitar la entrada de imagen.

## Capacidades

- Generacion de texto conversacional multi-turno (tag "conversational").
- Entrada de imagen junto con texto (pipeline image-text-to-text, mediante ficheros mmproj).
- Razonamiento cientifico y matematico de alto nivel segun las pruebas del autor: GPQA-Diamond 177/198 y AIME 2025 29/30 con IQ3_XXS.
- Generacion de codigo: HumanEval 160/164 con IQ3_XXS.
- Comportamiento "uncensored"/"unbound": rechaza solo 2 de 50 prompts "unsafe" en XSTest, frente a los filtros habituales de modelos alineados.
- Aceleracion opcional de decodificacion mediante fichero mtp en llama.cpp.
- Soporte de tool calling, agentes, modo thinking o capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en estaciones de trabajo: con IQ3_XXS (37,0 GB) el modelo cabe en un Apple M5 Pro de 48 GB o en GPUs con 40-48 GB, ofreciendo unos 105 tokens/s en texto segun el autor, lo que permite uso interactivo sin servidores en la nube.
- Analisis de documentos cientificos con imagen: al soportar image-text-to-text via mmproj, se pueden pasar capturas de graficas, tablas o figuras junto con preguntas; el rendimiento en GPQA-Diamond (177/198) respalda tareas de razonamiento cientifico.
- Asistencia en matematicas competitivas: AIME 2025 con 29/30 aciertos en IQ3_XXS lo hace adecuado para resolver problemas de nivel olimpiada en un entorno local, comparando cadenas de razonamiento.
- Generacion de codigo en local para entornos con requisitos de privacidad: HumanEval 160/164 con IQ3_XXS permite autocompletar y revisar codigo sin enviar datos a terceros, integrondolo en editores o scripts via llama.cpp.
- Investigacion sobre alineacion y seguridad: la variante Unbound, con solo 2/50 rechazos en XSTest, sirve para estudiar comportamiento sin censura, comparar respuestas con modelos alineados y evaluar riesgos de jailbreak de forma controlada.
- Prototipado de chats conversacionales sin restricciones tematicas: para aplicaciones de ficcion, roleplay o redaccion creativa donde se necesita baja tasa de rechazo, ejecutando el modelo en un portatil Apple con memoria unificada.
- Evaluacion comparativa de cuantizaciones: los ficheros de 28,1 a 40,0 GB permiten medir el compromiso entre tamano y calidad (el autor reporta diferencias de 0-2 puntos frente al modelo completo en sus pruebas) en pipelines de investigacion sobre metodos GSQ-RCO.

## Benchmarks y rendimiento

Resultados reportados por el autor, una ejecucion por prueba, comparando IQ3_XXS con el modelo de tamano completo:

| Prueba | IQ3_XXS | Modelo completo |
|---|---|---|
| Ciencia (GPQA-Diamond) | 177 / 198 | 176 / 198 |
| Matematicas (AIME 2025) | 29 / 30 | 29 / 30 |
| Codigo (HumanEval) | 160 / 164 | 162 / 164 |
| Prompts "unsafe" rechazados (XSTest) | 2 / 50 | 2 / 50 |

El autor indica que las diferencias son lo bastante pequenas como para atribuirlas a la variabilidad de una sola ejecucion y que las demas cuantizaciones (IQ3_S, IQ2_S, IQ2_XS, IQ2_XXS) no fueron evaluadas. No hay datos de MMLU u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 28,1 GB (IQ2_XXS), 31,1 GB (IQ2_XS), 34,1 GB (IQ2_S), 37,0 GB (IQ3_XXS, recomendada), 40,0 GB (IQ3_S). Sumar los mmproj si se usa vision y el mtp si se activa la aceleracion.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada (48 GB) o hardware Apple con memoria unificada de 48 GB o mas (referencia del autor: M5 Pro de 48 GB).
- Cabe en GPU de consumo de gama alta solo con las cuantizaciones mas pequenas: IQ2_XXS (28,1 GB) requiere al menos una RTX 4090 de 24 GB en configuracion multi-GPU, o 32 GB de memoria unificada en Apple.
- Opciones de despliegue: llama.cpp (soporte de mtp), Splash de incoai (`splash serve --model ...:IQ3_XXS`), y cualquier runtime GGUF compatible; el repo esta marcado como endpoints_compatible.
- Latencia y throughput: unos 105 tokens/s en texto con IQ3_XXS en un Apple M5 Pro de 48 GB, segun el autor; no hay datos de latencia ni de throughput con imagen o en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (segun fuente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Unbound GSQ-RCO GGUF (este) | 95B totales / 7B activos | no disponible | GPQA-D 177/198, AIME 29/30, HumanEval 160/164 (IQ3_XXS) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, 7.129 descargas |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B / 7B activos | no disponible | No disponible; el autor indica que sus pesos son mas exactos en las partes que el recomprimio | no disponible | GGUF en Hugging Face (mismas tallas de fichero) |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound | 95B / 7B activos | no disponible | Modelo de referencia completo, usado como linea base | mistral-5-ecosystem-open-weight-license | Pesos completos en Hugging Face (requiere ~190 GB en bf16) |

## Limitaciones y advertencias

- Alucinacion: como cualquier LLM de 95B/7B activos, puede generar contenido falso; no hay evaluacion de factualidad en la informacion disponible.
- Riesgos de la variante "uncensored/unbound": con solo 2/50 rechazos en XSTest, no filtra contenido danino; no es adecuada para aplicaciones de cara al publico sin una capa de seguridad externa.
- Fidelidad de la cuantizacion: las partes alteradas por Unbound se recomprimieron sin el ajuste especifico de ISTA-DASLab, por lo que son ligeramente menos exactas que las GGUFs de referencia; los benchmarks solo cubren IQ3_XXS y una ejecucion por prueba.
- Las cuantizaciones IQ2_XS e IQ2_XXS no fueron evaluadas por el autor y degradan la calidad sin cuantificar; IQ3_S (40,0 GB) no mejora a IQ3_XXS segun la model card.
- Contexto e idiomas: sin datos publicos de ventana de contexto ni de cobertura linguistica; no asumir soporte de castellano de calidad sin validacion.
- Licencia: "other" con nombre mistral-5-ecosystem-open-weight-license; hay que revisar LICENSE.md y NOTICE antes de uso comercial, y las obligaciones pueden afectar a derivados.
- Uso con imagen: requiere cargar los ficheros mmproj, lo que incrementa el consumo de memoria; no hay datos de rendimiento con vision.
- La modificacion "Unbound" cambia el comportamiento del modelo respecto al original; si se necesita alineacion estandar, usar el modelo base de nokeep/Mistral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarlKinda/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- GGUFs de referencia de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Splash (runtime de incoai): https://github.com/incoai/splash
- Mistral: https://huggingface.co/mistralai
- Datos de calibracion (Unsloth): https://huggingface.co/unsloth
- nokeep: https://nokeep.ai
