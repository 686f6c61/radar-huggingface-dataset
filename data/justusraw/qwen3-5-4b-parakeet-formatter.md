# justusraw/Qwen3.5-4B-Parakeet-formatter

## Resumen

Qwen3.5-4B-Parakeet-formatter es un ajuste fino supervisado (LoRA fusionado) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario justusraw. Su proposito no es la generacion de texto general, sino la limpieza de transcripciones de dictado: corrige puntuacion y mayusculas, elimina muletillas, normaliza numeros y convierte enumeraciones habladas en listas, preservando el significado y el vocabulario original. Esta especializado en dictado bilingue ingles-aleman, incluido el dictado mixto entre ambos idiomas.

El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M (2,78 GB) y esta pensado para ejecucion local con MacParakeet y LM Studio. La salida es JSON estructurado con un unico campo `cleaned_text`. Incorpora la cabeza MTP (multi-token prediction) del modelo base, restaurada tras el ajuste, lo que permite aceleracion por decodificacion especulativa en runtimes compatibles.

Su relevancia practica es concreta: cubre una etapa del pipeline de dictado que los modelos generalistas hacen de forma inconsistente (normalizacion de muletillas, autocorrecciones y numeros) con una latencia medida de 1,72 s de mediana en un Apple M2 Pro. El autor advierte de que existe una version v4 posterior basada en Ministral-3-3B, mas rapida y pequena, lo que conviene tener en cuenta antes de adoptar este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B) con cabeza MTP |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuracion de uso probada) |
| Tipos de cuantizacion | Q4_K_M (4 bits); no se listan otras |
| Idiomas soportados | ingles (en) y aleman (de), incluido dictado mixto |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y aplica un ajuste fino con LoRA fusionado (build "Dictation v3"). El entrenamiento se realizo sobre 2.782 ejemplos originales procedentes del historial personal de dictado del autor, transcripciones reales de Parakeet y ejemplos sinteticos. La continuacion v3 anadio 260 ejemplos dirigidos en ingles y aleman (correcciones, negaciones, listas frente a prosa, numeros, unidades y texto mixto), cada uno replicado dos veces junto con los datos originales. Esa fase uso LoRA de rango 16 durante una epoca con learning rate 3e-5.

Un detalle tecnico relevante es la cabeza MTP: el decoder principal esta ajustado, pero la cabeza de multi-token prediction se restaura desde el modelo base y requiere un runtime compatible para aprovechar la aceleracion. No se documenta el volumen total de tokens de preentrenamiento del modelo base ni el uso de RLHF o DPO en esta ficha. Los datos personales de entrenamiento no se incluyen en el repositorio.

## Capacidades

- Limpieza de transcripciones de voz a texto: puntuacion, mayusculas, eliminacion de muletillas y normalizacion de numeros y unidades.
- Resolucion de autocorrecciones habladas y negaciones, con mejor rendimiento cuando hay marcadores explicitos como "I mean".
- Conversion de enumeraciones dictadas en listas con guion.
- Salida estructurada en JSON con el campo `cleaned_text`.
- Dictado bilingue ingles-aleman y texto mixto entre ambos idiomas.
- Conservacion del vocabulario y el significado originales, sin reescritura libre.
- Aceleracion mediante decodificacion especulativa con la cabeza MTP (3 tokens de borrador) en runtimes compatibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio; el reconocimiento de voz se realiza en una etapa separada.

## Casos de uso

- Dictado personal en local: integrar el GGUF en LM Studio o MacParakeet para limpiar transcripciones antes de guardarlas en notas o documentos, con contexto de 8192 tokens suficiente para dictados largos.
- Documentacion tecnica dictada: normaliza numeros, unidades y enumeraciones, de modo que una explicacion hablada de pasos se convierte en una lista lista para pegar en un README.
- Flujos de trabajo bilingues: permite dictar en ingles con incisos en aleman (o al reves) manteniendo el idioma de cada fragmento, util en equipos con ambos idiomas.
- Pipeline de correo y mensajeria: el formato JSON con `cleaned_text` encaja en automatizaciones que reciben texto de un motor ASR y necesitan un campo limpio antes de enviarlo.
- Preprocesado de actas de reunion: limpia transcripciones de Parakeet antes de pasarlas a un modelo mayor de resumen, reduciendo ruido y muletillas en la entrada.
- Prototipado offline en Apple Silicon: con 2,78 GB en Q4_K_M cabe en un M2 Pro de 16 GB y permite pruebas sin conexion ni coste de API.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos internos o comerciales.

