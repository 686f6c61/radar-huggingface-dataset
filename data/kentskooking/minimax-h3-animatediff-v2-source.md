# kentskooking/MiniMax-H3-AnimateDiff-V2-Source

## Resumen

MiniMax-H3-AnimateDiff-V2-Source es un repositorio de archivo científico abierto publicado por el usuario kentskooking que documenta el entrenamiento completo de un LoRA de transferencia de movimiento para el modelo base MiniMax-H3, un generador de vídeo imagen-a-vídeo desarrollado por MiniMax. El repositorio no es un modelo en sí, sino un kit de reproducción que incluye los 17 checkpoints de la progresión de entrenamiento, los parches de código, el dataset y el registro de iteraciones de la versión interna denominada Motion-Pure V5. Su objetivo declarado es capturar el movimiento de morphing surrealista y la física de cámara del AnimateDiff de SD 1.5 preservando el fotorrealismo nativo de MiniMax-H3.

El LoRA entrenado se compone de adaptadores de atención de rango 12 (100 módulos, 200 tensores en F32) que se aplican sobre el modelo base MiniMax-H3 mediante un esquema de rectified flow. El repositorio incluye tres fases de entrenamiento: una fase 1 de absorber de apariencia congelada (solo para entrenamiento, no usable en inferencia), una fase 2 a resolución 512p y una fase 3 a resolución 768p (672×864) que constituye la versión recomendada para uso final. El checkpoint principal de la fase 3 (step 1000) ocupa 90,3 MiB.

La relevancia de este repositorio es doble: por un lado, ofrece un LoRA listo para usar en ComfyUI para transferencia de movimiento sobre MiniMax-H3; por otro, publica de forma transparente todo el proceso de entrenamiento con checksums SHA256, lo que permite reproducir y auditar cada paso. Está publicado bajo licencia MIT y se distribuye como safetensors en formato PEFT estándar sin alpha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de atención) sobre MiniMax-H3, modelo de difusión con rectified flow para generación de vídeo |
| Parámetros totales | No disponible (el LoRA tiene rango 12, 100 módulos de atención, 200 tensores F32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Compatible con INT8 ConvRot y NVFP4 del modelo base (requiere loader específico para no degradar la señal) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT vanilla, sin alpha, con Soft-TAP y máscara RoPE parcial plegadas en lora_B.weight) |

## Arquitectura y entrenamiento

El LoRA se entrena sobre MiniMax-H3, un modelo de generación de vídeo imagen-a-vídeo que emplea un esquema de rectified flow. Los adaptadores son de tipo atención únicamente, con rango 12 (r=12) y Soft-TAP plegado, lo que da 100 módulos y 200 tensores en F32 por checkpoint. La fase 1 incorpora un absorber de apariencia congelada desechable (L_app) con 108 módulos MLP+refiner y rango 16, que no debe usarse en inferencia. Las fases 2 y 3 exportan PEFT vanilla sin alpha, con EMA activo y los adaptadores de entrenamiento excluidos.

El entrenamiento se organiza en tres fases progresivas: fase 1 a 512p con absorber de apariencia, fase 2 a 512p (448×576) con 9 checkpoints y fase 3 a 768p (672×864) con 5 checkpoints. La técnica clave es el etiquetado explícito en los captions de los artefactos de SD 1.5 (piel lisa, aerografiado, alucinaciones florales) para que el trigger "AnimateDiff, " se vincule al movimiento y no a esos artefactos. El repositorio incluye parches de código y un nodepack de ComfyUI (MiniMax H3 Experiments) con un loader específico que evita la pérdida de señal del 41–82% al fusionar el LoRA en pesos cuantizados.

## Capacidades

- Transferencia de movimiento imagen-a-vídeo: aplica movimiento de morphing surrealista y física de cámara sobre un fotograma inicial, preservando el fotorrealismo del modelo base.
- Generación de vídeo texto-a-vídeo (T2V) e imagen-a-vídeo (I2V) mediante el modelo base MiniMax-H3.
- Compatibilidad con schedules turbo de 8 pasos y estándar de 20 pasos.
- Integración con ComfyUI mediante el nodepack MiniMax H3 Experiments (loader bypass, sigmas personalizadas).
- Control de fuerza del LoRA entre 1.0 y 1.5 en flujos estándar.
- Soporte de schedules de sigma personalizados (shift 8, denoise 0.85 para T2V; anchor 1.0 para I2V).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generación de vídeo.

