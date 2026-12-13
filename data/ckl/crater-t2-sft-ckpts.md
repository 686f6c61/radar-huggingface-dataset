# CKL/crater-t2-sft-ckpts

## Resumen

Crater-t2-sft-ckpts es una colección de checkpoints de investigación publicada por el usuario CKL en Hugging Face. No se trata de un modelo entrenado para uso general, sino de los pesos intermedios de la etapa `T2_sft` de un linaje experimental denominado "Halo-competition", construido sobre el modelo base Ministral 3 3B Base 2512 de Mistral AI. El objetivo del experimento es entrenar a un modelo pequeño para jugar a Crater, un juego de artillería por turnos, mediante imitación de movimientos de un profesor (SFT) y, en etapas posteriores del linaje, autoaprendizaje con GRPO ambiental y una recompensa basada en el pago del juego.

El repositorio contiene únicamente pesos (weights only) organizados en carpetas `ckpt/step-NNNN/`, donde cada carpeta corresponde a un paso de optimizador guardado. La carpeta con el step más alto representa el modelo SFT final. No se publican estados de optimizador, logs, datos de entrenamiento ni elementos de evaluación, y el autor advierte explícitamente de que son checkpoints de investigación no ajustados para uso general.

La relevancia es por tanto acotada: sirve como material de reproducibilidad y estudio para quienes investigan SFT y aprendizaje por refuerzo en entornos de juego con modelos de 3B parámetros, no como un modelo listo para producción. El tamaño del repositorio (69,3 GB) refleja la acumulación de múltiples checkpoints completos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral 3 3B Base 2512; detalles no disponibles en la información proporcionada) |
| Parametros totales | 3B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Ministral 3 3B Base 2512 (revisión `6f9c4b12a95b139af68670a6713616b757923735`), un transformer decoder-only de 3B parámetros. Sobre él se aplica un proceso de ajuste supervisado (SFT) en el que el estudiante parte del modelo base y se entrena con un prompt de completación simple sobre partidas del juego de artillería por turnos Crater, imitando los movimientos de un profesor. Esta es la etapa `T2_sft` que contiene el repositorio.

El linaje completo descrito por el autor incluye además etapas de self-play que emplean GRPO ambiental de Halo con una recompensa basada en el pago del juego, y una etapa de control entrenada contra una recompensa aleatoria. Cada carpeta `ckpt/step-NNNN/` corresponde a un paso de optimizador guardado, y el archivo `MANIFEST.json` lista cada fichero con su tamaño, sha256 y el modelo padre. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta etapa concreta.

## Capacidades

- Generación de texto por completación, heredada del modelo base Ministral 3 3B.
- Juego del entorno Crater: selección de movimientos en un juego de artillería por turnos, aprendida por imitación de un profesor.
- Razonamiento multi-paso limitado al contexto del juego (planificación de trayectorias y turnos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible; el entrenamiento se limita a la política de juego.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en SFT sobre entornos de juego: usar los checkpoints para reproducir y analizar cómo evoluciona la política de imitación a lo largo de los pasos de optimizador guardados.
- Estudio comparativo de etapas de un linaje de RL: comparar los checkpoints `T2_sft` con las etapas posteriores de self-play con GRPO para medir el efecto del refuerzo sobre la política inicial.
- Reproducibilidad de experimentos: el `MANIFEST.json` con hashes sha256 permite verificar la integridad de los pesos y reconstruir el linaje exacto en un pipeline de investigación.
- Análisis de recompensas en entornos de juego: emplear la etapa de control con recompensa aleatoria como línea base para estudiar la sensibilidad del entrenamiento a la señal de recompensa.
- Docencia y divulgación: ilustrar el flujo completo base → SFT → self-play con un modelo de 3B parámetros manejable en hardware de laboratorio.
- Punto de partida para fine-tuning propio: al estar bajo Apache 2.0, puede servir como inicialización para experimentos de SFT en dominios de juego similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6-7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 8-12 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 3-4 GB de pesos; a 4 bits: alrededor de 2 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB usando cuantización GGUF.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI, siempre que se conviertan los pesos safetensors a los formatos correspondientes; el repositorio solo publica safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CKL/crater-t2-sft-ckpts | 3B | no disponible | Apache 2.0 | Hugging Face, pesos safetensors | Checkpoints de investigación, no ajustados para uso general |
| mistralai/Ministral-3-3B-Base-2512 | 3B | no disponible | Apache 2.0 | Hugging Face | Modelo base del que deriva; uso general |
| Llama 3.2 3B | 3B | 128k (según su model card pública) | Llama 3.2 Community License | Hugging Face, amplia adopción | Alternativa de uso general de tamaño comparable |
| Qwen2.5 3B | 3B | 32k (según su model card pública) | Apache 2.0 | Hugging Face | Alternativa de uso general con licencia permisiva |

La comparación con Llama 3.2 3B y Qwen2.5 3B es orientativa por tamaño y licencia; no se dispone de datos de rendimiento del modelo Crater para comparar en benchmarks.

## Limitaciones y advertencias

- Checkpoints de investigación: el propio autor indica que no están ajustados para uso general; no deben desplegarse en producción sin un fine-tuning adicional.
- Entrenados específicamente para el juego Crater con un prompt de completación simple; el comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- No se publican datos de entrenamiento, logs ni elementos de evaluación, lo que impide auditar sesgos o calidad de forma independiente.
- Riesgo de alucinación: no evaluado en la información disponible; al derivar de un modelo base de 3B, es esperable un riesgo similar al de su clase.
- Idiomas soportados no especificados; el ajuste SFT puede haber reducido la competencia multilingüe del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de pesos derivados de Ministral conviene verificar las condiciones del modelo base y de sus dependencias.
- El repositorio ocupa 69,3 GB por la acumulación de checkpoints; la descarga completa no es necesaria si solo se quiere el step final.
- No hay garantía de mantenimiento ni soporte por parte del autor; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/CKL/crater-t2-sft-ckpts
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
