# moonbox-dev/stable-audio-3-small-sfx-MLX

## Resumen

Stable Audio 3 Small SFX MLX es una conversión comunitaria del modelo de generación de efectos de sonido Stable Audio 3 Small SFX de Stability AI, adaptada para ejecutarse en Apple Silicon mediante el framework MLX. El trabajo lo firma moonbox-dev y su objetivo es permitir la síntesis de audio a partir de descripciones textuales directamente en Macs con chip de la serie M, sin depender de PyTorch ni de GPUs de NVIDIA. El modelo genera audio estéreo a 44,1 kHz con una duración de hasta 120 segundos en tan solo 8 pasos de muestreo.

La arquitectura combina un transformer de difusión (DiT) de 0,46 mil millones de parámetros con un decodificador SAME-S que transforma los latentes en forma de onda, y un codificador de texto basado en la mitad encoder de T5Gemma b-b-ul2. El repositorio distribuye dos builds cuantizados (8 bits y 6 bits) con cuantización afín de grupo 64 aplicada a las capas de atención y feed-forward del DiT, mientras que el resto de componentes permanece en float16 o float32. El tamaño total del repositorio es de 1,7 GB.

La relevancia de esta ficha radica en que ofrece una vía práctica para generar efectos de sonido y ambientes en hardware de consumo de Apple, con métricas de fidelidad publicadas frente al modelo original en PyTorch. El build de 8 bits mantiene una similitud coseno de latentes superior a 0,999 y una puntuación CLAP de 0,954 a 0,999 respecto a fp16, lo que lo hace apto para producción; el build de 6 bits se marca explícitamente como experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) + decodificador SAME-S + codificador de texto T5Gemma b-b-ul2 (mitad encoder) |
| Parámetros totales | 0,46 mil millones (DiT); total del pipeline no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (duración de audio generado: hasta 120 segundos) |
| Tipos de cuantización | 8 bits y 6 bits (cuantización afín MLX, grupo 64) en atención y feed-forward del DiT; resto en float16/float32 |
| Idiomas soportados | No disponible |
| Licencia | stable-audio-community (licencia "other") |
| Formato de pesos | safetensors (MLX), más tokenizer.model y mlx_model.py |
| Frecuencia de muestreo | 44,1 kHz estéreo |
| Pasos de muestreo | 8 |
| Tamaño del repositorio | 1,7 GB |
| Librería | MLX |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro piezas diferenciadas. El núcleo generativo es un transformer de difusión de 0,46 mil millones de parámetros (`dit.safetensors`) cuyas capas de atención y feed-forward han sido cuantizadas de forma afín a 8 o 6 bits con tamaño de grupo 64, manteniendo el resto en float16. La decodificación de latentes a audio la realiza un decodificador SAME-S en float32 (`decoder.safetensors`), idéntico en ambas carpetas. La comprensión del prompt textual recae en la mitad encoder de T5Gemma b-b-ul2 en float16 junto con su vocabulario SentencePiece, y un cuarto componente (`conditioner.safetensors`) aporta el embedding de relleno del prompt y el embedder de segundos que controla la duración.

El runtime es un archivo único `mlx_model.py` de 40 kB que depende solo de mlx, numpy y sentencepiece, sin PyTorch. El código procede de `mlx-audio` (licencia MIT) y los pesos son la exportación MLX oficial de Stability AI (`stabilityai/stable-audio-3-optimized`), renombrados y, en el caso del transformer, cuantizados. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información disponible; el modelo base es un modelo de difusión para audio, no un LLM, por lo que esos parámetros no aplican de la misma forma.

## Capacidades

- Generación de efectos de sonido (SFX) a partir de descripciones textuales: lluvia, truenos, pasos, puertas, etc.
- Generación de ambientes y paisajes sonoros de hasta 120 segundos de duración.
- Salida de audio estéreo a 44,1 kHz, calidad apta para producción.
- Generación rápida en 8 pasos de muestreo.
- Control de duración mediante el embedder de segundos.
- Reproducibilidad mediante semilla (`seed`) en la llamada de generación.
- Ejecución nativa en Apple Silicon mediante MLX, sin PyTorch.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Diseño de sonido para videojuegos: generar efectos de sonido únicos (impactos, ambientes, UI) a partir de descripciones, iterando con semillas distintas para obtener variaciones sin salir del Mac de desarrollo.
- Postproducción de audio para vídeo: crear ambientes de fondo (lluvia, tráfico, bosque) de hasta dos minutos que encajen con la duración exacta de un plano, gracias al control del parámetro de segundos.
- Prototipado rápido de podcasts y audiolibros: insertar efectos y transiciones generados bajo demanda sin depender de librerías de samples.
- Pruebas de accesibilidad y UX sonora: generar avisos y feedback auditivo para interfaces en fases de diseño, con la ventaja de ejecutarse localmente y sin coste por llamada.
- Investigación en generación de audio: servir como baseline reproducible en MLX para comparar cuantizaciones (8 vs 6 bits) y medir impacto en latentes, log-mel, SNR y CLAP.
- Educación y demos: mostrar pipelines de difusión de audio en talleres sobre Apple Silicon, ya que el runtime es un único archivo Python con dependencias mínimas.
- Generación offline y privada: producir audio en entornos sin conexión o con requisitos de confidencialidad, al no requerir servicios en la nube.

