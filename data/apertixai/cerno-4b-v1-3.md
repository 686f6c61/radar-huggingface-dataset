# apertixai/cerno-4b-v1.3

## Resumen

Cerno 4B v1.3 es un modelo de decisión ("System One") desarrollado por apertixai, afinado a partir de Qwen/Qwen3.5-4B. A diferencia de un modelo generativo al uso, no produce texto: recibe un *estado* (cualquier texto o JSON) junto con un conjunto de preguntas tipadas y devuelve una distribución de probabilidad sobre cada opción de cada pregunta. Los tipos de pregunta soportados son elección múltiple con criterios explícitos (de 2 a 255 opciones) y sí/no; las preguntas de escala valorada se declaran no soportadas.

El modelo resuelve el problema de clasificación y enrutamiento determinista en pipelines de agentes: en lugar de pedir a un LLM que "razone" y genere una respuesta, se obtiene una probabilidad calibrada por opción, lo que permite umbrales y guardarraíles reproducibles. Con 4.205.751.296 parámetros en bf16 y licencia Apache 2.0, se posiciona como la variante de 4B de la familia Cerno, que abarca desde 2B hasta 31B y una rama multimodal (Cerno-VL).

Es relevante ahora porque cubre el hueco de la evaluación de decisiones como tarea medible: el autor publica el Decision Index 0.3, una suite de 37 benchmarks y 140.178 peticiones, con un índice público de 69,38 para esta versión. El modelo se sirve exclusivamente con el motor de inferencia propio del repositorio, que aplica los ajustes de `decider_config.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-4B), adaptada a decisión tipada sin generación |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros, y se afina como clasificador de decisiones tipadas. La innovación central no está en la arquitectura base sino en la interfaz: cada pregunta de una petición recibe su propio prompt y su propio forward pass, y la cabeza produce una probabilidad por opción. No hay decodificación autoregresiva ni generación de texto; por eso el autor advierte que las pilas de serving genéricas y la generación de texto dan respuestas incorrectas con estos pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. El autor no detalla innovaciones de atención ni decodificación especulativa; la única referencia técnica de serving es el motor del repositorio cerno-inference, que aplica los ajustes de `decider_config.json`. La versión 1.3 es la cuarta release de la rama 4B, posterior a la v1.2.

## Capacidades

- Clasificación de decisiones tipadas: elección múltiple con criterios explícitos (2 a 255 opciones) y preguntas de sí/no.
- Salida de probabilidad por opción y por pregunta, sin generación de texto.
- Soporte de múltiples preguntas por petición, cada una con su propio prompt y forward pass.
- Entrada de estado en texto libre o JSON.
- Uso como guardarraíl en pipelines de agentes (por ejemplo, decidir si una llamada a herramienta debe ejecutarse sin confirmación).
- No soporta preguntas de escala valorada.
- Capacidades multilingües: no disponibles.
- No dispone de tool calling, agentes multi-step ni modo thinking propios; su función es precisamente sustituir el razonamiento generativo por decisiones probabilísticas.

## Casos de uso

- Guardarraíl de llamadas a herramientas en agentes: dado el comando o la llamada a herramienta y una serie de preguntas de sí/no (¿es destructivo?, ¿coincide con la petición del usuario?, ¿tiene efecto externo?), el modelo devuelve probabilidades que el orquestador compara con umbrales antes de ejecutar.
- Enrutamiento de tickets de soporte: clasificar cada petición en una de las categorías del sistema de colas mediante elección múltiple con criterios explícitos, aprovechando la salida probabilística para derivar a revisión humana cuando la confianza es baja.
- Moderación de contenido: preguntas de sí/no sobre categorías de riesgo, con probabilidad por categoría y umbrales ajustables por política.
- Validación de salidas en pipelines de CI/CD: comprobar si un cambio generado cumple criterios definidos (¿modifica datos de producción?, ¿respeta la política de estilo?) antes de fusionar.
- Clasificación de documentos y correos: asignar etiquetas tipadas a estados en texto o JSON, con soporte de varias preguntas por documento.
- Toma de decisiones en sistemas de recomendación o scoring: convertir reglas de negocio en preguntas de elección múltiple y usar las probabilidades como señal de scoring.
- Despliegue de bajo coste en entornos con H200: 139 ms de mediana por petición en una H200 con una petición a la vez, adecuado para guardarraíles síncronos en línea.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Resultado |
|---|---|---|
| Decision Index 0.3 public suite (37 benchmarks, 140.178 peticiones) | Índice público, ejecución completa | 69,38 |
| Decision Index 0.3 public suite | Peticiones respondidas | 140.178 de 140.178 |

El índice público es la ejecución de validación del board, no su ranking; el ruido entre ejecuciones es de aproximadamente 0,1 a 0,2 puntos. El Full score del board (sobre tests privados) está pendiente. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,4 GB de pesos más overhead de activaciones y del motor; se recomienda reservar al menos 12-16 GB.
- GPU recomendadas: H200 (medición oficial de 139 ms de mediana por petición, una petición a la vez); A100 y H100 como alternativas de centro de datos.
- GPU de consumo: los pesos en bf16 caben en tarjetas con 16 GB o más (RTX 4090, RTX 4080, etc.); no se han publicado mediciones en estas tarjetas.
- Despliegue: exclusivamente mediante el motor del repositorio cerno-inference (rama 4b-v1.3), con torch 2.14.1, transformers 5.17.0 y flash-linear-attention 0.5.2. Las pilas genéricas (vLLM, llama.cpp, Ollama, TGI) no están soportadas y producen respuestas incorrectas.
- Latencia: 139 ms de mediana por petición en una H200, una petición a la vez. Throughput con concurrencia no disponible.

## Comparativa con modelos similares

Comparación dentro de la familia Cerno (índice público del Decision Index 0.3, text 0.3):

| Modelo | Base | Parámetros | Índice público |
|---|---|---|---|
| Cerno 31B v1 | Gemma-4-31B-it | 31B | 71,45 |
| Cerno 27B v1.1 | Qwen3.8-27B | 27B | 69,73 |
| Cerno 4B v1.3 | Qwen3.5-4B | 4,2B | 69,38 |
| Cerno 9B v1.2 | Qwen3.5-9B | 9B | 66,83 |
| Cerno 2B v1.0 | Qwen3.5-2B | 2B | 62,94 |

Cerno 4B v1.3 iguala prácticamente al 27B (69,38 frente a 69,73) con una sexta parte de parámetros, y supera al 9B de la misma familia. No se dispone de comparación con modelos de decisión de otros proveedores en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generar texto ni con pilas de serving genéricas; el autor advierte que dará respuestas incorrectas.
- Solo admite elección múltiple con criterios explícitos y preguntas de sí/no; las preguntas de escala valorada no están soportadas.
- El índice público de 69,38 es la ejecución de validación del board, no su ranking; el Full score sobre tests privados está pendiente y el dato no está verificado.
- Ruido entre ejecuciones de 0,1 a 0,2 puntos en el índice público.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible; puede limitar el tamaño del estado de entrada en documentos largos.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de clasificación probabilística, el riesgo se traslada a calibración de umbrales.
- Sesgos conocidos no documentados.
- Licencia Apache 2.0, permisiva para uso comercial; conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Requiere el motor de inferencia propio y versiones concretas de dependencias (torch 2.14.1, transformers 5.17.0, flash-linear-attention 0.5.2), lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apertixai/cerno-4b-v1.3
- Cerno 2B v1.0: https://huggingface.co/apertixai/cerno-2b-v1.0
- Cerno-VL-4B-v1.0: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Cerno 31B v1: https://huggingface.co/apertixai/cerno-31b-v1
- Código de inferencia (rama 4b-v1.3): https://github.com/apertixsk/cerno-inference/tree/4b-v1.3
- Dataset Decision Index runs: https://huggingface.co/datasets/apertixai/cerno-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