## Benchmarks y rendimiento

| Metrica (Apple M2 Pro, 16 GB, llama.cpp 2.51.0, MTP activo) | Resultado |
|---|---|
| Latencia mediana (formatter en caliente) | 1,72 s |
| Percentil 95 | 3,59 s |
| Peticiones por debajo de 2 s | 67 de 96 |
| Casos de lista larga (benchmark separado) | 8,56 s |

Las mediciones repiten tres veces los mismos 32 clips reales de Parakeet y cubren solo la API del formatter, excluyendo reconocimiento de voz, carga del modelo y pegado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 2,78 GB para el unico archivo GGUF Q4_K_M publicado.
- Cabe en GPU de consumo: si, con 4 GB o mas de memoria libre; probado en Apple M2 Pro con 16 GB de RAM unificada.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB (RTX 3060 en adelante); para lotes concurrentes, A100 o H100 no aportan ventaja significativa dado el tamano.
- Despliegue: LM Studio y MacParakeet son los entornos probados; al ser GGUF, es compatible con llama.cpp y potencialmente con Ollama, aunque no se documenta esta ultima.
- Configuracion recomendada: thinking desactivado, temperatura 0.2, contexto 8192, salida maxima 1536 tokens, MTP con 3 tokens de borrador y un solo slot de prediccion concurrente.
- Latencia: mediana de 1,72 s y p95 de 3,59 s en M2 Pro; el throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Parakeet-formatter | 4,33 B | 8192 (uso probado) | 1,72 s mediana (M2 Pro) | Apache 2.0 | GGUF Q4_K_M |
| Ministral-3-3B-Parakeet-formatter (v4 del mismo autor) | 3 B | no disponible | 0,37 s mediana (M2 Pro) | no disponible en la informacion | GGUF Q4_K_M, 2,00 GiB |
| Qwen/Qwen3.5-4B (modelo base) | 4,33 B | no disponible | no disponible | no disponible en la informacion | safetensors y otros formatos |

La comparativa con modelos de limpieza de dictado de otros autores no esta disponible en la informacion proporcionada. El propio autor senala que la v4 supera a este modelo en latencia (0,37 s frente a 1,10 s), tamano y ausencia de modo thinking, ademas de superar 32 de 32 comprobaciones de autocorreccion y negacion en ingles y aleman.

## Limitaciones y advertencias

- Las correcciones habladas cortas, como "Tuesday no Thursday", pueden interpretarse mal y alterar el significado; conviene revisar fechas, nombres, cantidades y negaciones.
- La evaluacion es pequena y personal: solo 2 de los 32 clips reales son en aleman, por lo que el rendimiento en aleman esta poco validado.
- Los ejemplos sinteticos de validacion sirvieron para seleccionar el checkpoint y no constituyen un conjunto de test independiente.
- El modelo solo limpia texto; no transcribe audio. Requiere un motor ASR previo como Parakeet.
- La aceleracion MTP exige un runtime compatible; sin ella, la latencia aumenta.
- El modo thinking debe desactivarse explicitamente en la configuracion probada; dejarlo activo puede degradar la latencia y el formato de salida.
- Riesgo de alucinacion o reescritura no controlada en entradas muy alejadas del dominio de dictado; el modelo esta ajustado para preservar el texto, pero no hay evaluacion fuera de ese dominio.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero los datos personales de entrenamiento no se distribuyen, lo que limita la reproducibilidad del ajuste.
- Existe una version v4 posterior del mismo autor que el propio modelo recomienda como sustituta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justusraw/Qwen3.5-4B-Parakeet-formatter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version v4 recomendada por el autor: https://huggingface.co/justusraw/Ministral-3-3B-Parakeet-formatter
