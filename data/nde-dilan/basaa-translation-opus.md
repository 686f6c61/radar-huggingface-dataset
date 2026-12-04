# nde-dilan/basaa-translation-opus

## Resumen

Basaa translation opus es un paquete de publicación experimental para la traducción desde basaa (Bàsàá, `bas`, Camerún) hacia francés e inglés. Lo publica el usuario nde-dilan bajo el paraguas de un "project baseline" y no introduce pesos nuevos: rehostea el checkpoint upstream `Helsinki-NLP/opus-mt-tc-bible-big-bnt-deu_eng_fra_por_spa` (commit `12fae154ff0cd7ef6c755b641b80dc01ff3d2f9a`), desarrollado por el Language Technology Research Group de la Universidad de Helsinki. El valor añadido del repositorio es el código de inferencia de referencia, los metadatos de reproducibilidad y una evaluación medida sobre basaa.

El modelo es un MarianMT de tipo encoder-decoder con 239.509.676 parámetros totales (FP32) y licencia Apache-2.0. No se declara una longitud de contexto explícita; el envoltorio de referencia segmenta la entrada por presupuesto de tokens y usa tramos de hasta 256 tokens de origen y hasta 384 tokens generados en la evaluación. Soporta tres idiomas (`bas`, `fr`, `en`) y se distribuye en safetensors para `transformers`.

Es relevante ahora porque cubre un par de lenguas de bajos recursos (basaa) con material de evaluación explícito y procedencia trazable, algo poco habitual. El autor advierte que es una release de investigación, que la validación por hablantes nativos está pendiente y que los resultados no acreditan preparación para producción ni despliegue en teléfono.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder, text2text-generation) |
| Parámetros totales | 239.509.676 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el wrapper segmenta por presupuesto de tokens; evaluación con tramos de origen de hasta 256 tokens y hasta 384 tokens generados) |
| Tipos de cuantización | no disponible (el repo contiene el checkpoint FP32; no se incluye artefacto cuantizado ni móvil) |
| Idiomas soportados | bas (basaa), fr (francés), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Se trata de un MarianMT estándar, la familia de modelos de traducción neuronal de Helsinki-NLP, con tokenizador `MarianTokenizer` y modelo `MarianMTModel`. El checkpoint upstream es un modelo multilingüe entrenado sobre corpus bíblicos de gran tamaño (`opus-mt-tc-bible-big-bnt-deu_eng_fra_por_spa`), en el que el basaa figura como una de las lenguas de origen y el inglés y el francés como lenguas de destino. Para forzar el destino en uso directo hay que anteponer `>>fra<<` o `>>eng<<` a la fuente.

El autor declara explícitamente que **no ha hecho fine-tuning**: los pesos son los upstream sin modificar. El repositorio añade código de inferencia de referencia, segmentación de entradas largas, conservación de separadores de línea e indentación, y metadatos de evaluación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el material de evaluación derivado de MT560 tiene una cobertura sustancial del dominio religioso.

## Capacidades

- Traducción de texto basaa a francés y de basaa a inglés, con selección explícita de destino (`fr`/`en`).
- Segmentación automática de entradas largas según presupuesto de tokens y conservación de separadores de línea e indentación (verificado en los 57 ejemplos multilínea de BOUQuET en cada destino).
- Uso directo con `MarianTokenizer` y `MarianMTModel` de `transformers`, sin código remoto ni `trust_remote_code=True`.
- Envoltorio de referencia (`basaa_translation.load_translator`) con API `translate(texto, destino)`.
- Error explícito si la generación alcanza el límite de tokens de salida.
- Capacidad multilingüe limitada a los tres idiomas declarados; no se documentan tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción de documentación religiosa y textos bíblicos del basaa al francés o al inglés: el checkpoint upstream se entrenó sobre corpus bíblicos, por lo que este dominio es el mejor alineado con sus datos y donde la terminología resulta más predecible.
- Investigación lingüística y documentación de lenguas de bajos recursos: el paquete incluye procedencia, hashes y métricas de evaluación, lo que permite reproducir experimentos y comparar variantes sobre basaa.
- Creación de un baseline para proyectos de traducción comunitaria: sirve como punto de partida medido (chrF++ y BLEU sobre MT560 y BOUQuET) antes de invertir en fine-tuning o en datos propios.
- Pre-traducción asistida por humanos en flujos de revisión: el wrapper conserva líneas e indentación, lo que facilita el trabajo por párrafos con revisores nativos que corrigen la salida.
- Prototipos de traducción basaa-francés en entornos de investigación con CPU: el checkpoint FP32 y la API de `transformers` permiten desplegar en local sin infraestructura GPU dedicada, aceptando la latencia de un MarianMT de ~240M parámetros.
- Evaluación comparativa de modelos de traducción para lenguas camerunesas: las métricas publicadas y los intervalos bootstrap permiten contrastar candidatos frente a este baseline en los mismos conjuntos.

