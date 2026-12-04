# abide1622/krea2-lora-perky-booty-v1

## Resumen

Krea 2 Perky Booty LoRA (v1) es un adaptador LoRA de concepto para el modelo de generacion de imagenes Krea 2, desarrollado por el usuario abide1622. Su proposito es modificar la forma de los gluteos en las imagenes generadas por Krea 2 Raw, actuando como un ajuste fino de bajo rango sobre el modelo base. Se trata de una primera version experimental, entrenada sobre un conjunto de datos muy reducido y sin leyendas descriptivas.

El adaptador se apoya en la arquitectura del modelo base Krea 2 Raw, un modelo de difusion texto-a-imagen del que no se detallan especificaciones tecnicas en la informacion disponible. El LoRA tiene un rango de 16 y se distribuye como un unico archivo de pesos de aproximadamente 0,1 GB, lo que lo hace muy ligero en comparacion con el modelo base.

Su relevancia es limitada y muy especifica: sirve como ejemplo de flujo de trabajo de entrenamiento de LoRAs de concepto con ai-toolkit sobre Krea 2, y esta dirigido a usos no comerciales segun la licencia del dataset de entrenamiento. No se han publicado resultados de benchmarks ni metricas de calidad subjetiva mas alla de una prueba de humo estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Raw |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; rango 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License; uso no comercial (dataset CC BY-NC 4.0) |
| Formato de pesos | no disponible (repo de 0,1 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 entrenado con ai-toolkit sobre Krea 2 Raw en precision bf16. El entrenamiento uso 1.950 pasos (50 por imagen), batch size 1, optimizador AdamW de 8 bits con tasa de aprendizaje 1e-4, programacion de ruido por flow matching con pasos lineales, resolucion 1024 con buckets de relacion de aspecto y una unica GPU NVIDIA B200. El paquete de flujo de trabajo esta fijado como krea2-lora v1 y la imagen del entrenador como ostris/aitoolkit:0.13.23.

El conjunto de datos consta de 39 imagenes sin leyendas, cada una entrenada unicamente con la palabra disparadora, sin mascaras. Antes del entrenamiento cada imagen se restauro ligeramente con un upscaler fotografico y se redimensiono a un lado corto de 1024, sin pasar por generacion. La validacion consistio en una comprobacion estructural (256 modulos, rango 16, todas las claves coincidentes con Krea 2 Raw) y una prueba de humo con la misma semilla con y sin el LoRA, con una diferencia absoluta media de pixeles de 24,8 frente a un umbral de aprobado de 4,0.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el modelo base Krea 2 Raw.
- Modificacion de la forma de los gluteos mediante la palabra disparadora p3rkyb00ty, colocada al inicio del prompt.
- Funciona junto a otros LoRAs de cuerpo y estilo, segun indica el autor.
- Compatible con checkpoints basados en Krea 2 Turbo (probado a 8 pasos, CFG 1, sampler euler y scheduler simple).
- Pensado para vistas traseras o de tres cuartos traseras en las que las caderas y los gluteos esten en el encuadre.
- Sin capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagen.
- Capacidades multilingues: no disponibles (dependen del modelo base y no se documentan).

## Casos de uso

- Experimentacion en entrenamiento de LoRAs de concepto: sirve como referencia reproducible para estudiar el flujo de ai-toolkit sobre Krea 2 Raw, dado que el autor publica la configuracion y los ajustes del entrenamiento.
- Pruebas de composicion corporal en ilustracion de personajes: permite ajustar la silueta en vistas traseras para bocetos o arte conceptual, combinado con otros LoRAs de estilo.
- Investigacion sobre sobreajuste con datasets pequenos: al entrenarse con 39 imagenes sin leyendas, es un caso util para analizar como el modelo aprende el aspecto global del conjunto ademas de la forma objetivo.
- Evaluacion de compatibilidad entre LoRAs: el autor lo ha ejecutado a fuerzas de 0,6 a 2,0 junto a otros adaptadores, lo que permite estudiar interacciones entre LoRAs.
- Pruebas de inferencia en checkpoints Turbo: valido para medir el comportamiento del adaptador con pocos pasos (8) y CFG 1 en pipelines rapidos.
- Docencia y demostracion de licencias y trazabilidad: el repo incluye NOTICE, la licencia y los archivos de configuracion, util como ejemplo de publicacion responsable de un adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la diferencia absoluta media de pixeles de 24,8 en la prueba de humo con la misma semilla, frente a un umbral de aprobado de 4,0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por separado; depende del modelo base Krea 2 Raw, cuyos requisitos no se documentan en la informacion proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una NVIDIA B200.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en si ocupa unos 0,1 GB, pero el modelo base condiciona el requisito real.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a difusion texto-a-imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRAs de concepto comparables ni especificaciones del modelo base que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Primera version: el dataset es pequeno (39 imagenes) y no tiene leyendas, por lo que todo el contenido de las imagenes de entrenamiento queda ligado a la palabra disparadora, no solo la forma corporal objetivo.
- Solo para sujetos adultos: el autor indica que esta pensado para imagenes de personas adultas.
- Contenido marcado como not-for-all-audiences; requiere criterio en su uso y difusion.
- Licencia no comercial: el dataset de entrenamiento es CC BY-NC 4.0, por lo que el LoRA se ofrece unicamente para uso no comercial.
- Sujeta a la Krea 2 Community License por ser una modificacion del modelo Krea 2; no es un producto oficial de Krea ni esta respaldado por Krea.
- La fuerza optima no esta establecida: se ha probado entre 0,6 y 2,0 sin concluir un valor mejor.
- Riesgo de sobreajuste al estilo y aspecto del conjunto de entrenamiento, con posible degradacion de la diversidad de las imagenes generadas.
- No se documentan sesgos, comportamiento multilingue ni limites de contexto del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/abide1622/krea2-lora-perky-booty-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/abide1622/perky-booty
- Paquete de flujo de trabajo krea2-lora v1: https://huggingface.co/abide1622/ldc-workflow-krea2-lora/tree/v1
- Repositorio ai-toolkit: https://github.com/ostris/ai-toolkit
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://huggingface.co/abide1622/krea2-lora-perky-booty-v1/blob/main/LICENSE-Krea-2.pdf
