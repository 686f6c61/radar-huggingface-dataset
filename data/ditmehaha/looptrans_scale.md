# ditmehaha/looptrans_scale

## Resumen

`looptrans_scale` es un repositorio de artefactos de investigacion publicado por el usuario `ditmehaha` en Hugging Face, no un modelo listo para usar en produccion. Contiene la inicializacion de un estudiante de 15 bloques derivado del modelo text-to-video Wan2.1-T2V-1.3B, un ajuste fino del estudiante a resolucion 240p y cinco estados de entrenamiento intermedios para reanudar experimentos de ablacion arquitectonica con transformer en bucle.

El modelo base es Wan-AI/Wan2.1-T2V-1.3B-Diffusers, un transformer de difusion 3D para generacion de video a partir de texto. El estudiante se obtiene destilando los bloques 1-14 y 20 del profesor (mascara `m1-14x20`), lo que reduce el modelo a 722M de parametros y 15 bloques. El repositorio ocupa 92.5 GB y se publica bajo licencia Apache 2.0.

Su relevancia es experimental: sirve para estudiar arquitecturas con bucles de profundidad, congelacion de escrituras entre pasadas y salidas tempranas en modelos de difusion de video. No hay resultados de benchmarks ni metricas de calidad publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion 3D (WanTransformer3DModel), variante de 15 bloques con posible ejecucion en bucle |
| Parametros totales | 722M (estudiante de 15 bloques) |
| Parametros activos | No aplica (no es MoE); no disponible para el modelo base |
| Longitud de contexto | No disponible (modelo text-to-video, sin ventana de contexto de texto declarada) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp32 |
| Idiomas soportados | No disponible (la generacion de video a partir de texto de Wan2.1 se asocia habitualmente a ingles, pero no se declara aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | Diccionario `torch.save` (`.pt`) con state dict en fp32; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El estudiante es un `WanTransformer3DModel` de 15 bloques construido a partir de los bloques 1-14 y 20 del profesor Wan2.1-T2V-1.3B (mascara `m1-14x20`), destilado durante 19.000 pasos. Los pesos iniciales se guardan en fp32 con 722M de parametros. Las variantes de entrenamiento exploran "loops" de profundidad: pasadas repetidas por la red, congelacion de escrituras en las pasadas 2 a 4 (`A0F`), salidas solo por la ultima pasada (`A0K`) y salidas sobre una pasada aleatoria 2-4 (`A0K·X`), con y sin ancla de la primera pasada (`L3`, `L3-E1`).

El ajuste fino a 240p (81 fotogramas, resolucion 240x416) usa solo la perdida de flow matching `|v - (noise - x0)|^2`, batch global de 8, tasa de aprendizaje 4e-6 tras 500 pasos de warm-up, sigma uniforme con shift 5, dropout de caption de 0.1 y semilla 1. Se guarda el paso 12.000, continuando la receta por defecto de 10.000 pasos. El repositorio incluye, ademas, cinco estados completos de entrenamiento (`state/latest.pt`, pesos crudos y EMA, especificacion del bucle y metricas) para reanudar runs de ablacion.

## Capacidades

- Generacion de video a partir de texto (pipeline `text-to-video`) heredada de Wan2.1-T2V-1.3B.
- Generacion a 240p, 81 fotogramas, 240x416 en el ajuste fino publicado.
- Ejecucion del estudiante con distintas configuraciones de bucle de profundidad, incluyendo congelacion de escrituras y salidas tempranas.
- Reanudacion de entrenamiento desde estados guardados con pesos crudos y EMA.
- No hay soporte declarado de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues no disponibles.

## Casos de uso

- Investigacion en transformers con bucle de profundidad: usar los estados guardados (`loopstudy/l2a0rl3/`, `l2a0fl3/`, `l2a0fl3n1/`, `l2a0kx/`, `l2a0k4/`) para reproducir y comparar ablaciones de escrituras congeladas y salidas tempranas sin reentrenar desde cero.
- Destilacion de modelos de difusion de video: partir de `init/student_m1-14x20_step19000.pt` como inicializacion de un estudiante de 15 bloques (722M) frente a un profesor de 1.3B.
- Ajuste fino ligero de generacion de video: usar `finetune/ft240fm/student_m1-14x20_ft240fm_step12000.pt` como punto de partida para experimentos a 240p con la perdida de flow matching.
- Estudios de eficiencia de parametros: comparar un estudiante de 722M con el modelo base Wan2.1-T2V-1.3B en coste de memoria y velocidad, dentro de un entorno de laboratorio.
- Reproduccion de recetas de entrenamiento: ejecutar `scripts/finetune/ft240_fm.sh` y los scripts de `scripts/arch_ablations/` para validar hiperparametros (batch 8, LR 4e-6, shift 5, dropout 0.1).
- Analisis de convergencia con EMA: los estados guardados incluyen pesos crudos y EMA junto a metricas, utiles para estudiar estabilidad de entrenamiento en bucles de profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del estudiante en fp32 ocupan aproximadamente 2.89 GB en disco (722M parametros); no se declara requisito de VRAM para el pipeline completo de difusion 3D ni para el modelo base.
- GPU recomendadas: no disponible; no se especifican GPU (A100, H100, RTX 4090 u otras) en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; no se confirma ni descarta.
- Opciones de despliegue: los artefactos son state dicts de PyTorch (`.pt`) y no hay formatos GGUF ni integracion declarada con vLLM, llama.cpp, Ollama o TGI. El uso previsto es reanudar entrenamiento con los scripts del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ditmehaha/looptrans_scale (estudiante) | 722M | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers (modelo base) | Aprox. 1.3B (segun nombre del modelo) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (referenciado como base) |
| Otros modelos text-to-video comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio contiene artefactos de investigacion (state dicts `.pt`), no un modelo con inferencia documentada ni demos.
- No hay benchmarks, metricas de calidad ni comparativas publicadas; el rendimiento del estudiante frente al profesor no se puede evaluar con los datos disponibles.
- Los pesos estan en fp32 y en formato `torch.save`, lo que dificulta el despliegue en herramientas de inferencia habituales.
- El ajuste fino a 240p es de baja resolucion (240x416) y 81 fotogramas; no se documenta capacidad para resoluciones mayores.
- Riesgo de sesgos y alucinacion no evaluado en la informacion disponible; al tratarse de un modelo de video, las alucinaciones se manifiestan como artefactos visuales o incoherencias temporales no medidas.
- Idiomas soportados no declarados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y de soporte hace desaconsejable el uso en produccion sin validacion propia.
- La carpeta de estados de entrenamiento reanuda runs concretos de ablacion; usar esos estados fuera de su script asociado puede producir configuraciones incoherentes.

## Enlaces

- Hugging Face: https://huggingface.co/ditmehaha/looptrans_scale
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
