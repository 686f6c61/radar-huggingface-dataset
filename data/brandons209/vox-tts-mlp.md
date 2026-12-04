# brandons209/vox-tts-mlp

## Resumen

vox-tts-mlp es una colección de checkpoints de síntesis de voz (text-to-speech) afinados a partir de IndexTTS-2.5, el modelo de clonación de voz de IndexTeam. El autor, brandons209, ha entrenado ocho bundles independientes que reproducen las voces de otros tantos personajes de la serie My Little Pony: Friendship is Magic, pensados para integrarse con su servidor de inferencia vox-tts. Cada bundle incluye un checkpoint del módulo GPT (el encargado de modelar los tokens semánticos del habla) y otro del módulo s2mel (el vocoder que convierte esos tokens en audio).

El modelo no es un TTS generalista, sino un conjunto de adaptaciones de voz concreta sobre una base que ya soporta clonación zero-shot. Su interés es acotado: sirve como ejemplo reproducible de fine-tuning de IndexTTS-2.5, como material docente para pipelines de TTS y como base para experimentar con el servidor vox-tts. No está pensado para producción comercial ni para clonación de personas reales, y de hecho la propia model card restringe su uso a fines educativos y de investigación.

El repo ocupa 16,3 GB y contiene pesos en formato .pth (PyTorch), no safetensors ni GGUF. La licencia es la bilibili Model Use License Agreement, heredada del modelo base, con restricciones de uso y umbrales específicos para grandes operadores. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas sobre IndexTTS-2.5: módulo GPT autorregresivo para tokens semánticos + vocoder s2mel |
| Parametros totales | no disponible (cada checkpoint GPT pesa 1,55 GB y cada s2mel 394 MB; el total depende de los pesos base de IndexTTS-2.5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en .pth sin cuantizar) |
| Idiomas soportados | en (inglés) |
| Licencia | bilibili-model-use-license (Model Use License Agreement de bilibili) |
| Formato de pesos | .pth (PyTorch); requiere los pesos base de IndexTTS-2.5 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de IndexTTS-2.5, un sistema TTS de dos etapas. La primera etapa es un transformer autorregresivo tipo GPT que genera tokens semánticos a partir del texto y de una referencia de voz; la segunda es s2mel, un vocoder basado en mel-espectrograma que sintetiza la forma de onda final. El fine-tuning se ha hecho por separado para cada personaje: se entrenan el GPT y el s2mel de forma independiente, con números de época y step distintos por bundle (por ejemplo, pinkie_idx_v2 usa gpt_e03_s1125 y s2mel_e28_s6524, mientras que trixie_idx_v1 llega a gpt_e22_s2200 y s2mel_e60_s5500).

Los datos de entrenamiento proceden del dataset pony-speech del Pony Preservation Project, alojado en Hugging Face, que contiene audio extraído de la serie. No se especifican en la información disponible el número de horas, la composición exacta del corpus ni si hubo etapas de RLHF o DPO; el autor remite a docs/training.md del repositorio vox-tts para los detalles del proceso. No se documentan innovaciones técnicas adicionales más allá del propio esquema de fine-tuning por personaje sobre la base IndexTTS-2.5.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Clonación de voz zero-shot heredada de IndexTTS-2.5, usando clips de referencia.
- Ocho voces diferenciadas: Applejack, Fluttershy, Pinkie Pie, Rainbow Dash, Rarity, Starlight Glimmer, Trixie y Twilight Sparkle.
- Carga modular: cada bundle se compone de un checkpoint GPT y uno s2mel que se superponen a los pesos base.
- Integración con el servidor vox-tts para servir los modelos mediante `vox-serve fetch`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking.

## Casos de uso

