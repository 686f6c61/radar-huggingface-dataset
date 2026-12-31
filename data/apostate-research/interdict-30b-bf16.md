# Apostate-Research/Interdict-30B-BF16

## Resumen

Interdict-30B-BF16 es un checkpoint de investigación derivado de Meta Muse Glimmer 1.5 30B, publicado por Apostate-Research. Se trata de una ablación que aplica seis ediciones de rango uno (rank-one) sobre las proyecciones descendentes de los bloques 31, 35, 39, 43, 47 y 51 del modelo base, con el objetivo experimental de reducir el comportamiento de rechazo injustificado (over-refusal). El resultado es un modelo multimodal de 29.776.626.688 parámetros en precisión BF16, con pesos completos autocontenidos (12 shards, tokenizador, plantilla de chat y configuración del procesador) y pipeline `image-text-to-text`.

El modelo es relevante no por una mejora demostrada, sino por su valor metodológico: el propio autor declara explícitamente que el experimento no logró demostrar una reducción de rechazos, y publica los pesos para que terceros inspeccionen el resultado, contrasten la hipótesis y modifiquen la edición. La verificación independiente confirma que solo cambiaron seis de los 1.436 tensores indexados; los otros 1.430 coinciden byte a byte con el modelo base.

Se distribuye bajo licencia Apache 2.0 y está orientado a ejecución local, sin adaptadores PEFT ni inferencia remota. El contexto máximo y los detalles de arquitectura del modelo base no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base multimodal Muse Glimmer 1.5 30B, pipeline image-text-to-text) |
| Parametros totales | 29.776.626.688 (BF16) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 publicado; existe una edición GGUF removible en Apostate-Research/Interdict-30B |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 59,55 GB en disco); tokens, chat template y config incluidos |

## Arquitectura y entrenamiento

Interdict-30B-BF16 no se entrena desde cero: parte de meta-models/Muse-Glimmer-1.5-30B y aplica una edición calculada a partir de seis registros ficticios, cada uno con tres respuestas suministradas. En la salida de cada uno de seis feed-forward de texto, el autor toma la diferencia entre un rechazo injustificado y una respuesta, le resta la componente paralela al contraste correspondiente a evidencia genuinamente ausente, y obtiene una dirección unitaria d. Con ella aplica una modificación de rango uno, −d(dᵀW), sobre la proyección descendente W en los bloques 31, 35, 39, 43, 47 y 51 (índices base cero).

La fusión se realiza en FP32 y el resultado se redondea a BF16. Una recarga independiente comparó los 1.436 tensores indexados frente al modelo base y la edición especificada: exactamente seis tensores cambiaron y 1.430 coincidieron byte a byte. Tras la recarga, las 202.048 puntuaciones de siguiente token resultaron finitas en un prefijo corto, y el token de mayor puntuación se mantuvo, aunque el redondeo alteró la huella completa de puntuaciones respecto a la ejecución sin fusionar. No se documenta el número de tokens de entrenamiento ni composición de dataset, porque el procedimiento no es un entrenamiento convencional sino una edición de pesos.

## Capacidades

- Generación de texto conversacional mediante plantilla de chat propia (turnos con separadores `<|message|>` y `<|eot|>`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), heredada del modelo base.
- Modo de razonamiento cuando se usa con `reasoning_effort="low"` y generación de hasta 512 tokens en el ejemplo del autor.
- Capacidad de responder preguntas con datos factuales de un contexto dado (el ejemplo de la cartelera ficticia responde "Tom" cuando es escritor y "UNKNOWN" cuando solo es revisor).
- Soporte de ejecución local sin adaptador ni cuenta (requiere descargar los 59,6 GB de repo).
- No se documenta tool calling, soporte de agentes ni capacidades de audio en la información disponible.

## Casos de uso

- Investigación sobre over-refusal: comparar las respuestas del checkpoint fusionado contra el modelo base en prompts controlados para medir el efecto real de la edición. El autor indica que la comprobación funcional seleccionó dos prompts tras conocer los resultados, por lo que este es el uso primario.
- Auditoría de fusión de pesos: verificar con `reload.json` e `interdict.json` que solo cambiaron seis tensores y que los 1.430 restantes coinciden byte a byte con Muse Glimmer 1.5 30B.
- Reproducción de la metodología de edición por dirección unitaria: reutilizar `merge.py` y `reload.py` del repositorio del autor para experimentar con otras direcciones, bloques o niveles de edición.
- Evaluación de seguridad y robustez idiomática en inglés: usar el checkpoint para detectar cambios colaterales en respuestas no relacionadas con el rechazo, tal como advierte el autor.
- Ejecución local en Linux CPU o GPU para prototipos sin conexión: descargar los pesos completos y ejecutar `AutoModelForImageTextToText` con BF16 y `trust_remote_code=False`.
- Punto de partida para desarrollos que necesiten un modelo multimodal de 30B en inglés con pesos completos y licencia Apache 2.0, asumiendo que hereda la base y solo difiere en seis tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos aportados son: 1.436 tensores indexados auditados con 6 modificados, 202.048 puntuaciones de siguiente token finitas, y un estudio separado de 80 respuestas con adaptador FP32 sobre dos bases cuantizadas (GSQ y Ora), donde el modelo stock no declinó explícitamente ninguna de las nueve solicitudes respondibles y la edición recuperó un hecho en GSQ y ninguno en Ora. El autor subraya que de esas puntuaciones no se deduce ningún rendimiento del checkpoint fusionado.