## Benchmarks y rendimiento

Los datos publicados comparan cada build cuantizado con el modelo original en PyTorch sobre las mismas entradas. No son benchmarks estándar (MMLU, HumanEval, etc.), sino métricas de fidelidad de la conversión.

| Métrica | 8 bits | 6 bits (experimental) |
|---|---|---|
| Primer paso (diferencia) | 0,020-0,029 | 0,078-0,096 |
| Similitud coseno de latentes | >= 0,999 | 0,88-0,99 |
| Log-mel (dB) | 0,28-0,47 | 0,94-7,0 |
| SNR | 21-28 dB | No disponible |
| CLAP vs fp16 | 0,954-0,999 | 0,904-0,981 |
| Coincidencia de prompt | 0,48 (fp16: 0,46) | 0,47 |

El build de 6 bits se marca explícitamente como por debajo del umbral de calidad aceptable. No se han publicado resultados de benchmarks estándar de generación de audio (FAD, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (serie M1, M2, M3, M4 y posteriores) con MLX; no funciona en GPUs NVIDIA ni en CPU x86 sin adaptación.
- VRAM/unified memory estimada: el repositorio completo pesa 1,7 GB; el build de 8 bits ocupa aproximadamente 1,3 GB en disco (text encoder 563 MB + DiT 525 MB + decoder 218 MB + conditioner y tokenizer), por lo que cabe holgadamente en Macs con 8 GB de memoria unificada o más.
- El build de 6 bits reduce el DiT a 420 MB, con un ahorro marginal de memoria.
- Opciones de despliegue: runtime `mlx_model.py` incluido en el repositorio, con dependencias `mlx`, `numpy`, `sentencepiece` y `soundfile`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a audio).
- Latencia y throughput: no disponibles en la información proporcionada; el modelo genera en 8 pasos, lo que sugiere una inferencia rápida, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/duración | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| stable-audio-3-small-sfx-MLX (este) | 0,46 B (DiT) | 120 s audio | 8 y 6 bits | stable-audio-community | Apple Silicon (MLX) |
| stabilityai/stable-audio-3-small-sfx | 0,46 B (DiT) | 120 s audio | fp16 (original) | stable-audio-community | PyTorch (GPU/CPU) |
| stabilityai/stable-audio-3-optimized | No disponible | 120 s audio | Export MLX fp16 | stable-audio-community | Apple Silicon (MLX) |
| moonbox-dev/stable-audio-3-medium-MLX | No disponible (mayor) | No disponible | 8/6 bits | stable-audio-community | Apple Silicon (MLX) |

La comparativa con modelos de otras familias (AudioLDM, AudioGen, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El build de 6 bits está marcado como experimental y por debajo del umbral de calidad: no se recomienda para producción.
- Solo se han convertido los componentes listados; el resto del pipeline debe tomarse del repositorio original salvo que se indique lo contrario.
- Cada carpeta de precisión es un pipeline completo: no se deben mezclar archivos entre carpetas de distinta precisión.
- Licencia stable-audio-community: es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Riesgo de alucinación sonora: el modelo puede generar audio que no corresponde fielmente al prompt; la coincidencia de prompt medida es de 0,46-0,48, lo que indica margen de mejora.
- Idiomas soportados no documentados: el comportamiento con prompts en castellano u otros idiomas distintos del inglés no está verificado.
- Dependencia exclusiva de Apple Silicon: no es portable a otras plataformas sin reescribir el runtime.
- Sin datos publicados sobre sesgos, composición del dataset de entrenamiento ni evaluación de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/moonbox-dev/stable-audio-3-small-sfx-MLX
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-sfx
- Export MLX oficial: https://huggingface.co/stabilityai/stable-audio-3-optimized
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Modelo relacionado: https://huggingface.co/moonbox-dev/stable-audio-3-medium-MLX
- Paper referenciado (arXiv:2605.17991): https://arxiv.org/abs/2605.17991
