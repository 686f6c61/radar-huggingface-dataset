# Lucasgitguy-co/cohere-transcribe-2x2-nano-MLX

## Resumen

cohere-transcribe-2x2-nano-MLX es una compilación cuantizada a 8 bits del modelo de reconocimiento automático de voz Lucasgitguy-co/cohere-transcribe-2x2-nano, derivado a su vez de Cohere Transcribe 2 Nano. El autor original (Lucasgitguy-co) amplió el modelo base de Cohere, que cubre 14 idiomas, añadiendo galés y suajili, hasta un total de 16 idiomas. Esta versión MLX está pensada específicamente para Macs con Apple silicon y se distribuye como safetensors de 8 bits con un tamaño de repositorio de 0,6 GB.

El modelo tiene 456 millones de parámetros y conserva las capacidades de la versión original: marcas de tiempo a nivel de palabra, detección de idioma y los modos clean y verbatim. Es un modelo de reconocimiento de voz ligero orientado a ejecución local en portátiles y equipos de escritorio, no a servidores de gran escala.

Su relevancia ahora es doble: por un lado, demuestra que es viable añadir idiomas de bajos recursos (galés, suajili) a un ASR comercial cerrado mediante fine-tuning parcial sobre datos de Common Voice y FLEURS; por otro, la ruta de cuantización (safetensors, GGUF y MLX) facilita el despliegue en hardware heterogéneo sin depender de infraestructura de nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ASR basado en Cohere Transcribe 2 Nano; detalles internos no especificados) |
| Parametros totales | 456 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el proyecto padre ofrece tambien F16 y Q8_0 en GGUF |
| Idiomas soportados | 16: ar, cy, de, el, en, es, fr, it, ja, ko, nl, pl, pt, sw, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 8-bit) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base de Cohere ni la del derivado en la información disponible. Se sabe que el modelo base Cohere Transcribe 2 Nano tiene 456 millones de parámetros y que admite marcas de tiempo a nivel de palabra y detección de idioma. El derivado 2x2 Nano se entrenó a partir de ese modelo congelando las cabezas de temporización de palabras y las estadísticas de batch-norm, mientras que el resto de los pesos se reentrenó parcialmente.

El entrenamiento se realizó durante 14 293 pasos, en aproximadamente 4,8 horas sobre dos tarjetas T4 en Kaggle. Los datos consistieron en 24 395 clips de galés (Common Voice 17 y FLEURS), 102 438 clips de suajili (Common Voice 17 y FLEURS) y 15 243 clips de los idiomas originales procedentes de YODAS, transcritos con Cohere Transcribe 2 (2B), cuyas probabilidades de palabra también se usaron como objetivo de entrenamiento. Los pesos finales son un 70% entrenados y un 30% originales. El conjunto de test de Common Voice se excluyó del entrenamiento y la selección de versión se hizo con clips de validación.

Una innovación técnica destacable es el proceso de evaluación y selección de la mezcla: el autor cambió la regla de selección tras detectar que la primera regla, que mantenía las lenguas originales dentro del 3% de error del modelo original, perdía casi todo el galés aprendido. También se documenta que aproximadamente el 45% de los pesos de Nano están cerca de 0,0, un dato que puede ser relevante para quien planifique cuantizaciones más agresivas.

## Capacidades

- Transcripción automática de voz en 16 idiomas, incluidos galés y suajili añadidos por el autor sobre los 14 originales de Cohere.
- Marcas de tiempo a nivel de palabra (opción `--words` en el script de uso).
- Detección automática de idioma (heredada del modelo original).
- Modos clean y verbatim: `--clean` elimina muletillas y disfluencias en la transcripción.
- Reconocimiento de habla multilingüe orientado a grabaciones de Common Voice y FLEURS, con atención especial a lenguas de bajos recursos.
- Integración con mlx-audio para ejecución local en Apple silicon.

## Casos de uso