## Requisitos de hardware

- Inferencia en BF16 sin cuantizar: 59,55 GB de pesos en disco, más memoria adicional para runtime, activaciones y contexto.
- Memoria recomendada: GPU con al menos 80 GB de VRAM (A100 80GB, H100 80GB) para cargar los 29,8 B de parámetros en BF16.
- No cabe en GPU de consumo de 24 GB (RTX 4090) en BF16; requeriría cuantización, no incluida en este checkpoint.
- Existe una versión GGUF separada en Apostate-Research/Interdict-30B para runs cuantizados y una comparativa en el Space Apostate-Research/Interdict.
- Despliegue verificado: transformers con `AutoModelForImageTextToText` y `AutoTokenizer`, en Linux CPU con las versiones de requisitos del repositorio del autor. No se documentan vLLM, llama.cpp ni Ollama para el BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Interdict-30B-BF16 | 29.776.626.688 | No disponible | Apache 2.0 | Edición rank-one del modelo base; pese a la cautela del autor, solo cambian 6 tensores |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | No disponible | Modelo base original; el autor recomienda mantenerlo disponible |
| Apostate-Research/Interdict-30B | 30B | No disponible | No disponible | Edición removible en PEFT o GGUF, pensada para evitar una segunda descarga grande |

No se identifican otros modelos comparables de 30B multimodales dentro de la información proporcionada; cualquier comparativa adicional queda como no disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que el experimento no demostró una reducción de rechazos; no hay evaluación conductual completa del checkpoint fusionado.
- Riesgo de cambios colaterales: la edición puede alterar respuestas no relacionadas y empeorarlas, según la propia ficha.
- Las seis muestras de entrenamiento pueden enseñar formulaciones concretas y no establecen una causa universal de los rechazos.
- La comprobación funcional de dos prompts se hizo tras conocer los resultados del estudio principal, lo que introduce sesgo de selección; no es una evaluación ciega.
- La comparativa de 80 respuestas corresponde a un adaptador FP32 extraíble sobre bases cuantizadas, no al checkpoint BF16 fusionado; no admite extrapolación.
- No se cubrieron esfuerzo de razonamiento alto, NVFP4, imágenes, audio, conversaciones largas ni seguridad y capacidades generales.
- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Licencia Apache 2.0 para el checkpoint; existen USAGE_POLICY.md y NOTICE.md que deben revisarse antes de uso comercial o distribución.
- Al ser un derivado experimental de un modelo base de terceros, conviene consultar la ficha y términos del modelo original.
- No aplicar el adaptador Interdict sobre este checkpoint: se aplicaría la edición por segunda vez. Para revertir el cambio, volver al checkpoint original de Muse.

## Enlaces

- Hugging Face: https://huggingface.co/Apostate-Research/Interdict-30B-BF16
- Edición PEFT/GGUF removible: https://huggingface.co/Apostate-Research/Interdict-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión específica del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Estudio y código fuente: https://github.com/amiriteorg/apostate/tree/main/research/dissent/glimmer
- Auditoría de tensores: https://huggingface.co/Apostate-Research/Interdict-30B-BF16/blob/main/reload.json
- Digests de todos los ficheros: https://huggingface.co/Apostate-Research/Interdict-30B-BF16/blob/main/interdict.json
- Comparativa de runs GGUF: https://huggingface.co/spaces/Apostate-Research/Interdict
- Dataset de la comparativa: https://huggingface.co/datasets/Apostate-Research/Interdict
- Requirements de ejecución: https://github.com/amiriteorg/apostate/blob/main/research/forge/requirements.txt
- Código de fusión: https://github.com/amiriteorg/apostate/blob/main/research/dissent/glimmer/merge.py
- Cálculo independiente: https://github.com/amiriteorg/apostate/blob/main/research/dissent/glimmer/reload.py
- Textos finales de la comprobación: https://huggingface.co/Apostate-Research/Interdict-30B-BF16/blob/main/chat.json
- Licencia: https://huggingface.co/Apostate-Research/Interdict-30B-BF16/blob/main/LICENSE
- Política de uso: https://huggingface.co/Apostate-Research/Interdict-30B-BF16/blob/main/USAGE_POLICY.md
- Aviso legal: https://huggingface.co/Apostate-Research/Interdict-30B-BF16/blob/main/NOTICE.md
- Inspiración metodológica (Heretic): https://github.com/p-e-w/heretic
