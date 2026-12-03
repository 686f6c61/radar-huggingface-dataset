# Duckets/Tess-4.5-26B-A3B-Prime-Splash

## Resumen

Tess-4.5-26B-A3B-Prime-Splash es una compilación cuantizada en MLX (NVFP4, 4 bits) del modelo Tess-4.5-26B-A3B de Migel Tissera, con el adaptador LoRA "Prime" de nokeep fusionado en los pesos. Tess es a su vez un fine-tune de Inkling-2-Mini de Thinking Machines Lab, un transformer de arquitectura MoE con 26.388.641.280 parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B). El modelo resuelve el problema del "doom loop" o sobre-razonamiento: la tendencia de Inkling y sus derivados a generar largas cadenas de razonamiento privado que retrasan o desplazan la respuesta final.

El adaptador Prime, de rango 32 y aplicado a todas las capas lineales, se entrenó exclusivamente con tareas inocuas (depuración de código, matemáticas, redacción, preguntas cotidianas) para enseñar al modelo a dejar de deliberar y actuar. Esta build concreta está pensada para el motor Splash de LM Studio y para Splash standalone ≥ 1.3.1, con cuantización NVFP4 de 5,236 bits por peso y un tamaño de repo de 17,3 GB.

La relevancia actual radica en que ofrece una vía práctica de desplegar un MoE multimodal de 26B en hardware Apple Silicon con un consumo de memoria contenido, corrigiendo uno de los defectos más reportados de la familia Inkling sin sacrificar velocidad de decodificación (44-46 tok/s en el motor MLX).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, base Inkling-2-Mini |
| Parámetros totales | 26.388.641.280 |
| Parámetros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 4-bit, grupo de 16 (5,236 bpw); pesos BF16 en atención, MXFP8 en expertos de capas 20-23 y NVFP4 en capas 0-19 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 1.449 claves, 422 de visión, 17.265.666.048 B) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y capacidad multimodal image-text-to-text, derivado de Inkling-2-Mini de Thinking Machines Lab. La build parte del checkpoint `migtissera/Tess-4.5-26B-A3B` (commit `aa4682763e42c4efd0bf8209d8aa5986f731c691`, safetensors de 19.526.019.168 B) y fusiona el adaptador `lora-v3-fix` de nokeep, de rango 32 y aplicado a todas las capas lineales, entrenado solo con tareas benignas. La fusión se realizó con `merge_adapter.py` usando `--parts attn_experts --rounding stochastic --seed 0`, con verificación byte a byte de 240 tensores reescritos y 1.004 tensores intactos.

Tras la fusión se eliminó el módulo MTP (`mtp_config`), ya que Splash empareja su propio draft DFlash2, y se convirtió con `mlx_vlm 0.8.1 convert -q --q-mode nvfp4 --q-group-size 16`. La supervivencia del delta del adaptador tras la cuantización se proyectó en 1.000 para la atención en BF16, 0.998 para los expertos MXFP8 de las capas 20-23 y 0.944 para los expertos NVFP4 de las capas 0-19. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con identidad y voz consistentes.
- Razonamiento matemático y resolución de problemas aritméticos (verificado con 17×23 y √169).
- Depuración de código multi-paso con correcciones correctas.
- Razonamiento privado ("thinking") acotado por el adaptador Prime, con límite recomendado de 4096 tokens.
- Procesamiento image-text-to-text (422 claves de visión en el checkpoint).
- Capacidad multimodal de entrada de imagen y texto según el pipeline declarado.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso autónomo más allá del thinking interno.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 17,3 GB y se ejecuta vía LM Studio con el motor Splash (Metal), lo que permite desplegar un MoE de 26B en un Mac con memoria unificada suficiente sin depender de la nube.
- Depuración de código asistida: el adaptador Prime reduce el consumo de tokens en tareas de debugging multi-paso un 64% a temperatura 0,6 (de 880 a 321 tokens) manteniendo la corrección, lo que abarata y acelera la integración en editores o pipelines de CI.
- Atención al cliente automatizada: la ventana de contexto no está documentada, pero el modelo mantiene voz e identidad estables en conversaciones multi-turno, lo que lo hace apto para chatbots de soporte en inglés.
- Tutoría matemática: resuelve operaciones aritméticas y problemas con razonamiento breve, adecuado para aplicaciones educativas que requieren respuestas rápidas y explicadas.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos de digitalización.
- Prototipado de investigación sobre razonamiento: sirve como banco de pruebas para estudiar el efecto del adaptador Prime frente al modelo original, con métricas de tokens de pensamiento y latencia reproducibles.
- Generación de contenido en inglés: redacción de textos cotidianos y respuestas directas, con menor tendencia a la deliberación excesiva que el Tess original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta una prueba A/B contra el Tess original con las mismas máquinas y prompts:

