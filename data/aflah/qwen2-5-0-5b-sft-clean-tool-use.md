# aflah/Qwen2.5-0.5B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-0.5B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en BF16 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario aflah en Hugging Face. Su propósito declarado es servir como punto de partida para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenómeno conocido como tool deference), un problema relevante en sistemas agénticos donde el modelo debe cuestionar salidas erróneas de una API en lugar de aceptarlas acríticamente.

El modelo se ha entrenado con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Con 494 millones de parámetros y un tamaño de repositorio de 1,0 GB, es un modelo pequeño orientado a investigación y prototipado rápido, no a producción de alta capacidad. Su relevancia actual radica en que permite experimentar con comportamiento agéntico y fidelidad a herramientas en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; contexto nativo de Qwen2.5-0.5B no disponible en la información) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); cuantizaciones GGUF/INT8 no disponibles en el repo |
| Idiomas soportados | No disponibles en la model card |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-clean |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención completa estándar (no se menciona atención lineal ni SSM). El ajuste fino es de parámetros completos en precisión BF16, con FlashAttention 2, gradient checkpointing y una sola GPU. La receta usa 10.000 ejemplos durante 1 época y 625 pasos de optimizador, con longitud máxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU, acumulación de gradientes de 16 pasos y tamaño de batch efectivo de 16. El optimizador emplea learning rate 1e-5 con scheduler coseno, weight decay 0,1 y semilla 42.

El dataset de entrenamiento está compuesto por 10.000 trayectorias limpias de uso de herramientas (Dolci tool-use), filtradas para no contener errores en las respuestas de las herramientas. El objetivo es establecer una línea base "limpia" frente a la cual comparar checkpoints entrenados con respuestas de herramienta incorrectas, de modo que se pueda medir la tendencia del modelo a aceptar información errónea. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat incluida en el checkpoint.
- Soporte de tool calling / function calling, adquirido mediante el ajuste fino sobre trayectorias de uso de herramientas.
- Capacidad de seguir trayectorias de múltiples pasos con llamadas a herramientas, limitada a la ventana de 4.096 tokens.
- Razonamiento básico y generación de código heredados del modelo base Qwen2.5-0.5B-Instruct.
- Capacidades multilingües: no documentadas en la información disponible; dependen del modelo base.
- No se documentan capacidades de visión, audio, modo de pensamiento extendido ni decodificación especulativa.

## Casos de uso

- Investigación sobre fidelidad a herramientas: el checkpoint sirve como línea base limpia para comparar con variantes entrenadas con respuestas erróneas y medir la tasa de deferencia a salidas incorrectas.
- Evaluación de sistemas agénticos en laboratorio: permite probar pipelines de function calling en un modelo pequeño antes de escalar a modelos mayores, reduciendo coste de iteración.
- Prototipado de asistentes con herramientas en entornos de desarrollo: con 494 millones de parámetros se puede ejecutar en una GPU de consumo y validar prompts, plantillas de chat y esquemas de herramientas.
- Generación de código asistida por herramientas: el modelo puede emitir llamadas a funciones para consultar APIs o ejecutar cálculos, útil en entornos de CI/CD de bajo presupuesto.
- Educación e investigación académica: permite reproducir experimentos de tool deference con la receta y el código publicados, sin necesidad de infraestructura grande.
- Agentes multi-paso en dominios acotados: tareas de consulta y agregación de información con cadenas cortas de llamadas a herramientas, dentro del límite de 4.096 tokens.
- Benchmarking comparativo de ajuste fino: al estar publicado el dataset y la receta, sirve como referencia reproducible para comparar técnicas de SFT en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en BF16 para los pesos (494 millones de parámetros), más overhead de activaciones y caché KV; en cuantización de 8 bits o 4 bits bajaría a unos 0,5-0,3 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, así como en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, y también en Apple Silicon y CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta text-generation-inference en el repo), endpoints compatibles; vLLM, llama.cpp y Ollama no están documentados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-SFT-Clean-Tool-Use | 494 M | 4.096 tokens (entrenamiento) | SFT en tool use limpio | No disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | Contexto nativo de Qwen2.5-0.5B (no disponible aquí) | Instruct generalista | No disponible en la información | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M aprox. | No disponible | Instruct generalista | No disponible en la información | Hugging Face |
| SmolLM2-360M-Instruct | 360 M aprox. | No disponible | Instruct ligero | No disponible en la información | Hugging Face |

La comparativa se limita a modelos de la misma familia y rango de tamaño; no se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base, que no se detallan en la información disponible.
- Riesgo de alucinación: presente, como en cualquier modelo de 494 millones de parámetros; el ajuste fino en tool use no elimina este riesgo y el propio objetivo del proyecto es estudiar cuándo el modelo acepta información incorrecta.
- Limitaciones de contexto: la ventana de entrenamiento es de 4.096 tokens, lo que restringe tareas con muchas llamadas a herramientas o contextos largos.
- Idiomas: no se documenta el soporte multilingüe del checkpoint; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia: no disponible en la información proporcionada; no se puede confirmar si permite uso comercial. Es imprescindible verificar la licencia del modelo base Qwen2.5-0.5B-Instruct antes de cualquier despliegue.
- Caveat de producción: es un checkpoint de investigación con 81 descargas y 0 likes, sin benchmarks publicados ni garantías de calidad; no se recomienda su uso en producción sin evaluación propia.
- El identificador del modelo en la model card (Tool-Deference/Qwen2.5-0.5B-SFT-Clean-Tool-Use) difiere del ID del repositorio en Hugging Face (aflah/Qwen2.5-0.5B-SFT-Clean-Tool-Use); hay que usar el ID correcto al cargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aflah/Qwen2.5-0.5B-SFT-Clean-Tool-Use
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección de modelos del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
