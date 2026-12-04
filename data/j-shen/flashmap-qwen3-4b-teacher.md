# j-shen/FlashMap-Qwen3-4B-Teacher

## Resumen

FlashMap-Qwen3-4B-Teacher es el modelo maestro ("teacher") del sistema FlashMap, un mecanismo de decodificación especulativa basado en flow matching desarrollado por Jeff Shen, Zhejian Zhou, Ryan Lee, Jonathan May y Shirley Ho. Se trata de un denoiser de bloques que transforma ruido gaussiano en bloques de 16 tokens borrador mediante pasos de Euler de un flujo (Flow Map Language Models), condicionado por los estados ocultos del modelo objetivo Qwen/Qwen3-4B. Su función es servir de referencia para destilar el modelo borrador FlashMap-Qwen3-4B, que es el que se emplea en producción.

El modelo no es un generador de texto autónomo: es un componente auxiliar de aceleración de inferencia que se acopla a Qwen3-4B para proponer tokens candidatos que el modelo objetivo verifica. Comparte arquitectura con el drafter, pero se condiciona a un único tiempo en lugar del inicio y el fin de un salto, y lee su estado únicamente a través de la posterior.

Con 474.806.784 parámetros reales en safetensors, licencia Apache-2.0 y un repositorio de 0,9 GB, se publica exclusivamente con fines de investigación como referencia del drafter FlashMap. No está configurado para SGLang ni vLLM y solo funciona a través del modelo PyTorch de referencia incluido con los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow Map Language Model (denoiser de bloques con pasos de Euler), condicionado por estados ocultos de Qwen3-4B |
| Parametros totales | 474.806.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); MIT (codigo del modelo) |
| Formato de pesos | safetensors, con codigo Python personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

FlashMap-Qwen3-4B-Teacher es un denoiser de bloques que genera 16 tokens borrador a partir de ruido gaussiano mediante pasos de Euler de un flujo, condicionado por los estados ocultos del modelo objetivo Qwen/Qwen3-4B. A diferencia del drafter FlashMap-Qwen3-4B, que se condiciona al inicio y al fin de un salto, este teacher se condiciona a un único tiempo y lee su estado a través de la posterior exclusivamente. El número de pasos de Euler es configurable entre 1 y 32, con 16 por defecto.

El modelo se ha entrenado sobre el dataset mlabonne/open-perfectblend según los metadatos de la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es el uso de flow matching para la generación de borradores especulativos, un enfoque alternativo a los drafters autorregresivos convencionales.

## Capacidades

- Generación de tokens borrador para decodificación especulativa sobre Qwen3-4B: produce bloques de 16 tokens candidatos que el modelo objetivo verifica.
- Denoising por flow matching: transforma ruido gaussiano en tokens mediante pasos de Euler configurables (1 a 32).
- Condicionamiento por estados ocultos: utiliza las representaciones internas del modelo objetivo para guiar la generación.
- Modo de generación especulativa vía `spec_generate` con control de temperatura y número de pasos.
- Reporte de longitud de aceptación (`acceptance_length`) para evaluar la calidad del borrador.
- No soporta tool calling, agentes, visión, audio ni otras capacidades de generación autónoma: es un componente auxiliar, no un modelo de chat.

## Casos de uso

- Investigación en decodificación especulativa: sirve como referencia para estudiar y reproducir el método FlashMap y comparar el teacher con el drafter destilado.
- Destilación de modelos borrador: es la fuente de la que se destila FlashMap-Qwen3-4B, por lo que se usa en pipelines de investigación para generar nuevos drafters.
- Evaluación de acceptance length: permite medir la tasa de aceptación de tokens borrador con distintos números de pasos de Euler (1 a 32) para analizar el compromiso entre calidad y coste.
- Reproducción de resultados del paper: al ejecutarse con el modelo PyTorch de referencia incluido, facilita la replicación de los experimentos publicados en arXiv:2610.24365.
- Estudio de flow matching aplicado a LLM: sirve como caso práctico de Flow Map Language Models condicionados por estados ocultos de un transformer.
- Desarrollo de aceleradores de inferencia: permite experimentar con variantes del denoiser antes de trasladar mejoras al drafter optimizado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en bfloat16 (474,8 M de parámetros), más la VRAM necesaria para el modelo objetivo Qwen3-4B (unos 8 GB en bfloat16).
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para ejecutar conjuntamente teacher y target; A100 o H100 para experimentación a mayor escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que se ejecute junto al modelo objetivo.
- Opciones de despliegue: exclusivamente el modelo PyTorch de referencia incluido con los pesos (`trust_remote_code=True`); no está configurado para SGLang ni vLLM.
- Latencia y throughput: no disponibles. La model card indica que, con muchos pasos, el teacher genera borradores mucho más lentamente que FlashMap-Qwen3-4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashMap-Qwen3-4B-Teacher | 474,8 M | no disponible | Teacher de referencia para destilacion | Apache-2.0 (pesos), MIT (codigo) | Hugging Face, solo PyTorch de referencia |
| FlashMap-Qwen3-4B | no disponible | no disponible | Drafter destilado para produccion | no disponible | Hugging Face |
| Qwen/Qwen3-4B | 4 B (aproximado) | no disponible | Modelo objetivo generador | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo funciona acoplado a Qwen/Qwen3-4B como modelo objetivo.
- No está configurado para SGLang ni vLLM; el despliegue en producción requiere el drafter destilado, no el teacher.
- Con muchos pasos de Euler, la generación de borradores es mucho más lenta que la del drafter FlashMap.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python personalizado incluido en el repositorio.
- Se publica únicamente con fines de investigación; no se documentan sesgos, tasas de alucinación ni comportamiento multilingüe.
- No se dispone de información sobre longitud de contexto, cuantizaciones soportadas ni idiomas.
- La licencia Apache-2.0 de los pesos sigue la de Qwen3; el código del modelo está bajo MIT, lo que conviene verificar antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/j-shen/FlashMap-Qwen3-4B-Teacher
- Drafter FlashMap-Qwen3-4B: https://huggingface.co/j-shen/FlashMap-Qwen3-4B
- Codigo (rama teacher): https://github.com/al-jshen/flashmap/tree/teacher
- Paper: https://arxiv.org/abs/2610.24365
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/mlabonne/open-perfectblend
