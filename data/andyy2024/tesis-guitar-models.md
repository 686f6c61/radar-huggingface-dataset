# andyy2024/tesis-guitar-models

## Resumen

`andyy2024/tesis-guitar-models` es una colección de pesos entrenados para la tesis de grado *Modelado de las interacciones acústicas en la guitarra mediante aprendizaje profundo*. No se trata de un modelo de lenguaje, sino de un conjunto de sintetizadores de audio específicos para guitarra: 25 redes de control DDSP (Differentiable Digital Signal Processing) que reciben MIDI por cuerda y generan parámetros de síntesis, más 15 refinadores neuronales derivados de BigVGAN-v2 a 44 kHz que posprocesan la salida DDSP.

El objetivo del trabajo es modelar explícitamente las interacciones acústicas del instrumento (cuerpo, acoplamiento simpático entre cuerdas, inarmonicidad, transitorio del plectro y supervisión de pastilla/hexafónico) y compararlas contra el baseline DDSP-guitar. Los experimentos se organizan en bloques (E2 comparación principal, E3 ablaciones, E4 entrenamiento adversarial, E5 pérdida en baja frecuencia, E6 modelos temporales, E7 refinadores).

Es relevante para investigadores en síntesis musical neuronal y para desarrolladores que quieran reproducir o extender un pipeline DDSP + vocoder aplicado a un instrumento polifónico concreta. El repositorio ocupa 17,9 GB y no incluye código de carga ni demos públicas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDSP (redes de control) + refinadores BigVGAN-v2 (generador neuronal 44 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio instrumental) |
| Licencia | CC BY 4.0 (pesos propios); checkpoint PANNs espejado conserva licencia MIT |
| Formato de pesos | PyTorch Lightning `.ckpt` (DDSP), `.pt` (refinadores), `.npz` (estadísticas mel), `.pth` (PANNs) |

## Arquitectura y entrenamiento

La parte DDSP sigue el paradigma de síntesis diferenciable: una red de control transforma MIDI por cuerda en parámetros de síntesis (frecuencias, amplitudes armónicas, ruido, envolventes), que un sintetizador DSP determinista convierte en audio. Sobre esa base se añaden módulos que modelan interacciones acústicas explícitas: respuesta de cuerpo, acoplamiento simpático entre cuerdas, inarmonicidad, transitorio del plectro y supervisión de pastilla o señal hexafónica. Los 25 checkpoints cubren las variantes E2–E6, incluyendo modelos temporales con atención y LSTM causal.

Los refinadores (E7) parten de BigVGAN-v2 a 44 kHz y 128 bandas mel con factor de upsampling 512, fine-tuneados sobre la salida DDSP para mejorar la calidad perceptual. Se distinguen rutas: mel (a), difusión/flow-matching (b), fuente (c), residual (r) y residual-mel (rm), además de variantes entrenadas sobre la salida del baseline (`_base`). Todo el entrenamiento se realiza sobre el split de entrenamiento de GuitarSet v1.1. La selección de checkpoints se hace por validación KAD (usando embeddings Wavegram-LogMel CNN14 de PANNs y CLAP-music) y, en algunos runs, también por FAD. No se detalla en la información disponible el número de tokens, horas de audio ni la composición exacta del dataset más allá de GuitarSet.

## Capacidades

- Síntesis de audio de guitarra polifónica a partir de MIDI por cuerda.
- Modelado de interacciones acústicas: cuerpo, acoplamiento simpático, inarmonicidad y transitorio de pulsación.
- Supervisión de pastilla y señal hexafónica para separar fuentes por cuerda.
- Refinamiento neuronal de audio DDSP mediante generadores BigVGAN-v2 a 44 kHz.
- Rutas alternativas de refinamiento: mel, difusión/flow-matching, fuente y residual.
- Evaluación perceptual automática mediante KAD (PANNs CNN14 + CLAP-music) y FAD.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio instrumental.

## Casos de uso