| Prompt | Temperatura | Tess original (tokens) | Tess-Prime (tokens) | Observaciones |
|---|---|---|---|---|
| Matemáticas (17×23, √169) | 0,6 | 123 | 154 | Ambos correctos (391 y 13) |
| Depuración multi-paso | 0,6 | 880 | 321 (−64%) | Ambos corrigen; Prime piensa breve y decide |
| Chat / identidad | 0,6 | 146 | 152 | Misma voz e identidad |
| Matemáticas | 1,0 | 141 | 185 | Ambos correctos |
| Depuración multi-paso | 1,0 | 696 | 536 (−23%) | Ambos correctos |
| Chat / identidad | 1,0 | 171 | 150 | Misma voz |

Velocidad de decodificación: 44-46 tok/s en el motor MLX, sin cambios respecto al build original.

## Requisitos de hardware

- VRAM/memoria estimada: 17,3 GB de pesos en NVFP4; se recomienda al menos 20-24 GB de memoria unificada o VRAM para margen de contexto y draft DFlash2.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (motor Splash Metal o MLX); no se documenta soporte para A100, H100 ni RTX 4090 en esta build concreta.
- Cabe en GPU de consumo con 24 GB (RTX 4090) solo si se usa un runtime MLX-compatible; la build está orientada a Apple Silicon.
- Opciones de despliegue: LM Studio con motor Splash (Metal) o motor MLX; Splash standalone ≥ 1.3.1 con `splash serve --model Duckets/Tess-4.5-26B-A3B-Prime-Splash`; emparejamiento automático con `incoai/Inkling-2-Mini-DFlash2`.
- Latencia y throughput: 44-46 tok/s de decodificación en el motor MLX según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-Splash | 26,4B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face, LM Studio, Splash | Build NVFP4 con Prime fusionado |
| Tess-4.5-26B-A3B (original) | 26,4B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face | Sin adaptador; sobre-razona más |
| Tess-4.5-26B-A3B-Prime | 26,4B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face | Checkpoint sin cuantizar del mismo merge |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original de Thinking Machines Lab |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara multilingüismo.
- La longitud de contexto no está documentada, lo que impide planificar cargas de contexto largo con precisión.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- El adaptador Prime se entrenó solo con tareas benignas; su comportamiento en dominios sensibles o adversariales no está evaluado.
- Temperatura 0 (decodificación greedy) provocó bucles en versiones anteriores de Inkling; se recomienda temperatura 0,6 y top_p 1,0 con límite de thinking de 4096 tokens.
- El modelo piensa ligeramente más en matemáticas triviales (~150-185 tokens) que el original, aunque en términos absolutos sigue siendo breve.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución a Tess (Migel Tissera / Continuity Research), al LoRA Prime (nokeep) y al modelo base (Thinking Machines Lab).
- La build está atada a los motores Splash y MLX; no hay garantía de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime-Splash
- Checkpoint sin cuantizar del mismo merge: https://huggingface.co/Duckets/Tess-4.5-26B-A3B-Prime
- Modelo base Tess: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Adaptador Prime LoRA: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
- Repo del adaptador Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Draft DFlash2 emparejado: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
