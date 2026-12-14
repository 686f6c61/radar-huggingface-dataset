# davia1337/Fonlume-3-ASR-2B

## Resumen

Fonlume 3 ASR 2B es un adaptador LoRA experimental para reconocimiento automatico del habla (ASR) en portugues de Brasil e ingles estadounidense, construido sobre el modelo CohereLabs/cohere-transcribe-2.0. Lo desarrolla Davi Antonio de Oliveira, investigador independiente, y se publica bajo licencia Apache-2.0. El objetivo declarado era mejorar la conservacion de numeros y puntuacion en texto dictado, aunque la propia model card reconoce que el resultado no cumple esa expectativa.

El modelo no constituye un checkpoint completo: es un adaptador de rango 4 y alpha 8 que modifica unicamente las proyecciones query y value de la atencion cruzada del decodificador (ocho proyecciones en total), aplicado a fuerza 1.0 sobre el modelo base congelado. El paquete se distribuye en formato MLX para Apple Silicon y esta pensado para dictado local y sin conexion.

La relevancia es limitada y de caracter exploratorio: con 1.566 lecturas publicas de FLEURS, el adaptador empeoro ligeramente el portugues (+0,019 puntos de WER) y mejoro marginalmente el ingles (−0,041 puntos), con intervalos de confianza que en ingles incluyen el cero. El autor recomienda explicitamente mantener el modelo original como opcion por defecto para uso bilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer encoder-decoder (Cohere Transcribe 2) |
| Parametros totales | 131.072 parametros entrenables en el adaptador (FP32); el modelo base no se distribuye en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de 192 tokens por fragmento en la evaluacion BF16; 112 tokens en el CLI MLX local) |
| Tipos de cuantizacion | Conversion MLX de 6 bits para el CLI local; benchmark en BF16 |
| Idiomas soportados | Portugues de Brasil (pt), ingles estadounidense (en) |
| Licencia | Apache-2.0 (adaptador); FLEURS retiene CC BY 4.0 |
| Formato de pesos | adapter.safetensors (LoRA), conversion MLX de 6 bits para el modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Cohere Transcribe 2, un modelo encoder-decoder para ASR. La intervencion de Fonlume es minima: LoRA de rango 4 y alpha 8 sobre las proyecciones query y value de la atencion cruzada del decodificador, lo que produce un multiplicador de 2 sobre el residual. El modelo base permanece congelado y el adaptador no contiene pesos fundacionales ni grabaciones.

El entrenamiento uso Adam sobre 131.072 parametros en FP32, con 64 lotes de ocho ejemplos, tasa de aprendizaje 0,000125 y semilla 606. El conjunto de datos fueron 512 prompts distintos de entrenamiento de FLEURS, mitad por idioma, con un total de 96,85 minutos de audio publico. La seleccion favorecio ejemplos con numeros y conservo mayusculas y puntuacion originales; se excluyeron IDs, nombres de fichero y textos normalizados de desarrollo y test en ambos idiomas. La funcion de perdida pondera por igual la coincidencia con las predicciones limpias del modelo congelado y la prediccion de los objetivos escritos, con doble peso para digitos y puntuacion seleccionada. Se desconoce el solapamiento de hablantes y la exposicion durante el preentrenamiento del modelo base.

## Capacidades

- Transcripcion de voz a texto en portugues de Brasil e ingles estadounidense.
- Conservacion de mayusculas y puntuacion en el texto dictado.
- Deteccion de grupos de digitos y cadenas tipo ano de cuatro cifras (con limitaciones, ver benchmarks).
- Modo verbatim y modo con puntuacion, con idioma conocido de antemano.
- Ejecucion local sin conexion en Apple Silicon tras la primera descarga.
- Entrada de audio mono a 16 kHz en WAV de hasta 35 segundos por fragmento.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Dictado local en portugues de Brasil: el adaptador permite transcribir notas de voz en un Mac con Apple Silicon sin enviar audio a la nube, usando el CLI con `--language pt` sobre WAV mono de 16 kHz.
- Dictado en ingles estadounidense: con `--language en`, util para redactar correos o apuntes en un entorno sin conexion, aceptando la ligera mejora observada en WER (3,603 % frente a 3,644 %).
- Evaluacion de adaptadores LoRA para ASR: sirve como caso de estudio reproducible de como un adaptador de 131.072 parametros afecta marginalmente a un modelo grande, con scripts de reproduccion publicados.
- Investigacion sobre preservacion de numeros en transcripcion: aunque no mejoro el reconocimiento de digitos, el paquete incluye una metodologia de evaluacion por grupos de digitos que puede reutilizarse.
- Prototipado de pipelines de dictado en entornos offline: el flujo con `HF_HUB_OFFLINE=1` permite integrar la transcripcion en herramientas internas sin dependencia de red.
- Comparacion base vs adaptador: el flag `--base` permite ejecutar ambas variantes sobre el mismo audio para auditar diferencias antes de adoptar el adaptador en produccion.

