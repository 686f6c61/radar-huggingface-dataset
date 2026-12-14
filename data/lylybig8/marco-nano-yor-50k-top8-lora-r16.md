# lylybig8/Marco-Nano-yor-50k-top8-lora-r16

## Resumen

Marco-Nano-yor-50k-top8-lora-r16 es un checkpoint de ajuste fino (LoRA de rango 16) sobre el modelo base lylybig8/Marco-Nano-Base, publicado por el usuario lylybig8 en Hugging Face. El nombre sugiere un entrenamiento sobre datos yoruba con 50 000 ejemplos ("yor-50k"), una configuración MoE con top-8 expertos activos y un adaptador LoRA de rango 16. El repositorio contiene pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando están presentes.

El modelo se enmarca en una familia de artefactos de entrenamiento multilingües con arquitectura de mezcla de expertos (MoE), según las etiquetas de la model card. Se trata de un artefacto de investigación y no de un modelo listo para producción: la model card no documenta pipeline, licencia, idiomas soportados ni métricas de evaluación.

La relevancia de esta ficha es limitada por la escasez de información publicada. No hay resultados de benchmarks, no se especifica el tamaño total de parámetros ni la longitud de contexto, y el repositorio (0,9 GB) contiene principalmente estados de entrenamiento. Se recomienda tratarlo como material de auditoría y reproducibilidad más que como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), top-8 expertos activos, según tags de la model card; detalles de capas y atención no disponibles |
| Parametros totales | no disponible |
| Parametros activos | top-8 expertos (número de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | multilingüe según tag; lista concreta no disponible (el sufijo "yor" sugiere yoruba) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA r16 y checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

La información disponible indica una arquitectura de mezcla de expertos con enrutamiento top-8, es decir, cada token activa ocho expertos por capa. El ajuste se realizó mediante LoRA de rango 16 sobre el modelo base lylybig8/Marco-Nano-Base, lo que implica que los pesos publicados son adaptadores de bajo rango más posibles estados de entrenamiento, no un modelo completo fusionado. El nombre del repositorio apunta a un conjunto de datos de aproximadamente 50 000 ejemplos en yoruba.

No se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio incluye checkpoints intermedios y estados de optimizador, pero la propia model card advierte que los directorios de checkpoint sin archivos de pesos no deben asumirse reanudables. Los adaptadores pueden conservar rutas de servidor originales en sus configuraciones, por lo que es necesario cargar explícitamente el repositorio Base público correspondiente.

## Capacidades

- Generación de texto multilingüe: el tag "multilingual" sugiere cobertura de varios idiomas, aunque no se detalla cuáles.
- Ajuste específico para yoruba: el sufijo "yor-50k" indica un entrenamiento orientado a este idioma de África Occidental.
- Razonamiento y generación condicionados por el modelo base: las capacidades heredadas de Marco-Nano-Base no están documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Al ser un adaptador LoRA, requiere cargarse junto al modelo base para su uso.

## Casos de uso

- Investigación en ajuste eficiente: el adaptador LoRA r16 sirve como ejemplo reproducible de cómo ajustar un modelo MoE multilingüe con recursos limitados, comparando el adaptador con el modelo base.
- Experimentación con yoruba: evaluación de la calidad de generación en yoruba tras un ajuste de 50 000 ejemplos, útil para proyectos de preservación lingüística.
- Auditoría de artefactos de entrenamiento: el repositorio incluye estados de optimizador y checkpoints, lo que permite estudiar dinámicas de entrenamiento y reproducibilidad.
- Punto de partida para ajustes posteriores: el adaptador puede servir como inicialización para fine-tuning adicional en otros idiomas de bajos recursos.
- Docencia y formación: ejemplo didáctico de estructura de repositorio LoRA con metadatos originales preservados en `original_metadata/`.
- Evaluación comparativa de enrutamiento MoE: análisis de cómo el ajuste LoRA afecta a la distribución de expertos activados en un modelo top-8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el tamaño total de parámetros del modelo base. El adaptador LoRA en sí ocupa una fracción de 0,9 GB, pero la inferencia requiere cargar el modelo base completo.
- GPU recomendadas: no disponible; depende del tamaño de Marco-Nano-Base.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: al ser un adaptador LoRA en safetensors, es compatible con frameworks que soporten carga de adaptadores (PEFT, vLLM con LoRA, TGI). No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia con información pública suficiente (parámetros, contexto, licencia) para establecer una comparación rigurosa. El propio modelo base lylybig8/Marco-Nano-Base carece de ficha técnica detallada en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de licencia documentada: no se puede determinar si el uso comercial está permitido.
- Sin métricas de evaluación: no hay evidencia publicada de calidad, lo que desaconseja su uso en producción.
- Model card mínima: no se especifican idiomas, contexto, parámetros ni datos de entrenamiento.
- Riesgo de alucinación: inherente a modelos generativos sin evaluación publicada; no cuantificado.
- Sesgos: no documentados; el ajuste en yoruba podría introducir sesgos específicos del corpus utilizado, desconocido.
- Checkpoints no reanudables: la model card advierte que los directorios sin pesos no deben asumirse reanudables.
- Rutas de servidor en configuraciones de adaptadores: pueden requerir corrección manual para cargar el modelo base correcto.
- Repositorio de 0,9 GB: gran parte del contenido son estados de entrenamiento, no pesos desplegables.
- Fecha de creación futura (2026-12-14): metadato anómalo que sugiere posible error de publicación o repositorio de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-yor-50k-top8-lora-r16
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
