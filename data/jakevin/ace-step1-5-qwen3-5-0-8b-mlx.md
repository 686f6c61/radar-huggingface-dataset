# Jakevin/ACE-Step1.5-Qwen3.5-0.8B-MLX

## Resumen

ACE-Step 1.5 Qwen3.5-0.8B MLX es un paquete experimental de generación de música a partir de texto, empaquetado para Macs con Apple Silicon. Lo publica el usuario Jakevin en Hugging Face y combina un planificador semántico-audio de 5 Hz construido sobre un fine-tune de Qwen3.5-0.8B-Base con la pila de renderizado oficial de ACE-Step 1.5 (DiT `acestep-v15-turbo`, VAE Oobleck a 48 kHz y codificador de texto Qwen3-Embedding-0.6B). El objetivo es permitir que un solo comando genere un archivo `.wav` completamente offline en hardware de consumo Apple, sin descargas adicionales de modelos.

El componente entrenado es el planificador: un transformer híbrido de 24 capas (18 GatedDeltaNet y 6 de atención completa) con 819.252.032 parámetros, que emite códigos de audio a 5 Hz a partir de un prompt de estilo y una letra. El checkpoint se seleccionó exclusivamente por la menor entropía cruzada en validación enmascarada (6,933546922), no por calidad perceptual. El autor advierte que el baseline oficial `ACE-Step/acestep-5Hz-lm-0.6B` es más rápido y obtiene mejores métricas de validez y CLAP en el conjunto `dev-100`, por lo que la evaluación global de calidad figura como incompleta.

Es relevante ahora porque demuestra un flujo completo de generación musical local en Apple Silicon con una arquitectura híbrida reciente (GatedDeltaNet) y porque documenta con inusual franqueza sus fallos: menor diversidad de códigos de audio y tendencia a bucles de código único en pistas largas, mitigados con un pipeline de anti-repetición activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas GatedDeltaNet + 6 capas de atención completa (planificador); DiT `acestep-v15-turbo` para el renderizado |
| Parametros totales | 819.252.032 (planificador); el bundle completo incluye DiT, VAE y codificador de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint principal `S-lr3e5-best-bf16`); no se documentan otras |
| Idiomas soportados | inglés (letras en inglés e instrumentales); no funciona con letras en chino ni japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 8,0 GB |

## Arquitectura y entrenamiento

El planificador parte de Qwen/Qwen3.5-0.8B-Base y se fine-tunea para predecir códigos de audio semánticos a 5 Hz. La arquitectura base combina capas GatedDeltaNet, un mecanismo de atención lineal con estado recurrente, con capas de atención completa, lo que reduce el coste de secuencias largas manteniendo capacidad de atención global. La decodificación se organiza en dos etapas: una primera etapa de razonamiento en YAML con etiquetas think que planifica la estructura de la pieza, y una segunda etapa que emite los códigos de audio (`<|audio_code_0|>` a `<|audio_code_63999|>`, 64.000 códigos posibles) a razón de 5 por segundo.

El checkpoint se eligió por la menor entropía cruzada en validación enmascarada (6,933546922) entre las variantes entrenadas. El autor no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de que el fine-tune se hizo solo con pistas con letra en inglés e instrumentales. El renderizado corre a cargo de la pila oficial ACE-Step 1.5 sin modificar: un DiT turbo, un VAE Oobleck que produce audio a 48 kHz y el codificador de texto Qwen3-Embedding-0.6B. La innovación práctica más destacable es el pipeline de anti-repetición en tiempo de inferencia, que aplica en orden fusión CFG, máscara del vocabulario de audio, penalizaciones de repetición, frecuencia y presencia sobre los últimos 40 códigos (8,0 s a 5 Hz), bloqueo de 8-gramas sobre los últimos 80 códigos (16,0 s) y un aumento lineal de temperatura a partir del 40 % de los pasos.

## Capacidades

- Generación de música a partir de texto con estilo descrito en lenguaje natural y letra estructurada por secciones ([Verse 1], [Chorus], etc.).
- Generación de pistas instrumentales mediante la etiqueta `[Instrumental]`.
- Planificación semántica en dos etapas con razonamiento previo en YAML (etapas con etiquetas think) antes de la emisión de códigos de audio.
- Control de duración de la pista en segundos, con la secuencia de códigos limitada a 5 por segundo.
- Generación de audio a 48 kHz mediante el VAE Oobleck incluido.
- Ejecución completamente offline tras instalar el entorno, sin descargas adicionales de modelos.
- Control de semilla para reproducibilidad de la decodificación.
- Anti-repetición configurable: activado por defecto y desactivable con `--no-antirepeat` para obtener la decodificación cruda.
- No soporta tool calling, function calling ni capacidades de agente; no es un modelo de visión ni de audio de entrada.

## Casos de uso

