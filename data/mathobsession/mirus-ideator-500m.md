# MathObsession/mirus-ideator-500m

## Resumen

Mirus Ideator 0.6B es un adaptador LoRA experimental publicado por el usuario MathObsession sobre el modelo base Qwen/Qwen3-0.6B. No es un modelo entrenado desde cero: se trata de un adaptador de rango 16 entrenado mediante aprendizaje supervisado para generar "blueprints" de producto a partir de plantillas. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato PEFT/safetensors bajo licencia Apache 2.0.

El propio autor advierte de que el entrenamiento no se completó: el run falló durante la carga del dataset de proyectos después de guardar el checkpoint, y la evaluación de las salidas generadas está pendiente. El mejor paso guardado fue el 1200, con una pérdida de validación de 0,03399, y el generador se detuvo en el paso 1955 por límite de tiempo de pared. El autor indica explícitamente que la pérdida de validación no debe interpretarse como evidencia de originalidad, viabilidad o calidad del producto.

Su relevancia es limitada y de carácter experimental: sirve como ejemplo de adaptador LoRA de bajo coste sobre un modelo pequeño de 0,6B, pero no está conectado a ninguna aplicación en producción ni cuenta con resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA de rango 16 sobre el modelo base |
| Parametros totales | No disponible (el adaptador LoRA es una fracción del modelo base Qwen3-0.6B, cuyo tamaño exacto no se detalla en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT; requiere cargar por separado el modelo base Qwen/Qwen3-0.6B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 acoplado a Qwen/Qwen3-0.6B, un transformer de 0,6 mil millones de parámetros. El entrenamiento consistió en aprendizaje supervisado sobre completaciones de "blueprints" de producto derivadas de plantillas. El mejor paso registrado fue el 1200, con una pérdida de tokens de validación de 0,03399387374520302; el entrenamiento se detuvo en el paso 1955 al alcanzar el límite configurado de tiempo de pared.

El autor señala que el dataset de entrenamiento proviene de fuentes importadas con declaraciones de licencia registradas en `dataset_summary.json`, y que los objetivos son blueprints de producto generados a partir de plantillas. Advierte de que una pérdida de tokens baja puede reflejar un formato repetitivo en lugar de calidad real. No se incluyen los registros de entrenamiento en bruto ni campos personales de las fuentes. El componente de puntuación de dos torres y el índice de cobertura de proyectos propuestos no llegaron a completarse, ya que el run falló durante la carga del dataset de proyectos tras guardar este checkpoint.

## Capacidades

- Generación de texto orientada a completar blueprints de producto a partir de plantillas.
- Aprendizaje supervisado sobre un modelo base de razonamiento y generación de texto (Qwen3-0.6B).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas aparece vacío en la información del repositorio).
- No se documentan capacidades especiales como modo de pensamiento, visión o audio.
- Evaluación de las salidas generadas pendiente según el propio autor.

## Casos de uso

- Prototipado experimental de generación de blueprints de producto: el adaptador puede completar plantillas de descripción de producto, aunque sin evaluación publicada que respalde la calidad de las salidas.
- Investigación sobre adaptadores LoRA de bajo rango: sirve como referencia de un run de ajuste fino con rango 16 sobre un modelo de 0,6B y pérdida de validación registrada.
- Reproducción de experimentos de fine-tuning supervisado: el repositorio documenta paso óptimo, pérdida de validación y límite de tiempo, lo que permite replicar el procedimiento.
- Estudio de fallos en pipelines de entrenamiento: el caso ilustra un run interrumpido por un fallo en la carga del dataset de proyectos tras guardar el checkpoint.
- Base para experimentos de comparación con Qwen3-0.6B sin adaptar: permite medir el efecto del adaptador frente al modelo base en tareas de generación de plantillas.
- Docencia y formación en PEFT: ejemplo práctico de carga de un adaptador con la librería PEFT y safetensors sobre un modelo base descargado por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico reportado es la pérdida de tokens de validación de 0,03399387374520302 en el paso 1200, que el autor advierte explícitamente que no debe interpretarse como evidencia de calidad, originalidad o viabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen3-0.6B, el requisito vendrá determinado por el modelo base (del orden de unos pocos GB en precisión completa, menor con cuantización), aunque no se proporcionan cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no documentada; el tamaño del modelo base (0,6B) sugiere que podría ejecutarse en GPU de consumo, pero no hay confirmación en la ficha.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base Qwen/Qwen3-0.6B; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirus Ideator 0.6B (adaptador LoRA) | Adaptador rango 16 sobre Qwen3-0.6B | No disponible | Sin benchmarks publicados; evaluación pendiente | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-0.6B (modelo base) | 0,6B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de 0,6B de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo experimental: el autor indica que el entrenamiento no se completó y que el run falló durante la carga del dataset de proyectos.
- Evaluación pendiente: no hay resultados de generación ni de ranking sobre conjuntos de validación retenidos.
- La pérdida de validación baja (0,03399) puede reflejar un formato repetitivo derivado de plantillas, no calidad real del contenido generado.
- No está conectado a la aplicación Mirus en producción.
- No es un modelo entrenado desde cero ni contiene los pesos originales de los investigadores; requiere descargar el modelo base Qwen/Qwen3-0.6B por separado.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Idiomas soportados: no disponibles; no hay garantía de cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de evaluación desaconsejan su uso en producción.
- No se incluyen los registros de entrenamiento en bruto ni campos personales de las fuentes.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/MathObsession/mirus-ideator-500m
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Librería PEFT: https://huggingface.co/docs/peft