## Benchmarks y rendimiento

Evaluación medida el 1 de diciembre de 2026 sobre el checkpoint sin modificar. La columna "v2" es un candidato experimental anterior del proyecto, no un benchmark oficial upstream.

| Cohorte | Destino | Ejemplos | chrF++ | BLEU | chrF++ v2 anterior |
|---|---|---:|---:|---:|---:|
| mt560_test | fr | 2517 | 45.39 | 24.86 | 38.79 |
| mt560_test | en | 2517 | 54.05 | 38.40 | 34.68 |
| bouquet_dev | fr | 120 | 30.55 | 6.25 | 26.24 |
| bouquet_dev | en | 120 | 30.22 | 7.37 | 25.46 |

Los cuatro intervalos bootstrap pareados al 95% para la mejora en chrF++ sobre v2 son positivos. La ejecución registró cero fallos de generación y cero salidas vacías. Configuración: 2 beams, sin muestreo, tramos de origen de hasta 256 tokens, hasta 384 tokens generados y segmentación por frases; intervalos con 1.000 remuestreos pareados. El autor advierte que son puntuaciones de solapamiento, no porcentajes de significado correctamente traducido, y que MT560 puede solaparse con los corpus de entrenamiento upstream, por lo que sus resultados son evidencia de regresión y no un test ciego certificado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1 GB solo para pesos (239,5M parámetros × 4 bytes), más memoria de activaciones y del tokenizador; cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos ~2-4 GB de VRAM para FP32; RTX 3060/4060 o superiores son suficientes. Para lotes grandes o evaluación masiva, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas actuales; también funciona en CPU (el autor verificó carga e inferencia en CPU en proceso limpio).
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer`, el wrapper `basaa_translation` del propio repo, y `snapshot_download` de `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni artefactos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| nde-dilan/basaa-translation-opus | 239,5M | no disponible | bas, fr, en | Apache-2.0 | Rehost de OPUS con evaluación basaa y wrapper propio |
| Helsinki-NLP/opus-mt-tc-bible-big-bnt-deu_eng_fra_por_spa | no disponible en la información | no disponible | bas, deu, eng, fra, por, spa | Apache-2.0 | Modelo upstream original del que proceden los pesos |
| Candidato v2 del proyecto (no publicado como repo independiente) | no disponible | no disponible | bas, fr, en | no disponible | Candidato experimental previo; peor chrF++ en las cuatro cohortes |

No se dispone de datos de otros modelos comparables de traducción basaa en la información proporcionada.

## Limitaciones y advertencias

- Release de investigación: el autor indica que persisten errores de significado, omisiones, información inventada y sesgo de dominio; la validación por hablantes nativos está pendiente.
- Los pesos no están fine-tuneados; cualquier mejora futura debe documentar el commit base, la procedencia de los datos y una validación separada.
- Sesgo de dominio religioso: el material de evaluación derivado de MT560 tiene una cobertura sustancial de ese dominio, lo que puede penalizar el rendimiento en otros registros.
- Riesgo de alucinación y de invención de contenido, especialmente fuera de los dominios vistos en entrenamiento.
- Los resultados de MT560 pueden solaparse con los corpus de entrenamiento upstream; no constituyen un test ciego certificado. BOUQuET dev es datos de desarrollo, no el split oficial de test.
- Las banderas de repetición de párrafo son diagnósticos sin calibrar, no tasas verificadas de bucles de generación.
- No se incluyen predicciones por ejemplo, identidades de revisores, ficheros privados, estados de optimizador ni checkpoints de entrenamiento.
- No hay artefacto cuantizado ni móvil; el rendimiento real con ruido de OCR y la calidad/latencia en teléfono físico siguen pendientes.
- Licencia Apache-2.0 heredada del upstream; se conserva el texto de licencia y la atribución en `LICENSE` y `provenance/`. Verificar la atribución al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nde-dilan/basaa-translation-opus
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-bnt-deu_eng_fra_por_spa
- Dataset BOUQuET: https://huggingface.co/datasets/facebook/bouquet