- Prototipado musical local en Mac: un desarrollador puede generar maquetas de 30 a 40 segundos con un solo comando en un Mac mini M4 de 16 GB, útil para iterar rápidamente sobre ideas de estilo y estructura sin depender de servicios en la nube.
- Generación de música de fondo para vídeo y pódcast: con prompts instrumentales y duraciones controladas, el modelo produce pistas libres de voces adecuadas para bandas sonoras de contenido corto, con licencia Apache 2.0 que facilita su uso comercial.
- Emisión automatizada tipo radio: el autor mantiene un directo de radio de piano con IA en YouTube donde cada pista se genera al vuelo en un Mac mini M4; sirve como referencia de un pipeline de generación continua con semilla y prompts variables.
- Investigación sobre planificadores semántico-audio: el repositorio expone el checkpoint, el script de generación y las métricas de validación, lo que permite reproducir experimentos sobre destilación de planificadores de 0.6B a 0.8B y medir diversidad de códigos.
- Pruebas de arquitecturas híbridas en MLX: al usar capas GatedDeltaNet con `mlx-lm==0.32.2`, el modelo sirve para validar el soporte de esta arquitectura en Apple Silicon y comparar su comportamiento frente a atención completa.
- Generación de jingles y demos vocales en inglés: con letras estructuradas por secciones y prompts de estilo detallados, se pueden producir demos cantadas en inglés para presentar a clientes antes de una producción profesional.
- Evaluación de técnicas de anti-repetición: el pipeline documentado (penalizaciones por ventana, bloqueo de n-gramas, rampa de temperatura) puede reutilizarse como banco de pruebas para estudiar el colapso de decodificación en modelos de audio pequeños.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto `dev-100` comparando con el baseline oficial `ACE-Step/acestep-5Hz-lm-0.6B`:

| Metrica | Este modelo (0.8B) | Baseline oficial (0.6B) |
|---|---|---|
| Tiempo de decodificacion | 7,96 s | 5,71 s |
| Validez estricta | 97/100 | 100/100 |
| Puntuacion CLAP | 0,2832 / 0,2920 | 0,3451 |
| Entropia cruzada en validacion (enmascarada) | 6,933546922 | no disponible |
| Ratio medio de codigos unicos | 0,4326 | no disponible |

La evaluación global de calidad figura como `INCOMPLETE` en la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Macs con Apple Silicon (arm64) y macOS; el autor cita un Mac mini con Apple M4 y 16 GB de RAM como equipo de referencia para el directo.
- El repositorio ocupa 8,0 GB, por lo que se necesita espacio en disco para los checkpoints del planificador, el DiT, el VAE y el codificador de texto.
- VRAM o memoria unificada estimada: no disponible de forma explícita; el funcionamiento en 16 GB de memoria unificada está demostrado por el autor.
- GPU: no aplica a CUDA; el paquete está construido sobre MLX y no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo Apple (M1, M2, M3, M4); no se documenta compatibilidad con GPUs de consumo NVIDIA.
- Despliegue: script `generate.py` con MLX; requiere Python 3.12 (>=3.11,<3.13), `mlx-lm==0.32.2` instalado con `--no-deps` y `transformers==4.57.6` para mantener la compatibilidad con `ace-step==1.5.0`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la decodificación del planificador tarda 7,96 s en `dev-100`; el tiempo total de generación de audio depende de la duración solicitada y del renderizado del DiT, pero no se publican cifras completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `dev-100` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step1.5-Qwen3.5-0.8B-MLX (este) | 819.252.032 | no disponible | 7,96 s; validez 97/100; CLAP 0,2832-0,2920 | Apache 2.0 | Hugging Face, MLX |
| ACE-Step/acestep-5Hz-lm-0.6B | 0,6B (aprox.) | no disponible | 5,71 s; validez 100/100; CLAP 0,3451 | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | no aplica (modelo de texto base) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de generación de música texto-a-audio en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: seleccionado por entropía cruzada de validación, no por calidad perceptual; la evaluación global de calidad está marcada como `INCOMPLETE`.
- Inferior al baseline oficial de 0.6B en velocidad (7,96 s frente a 5,71 s), validez estricta (97/100 frente a 100/100) y CLAP (0,2832-0,2920 frente a 0,3451).
- Menor diversidad de códigos de audio (ratio medio de códigos únicos de 0,4326) y riesgo de colapso en bucles de código único en pistas largas (60-120 s); por eso el anti-repetición está activado por defecto.
- Solo admite letras en inglés e instrumentales; las letras en chino y japonés resultan ininteligibles según las comprobaciones informales del autor.
- Requiere macOS sobre Apple Silicon y Python 3.12; no funciona en CUDA ni en otras plataformas.
- Dependencia frágil de versiones: `mlx-lm==0.32.2` debe instalarse con `--no-deps` para preservar `transformers==4.57.6` que exige `ace-step==1.5.0`.
- Riesgo de alucinación musical: el planificador puede generar estructuras incoherentes o códigos inválidos, como refleja la validez estricta de 97/100.
- Licencia Apache 2.0 para el planificador; conviene verificar por separado las licencias de los componentes oficiales de ACE-Step incluidos en el bundle antes de un uso comercial.
- No se documentan sesgos específicos del modelo; al ser un fine-tune sobre pistas en inglés, la representación de estilos musicales no ingleses es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/ACE-Step1.5-Qwen3.5-0.8B-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Baseline oficial citado: https://huggingface.co/ACE-Step/acestep-5Hz-lm-0.6B
- Muestra de audio de 40 s: https://huggingface.co/Jakevin/ACE-Step1.5-Qwen3.5-0.8B-MLX/resolve/main/samples/demo_40s.mp3
- Directo de radio de piano con IA en YouTube: https://www.youtube.com/watch?v=bFjeMOIhnAM
