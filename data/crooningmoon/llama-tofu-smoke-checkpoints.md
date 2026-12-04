# CrooningMoon/Llama-TOFU-smoke-checkpoints

## Resumen

Llama-TOFU-smoke-checkpoints es un repositorio de artefactos de investigación publicado por el usuario CrooningMoon que contiene tres checkpoints de prueba (smoke test) generados durante la validación del pipeline de un experimento de *unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning). No se trata de un modelo entrenado para uso productivo: cada checkpoint corresponde a un modelo Llama afinado sobre TOFU tras únicamente 3 pasos de optimizador (semilla 99) de una rama de desaprendizaje, y su propósito declarado es verificar que la ruta de entrenamiento y exportación funciona correctamente.

Los tres artefactos se construyen sobre los finetunes TOFU publicados por el proyecto open-unlearning, que a su vez parten de los modelos Instruct de Meta: Llama 3.2 1B, Llama 3.2 3B y Llama 3.1 8B. El autor indica explícitamente que no son modelos desaprendidos útiles y que no se reclama ningún resultado sobre ellos. El repositorio ocupa 25,0 GB y los pesos se guardan en bfloat16 mediante `save_pretrained` de `transformers`.

Su relevancia es metodológica, no de rendimiento: sirve como referencia para quienes reproducen pipelines de unlearning y necesitan ejemplos de salida intermedios, así como para verificar la compatibilidad de herramientas de carga con checkpoints derivados de Llama. La licencia aplicable es la Llama 3.1/3.2 Community License, con las restricciones de uso aceptable correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.x Instruct); variantes de 1B, 3B y 8B |
| Parametros totales | 1B (Llama 3.2 1B), 3B (Llama 3.2 3B), 8B (Llama 3.1 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de los modelos base Llama 3.1/3.2) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1-and-llama3.2-community (Llama 3.1 y Llama 3.2 Community License) |
| Formato de pesos | safetensors (bfloat16, guardados con `transformers` `save_pretrained`) |

## Arquitectura y entrenamiento

Cada checkpoint es un modelo Llama Instruct de la familia 3.x (transformer decoder-only con atención causal estándar) que ha pasado por dos etapas de ajuste: primero un finetune completo sobre TOFU publicado por open-unlearning, y después 3 pasos de optimizador de una rama de unlearning con semilla 99. No se documentan hiperparámetros, tamaño del dataset, composición de tokens ni uso de RLHF/DPO en la información disponible; el autor solo declara la semilla y el número de pasos.

El propósito del entrenamiento es exclusivamente de validación de infraestructura: comprobar que el pipeline de entrenamiento y exportación produce artefactos cargables en formato safetensors. No hay innovaciones técnicas asociadas (ni decodificación especulativa, ni atención lineal, ni variantes arquitectónicas); se trata de checkpoints intermedios de un experimento mayor de desaprendizaje sobre TOFU.

## Capacidades

- Generación de texto conversacional heredada de los modelos base Llama 3.1/3.2 Instruct.
- Razonamiento e instrucciones generales en la medida en que lo permitan los modelos base.
- Capacidad de código y matemáticas heredada del modelo base, sin evaluación específica en este repositorio.
- Soporte de tool calling / function calling: no documentado en este repositorio (depende del modelo base subyacente).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Advertencia: al haberse entrenado solo 3 pasos sobre TOFU, el comportamiento real puede desviarse del modelo base y no debe asumirse ninguna capacidad concreta.

## Casos de uso