- Síntesis de guitarra para producción musical: dado un MIDI por cuerda, generar audio realista usando el sintetizador DDSP y el refinador seleccionado, útil para maquetas y prototipos.
- Investigación en síntesis neuronal: reproducir las ablaciones E3–E6 para estudiar el impacto de cada interacción acústica sobre métricas KAD y FAD.
- Evaluación de vocoders: usar los refinadores E7 como banco de pruebas para comparar rutas mel, difusión y residual sobre una misma señal DDSP.
- Generación de datos aumentados: sintetizar variaciones de interpretación a partir de MIDI existente para entrenar modelos de transcripción o separación de cuerdas.
- Educación musical y análisis: renderizar pasajes con control explícito de parámetros físicos (inarmonicidad, acoplamiento) para estudiar su efecto perceptual.
- Benchmarking de métricas perceptuales: emplear los embeddings KAD cacheados (`kad_emb/`) para recalcular tablas sin re-renderizar, como referencia en trabajos de evaluación de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen tablas KAD y FAD calculadas durante la tesis y que los embeddings están cacheados para recalcularlas, pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de cada red DDSP y del generador BigVGAN-v2 a 44 kHz.
- GPU recomendadas: no disponible; por el uso de BigVGAN-v2 a 44 kHz se espera que una GPU con al menos 8–16 GB resulte adecuada, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio de 17,9 GB incluye 25 checkpoints DDSP y 15 refinadores, por lo que conviene cargar solo el run necesario.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a modelos de audio). El código de carga está en el repositorio del proyecto, pendiente de publicación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|
| andyy2024/tesis-guitar-models | DDSP + refinadores BigVGAN-v2 | Audio 44 kHz (refinadores) | CC BY 4.0 | Pesos en HF, código pendiente |
| erl-j/ddsp-guitar-unified | DDSP baseline para guitarra | Audio DDSP | Apache-2.0 (código) | Público en HF |
| nvidia/bigvgan_v2_44khz_128band_512x | Vocoder neuronal | Audio 44 kHz | MIT | Público en HF |
| DDSP original (Engel et al.) | Síntesis diferenciable genérica | Audio | Apache-2.0 | Público en GitHub |

La comparación se limita a la categoría (síntesis de audio); no se dispone de métricas numéricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de audio instrumental: no procesa texto ni mantiene conversaciones; no debe evaluarse con benchmarks de lenguaje.
- Entrenado únicamente sobre GuitarSet: probable sesgo hacia el estilo, la técnica y las condiciones de grabación de ese dataset.
- Sin código de carga publicado en el momento de la consulta: la reproducibilidad depende del repositorio del proyecto, aún no liberado.
- Riesgo de artefactos y alucinaciones acústicas: los refinadores generativos pueden introducir contenido espectral no presente en la entrada MIDI.
- Checkpoints seleccionados por KAD/FAD, no por juicio humano: la calidad perceptual subjetiva puede diferir de las métricas.
- El repositorio incluye un checkpoint PANNs espejado con licencia MIT propia; su uso debe respetar esa licencia, no la CC BY 4.0 de los pesos del autor.
- Uso comercial permitido por CC BY 4.0 con atribución, pero conviene verificar las licencias de GuitarSet y BigVGAN-v2 en productos derivados.
- Sin garantías de soporte ni mantenimiento; descargas y likes nulos en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/andyy2024/tesis-guitar-models
- GuitarSet v1.1 (Zenodo 3371780): https://zenodo.org/record/3371780
- Baseline DDSP-guitar: https://huggingface.co/erl-j/ddsp-guitar-unified
- BigVGAN-v2 44 kHz: https://huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x
- Código BigVGAN (commit 7d2b4545): https://github.com/NVIDIA/BigVGAN
- PANNs (Kong et al. 2020): https://github.com/qiuqiangkong/audioset_tagging_cnn
- LAION-CLAP music: https://huggingface.co/lukewys/laion_clap
