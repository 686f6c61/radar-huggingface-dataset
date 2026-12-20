# Fracklabs/Kraken-R1

## Resumen

Kraken R1 es un adaptador LoRA de rango 32 para el modelo de generación de imágenes Qwen/Qwen-Image-2.1, desarrollado por Fracklabs. Se trata de un post-entrenamiento en tres etapas encadenadas (Spatial-v1, GRPO-R1 y EditRemove-v1) que combina DPO programático, RL on-policy con auto-juego y edición contrafactual autosupervisada, todo ello sin etiquetas humanas y sin pasos de inferencia adicionales respecto al modelo base.

El adaptador pesa 160,1 MiB en BF16 y fue entrenado en una única GPU de consumo de 24 GB mediante QLoRA. Su relevancia radica en que demuestra que es posible mejorar simultáneamente la generación texto-a-imagen y la edición de imágenes con un presupuesto de cómputo muy reducido, manteniendo la diversidad de semillas y sin olvido catastrófico apreciable respecto al modelo base.

La distribución se realiza bajo la licencia Qwen Research, restringida a investigación y evaluación no comercial, y el repositorio ocupa 0,5 GB en total.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre el modelo de difusión Qwen/Qwen-Image-2.1 |
| Parámetros totales | No disponible (adaptador de 160,1 MiB en BF16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes) |
| Tipos de cuantización | BF16 para el adaptador; el entrenamiento se realizó en QLoRA NF4 sobre el checkpoint base |
| Idiomas soportados | No disponible (el modelo base maneja prompts en inglés y chino según la model card) |
| Licencia | Qwen Research License (uso no comercial, solo investigación y evaluación) |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors), compatible con diffusers |

## Arquitectura y entrenamiento

Kraken R1 es un adaptador LoRA de rango 32 y alpha 32 que se aplica sobre el pipeline QwenImage21Pipeline del modelo base Qwen/Qwen-Image-2.1. El entrenamiento se estructuró como una cadena continua de QLoRA en tres etapas sobre una GPU de consumo de 24 GB, sin etiquetas humanas:

1. **Stage 1 (Spatial-v1):** DPO programático con Mask2Former Swin-L, HPSv2.1 y PickScore v1 sobre 80 pares sin fuga de datos.
2. **Stage 2 (GRPO-R1):** RL on-policy con auto-juego continuo, 1.200 rollouts (300 prompts disjuntos por 4 semillas), emparejando la mejor y la peor generación de cada grupo de 4 semillas para obtener 196 pares de ventaja de grupo.
3. **Stage 3 (EditRemove-v1 ep2, Kraken R1):** QLoRA de edición autosupervisada por adición inversa. Aprovechando la precisión del 97,5 % del modelo base en adición de sujetos (117/120 verificados), se sintetizaron 92 pares contrafactuales de eliminación verificados con Mask2Former y 40 pares de preferencia anti-no-op.

La edición contrafactual condicionada por imagen actuó como regularizador de anclaje espacial, elevando tanto la edición como la generación texto-a-imagen pura sin olvido catastrófico (GenEval-553 global 55,15 % frente a 55,33 %, p = 1,0). El entrenamiento v1.0 se realizó sobre el checkpoint comunitario cuantizado en NF4 chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized, usando el codificador de texto y el VAE oficiales de Qwen/Qwen-Image-2.1.

## Capacidades

- Generación texto-a-imagen de alta fidelidad sobre el modelo base Qwen-Image-2.1, con mejora medible en HPSv2.1, PickScore y CLIP.
- Edición de imágenes condicionada por imagen, incluyendo eliminación de objetos (subject-remove) y edición contrafactual.
- Composición multiobjeto (GenEval two_object) y tipografía en inglés.
- Composición con dos referencias de imagen (2-ref compositing).
- Funcionamiento en modo rápido de 8 pasos con adaptador Turbo opcional, o en modo completo de 28 pasos sin Turbo.
- Preservación de diversidad de semillas (96,6 % de diversidad CLIP conservada, +4,8 % de RMS de píxel).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo, al tratarse de un adaptador de generación de imágenes.

## Casos de uso

- Generación de ilustraciones y fotografías para prototipado de producto: el adaptador mejora la calidad estética y la alineación con el prompt respecto al base, con solo 8 pasos de inferencia en modo Turbo, lo que permite iterar rápido en un portátil con GPU de 24 GB.
- Edición de imágenes para eliminación de objetos: los pares contrafactuales de eliminación permiten limpiar fondos o retirar elementos no deseados de una fotografía manteniendo el resto de la escena, útil en flujos de retoque automatizado.
- Composición publicitaria con múltiples objetos: la mejora en GenEval two_object (71,72 %, p = 0,0044) lo hace adecuado para generar escenas con varios productos coexistiendo en el mismo plano.
- Generación de tipografía en inglés para carteles y mockups: el adaptador mejora la tipografía inglesa (+1,61 SigLIP) respecto al base, lo que resulta útil en plantillas de marketing en inglés.
- Investigación en RL para modelos de difusión: el código de entrenamiento y los JSON de McNemar publicados permiten reproducir y extender la cadena de auto-juego y DPO programático como referencia metodológica.
- Evaluación comparativa de adaptadores LoRA: al no añadir pasos de inferencia y mantener el pipeline estándar de diffusers, se puede integrar en pipelines de evaluación A/B junto con otros adaptadores.
- Composición con dos imágenes de referencia: la mejora de +1,00 en 2-ref compositing permite fusionar dos referencias visuales en una escena coherente para aplicaciones de diseño.

