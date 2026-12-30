# AlElG/ZONOS3-Small-MLX

## Resumen

ZONOS3-Small-MLX es un port independiente de inferencia en MLX para Apple Silicon del modelo de texto a voz ZONOS3-Small, desarrollado originalmente por Zyphra. El repositorio, publicado por AlElG, no introduce nuevo entrenamiento, fine-tuning ni recuantización: reempaqueta los cinco safetensors originales (40,31 GB en total) junto con el tokenizador y una implementación en Python que verifica los archivos, lee los expertos NVFP4 bajo demanda, cachea sus valores empaquetados y decodifica audio mono a 44,1 kHz.

El modelo resuelve la síntesis de voz en inglés de forma completamente local y sin conexión en hardware Apple, con soporte de generación con semilla, condicionamiento por referencia sintética, instrucciones de entrega (énfasis, pausas) y un kernel Metal opcional. Es relevante porque permite ejecutar un TTS de calidad de estudio sin endpoint alojado ni carga automática de Transformers, algo poco habitual en el ecosistema NVFP4.

La arquitectura subyacente de ZONOS3-Small no se detalla en la información proporcionada; el pipeline declarado es text-to-speech y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline text-to-speech; pesos NVFP4 con expertos y tensores densos en precisión mixta) |
| Parametros totales | No disponible (el checkpoint ocupa 40,31 GB en 5 safetensors) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en los expertos; precisión mixta en tensores densos |
| Idiomas soportados | Inglés (en) |
| Licencia | other (upstream-apache-2.0-and-separate-source-terms) |
| Formato de pesos | safetensors (5 archivos, 40,31 GB totales) + tokenizador |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de ZONOS3-Small. Los pesos se distribuyen como expertos en formato NVFP4 junto a tensores densos en precisión mixta, lo que sugiere un diseño con componentes de mezcla de expertos, aunque no se confirma en la información disponible. El runtime implementa lectura selectiva de expertos bajo demanda y caché de valores empaquetados; para el modo de manifiesto por lotes, la caché de carga útil de expertos es de 4 GiB, y el uso total de memoria unificada es superior.

No hubo entrenamiento, fine-tuning ni recuantización por parte del autor del port: se trata de una reimplementación independiente de inferencia sobre los pesos originales de Zyphra. El entorno validado es Apple M5 Max con 64 GiB de memoria unificada, macOS 27, CPython 3.14.3 y Apple MLX 0.33.0; otras versiones y máquinas no han sido validadas. El lanzador requiere `macOS sandbox-exec` y `zsh`, y solo el proceso hijo de inferencia está aislado contra red y escritura en disco.

## Capacidades

- Síntesis de voz en inglés a 44,1 kHz, audio mono, con salida en WAV más un sidecar JSON con texto, ajustes y transcripción de referencia.
- Generación con semilla (`--seed`) para reproducibilidad.
- Condicionamiento por voz de referencia: acepta un WAV sintético autorizado (`synthetic.wav`, PCM16 mono, 44,1 kHz, 1–12 segundos) con transcripción asociada.
- Instrucciones de entrega (`--instruction`) para modular énfasis y pausas.
- Procesamiento por lotes mediante manifiesto JSON con texto, semilla y nombres de salida únicos (sesión persistente).
- Segmentación de textos largos en el modo `narration`, que divide el texto en segmentos completados (sin streaming de reproducción).
- Kernel Metal opcional con comprobación aritmética al arranque.
- Ejecución totalmente offline, sin endpoint alojado ni carga automática de Transformers.
- No se declaran capacidades de razonamiento, código, visión, tool calling ni agentes; el modelo es exclusivamente TTS.

## Casos de uso

- Narración local de artículos o documentación en inglés: el modo `narration` segmenta textos largos en fragmentos completados y genera un WAV por pasada, sin depender de servicios en la nube y manteniendo los datos en el equipo.
- Audiolibros y boletines con control de entrega: las instrucciones permiten marcar énfasis y pausas en pasajes concretos, útil para locuciones con estructura dramática o didáctica.
- Investigación en clonación sintética controlada: el condicionamiento por referencia sintética con transcripción permite estudiar variabilidad de hablante y prosodia usando únicamente voces sintéticas declaradas.
- Evaluación comparativa de implementaciones (benchmark tipo Bard-100): el manifiesto JSON con pares fijados de texto, semilla y voz permite repetir experimentos y comparar implementaciones con el mismo material.
- Generación por lotes de avisos y mensajes pregrabados: el modo `benchmark` con manifiesto procesa múltiples entradas en una sola sesión, reutilizando la caché de expertos de 4 GiB para evitar recargas.
- Integración en pipelines de desarrollo para Apple Silicon: el script `zonos` y el sandbox de red permiten ejecutar la síntesis en un entorno aislado dentro de flujos de CI o de preproducción local.
- Reproducción determinista de audio para pruebas de regresión: las semillas fijas y el sidecar JSON con ajustes hacen viable comparar versiones y detectar cambios en la salida.

## Benchmarks y rendimiento

La model card incluye una evaluación exploratoria denominada Bard-100: 100 pasajes de 33 obras de teatro, 200 primeras tomas por implementación, con texto, semilla y voz sintética fijados y una dirección aplicada a una de las tomas. La puntuación principal promedia la fracción de apariciones de palabras solicitadas oídas como enfatizadas; la "entrega completa" exige guion intacto y todos los énfasis y pausas objetivo.

| Ejecuciones separadas | Énfasis sin nota | Con nota | Entrega completa con nota | Segundos de generación por segundo de audio |
|---|---:|---:|---:|---:|
| MLX independiente, local-dot-v1 | 72,5 % | 75,5 % | 53/100 | 2,73 |
| Prototipo NVFP4 archivado | 75,2 % | 70,3 % | 49/100 | 0,51 |

