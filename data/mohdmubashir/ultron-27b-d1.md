# MOHDMUBASHIR/ULTRON-27B-D1

## Resumen

ULTRON-27B-D1 es un conjunto de adaptadores LoRA publicados por Mohammed Mubashir Uddin Faraz (equipo ULTRON, curso WPI CS541, otoño de 2026) sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo completo, sino de dos adaptadores finales (pares de semillas 0 y 1, paso 295) resultantes de un experimento de destilación por profesor (teacher distillation) sobre un modelo de 27.000 millones de parámetros. El repositorio ocupa 0,9 GB y contiene únicamente los pesos de los adaptadores, los ficheros de configuración y los metadatos de integridad.

El objetivo del experimento es evaluar si la destilación desde un profesor de mayor capacidad (Qwen/Qwen3.8-Flash-Next-FP8) mejora las capacidades de razonamiento y resolución de problemas de programación del estudiante. La receta combina entropía cruzada (peso 0,75) con una divergencia KL por buckets hacia la distribución del profesor sobre sus 64 tokens más probables (peso 0,25), con una temperatura de 1. El entrenamiento usó soluciones verificadas a problemas de programación públicos y las distribuciones de tokens almacenadas del profesor.

Es relevante como artefacto de investigación reproducible: la model card documenta hiperparámetros con hash, digests de manifiesto y rutas originales en el clúster, pero también advierte de que el análisis confirmatorio del estudio (K = 2) no se completó y de que no existe ninguna cifra de resultado K = 2. Por tanto, debe tratarse como material de investigación sin tuning de seguridad, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); adaptadores LoRA sobre capas lineales |
| Parametros totales | 27.000 millones (modelo base; los adaptadores LoRA son un subconjunto, r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantizacion y computo en BF16 (segun el ejemplo de carga); no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-qwen-community-1.0-notice (obras derivadas del estudiante Apache-2.0 y del profesor bajo Qwen Community License 1.0) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el base no se incluye |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros. La configuración LoRA usa r=16, alpha=32, dropout 0 y se aplica a todas las capas lineales. El entrenamiento se realizó sobre el base cuantizado en 4-bit NF4 con doble cuantizacion y computo en BF16, en modo determinista, con AdamW, un epoch, micro-batch 1, clipping de gradiente 1,0 y learning rate pico de 1e-5 con decaimiento coseno a lo largo de 295 actualizaciones y sin warm-up.

La innovación metodológica es la función de pérdida de destilación: 0,75 × entropía cruzada más 0,25 × divergencia KL por buckets hacia la distribución del profesor, calculada sobre sus 64 tokens más probables, con la etiqueta think como bucket propio y un bucket de cola para el resto de la masa de probabilidad. Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos junto con las distribuciones de tokens del profesor almacenadas sobre ellas; según la model card, ningún elemento del conjunto de test reservado se usó para entrenar.

## Capacidades

- Generación de texto y razonamiento: heredadas del base Qwen3.8-27B, con un ajuste orientado a problemas de programación.
- Resolución de problemas de programación: el entrenamiento se realizó específicamente sobre soluciones verificadas a problemas públicos, por lo que el adaptador está especializado en este dominio.
- Modo de razonamiento con etiquetas think: la pérdida de destilación trata la etiqueta de cierre de razonamiento como un bucket propio, lo que sugiere soporte del formato de pensamiento del base.
- Tool calling / function calling: no documentado en la información disponible; dependería del base.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para los adaptadores.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio): el ejemplo de carga usa AutoModelForImageTextToText, lo que sugiere que el base es multimodal, pero la model card no detalla capacidades de visión para los adaptadores.

## Casos de uso