## Benchmarks y rendimiento

Resultados verificados con semillas idénticas y 0 pasos extra (modo rápido de 8 pasos):

| Etapa | HPSv2.1 (HPDv2-40) | PickScore v1 | CLIP ViT-L/14 | SigLIP-SO400M (no visto) | GenEval-553 global (two_object) | GEdit-Bench-60 | subject-remove |
|---|---|---|---|---|---|---|---|
| Base sin adaptar | 29,27 | 22,23 | 28,88 | 18,72 | 51,90 % (58,59 %) | 18,90 | 19,70 |
| Stage 1 · Spatial-v1 | 30,50 (+1,24) | 22,42 (+0,19) | 28,67 (-0,21) | 18,73 | 63,33 %* (GE-120) | 19,32 (+0,42) | 19,68 |
| Stage 2 · GRPO-R1 | 30,47 (+1,20) | 22,40 (+0,18) | 28,77 (-0,11) | 18,58 | 55,33 % (67,68 %, p=0,049) | 19,22 (+0,32) | 19,67 |
| Stage 3 · Kraken R1 | 30,76 (+1,49) | 22,51 (+0,28) | 28,93 (+0,05) | 18,79 (+0,07) | 55,15 % (71,72 %, p=0,0044) | 19,53 (+0,63) | 19,97 (+69 % acción) |

Datos adicionales:

- Transferencia al base no Turbo de 28 pasos (N=20, auditoría de Stage 2): +1,23 en HPSv2.1 (p = 0,041) y +0,20 en PickScore.
- Diversidad anti-colapso de semillas (60 pares): 96,6 % de diversidad CLIP preservada, +4,8 % de RMS de píxel.
- Auditoría de 4 hojas: tipografía inglesa +1,61 SigLIP, composición 2-ref +1,00, tipografía china plana (-0,24), transparencia RGBA nativa regresada a opaco (18,3 % → 0,0 % de fondo transparente).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade solo 160,1 MiB en BF16; el modelo base Qwen-Image-2.1 requiere aproximadamente 24 GB en BF16 para inferencia a 1024x1024.
- GPU recomendadas: una GPU de consumo de 24 GB (por ejemplo RTX 4090 o RTX 3090) es suficiente para inferencia en modo Turbo de 8 pasos; para el modo de 28 pasos se recomienda al menos 24 GB en BF16.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como RTX 4090 o RTX 3090; el entrenamiento se realizó en una única GPU de consumo de 24 GB con QLoRA NF4.
- Opciones de despliegue: diffusers con QwenImage21Pipeline; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión).
- Latencia y throughput estimados: no disponible; el modo Turbo de 8 pasos reduce el coste de inferencia frente al modo de 28 pasos, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kraken R1 (Fracklabs) | LoRA rango 32 sobre Qwen-Image-2.1 | 160,1 MiB (adaptador) | No aplica | HPSv2.1 30,76; GenEval-553 55,15 % (two_object 71,72 %) | Qwen Research (no comercial) | Hugging Face, Civitai |
| Qwen/Qwen-Image-2.1 (base) | Modelo de difusión texto-a-imagen | No disponible | No aplica | HPSv2.1 29,27; GenEval-553 51,90 % (two_object 58,59 %) | Qwen Research | Hugging Face |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 | LoRA Turbo de 8 pasos | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized | Checkpoint cuantizado NF4 | No disponible | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de Qwen-Image-2.1 hereda los del modelo base.
- Riesgo de alucinación: propio de los modelos de difusión; el adaptador no corrige errores de contenido del base y puede generar detalles inconsistentes con el prompt.
- Limitaciones de contexto o idioma: la posición (`position`, 12,0 %) sigue siendo difícil en inferencia de un solo paso a 8 pasos; `color_attr` empeoró ligeramente respecto a Stage 2 (44 % → 38 %, p = 0,109; plano frente al base 39 %, p = 1,0). La tipografía china se mantiene plana (-0,24) y la transparencia RGBA nativa regresó a opaco (18,3 % → 0,0 % de fondo transparente) por entrenar solo con pares opacos; para recortes transparentes hay que poner la escala del LoRA a 0,0.
- Restricciones de licencia: Qwen Research License, solo investigación y evaluación no comercial; el uso comercial está prohibido. Es un derivado de Qwen/Qwen-Image-2.1 y requiere las notas de copyright de NOTICE.
- Caveats para producción: el entrenamiento v1.0 se hizo sobre un checkpoint comunitario cuantizado en NF4 (chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized), no sobre el checkpoint oficial, lo que puede introducir diferencias de comportamiento; Kraken R2 está previsto sobre Qwen-Image-2.1-Turbo con replay RGBA.

## Enlaces

- Hugging Face: https://huggingface.co/Fracklabs/Kraken-R1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Informe de evaluación: https://fracklabs.ai/evals/
- Espejo en Civitai: https://civitai.com/models/3086016/kraken-r1-self-play-rl-and-counterfactual-edit-lora-qwen-image-21
- Código de entrenamiento y evaluación: https://github.com/infectedresearch/kraken-r1
- Adaptador Turbo opcional: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Checkpoint comunitario NF4 usado en entrenamiento: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