- Validación de pipelines de unlearning: usar los checkpoints como referencia para comprobar que un script de entrenamiento y exportación produce safetensors cargables con `transformers`, comparando la estructura de los tres tamaños.
- Pruebas de integración de herramientas de carga: verificar que frameworks como `transformers`, vLLM o llama.cpp aceptan checkpoints derivados de Llama 3.1/3.2 con pesos bfloat16 antes de lanzar experimentos completos.
- Reproducibilidad de experimentos TOFU: servir como punto de partida documentado (semilla 99, 3 pasos) para quienes replican el pipeline de open-unlearning y necesitan artefactos intermedios de control.
- Docencia e investigación en machine unlearning: ilustrar el flujo completo desde un modelo Instruct hasta un checkpoint intermedio de desaprendizaje, con tres escalas (1B, 3B, 8B) para estudiar el efecto del tamaño.
- Pruebas de regresión de infraestructura: comparar hashes, tamaños y estructura de los safetensors entre ejecuciones para detectar cambios no intencionados en el pipeline.
- Benchmarking de herramientas de cuantización: partir de estos pesos bfloat16 para generar versiones GGUF/AWQ y validar que las conversiones no rompen la carga del modelo, sin esperar calidad de salida útil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se reclama ningún resultado para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16 (aproximada, sin overhead de runtime): ~2 GB para el 1B, ~6 GB para el 3B y ~16 GB para el 8B.
- GPU recomendadas: RTX 4090 o A100/H100 para el 8B en bfloat16; RTX 3060/4060 o superiores para el 1B y el 3B.
- Cabe en GPU de consumo: sí, los tres modelos en bfloat16 caben en GPUs consumer con VRAM suficiente (8B requiere ~16 GB, por lo que una RTX 4090 de 24 GB es adecuada; en 12 GB habría que cuantizar).
- Opciones de despliegue: `transformers` (formato nativo safetensors); vLLM, llama.cpp, Ollama o TGI no están verificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-TOFU-smoke-checkpoints (este repo) | 1B / 3B / 8B | no disponible | no evaluado (3 pasos de entrenamiento) | Llama 3.1/3.2 Community | Hugging Face, 0 descargas |
| open-unlearning/tofu_Llama-3.2-1B-Instruct_full | 1B | no disponible | finetune TOFU completo | Llama 3.2 Community | Hugging Face (modelo base de este repo) |
| open-unlearning/tofu_Llama-3.1-8B-Instruct_full | 8B | no disponible | finetune TOFU completo | Llama 3.1 Community | Hugging Face (modelo base de este repo) |
| Meta Llama 3.1 8B Instruct | 8B | 128K (según model card de Meta) | benchmarks públicos de Meta | Llama 3.1 Community | Hugging Face |

La comparación relevante es con los finetunes TOFU completos de open-unlearning, de los que estos checkpoints son versiones intermedias tras solo 3 pasos; no son alternativas funcionales a los modelos base ni a los finetunes completos.

## Limitaciones y advertencias

- No son modelos desaprendidos útiles: solo 3 pasos de optimizador, por lo que el efecto del unlearning es prácticamente nulo y el autor no reclama resultados.
- Riesgo elevado de comportamiento degenerado o inconsistente respecto al modelo base, al ser checkpoints intermedios de un pipeline de prueba.
- Sesgos: no documentados; se heredan los de los modelos Llama 3.1/3.2 Instruct y los del dataset TOFU, sin evaluación en este repositorio.
- Riesgo de alucinación: no evaluado; no debe asumirse ningún nivel de fiabilidad.
- Idiomas y contexto: no disponibles en la información proporcionada; dependen de los modelos base.
- Licencia: Llama 3.1/3.2 Community License, con obligación de cumplir la Acceptable Use Policy de Meta (Llama 3.1: https://llama.meta.com/llama3_1/use-policy; Llama 3.2: USE_POLICY.md en las carpetas 3.2). Uso comercial sujeto a los términos de dicha licencia.
- No aptos para producción: el autor los describe como "throwaway checkpoints" y el repositorio tiene 0 descargas y 0 likes.
- Tamaño del repositorio de 25,0 GB, lo que implica coste de almacenamiento y descarga considerable para artefactos sin valor de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CrooningMoon/Llama-TOFU-smoke-checkpoints
- Modelo base 1B: https://huggingface.co/open-unlearning/tofu_Llama-3.2-1B-Instruct_full
- Modelo base 3B: https://huggingface.co/open-unlearning/tofu_Llama-3.2-3B-Instruct_full
- Modelo base 8B: https://huggingface.co/open-unlearning/tofu_Llama-3.1-8B-Instruct_full
- Política de uso aceptable Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Política de uso aceptable Llama 3.2: USE_POLICY.md incluido en las carpetas 3.2 del repositorio