- Investigación en destilación de conocimiento: reproducir el experimento D1 con los hiperparámetros documentados (λ 0,75, τ 1, lr 1e-5, 295 pasos) para estudiar el efecto de la KL por buckets frente a entropía cruzada pura en modelos de 27B.
- Evaluación comparativa de adaptadores: cargar los pares de semillas 0 y 1 y comparar su comportamiento en tareas de programación para medir la varianza entre semillas del mismo procedimiento.
- Generación asistida de código en entornos de investigación: usar el adaptador como generador de soluciones candidatas a problemas de programación, con revisión humana obligatoria dado que no hay tuning de seguridad.
- Estudio de formatos de razonamiento: analizar cómo el tratamiento de la etiqueta think como bucket separado afecta a la estructura de las cadenas de razonamiento generadas.
- Base para experimentos de alineación posteriores: partir de estos adaptadores como punto de control intermedio en pipelines de investigación que estudien DPO o RLHF sobre modelos destilados.
- Docencia y reproducibilidad: servir como ejemplo documentado de publicación de artefactos de investigación con manifiestos sha256 y trazabilidad de rutas de clúster, útil en cursos de machine learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el análisis confirmatorio del estudio (K = 2) no se completó y que no existe ninguna cifra de resultado K = 2; por tanto, no se reporta ningún resultado de comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 27B en 4-bit NF4 con doble cuantizacion ocupa aproximadamente 14-16 GB solo en pesos; con overhead de activaciones y contexto, se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 completo; RTX 4090 (24 GB) o A6000 (48 GB) para la carga en 4-bit del ejemplo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) usando cuantizacion 4-bit; en BF16 completo requiere múltiples GPU o una A100/H100.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (ruta documentada); vLLM, llama.cpp, Ollama o TGI no están documentados para estos adaptadores y requerirían conversión o fusión previa con el base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ULTRON-27B-D1 | 27B (base) + LoRA r=16 | no disponible | Apache-2.0 + Qwen Community 1.0 | safetensors (adaptadores) | Destilación de investigación, sin benchmarks publicados |
| Qwen/Qwen3.8-27B | 27B | no disponible | Apache-2.0 | safetensors | Modelo base sin ajuste de destilación |
| Qwen/Qwen3.8-Flash-Next-FP8 | no disponible | no disponible | Qwen Community 1.0 | FP8 | Profesor usado en la destilación |
| ULTRON-27B-D2 (pilot) | 27B (base) + LoRA | no disponible | misma familia | safetensors | Variante piloto del mismo estudio |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación sin tuning de seguridad: no debe desplegarse en producción sin evaluación y alineación adicionales.
- Análisis confirmatorio incompleto: el estudio registrado K = 2 no se completó y no existe ninguna cifra de resultado; la model card no reporta ningún resultado de comparación.
- Una tercera ejecución D1 (par de semillas 2) terminó antes del paso final y no se publica, lo que limita la reproducibilidad completa del brazo D1.
- Sesgos conocidos: no documentados en la información disponible; hereda los del base Qwen3.8-27B.
- Riesgo de alucinación: no cuantificado; aplicable el del base, potencialmente amplificado en dominios fuera de programación por el ajuste específico.
- Limitaciones de contexto e idioma: no documentadas para los adaptadores; dependen del base.
- Restricciones de licencia: al ser obra derivada del profesor bajo Qwen Community License 1.0, se aplican sus condiciones: el uso comercial a gran escala (más de 100 millones de usuarios activos mensuales o más de 20 millones de dólares de ingresos mensuales) exige mostrar el nombre del modelo de forma destacada en la interfaz; el negocio de Model-as-a-Service o AI Work Assistant requiere una licencia separada de Qwen antes de cualquier uso comercial.
- Carga no trivial: cada adapter_config.json conserva una ruta de clúster como base_model_name_or_path, por lo que es obligatorio pasar el modelo base explícitamente al cargar.
- El repositorio no incluye checkpoints de optimizador, adaptadores intermedios, logs ni registros, lo que impide reanudar el entrenamiento desde el estado publicado.

## Enlaces

- Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Código y guía de reproducción: https://github.com/machackgo/ULTRON-VERLX
- Release relacionada D2-pilot: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Pilotos: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
- Adaptadores intermedios: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
