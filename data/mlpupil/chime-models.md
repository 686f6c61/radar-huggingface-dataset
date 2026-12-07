# mlpupil/chime-models

## Resumen

Chime Models es un repositorio de checkpoints de entrenamiento, adaptadores LoRA y corpus sinteticos bilingues (chino-ingles) para Chime, un motor de entrada de texto (IME) de pinyin chino y dictado por voz que funciona integramente en local sobre macOS (Apple Silicon, MLX Metal) e iOS (CoreML / Neural Engine). El autor del repositorio es mlpupil y el proyecto de aplicacion subyacente es tyrchen/chime, publicado bajo licencia Apache-2.0.

El repositorio no contiene un unico modelo generativo de proposito general, sino una coleccion de artefactos especializados: cabezas de prediccion de teclado y autocompletado, estudiantes compactos destilados para iOS, checkpoints de reconocimiento automatico del habla (ASR) bilingue derivados de Qwen3-ASR, adaptadores LoRA de reescritura y reparacion de voz, y datasets sinteticos de entrenamiento y evaluacion. La mayoria de los componentes se construyen mediante destilacion de conocimiento a partir de modelos docentes Qwen3 y Qwen4 (incluido Qwen4-35B-A3B-FP8), con tamanos que van desde cabezas de 1 capa hasta estudiantes de 4, 6 y 8 capas.

La relevancia actual del repositorio radica en su enfoque de privacidad y ejecucion offline: todo el procesamiento (prediccion de pinyin, desambiguacion de homofonos, dictado y correccion) ocurre en el dispositivo, sin enviar pulsaciones ni audio a servidores. El repositorio almacena los pesos en precision completa (FP16/BF16) para reproducibilidad; los paquetes cuantizados listos para instalar (MLX 4-bit/8-bit) se distribuyen por separado en GitHub Releases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con destilacion de conocimiento; cabezas especializadas (SNLM de 12 capas, draft head EAGLE de 1 capa, estudiantes compactos de 4/6/8 capas) y adaptadores LoRA sobre Qwen3/Qwen4 |
| Parametros totales | No disponible (varia por checkpoint; el repositorio completo ocupa 19,8 GB) |
| Parametros activos | No disponible (los docentes incluyen Qwen4-35B-A3B-FP8, MoE con 35B totales y 3B activos, pero no se especifica el tamano de cada estudiante) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16/BF16 en este repositorio; los bundles de runtime se distribuyen en MLX 4-bit y 8-bit en GitHub Releases |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, MLX, CoreML |

## Arquitectura y entrenamiento

El repositorio agrupa varias familias de modelos con propositos distintos. En `tier1/` se encuentran checkpoints de teclado de vocabulario compacto `BI-12L` (12 capas, FP16), una cabeza de borrador para autocompletado fantasma basada en EAGLE de 1 capa, una cabeza de puntuacion inteligente y LoRA de rescate de pulsaciones. En `keyboard/` aparecen checkpoints de ranking semantico y listwise del mismo tipo `BI-12L`, junto con pares contrastivos de pinyin identico generados con Qwen4-35B-A3B-FP8. La carpeta `ios/` contiene estudiantes bilingues compactos de 4, 6 y 8 capas destilados para inferencia en CoreML y Neural Engine.

La parte de voz (`voice/`) incluye checkpoints ASR offline bilingues derivados por destilacion de Qwen3-ASR-0.6B y Pro-1.7B, con LoRA sobre el codificador acustico, un detector de actividad de voz (VAD) Mel causal de 83 KB y borradores de audio. La carpeta `rewrite/` contiene LoRA unificados de reparacion de voz, normalizacion de texto inversa (ITN) y reescritura de texto seleccionado sobre Qwen3-1.7B con rango 16. El entrenamiento combina destilacion de conocimiento desde docentes Qwen3 y Qwen4 con datos sinteticos: pares DPO contrastivos simetricos (9.844 pares) para desambiguacion de homofonos exactos en chino, homofonos tecnicos chino-ingles y glosas de radicales, ademas de corpus de reparacion oral, comandos hablados y ITN tecnico destilados de Qwen3-14B.

## Capacidades