## Benchmarks y rendimiento

Resultados sobre las particiones completas de test de FLEURS, con Cohere Transcribe 2 en BF16 sobre A100, decodificacion greedy, limite de 192 tokens por fragmento y modo verbatim con idioma conocido.

| Idioma | Clips | WER base | WER S6 | CER base | CER S6 | Ediciones de palabra (base a S6) |
|---|---:|---:|---:|---:|---:|---:|
| Portugues de Brasil | 919 | 2,897 % | 2,916 % | 1,275 % | 1,290 % | 622 a 626 |
| Ingles estadounidense | 647 | 3,644 % | 3,603 % | 1,666 % | 1,655 % | 531 a 525 |

Intervalos de confianza pareados al 95 % para el cambio en WER: +0,005 a +0,038 puntos porcentuales en portugues y −0,104 a +0,014 en ingles (este ultimo incluye el cero). En portugues no hubo grabaciones con menos errores de palabra y cuatro con mas; en ingles, siete con menos y dos con mas. Ambos sistemas coincidieron en todos los grupos de digitos en 153 de 187 grabaciones portuguesas y 106 de 122 inglesas con digitos; las cadenas tipo ano de cuatro cifras coincidieron en 62 de 63 y 43 de 43 respectivamente.

## Requisitos de hardware

- Inferencia pensada para Apple Silicon con Python 3.12 y `uv`; el CLI usa una conversion MLX de 6 bits del modelo base.
- No se documentan requisitos de VRAM ni de GPU CUDA para el adaptador; el benchmark BF16 se ejecuto en A100.
- No hay datos publicados sobre ejecucion en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue documentadas: CLI propio del proyecto (`fonlume.py`) con MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS pt | WER FLEURS en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fonlume 3 ASR 2B (S6) | Adaptador de 131.072 parametros sobre Cohere Transcribe 2 | 192 tokens por fragmento (BF16) | 2,916 % | 3,603 % | Apache-2.0 | Hugging Face, MLX |
| Cohere Transcribe 2 (base) | no disponible en la informacion | 192 tokens por fragmento (BF16) | 2,897 % | 3,644 % | no disponible en la informacion | Hugging Face |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos medidos es contra el propio modelo base. No se dispone de resultados de otros sistemas ASR en la informacion proporcionada.

## Limitaciones y advertencias

- El objetivo declarado (mejorar el reconocimiento de digitos) no se cumplio; el autor lo indica explicitamente.
- En portugues el adaptador empeora el WER y el CER de forma marginal pero consistente en la muestra evaluada.
- El intervalo de confianza del ingles incluye el cero, por lo que la mejora no es concluyente.
- El test mide habla leida del mismo dataset que los ejemplos de entrenamiento; aporta poca evidencia sobre reuniones, acentos no representados, silencio o dictado con ruido.
- Se desconoce el solapamiento de hablantes y la exposicion durante el preentrenamiento del modelo base.
- El CLI local usa una conversion MLX de 6 bits y un limite de 112 tokens, por lo que su salida puede diferir del benchmark BF16.
- El paquete no actualiza una aplicacion ya instalada.
- Riesgo de error en nombres, cantidades y compromisos: el autor recomienda verificar contra la grabacion.
- La licencia Apache-2.0 cubre solo el adaptador; FLEURS mantiene CC BY 4.0.
- Modelo experimental con cero descargas y cero likes en el momento de la consulta; no apto como opcion por defecto en produccion bilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-3-ASR-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion MLX de 6 bits: https://huggingface.co/mlx-community/cohere-transcribe-2.0-6bit
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio del proyecto: https://github.com/davi-1337/nexo-model
- Metodologia de evaluacion FLEURS: https://github.com/davi-1337/nexo-model/blob/74aa5e819d51bc634e14ceef179fc89039903970/lab/linux/cohere/FLEURS.md
- Reproduccion del entrenamiento S6: https://github.com/davi-1337/nexo-model/blob/74aa5e819d51bc634e14ceef179fc89039903970/lab/linux/cohere/S6.md
