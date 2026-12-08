# investtherapy/shrismriti-1b5b-maths

## Resumen

Shrismriti-1b5b-maths es un adaptador LoRA publicado por el usuario investtherapy sobre el modelo base Qwen/Qwen2.5-Math-1.5B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino supervisado (SFT) mediante la librería TRL de Hugging Face, empaquetado con PEFT 0.22.0. El repositorio contiene únicamente los pesos del adaptador (0,5 GB), por lo que para su uso es imprescindible cargar también el modelo base Qwen2.5-Math-1.5B-Instruct.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Math-1.5B, orientada específicamente a razonamiento matemático y con soporte de conversación multi-turno. El ajuste parece orientado a reforzar el comportamiento en tareas de matemáticas, aunque la model card no documenta el dataset, el número de pasos ni los hiperparámetros empleados.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin descargas ni validación pública, sin licencia declarada y sin benchmarks. Resulta útil como ejemplo de flujo de trabajo con TRL y PEFT, pero no como candidato para producción sin una evaluación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Math-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,5B en el modelo base; el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32 768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estándar de la familia Qwen2.5) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros de la familia Qwen2.5, especializado en matemáticas y ajustado para seguir instrucciones en formato conversacional. El adaptador LoRA introduce matrices de bajo rango en las capas del modelo base, lo que permite ajustar el comportamiento sin modificar los pesos originales.

El entrenamiento se realizó con SFT (supervised fine-tuning) usando TRL 0.29.1, PEFT 0.22.0, Transformers 5.26.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni la configuración de LoRA (rango, alpha, capas objetivo). El nombre del artefacto ("soup_maths_output") sugiere un ajuste orientado a matemáticas, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento matemático y resolución de problemas aritméticos y algebraicos (presuntamente reforzado por el ajuste, aunque no se documenta).
- Generación de código y matemáticas aplicadas, en la medida en que lo soporte el modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con LoRA y TRL: el repositorio sirve como ejemplo práctico de cómo empaquetar un adaptador SFT sobre un modelo de matemáticas, útil para desarrolladores que quieran replicar el flujo.
- Evaluación comparativa de ajustes matemáticos: se puede cargar junto al modelo base Qwen2.5-Math-1.5B-Instruct para medir el efecto del adaptador en tareas de aritmética y álgebra con un conjunto de validación propio.
- Prototipado de tutores matemáticos: el modelo base está orientado a explicar pasos de resolución; el adaptador podría usarse en demos de resolución guiada, siempre con validación humana.
- Generación de ejercicios y soluciones: para entornos educativos de bajo riesgo, con revisión posterior por parte de un docente.
- Investigación sobre sobreajuste en SFT: al ser un ajuste pequeño y sin documentación, es un caso útil para estudiar cómo afecta el SFT al comportamiento del modelo base en dominios específicos.
- Base para futuros ajustes: el adaptador puede servir como punto de partida para entrenamientos adicionales con DPO o RLHF, aunque requeriría documentar primero su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade un consumo mínimo adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en muchos casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama no soportan adaptadores PEFT directamente salvo conversión previa a GGUF; vLLM y TGI admiten adaptadores LoRA en algunas configuraciones, pero no está documentado para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shrismriti-1b5b-maths (este) | 1,5B (base) + adaptador LoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 32 768 tokens (según model card del base) | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente utilizado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens | Apache 2.0 | Hugging Face, muy popular |
| DeepSeek-Math-1.3B | 1,3B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sin licencia declarada: la model card incluye un campo de licencia vacío, lo que impide conocer las condiciones de uso comercial. No debe usarse en producción sin aclarar este punto.
- Sin documentación del entrenamiento: no se especifican dataset, hiperparámetros de LoRA, número de pasos ni criterios de evaluación, lo que dificulta reproducir o auditar el ajuste.
- Riesgo de sobreajuste: al ser un SFT sobre un modelo pequeño y especializado, es probable que el adaptador degrade capacidades generales del modelo base; no hay evidencia en sentido contrario.
- Riesgo de alucinación: el modelo base Qwen2.5-Math-1.5B puede generar pasos matemáticos incorrectos con apariencia de corrección; el adaptador no corrige este riesgo y podría amplificarlo si el dataset de entrenamiento contenía errores.
- Idiomas no documentados: no se puede garantizar un comportamiento correcto fuera del inglés o del chino, idiomas habituales del modelo base.
- Cero descargas y cero likes: no hay evidencia de uso real ni de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-08): el repositorio parece un experimento reciente o con metadatos inconsistentes; conviene verificar su estado antes de confiar en él.
- Uso en producción no recomendado sin evaluación propia: al no haber benchmarks ni licencia clara, cualquier despliegue debería ir precedido de una batería de pruebas específica del dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/investtherapy/shrismriti-1b5b-maths
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
