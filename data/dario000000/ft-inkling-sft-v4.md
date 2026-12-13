# dario000000/ft-inkling-sft-v4

## Resumen

ft-inkling-sft-v4 es un adaptador LoRA de ajuste supervisado (SFT) de primera etapa, publicado por el usuario dario000000 sobre el modelo base thinkingmachines/Inkling-2-Mini. Se enmarca en la competición White Circle Halo, en la pista de post-entrenamiento ft-inkling liderada por @riceharvest. El artefacto no es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse junto al modelo base para funcionar.

El adaptador se ha entrenado sobre un conjunto de 791 tareas de sistemas verificadas por ejecución, centradas en PyTorch y Triton, durante 2 épocas. El objetivo declarado es mejorar el comportamiento del modelo base en tareas de generación de código de sistemas de bajo nivel, un nicho donde la corrección ejecutable es el criterio principal de calidad.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental con cero descargas y cero likes en el momento de la consulta, sin model card completa en cuanto a licencia, idiomas o especificaciones técnicas del modelo base. Todo lo que no consta en la información proporcionada se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer, modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (el adaptador LoRA ocupa 0.1 GB en el repo; el base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado con la librería PEFT sobre el modelo thinkingmachines/Inkling-2-Mini. La información disponible no detalla el rango, el alpha, las capas objetivo ni la configuración exacta del entrenamiento. No se especifica si el modelo base es un transformer denso, un MoE o una arquitectura híbrida.

El dataset de entrenamiento es train_sft_v4.jsonl, con 791 tareas de sistemas verificadas por ejecución, orientadas a PyTorch y Triton, y se entrena durante 2 épocas. La verificación por ejecución implica que las respuestas se validan ejecutando el código generado, lo que reduce el ruido de etiquetas en comparación con SFT sobre datos generados sin comprobar. No consta el uso de RLHF, DPO ni otras técnicas de alineación posteriores en esta etapa.

## Capacidades

- Generación de código de sistemas, con foco en PyTorch y Triton, según la composición del dataset de entrenamiento.
- Resolución de tareas de programación verificables por ejecución, dado el criterio de filtrado del dataset.
- Herencia de las capacidades del modelo base thinkingmachines/Inkling-2-Mini, que no se detallan en la información disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de kernels Triton: el adaptador se ha entrenado sobre tareas de Triton verificadas por ejecución, por lo que es adecuado para proponer implementaciones de kernels que luego se validan en un pipeline de tests.
- Optimización de código PyTorch: puede emplearse para reescribir operaciones de tensores o capas de modelos en versiones más eficientes, dado el sesgo del dataset hacia este framework.
- Asistencia en entornos de investigación de sistemas: útil como borrador inicial de código de bajo nivel que un ingeniero revisa y ejecuta antes de integrar.
- Evaluación comparativa de adaptadores: sirve como punto de referencia en la pista ft-inkling de la competición Halo para medir el efecto de un SFT pequeño y verificado por ejecución.
- Fine-tuning incremental: al ser un adaptador LoRA, puede combinarse o continuarse con etapas posteriores de entrenamiento sin tocar los pesos del base.
- Reproducción de experimentos: el repositorio de recetas en GitHub permite replicar el entrenamiento y comparar configuraciones sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.1 GB, por lo que el requisito real de VRAM lo determina el modelo base thinkingmachines/Inkling-2-Mini, cuyas dimensiones no se especifican.
- GPU recomendadas: no disponible, al no conocerse el tamaño del modelo base.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse junto al base mediante la librería peft; el soporte en vLLM, llama.cpp, Ollama o TGI dependerá de la compatibilidad del modelo base, que no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin el base thinkingmachines/Inkling-2-Mini no es utilizable.
- Sesgos conocidos: no documentados; el dataset se limita a tareas de PyTorch y Triton, lo que puede estrechar la distribución de estilos de código hacia ese nicho.
- Riesgo de alucinación: no evaluado en la información disponible; la verificación por ejecución del dataset de entrenamiento no garantiza corrección en producción.
- Licencia no disponible: no puede asumirse uso comercial sin consultar la licencia del modelo base y del adaptador.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe.
- Contexto máximo desconocido: limita el diseño de aplicaciones con entradas largas.
- Artefacto experimental con cero descargas y cero likes: sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dario000000/ft-inkling-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/dario000000/ft-inkling-v5-data
- Código y recetas: https://github.com/riceharvest/halo (rama ft-inkling)
- Writeup de la competición: https://huggingface.co/spaces/dario000000/halo-competition-writeup
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
