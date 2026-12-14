# AEmotionStudio/pocket-tts-models

## Resumen

Pocket TTS es un sistema de síntesis de voz (text-to-speech) desarrollado por Kyutai, distribuido originalmente en el repositorio `kyutai/pocket-tts-without-voice-cloning`. El repositorio analizado, `AEmotionStudio/pocket-tts-models`, es un espejo (mirror) verbatim de los checkpoints por idioma que utiliza la aplicación MAESTRO, sin conversión ni modificación de los archivos: cada fichero es byte-idéntico al original y verificado por hash. Su propósito es ofrecer una fuente estable y autocontenida para el descargador integrado de MAESTRO.

El modelo está diseñado para inferencia en CPU y generación en streaming, con variantes multilingües para inglés, francés, alemán, español, italiano, portugués y neerlandés. La variante principal en inglés tiene 100M parámetros, e incluye versiones reducidas de 18,2M, 6,9M y 1,9M parámetros, además de un ajuste fino orientado a reducir la tasa de error de palabras (WER). Cada checkpoint se acompaña de su tokenizador y de 26 o 27 embeddings de voz predefinidas según la generación.

Es relevante ahora porque Kyutai mantiene los checkpoints con capacidad de clonación de voz tras un acceso restringido con acuerdo de uso prohibido, mientras que esta release sin clonación permite usar las voces predefinidas sin gating. El espejo respeta esa separación: los tensores `mimi.encoder*` están a cero, de modo que soporta las voces predefinidas pero no puede clonar voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con tokenizador Mimi; detalles no especificados en la información proporcionada) |
| Parametros totales | 100M (inglés por defecto); variantes de 18,2M, 6,9M y 1,9M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, de, es, it, pt, nl |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de text-to-speech con tokenizador Mimi y que los tensores del codificador Mimi (`mimi.encoder*`) aparecen a cero en esta release sin clonación. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El ajuste fino `english_2026-10_wer_rl` sugiere una optimización mediante aprendizaje por refuerzo orientada a reducir la tasa de error de palabras, aunque el procedimiento exacto no se describe en la model card.

La innovación destacable es la orientación a inferencia en CPU y generación en streaming, junto con la separación explícita entre checkpoints con y sin capacidad de clonación de voz. Kyutai reentrena los checkpoints en el mismo directorio, por lo que el espejo organiza cada generación en rutas inmutables: `v4/languages/` requiere pocket-tts ≥ 4.0.1 y `languages/` (congelado) requiere pocket-tts 3.0.x. No deben mezclarse generaciones.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas: inglés, francés, alemán, español, italiano, portugués y neerlandés.
- Generación en streaming, adecuada para respuestas de voz de baja latencia.
- Inferencia en CPU, sin necesidad de GPU.
- Uso de 26 o 27 embeddings de voz predefinidas según la generación del checkpoint.
- Variantes de tamaño reducido (18,2M, 6,9M y 1,9M parámetros) para entornos con recursos limitados.
- Ajuste fino específico para menor WER en inglés.
- No soporta clonación de voz en esta release (tensores del codificador Mimi a cero).
- No se documentan tool calling, capacidades de agente, visión ni audio de entrada.

## Casos de uso

- Lectura de artículos y documentos: el modelo convierte texto en voz en CPU, lo que permite integrarlo en aplicaciones de lectura sin depender de GPU ni de servicios externos.
- Asistentes de voz embebidos: su generación en streaming y su ejecución en CPU lo hacen adecuado para dispositivos con recursos limitados que necesitan respuestas habladas de baja latencia.
- Accesibilidad: narración de interfaces y contenido para usuarios con discapacidad visual, con voces predefinidas en varios idiomas europeos.
- Localización de contenido multimedia: generación de pistas de voz en inglés, francés, alemán, español, italiano, portugués y neerlandés a partir de un mismo texto.
- Prototipado de aplicaciones TTS: las variantes de 18,2M, 6,9M y 1,9M parámetros permiten experimentar con menor coste computacional antes de pasar a la variante de 100M.
- Integración en aplicaciones de escritorio como MAESTRO: el espejo ofrece una fuente estable y autocontenida para el descargador integrado, con rutas inmutables por generación.
- Sistemas de anuncios o notificaciones habladas: la inferencia en CPU facilita el despliegue en servidores sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar diseñado para CPU, no requiere VRAM para su funcionamiento básico; el tamaño del repositorio completo es de 6,7 GB, aunque cada checkpoint individual es mucho menor.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con suficiente memoria para el checkpoint elegido, aunque no se documentan requisitos concretos.
- Opciones de despliegue: librería `pocket-tts` (versión ≥ 4.0.1 para checkpoints `v4/`, versión 3.0.x para `languages/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, la familia Pocket TTS de Kyutai se posiciona frente a otros sistemas TTS por su ejecución en CPU y streaming, pero no se aportan cifras que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket TTS (este espejo) | 100M / 18,2M / 6,9M / 1,9M | no disponible | 7 | CC BY 4.0 | Hugging Face (sin gating) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No soporta clonación de voz: los tensores `mimi.encoder*` están a cero, por lo que solo funcionan las voces predefinidas.
- Dos voces (`cosette`, derivada de Expresso CC BY-NC 4.0, y `jean`, derivada de EARS CC BY-NC 4.0) proceden de datasets no comerciales; para uso comercial se recomienda emplear las demás voces.
- Uso prohibido según el upstream: suplantación o clonación de voz sin consentimiento explícito y lícito, desinformación o engaño, y generación de contenido ilícito, dañino, difamatorio, abusivo, discriminatorio o invasivo de la privacidad.
- No deben mezclarse generaciones: un checkpoint `v4/` requiere pocket-tts ≥ 4.0.1 y uno de `languages/` requiere 3.0.x.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Limitaciones de contexto e idioma: no se especifican longitudes máximas de texto ni calidad relativa por idioma.
- La licencia CC BY 4.0 exige atribución a Kyutai y a los autores del modelo.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AEmotionStudio/pocket-tts-models
- Repositorio upstream sin clonación: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Repositorio upstream con clonación (gated): https://huggingface.co/kyutai/pocket-tts
- Código: https://github.com/kyutai-labs/pocket-tts
- Paper: https://arxiv.org/abs/2509.06926
- Informe técnico: https://kyutai.org/blog/2026-01-13-pocket-tts
- Catálogo de voces: https://huggingface.co/kyutai/tts-voices
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