La ejecución independiente mejoró 3,0 puntos porcentuales con dirección (intervalo bootstrap por clúster de obra del 95 %: −3,8 a +9,9). Su respuesta estimada a la dirección superó a la del prototipo archivado en 7,8 puntos (−1,8 a +18,0). Ambos intervalos incluyen cero. La ejecución independiente tardó 48 min 50 s frente a 9 min 03 s, excluyendo arranque, transcripción y juicio.

Un único juez automático, GPT-6.3 Astra High, evaluó cada toma con condición y etiquetas de modelo ocultas; no hubo validación humana. Las ejecuciones fueron separadas, con representaciones de pesos e interfaces de juicio distintas (suscripción frente a API), por lo que no permiten establecer superioridad de una implementación. Los resultados archivados corresponden a un prototipo anterior, no a la rama actual de MLX Audio. No se incluyen grabaciones individuales, juicios ni prompts del benchmark.

No se han publicado resultados de benchmarks de calidad TTS estándar (MOS, WER) en la información disponible.

## Requisitos de hardware

- Entorno validado: Apple M5 Max con 64 GiB de memoria unificada, macOS 27, CPython 14.3/3.14.3-específico y MLX 0.33.0; otras máquinas y versiones no han sido validadas.
- Repositorio de 40,3 GB de pesos en disco, además de los dos wheels de MLX (`mlx` y `mlx-metal` 0.33.0 para arm64).
- Caché de carga útil de expertos de 4 GiB en el modo de manifiesto por lotes; el uso total de memoria unificada es superior.
- El arranque calcula el hash SHA-256 completo del archivo de expertos, por lo que el primer arranque tiene latencia elevada antes de la primera salida.
- Latencia y rendimiento estimados: 2,73 s de generación por segundo de audio en la ejecución independiente (Bard-100); el prototipo archivado registró 0,51 s por segundo de audio.
- Despliegue: solo mediante el runtime proporcionado (script `zonos`, submódulos `source/prepare_runtime.py`); no hay soporte de vLLM, llama.cpp, Ollama, TGI ni carga automática de Transformers.
- No cabe en GPUs consumer x86: el flujo depende de MLX y Metal en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Small-MLX | Port MLX de TTS | No disponible (40,31 GB en safetensors) | No disponible | other (upstream Apache 2.0 + términos separados) | Hugging Face, solo Apple Silicon |
| Zyphra/ZONOS3-Small | Modelo base TTS | No disponible | No disponible | No disponible | No disponible en esta ficha |
| Prototipo NVFP4 archivado | Prototipo de inferencia TTS | No disponible | No disponible | No disponible | No disponible |
| Conversión comunitaria `mlx-community/ZO…` | Conversión MLX (referenciada) | No disponible | No disponible | No disponible | Hugging Face (referencia truncada) |

La información disponible no permite comparar parámetros, contexto ni rendimiento con otras familias de TTS; únicamente se documenta la comparación interna entre la implementación MLX independiente y el prototipo NVFP4 archivado.

## Limitaciones y advertencias

- Licencia `other` con nombre `upstream-apache-2.0-and-separate-source-terms`: Apache 2.0 del modelo base más términos separados del port; es obligatorio revisar el archivo NOTICE antes de cualquier uso comercial.
- Idioma único: inglés. Pronunciación, precisión del guion y consistencia del hablante pueden variar, según la propia model card.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un TTS en inglés, la cobertura de acentos y variantes dialectales no está garantizada.
- Riesgo de alucinación en sentido de audio: el texto puede pronunciarse de forma distinta a la esperada, con omisiones o alteraciones del guion; la métrica de entrega completa (53/100) indica que cerca de la mitad de las tomas no cumplen todos los requisitos.
- No se incluyen voces en el repositorio. Cualquier referencia debe ser sintética y declararse como tal con `--synthetic`; se desaconsejan la suplantación, el engaño y el uso no autorizado de voces.
- El repositorio no autentica confianza: las sumas de comprobación internas detectan discrepancias, pero no validan un repositorio en el que no se confíe. Hay que revisar el código y verificar la release antes de ejecutarlo.
- El sandbox solo cubre al proceso hijo de inferencia contra red y escritura; el supervisor local lee entradas y escribe salidas, por lo que el directorio `zonos3/` debe mantenerse privado y no resincronizarse a un repositorio público.
- La evaluación Bard-100 tiene intervalos de confianza que incluyen cero, un solo juez automático y ninguna validación humana: no debe interpretarse como evidencia de superioridad.
- El tiempo de generación es 2,73 s por segundo de audio en la implementación independiente, lo que limita el uso en tiempo real.
- Validado únicamente en Apple M5 Max con 64 GiB, macOS 27, CPython 3.14.3 y MLX 0.33.0; el launcher exige `sandbox-exec` y `zsh`, lo que restringe el despliegue a macOS.

## Enlaces

- Hugging Face: https://huggingface.co/AlElG/ZONOS3-Small-MLX
- Aviso de licencia (NOTICE): https://huggingface.co/AlElG/ZONOS3-Small-MLX/blob/main/NOTICE
- Modelo base: Zyphra/ZONOS3-Small (en Hugging Face; sin URL completa en la información proporcionada)
- PR original de MLX Audio #1360: https://github.com/Neywa-Labs/mlx-audio/pull/1360
- Perfil del autor del PR original: https://github.com/cguldogan
- Archivos de referencia del repositorio: `inputs.json`, `SHA256SUMS` (rutas relativas en el repositorio)
- Conversión comunitaria mencionada: https://huggingface.co/mlx-community/ZO… (referencia truncada en la model card)