- Investigación en clonación de voz: permite reproducir el pipeline completo de fine-tuning de IndexTTS-2.5 sobre un corpus acotado y comparar el efecto de distintos hiperparámetros (épocas y steps) entre bundles.
- Docencia y divulgación sobre TTS: los ocho bundles sirven para demostrar cómo un modelo base se adapta a voces concretas y cómo se sirve con vox-tts.
- Desarrollo y pruebas de servidores de inferencia: el repo vox-tts incluye servidor y documentación, y estos checkpoints permiten validar el flujo de carga de pesos GPT y s2mel sin depender de modelos propietarios.
- Generación de audio para prototipos de videojuegos o mods no comerciales: las voces pueden usarse en demos internas siempre que se respete la licencia y la restricción de no comercialidad.
- Evaluación comparativa de vocoders: al compartir la misma base, los pares GPT/s2mel permiten aislar el impacto del vocoder frente al del modelo autorregresivo en la calidad final.
- Experimentos de personalización de voz: el esquema de bundles independientes sirve de plantilla para añadir nuevas voces sobre IndexTTS-2.5.
- Análisis de robustez y sesgos en TTS: útil para estudiar cómo se comporta un modelo afinado con pocos datos y un dominio muy específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, los pesos base de IndexTTS-2.5 más un bundle (1,55 GB GPT + 394 MB s2mel) requieren cargar varios GB en memoria; el repo completo son 16,3 GB en disco.
- GPU recomendadas: no disponible. Por el tamaño de los checkpoints, una GPU consumer con 8-12 GB de VRAM es plausible para un solo bundle, pero no hay cifras confirmadas.
- Cabe en GPU consumer: probablemente sí para un bundle individual, sin datos oficiales de VRAM pico.
- Opciones de despliegue: servidor vox-tts del propio autor (`vox-serve fetch`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| vox-tts-mlp | no disponible (8 bundles GPT+s2mel) | no disponible | en | bilibili-model-use-license | .pth |
| IndexTTS-2.5 (base) | no disponible | no disponible | no disponible | bilibili-model-use-license | no disponible |
| XTTS-v2 (Coqui) | no disponible | no disponible | multilingüe | CPML (no comercial) | .pth / safetensors |
| Bark (Suno) | no disponible | no disponible | multilingüe | MIT | .pt |

La comparación con XTTS-v2 y Bark es orientativa por categoría (TTS con clonación de voz); no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido: la licencia bilibili Model Use License Agreement incluye restricciones de uso (sección 4) y umbrales para grandes operadores (sección 2.2); es obligatorio revisarla antes de cualquier despliegue.
- Prohibición explícita de uso comercial y de suplantación: la model card indica que las voces no deben usarse para engañar, suplantar a personas reales ni con fines comerciales.
- Riesgo legal por propiedad intelectual: las voces imitan personajes de My Little Pony, marcas y derechos de Hasbro, Inc.; el proyecto no está afiliado ni respaldado por Hasbro.
- Idioma limitado: solo inglés declarado; no hay garantías de calidad en otros idiomas.
- Sesgos y alucinaciones de audio: no documentados, pero al ser un fine-tuning con datos de una única serie, es esperable una baja generalización fuera del dominio.
- Sin datos de benchmarks ni de VRAM: la evaluación de calidad y el dimensionamiento de hardware deben hacerse empíricamente.
- Formato .pth: requiere cargar los pesos base de IndexTTS-2.5 por separado; no es un modelo autónomo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandons209/vox-tts-mlp
- Repositorio vox-tts (servidor, docs y código de entrenamiento): https://github.com/brandons209/vox-tts
- Documentación de entrenamiento: https://github.com/brandons209/vox-tts/blob/main/docs/training.md
- Manifiestos y clips de referencia: https://github.com/brandons209/vox-tts/tree/main/models
- Licencia: https://huggingface.co/brandons209/vox-tts-mlp/blob/main/LICENSE-INDEXTTS
- Modelo base IndexTTS-2.5: https://huggingface.co/IndexTeam/IndexTTS-2.5
- Dataset pony-speech: https://huggingface.co/datasets/synthbot/pony-speech
