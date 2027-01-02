# AlElG/ZONOS3-Small-MLX

## Resumen

ZONOS3-Small-MLX es un port independiente de inferencia para Apple Silicon del modelo de texto a voz ZONOS3-Small de Zyphra, publicado por el usuario AlElG en Hugging Face. El repositorio no contiene entrenamiento nuevo ni re-cuantización: empaqueta el checkpoint original (cinco ficheros safetensors más el tokenizador, 40,31 GB en total) junto con una implementación en Python sobre MLX que lee los expertos NVFP4 bajo demanda, cachea sus valores empaquetados y decodifica audio mono a 44,1 kHz.

El objetivo es ejecutar síntesis de voz en inglés de forma completamente local y sin conexión en hardware Apple, con control mediante semilla, condicionamiento con referencias sintéticas e instrucciones de entrega (énfasis, pausas). Incluye un kernel opcional en Metal y una ruta de procesado por lotes con caché de 4 GiB para los expertos.

Es relevante porque demuestra una vía de despliegue offline de un TTS de gran tamaño (checkpoint de 40,31 GB) en memoria unificada de Apple, fuera del ecosistema habitual de CUDA, aunque con validación restringida a un único entorno (Apple M5 Max, 64 GiB, macOS 27, CPython 3.14.3, MLX 0.33.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base Zyphra/ZONOS3-Small usa expertos NVFP4 y tensores densos en precisión mixta; no se detalla la topología completa) |
| Parámetros totales | No disponible (el checkpoint ocupa 40,31 GB en cinco safetensors) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 para expertos y precisión mixta para tensores densos (sin re-cuantización respecto al original) |
| Idiomas soportados | Inglés (en) |
| Licencia | other: upstream-apache-2.0-and-separate-source-terms (Apache 2.0 del upstream más términos propios del port) |
| Formato de pesos | safetensors (5 ficheros) con tokenizador incluido; runtime MLX (ruedas mlx y mlx-metal 0.33.0) |

## Arquitectura y entrenamiento

El modelo base es Zyphra/ZONOS3-Small, un sistema de texto a voz en inglés. El port de AlElG no modifica los pesos: conserva los expertos en NVFP4 y los tensores densos en precisión mixta del checkpoint original y añade una capa de inferencia en MLX que verifica los ficheros, carga selectivamente los expertos necesarios, cachea sus valores empaquetados y decodifica audio mono a 44,1 kHz. El repositorio incluye una implementación en Python con generación determinista por semilla, condicionamiento con referencia sintética, instrucciones de entrega y un kernel Metal opcional que realiza una comprobación aritmética al arranque.

No hubo entrenamiento, ajuste fino ni re-cuantización en este port. El fichero `inputs.json` fija la revisión del checkpoint original, longitudes en bytes y hashes. El modelo exige macOS con `sandbox-exec` y `zsh`; el proceso hijo de inferencia se aísla de red y de escrituras, y el arranque calcula el hash completo del fichero de expertos, lo que añade latencia antes de la primera salida. No se ofrece endpoint alojado ni carga automática mediante Transformers.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, con salida WAV mono a 44,1 kHz y fichero JSON complementario con texto, ajustes y transcripción de referencia.
- Generación determinista mediante semilla (`--seed`).
- Condicionamiento con voz de referencia sintética (`--reference`, `--synthetic`, `--transcript`), restringido a audio sintético declarado por el usuario; no se incluyen voces.
- Instrucciones de entrega (`--instruction`) para modular énfasis y pausas.
- Procesado por lotes con sesión persistente mediante manifiesto JSON (`benchmark --manifest`), con caché de expertos de 4 GiB.
- Ruta separada para textos largos (`source/speak narration`) que trocea el texto en segmentos completos; no hay streaming de reproducción.
- Kernel Metal opcional con comprobación aritmética de arranque.
- Uso completamente offline, sin red en el proceso de inferencia.

## Casos de uso

- Narración de artículos y documentación en inglés: la ruta `speak narration` divide el texto en segmentos completos y genera audio local sin depender de servicios en la nube, útil en entornos con requisitos de confidencialidad.
- Investigación en voces sintéticas: el condicionamiento con referencia sintética permite estudiar variabilidad de hablante y consistencia entre tomas manteniendo fijas semilla, texto y voz de referencia.
- Generación por lotes de material de evaluación: el modo manifiesto con caché de 4 GiB permite sintetizar cientos de pasajes con semillas y nombres de salida únicos, adecuado para construir conjuntos de prueba reproducibles.
- Control de prosodia en doblaje y audiolibros: las instrucciones de entrega permiten marcar énfasis y pausas en pasajes concretos, aunque la consistencia del hablante puede variar.
- Prototipado en estaciones de trabajo Apple: al ejecutarse sobre MLX y memoria unificada, permite desarrollar y validar pipelines de TTS en macOS sin GPU NVIDIA.
- Auditoría de reproducibilidad: los hashes de `inputs.json`, `SHA256SUMS` y la verificación de arranque permiten comprobar que los pesos y el runtime coinciden con la revisión fijada.
- Evaluación comparativa de implementaciones: el script de benchmark con manifiesto permite comparar tomas entre implementaciones con texto, semilla y voz fijados.