## Casos de uso

- Transferencia de movimiento en producción audiovisual: aplicar el LoRA sobre MiniMax-H3 en ComfyUI con fuerza 1.0–1.5 para animar fotogramas fijos con movimiento de cámara realista, usando el checkpoint phase3_768_step001000 como versión estable.
- Previsualización de storyboards animados: generar clips de 672×864 a partir de imágenes clave con el schedule I2V Safe Surreal (shift 8, anchor 1.0) para validar secuencias antes de producción final.
- Investigación en transferencia de movimiento: usar los 17 checkpoints de la progresión para estudiar cómo evoluciona el aprendizaje del movimiento entre fases y pasos, con checksums SHA256 para verificación.
- Reproducción científica: el repositorio incluye dataset, parches de código y registro completo, lo que permite replicar el entrenamiento desde cero o auditar cada decisión de diseño.
- Integración en pipelines de ComfyUI: el nodepack permite encadenar el LoRA con LoRAs de velocidad o turbo sin degradar la señal, útil en flujos de trabajo automatizados de generación de vídeo.
- Experimentación con cuantización: el loader bypass (H3ExperimentsBypassLoRA) permite usar el LoRA sobre pesos INT8 ConvRot o NVFP4 en BF16 sin la pérdida de señal del 41–82% que provoca la fusión estándar.
- Docencia y divulgación: los pares de vídeos base vs. V5 (surfer, cellist) sirven como material comparativo para explicar el efecto del LoRA en la generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax-H3 y de la resolución (672×864 en fase 3).
- GPU recomendadas: no disponible; el modelo base MiniMax-H3 determina los requisitos, no el LoRA (90,3 MiB por checkpoint).
- Cabe en GPU consumer: no disponible; el LoRA en sí es ligero, pero el modelo base condiciona la viabilidad.
- Opciones de despliegue: ComfyUI con el nodepack MiniMax H3 Experiments (loader H3ExperimentsBypassLoRA, sigmas personalizadas). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a generación de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AnimateDiff-V2-Source (este) | LoRA de transferencia de movimiento sobre MiniMax-H3 | Rango 12, 100 módulos, 90,3 MiB | No disponible | MIT | Hugging Face |
| AnimateDiff (SD 1.5) | Módulo de movimiento para difusión de imagen | No disponible | No disponible | No disponible | Público |
| MiniMax-H3 (base) | Generador de vídeo I2V/T2V | No disponible | No disponible | No disponible | Comfy-Org/MiniMax-H3, MiniMaxAI/MiniMax-H3 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un archivo de entrenamiento, no un modelo autónomo: requiere el modelo base MiniMax-H3 para funcionar.
- El checkpoint de fase 1 (absorber de apariencia) es solo para entrenamiento y no debe usarse en inferencia.
- La fusión estándar del LoRA en pesos cuantizados INT8 ConvRot o NVFP4 pierde entre el 41% y el 82% de la señal; es obligatorio usar el loader bypass.
- El trigger exacto es "AnimateDiff, " (A y D mayúsculas, coma y espacio); omitir los descriptores de estilo SD 1.5 en los prompts para no reactivar artefactos.
- Riesgo de heredar artefactos de SD 1.5 si se usan prompts con lenguaje aerografiado o floral, aunque el entrenamiento los etiquetó explícitamente para evitarlo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma del LoRA.
- Licencia MIT permite uso comercial, pero el modelo base MiniMax-H3 puede tener sus propias restricciones que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica falta de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- LoRA listo para usar y workflow consumer: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Nodepack de ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Modelo base (Comfy-Org): Comfy-Org/MiniMax-H3
- Modelo base (MiniMaxAI): MiniMaxAI/MiniMax-H3
- Papers referenciados en los tags: arXiv:2505.03730, arXiv:2403.03206, arXiv:2411.14793, arXiv:2507.05964, arXiv:2501.16714, arXiv:2403.14572, arXiv:2506.05207, arXiv:2402.14780, arXiv:2310.08465, arXiv:2407.08674, arXiv:2312.04433, arXiv:2403.15249, arXiv:2312.00845, arXiv:2305.17493, arXiv:2307.01850
- Checksums de los 17 checkpoints: loras/SHA256SUMS.txt (dentro del repositorio)