- Transcripción local en Mac: periodistas, investigadores o estudiantes pueden transcribir entrevistas, clases o notas de voz sin enviar audio a servidores externos, usando el script `mac_transcribe.py` con soporte de galés y suajili que añade el autor.
- Archivado y búsqueda de material en galés o suajili: instituciones con corpus audiovisuales en estas lenguas pueden generar transcripciones de primer borrador para indexación; el autor advierte que el error sigue siendo alto (28% en galés, 17-24% en suajili), suficiente para búsqueda pero no para subtítulos sin revisión.
- Prototipado de pipelines de subtitulado: las marcas de tiempo a nivel de palabra permiten generar borradores de subtítulos en ventanas de 5 ms de precisión relativa frente al original, que luego se revisan manualmente.
- Transcripción multilingüe de reuniones y entrevistas en entornos de desarrollo: al cubrir 16 idiomas con un solo modelo de 456 M, se reduce el coste de mantener modelos separados por idioma.
- Investigación en ASR de bajos recursos: el modelo sirve como línea base reproducible (con datos y receta de entrenamiento documentados) para futuros fine-tunings en otras lenguas.
- Aplicaciones de accesibilidad offline en portátiles: la ventana de memoria de 1,9 GB en MLX permite ejecutar transcripción en un MacBook Air M4 sin GPU discreta, algo útil para herramientas de dictado o lectura asistida en entornos sin conectividad.

## Benchmarks y rendimiento

El autor publica tasas de error de palabra (WER, %) para galés y suajili, y CER para japonés, coreano y chino. Se muestran los resultados comparando con el modelo base de Cohere y las versiones previas Rumble:

| Prueba | Nano original | Rumble 2.1 | Rumble 2.2 | Rumble 2.3 | 2x2 Nano |
|---|---:|---:|---:|---:|---:|
| Gales, FLEURS | 103.7 | 38.2 | 36.4 | 33.4 | **28.2** |
| Gales, Common Voice | 106.3 | 56.0 | 38.3 | 34.0 | **28.5** |
| Suajili, FLEURS | 93.7 | 26.6 | 28.4 | 30.8 | **16.9** |
| Suajili, Common Voice | 111.1 | 47.5 | 42.6 | 44.8 | **23.8** |

Para los 14 idiomas originales (300 clips de FLEURS por idioma):

| Idioma | Nano original | 2x2 Nano | Cambio | Veredicto |
|---|---:|---:|---:|---|
| Arabe | 11.1 | 11.3 | -0.4 a +0.6 | sin cambio claro |
| Chino | 9.2 | 9.6 | -0.1 a +0.8 | sin cambio claro |
| Neerlandes | 5.6 | 6.0 | +0.1 a +0.8 | peor |
| Ingles | 4.8 | 5.0 | -0.0 a +0.5 | sin cambio claro |
| Frances | 4.8 | 4.9 | -0.3 a +0.5 | sin cambio claro |
| Aleman | 4.0 | 4.3 | -0.1 a +0.7 | sin cambio claro |
| Griego | 8.0 | 8.5 | -0.0 a +0.9 | sin cambio claro |
| Italiano | 2.1 | 2.2 | -0.1 a +0.4 | sin cambio claro |
| Japones | 4.2 | 4.3 | -0.3 a +0.5 | sin cambio claro |
| Coreano | 5.1 | 4.9 | -0.4 a -0.0 | mejor |
| Polaco | 6.1 | 6.8 | +0.1 a +1.3 | peor |
| Portugues | 3.9 | 4.3 | +0.2 a +0.7 | peor |
| Espanol | 3.3 | 3.5 | -0.2 a +0.4 | sin cambio claro |
| Vietnamita | 5.2 | 5.5 | +0.1 a +0.7 | peor |

En 200 clips de Common Voice por idioma, el deterioro es mayor: neerlandés de 2,9 a 4,9; vietnamita de 8,6 a 11,6; polaco de 6,8 a 7,9; griego de 14,2 a 14,9.

Comparativa entre builds (en MacBook Air M4, 20 clips de FLEURS por idioma):

| Build | Gales | Suajili | Neerlandes | Ingles | Polaco | Griego | Velocidad | Memoria |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Safetensors fp32 | 24.0 | 15.3 | 6.0 | 6.4 | 5.6 | 8.0 | 20x | 4.1 GB |
| GGUF F16 | 24.2 | 14.9 | 6.0 | 6.4 | 5.6 | 8.0 | 31x | 1.5 GB |
| GGUF Q8_0 | 23.8 | 14.9 | 6.0 | 6.4 | 5.1 | 8.0 | 34x | 1.5 GB |
| MLX 8-bit | 24.4 | 16.1 | 6.2 | 6.4 | 5.6 | 8.2 | 41x | 1.9 GB |