## Benchmarks y rendimiento

El autor publica una evaluación exploratoria propia, Bard-100, con 100 pasajes de 33 obras de teatro y 200 primeras tomas por implementación, juzgadas por un juez automático (GPT-6.3 Astra High) sin validación humana.

| Ejecuciones separadas | Énfasis sin nota | Con nota | Entrega completa con nota | Segundos de generación por segundo de audio |
|---|---:|---:|---:|---:|
| MLX independiente, local-dot-v1 | 72,5 % | 75,5 % | 53/100 | 2,73 |
| Prototipo NVFP4 archivado | 75,2 % | 70,3 % | 49/100 | 0,51 |

La mejora del run independiente con instrucción fue de 3,0 puntos porcentuales (intervalo bootstrap por clúster de obra del 95 %: −3,8 a +9,9) y su respuesta a la instrucción superó al run archivado en 7,8 puntos (−1,8 a +18,0). Ambos intervalos incluyen cero. El run independiente tardó 48 min 50 s frente a 9 min 03 s, excluyendo arranque, transcripción y evaluación. No se incluyen grabaciones individuales, juicios ni prompts del benchmark. El autor advierte que estas observaciones no permiten establecer superioridad de una implementación sobre otra. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entorno validado: Apple M5 Max con 64 GiB de memoria unificada, macOS 27, CPython 3.14.3 y Apple MLX 0.33.0; otras versiones y máquinas no han sido validadas.
- Checkpoint de 40,31 GB en disco; el arranque hashea el fichero completo de expertos, por lo que la primera salida tarda.
- Caché de expertos de 4 GiB en la ruta de benchmark por lotes; el uso total de memoria unificada es superior.
- Solo Apple Silicon: no hay soporte CUDA ni despliegue en GPU NVIDIA; no cabe en GPU de consumo convencionales por el formato MLX.
- Opciones de despliegue: ejecución local con `zsh -f source/zonos speak` o `benchmark`, ruedas fijadas `mlx==0.33.0` y `mlx-metal==0.33.0` extraídas por `source/prepare_runtime.py`; no se proporciona vLLM, llama.cpp, Ollama, TGI ni endpoint alojado.
- Latencia y rendimiento: 2,73 segundos de generación por segundo de audio en el run independiente local-dot-v1 frente a 0,51 en el prototipo archivado, según la evaluación Bard-100 del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZONOS3-Small-MLX (AlElG) | Port MLX de TTS | No disponible (checkpoint 40,31 GB) | No disponible | Bard-100: 72,5 % énfasis sin nota, 75,5 % con nota, 53/100 entrega completa | other (Apache 2.0 upstream + términos propios) | Hugging Face, 6 descargas, 1 like |
| Zyphra/ZONOS3-Small | TTS original | No disponible | No disponible | No disponible | Apache 2.0 (upstream) | Hugging Face (referenciado como modelo base) |
| Prototipo NVFP4 archivado (revisión c302cc2) | Prototipo de inferencia | No disponible | No disponible | Bard-100: 75,2 % énfasis sin nota, 70,3 % con nota, 49/100 entrega completa | No disponible | No publicado como modelo |
| MLX Audio PR #1360 (Neywa-Labs) | Implementación MLX Audio | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub |

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe declarado.
- Solo Apple Silicon y un entorno validado (M5 Max, macOS 27, CPython 3.14.3, MLX 0.33.0); el lanzador exige `sandbox-exec` y `zsh`.
- La pronunciación, la precisión del guion y la consistencia del hablante pueden variar según el autor.
- La evaluación Bard-100 la realizó un único juez automático sin validación humana, con intervalos de confianza que incluyen cero; los resultados no son concluyentes.
- Riesgo de uso indebido de la voz: el autor prohíbe la suplantación, el engaño y el uso no autorizado de voces, y exige declarar que el audio es generado.
- El flag `--synthetic` es una declaración del usuario; no se incluyen voces y no hay verificación automática de que la referencia sea sintética.
- El directorio de salida debe mantenerse privado y no resincronizarse a un repositorio público.
- La licencia es `other` con términos propios del port además de la Apache 2.0 del upstream; es necesario revisar `NOTICE` antes de uso comercial.
- Las sumas de verificación internas detectan discrepancias, pero no autentican un repositorio en el que no se confíe.
- No hay streaming de reproducción y el arranque verifica el fichero de expertos completo, lo que penaliza la latencia de la primera generación.
- El kernel Metal realiza una comprobación aritmética de arranque; si falla, debe omitirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlElG/ZONOS3-Small-MLX
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Small
- Términos de licencia: https://huggingface.co/AlElG/ZONOS3-Small-MLX/blob/main/NOTICE
- PR original de MLX Audio: https://github.com/Neywa-Labs/mlx-audio/pull/1360
- Perfil del colaborador cguldogan: https://github.com/cguldogan
- Perfil del colaborador lucasnewman: https://github.com/lucasnewman