- Prediccion y autocompletado de teclado para IME de pinyin chino, con ranking semantico y listwise de candidatos.
- Desambiguacion de homofonos exactos en chino y de homofonos tecnicos entre chino e ingles.
- Deteccion de puntuacion contextual (cabeza SmartPunct) y rescate de pulsaciones erroneas.
- Reconocimiento automatico del habla (ASR) bilingue offline con VAD causal Mel.
- Dictado por voz con reparacion oral de errores (self-repair) y comandos hablados como reemplazo o cancelacion entre turnos.
- Normalizacion de texto inversa (ITN) para convertir numeros y expresiones habladas a formato escrito.
- Reescritura de texto seleccionado mediante LoRA sobre Qwen3-1.7B.
- Capacidades multilingues limitadas a chino e ingles.
- Ejecucion en dispositivo: MLX Metal en macOS Apple Silicon y CoreML/ANE en iOS.

## Casos de uso

- IME de pinyin en macOS: el checkpoint `BI-12L` predice y ordena candidatos a partir de la secuencia de pulsaciones, usando ranking semantico para priorizar frases coherentes con el contexto de la frase en curso.
- Autocompletado fantasma en editores: la cabeza EAGLE de 1 capa genera sugerencias de continuacion de bajo coste computacional que se muestran mientras el usuario escribe, sin bloquear la interfaz.
- Dictado por voz offline en iOS: los estudiantes de 4/6/8 capas destilados se ejecutan en CoreML/ANE para transcribir audio bilingue sin conexion, manteniendo el audio en el dispositivo.
- Correccion de dictado en produccion: los LoRA de `rewrite/` detectan y reparan errores de reconocimiento oral y aplican ITN, convirtiendo expresiones habladas en texto escrito normalizado antes de insertarlo.
- Desambiguacion de homofonos en entradas tecnicas: los pares DPO y el corpus de homofonos chino-ingles permiten resolver terminos tecnicos que suenan igual pero se escriben distinto, reduciendo errores en documentacion bilingue.
- Segmentacion de audio en pipelines de voz: el VAD Mel causal de 83 KB separa voz de silencio con coste minimo, adecuado para activar el ASR solo cuando hay habla.
- Investigacion en destilacion: los datasets sinteticos y los checkpoints docentes permiten reproducir el entrenamiento de estudiantes compactos para otros idiomas o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 19,8 GB en precision FP16/BF16; no esta pensado para inferencia directa sino como material de entrenamiento y reproduccion.
- Para uso en produccion se deben usar los bundles cuantizados MLX 4-bit/8-bit de GitHub Releases, cuyo consumo de VRAM/RAM no se especifica en la informacion disponible.
- macOS: requiere Apple Silicon con soporte Metal (MLX); no se indican modelos de chip concretos.
- iOS: requiere dispositivos con Neural Engine para los estudiantes CoreML.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el stack previsto es MLX y CoreML.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chime Models (mlpupil) | Coleccion de cabezas IME/ASR y LoRA destilados | No disponible por checkpoint | No disponible | Apache-2.0 | Hugging Face (pesos) y GitHub Releases (bundles) |
| Qwen3-ASR-0.6B | ASR docente | 0,6B | No disponible | No disponible en la informacion | Usado como docente en este repositorio |
| Qwen3-1.7B | Modelo base para LoRA de reescritura | 1,7B | No disponible en la informacion | No disponible en la informacion | Usado como base en este repositorio |
| Qwen4-35B-A3B-FP8 | Docente MoE para sintesis de datos | 35B totales / 3B activos | No disponible en la informacion | Apache-2.0 (segun la model card) | Usado como docente en este repositorio |

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo unico ni una pipeline declarada; es una coleccion de artefactos de entrenamiento y evaluacion.
- Los idiomas cubiertos son exclusivamente chino e ingles; no hay soporte documentado para castellano.
- Los pesos estan en FP16/BF16 y no estan cuantizados para inferencia directa; requieren conversion o el uso de los bundles de GitHub Releases.
- No se han publicado benchmarks ni metricas de calidad en la informacion disponible, por lo que el rendimiento real no puede verificarse.
- Los datasets son sinteticos o derivados de benchmarks publicos; la model card afirma que no incluyen datos privados, pero la calidad de los datos sinteticos puede introducir sesgos del docente Qwen3/Qwen4.
- Riesgo de alucinacion en las tareas de reescritura y desambiguacion no cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos docentes y del repositorio tyrchen/chime antes de redistribuir derivados.
- El soporte esta ligado a plataformas Apple (MLX, CoreML); no se documenta compatibilidad con CUDA ni con GPUs de otros fabricantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlpupil/chime-models
- Proyecto Chime en GitHub: https://github.com/tyrchen/chime
- Bundles cuantizados y instaladores (GitHub Releases): https://github.com/tyrchen/chime/releases