La velocidad se expresa en segundos de audio procesados por segundo de cómputo. El autor indica que GGUF y MLX intercambiaron posiciones entre ejecuciones, por lo que deben considerarse igual de rápidos en Mac.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma directa; el autor reporta un pico de memoria del proceso de 1,9 GB para el build MLX 8-bit en MacBook Air M4, medido sin contar memoria de GPU discreta.
- GPU recomendadas: Macs con Apple silicon (la build MLX está pensada para ellos; el autor ha probado en MacBook Air M4). Para otras plataformas, las builds GGUF de 0,53 GB (Q8_0) y 0,94 GB (F16) cubren Windows, Linux y Mac.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple silicon; para GPUs discretas de consumo (RTX 3060/4070, etc.) las cifras no están publicadas, pero el tamaño de pesos (0,56 GB en MLX) sugiere que cabe sin problema en tarjetas con 2-4 GB de VRAM, siempre y cuando se use la build correspondiente.
- Opciones de despliegue: mlx-audio (vía `pip install git+https://github.com/Blaizzy/mlx-audio`, requiriendo el script `mac_transcribe.py`), llama.cpp u otras herramientas compatibles con GGUF para los builds alternativos, y `transformers` para la build de safetensors.
- Latencia y throughput: en MacBook Air M4, 41x en tiempo real (segundos de audio por segundo de cómputo) para el build MLX 8-bit con 20 clips de FLEURS por idioma. No hay cifras publicadas para GPU discretas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| cohere-transcribe-2x2-nano-MLX | 456 M | 16 (incluye cy, sw) | apache-2.0 | safetensors MLX 8-bit; GGUF y safetensors fp32 en los repos hermanos |
| Cohere/cohere-transcribe-2.0-nano | 456 M | 14 | apache-2.0 (segun el modelo base) | Modelo oficial de Cohere |
| Whisper (familia, version pequena) | ~244 M (small) / 769 M (medium) | ~99 | MIT | safetensors, GGUF, amplio ecosistema |
| Rumble 2.3 | no disponible | no disponible | no disponible | repositorios del mismo autor, orientados a gales y suajili |

El autor recomienda usar el modelo oficial de Cohere si solo se necesitan los 14 idiomas originales, ya que 2x2 Nano degrada ligeramente cuatro de ellos. Frente a Whisper, este modelo ofrece mejor cobertura específica en galés y suajili según las pruebas del autor, pero con menor soporte de ecosistema y sin datos publicados de comparación directa.

## Limitaciones y advertencias

- Calidad insuficiente para subtítulos sin revisión humana: el WER en galés supera el 28% y en suajili oscila entre el 17% y el 24% según el conjunto de prueba. Es apto para búsqueda o primer borrador, no para publicación directa.
- Errores en números: el autor documenta al menos un caso donde "120" se transcribió como "170".
- Regresión en cuatro idiomas originales: neerlandés, polaco, portugués y vietnamita empeoran entre 0,4 y 0,7 puntos en FLEURS, y más aún en Common Voice (neerlandés de 2,9 a 4,9; vietnamita de 8,6 a 11,6).
- Sesgos: no se detallan sesgos demográficos ni por acento en la información disponible; el entrenamiento se apoya en Common Voice 17 y FLEURS, que tienen distribuciones de hablantes sesgadas hacia ciertos países y acentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia, pero el autor aclara que este modelo no ha sido fabricado, revisado ni soportado por Cohere; cualquier garantía de calidad recae sobre el usuario.
- Integración limitada: mlx-audio solo acepta los 14 idiomas originales; para usar galés y suajili es necesario el script `mac_transcribe.py` del autor, lo que añade una dependencia extra al pipeline.
- Caveat de producción: los pesos finales son un 70% entrenados y un 30% originales, lo que puede implicar comportamientos inesperados en idiomas originales y no está validado fuera de los conjuntos que publica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-MLX
- Modelo base (safetensors, transformers): https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano
- Build GGUF: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-GGUF
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Transcribe 2 (2B): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Script de transcripción: https://raw.githubusercontent.com/Gitguy268/cohere-transcribe-2x2-nano/main/mac_transcribe.py
- Modelos Rumble: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
