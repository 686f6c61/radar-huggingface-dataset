# doubtsjohn/zils-lite-w52-d1

## Resumen

zils-lite-w52-d1 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario doubtsjohn bajo licencia Apache-2.0. Segun la model card, se trata de un "decision body" para el sistema Zils, etiquetado como `d3-lite`, lo que sugiere que el modelo esta orientado a tareas de toma de decisiones dentro de una arquitectura o pipeline mayor denominado Zils.

El modelo cuenta con 852.985.920 parametros segun los metadatos del Hub y un tamano de repositorio de 1,7 GB, lo que es coherente con pesos en precision de 16 bits para un modelo de aproximadamente 0,85 mil millones de parametros. Al derivar de Qwen3.5-0.8B, hereda la arquitectura transformer del modelo base, aunque la model card no proporciona detalles adicionales sobre el proceso de entrenamiento, los datos utilizados ni las capacidades especificas del ajuste.

Su relevancia actual es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, publicado recientemente (diciembre de 2026) y con una documentacion minima. Resulta util principalmente como ejemplo de fine-tune ligero sobre la familia Qwen3.5 para tareas de decision, pero no hay evidencia publicada de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un fine-tune de Qwen/Qwen3.5-0.8B, un modelo de aproximadamente 0,85 mil millones de parametros. La etiqueta `qwen3_5` y la presencia de `custom_code` en los tags sugieren que la arquitectura requiere codigo personalizado para su carga, probablemente porque el modelo base Qwen3.5 introduce componentes propios no estandarizados en la libreria `transformers`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card unicamente describe el modelo como un "decision body" para Zils (`d3-lite`), sin detallar el proceso de entrenamiento ni las innovaciones tecnicas del ajuste.

## Capacidades

- Generacion de texto y razonamiento basico, heredados del modelo base Qwen3.5-0.8B.
- Toma de decisiones dentro del sistema Zils, segun la descripcion de la model card ("decision body").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion y enrutamiento de decisiones en pipelines de agentes: el modelo puede actuar como "decision body" dentro de Zils para elegir entre acciones candidatas, aprovechando su tamano reducido (0,85B) para inferencia de baja latencia.
- Prototipado rapido de asistentes ligeros: al caber en GPU de consumo, sirve para experimentar con fine-tunes de Qwen3.5 sin infraestructura dedicada.
- Evaluacion de tecnicas de ajuste fino sobre modelos pequenos: util como referencia para comparar el efecto de un fine-tune de decision frente al modelo base Qwen3.5-0.8B.
- Componente de sistemas multi-modelo: puede integrarse como submodelo especializado en decisiones mientras un modelo mayor gestiona la generacion principal.
- Investigacion academica sobre modelos de decision de bajo coste: su licencia Apache-2.0 facilita el uso en estudios comparativos.
- Despliegue en entornos con recursos limitados: con 1,7 GB de pesos en fp16, es viable en GPUs de gama media o incluso CPU con cuantizacion, aunque no se han publicado cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp16 (pesos de 852.985.920 parametros); en cuantizacion de 8 bits rondaria 0,9 GB y en 4 bits unos 0,5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre, como RTX 3050, RTX 4060, RTX 4090, A100 o H100 (estas ultimas sobredimensionadas para este tamano).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: al requerir `custom_code`, es necesario usar `transformers` con `trust_remote_code=True`; no se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-w52-d1 | 852.985.920 | No disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | No disponible en esta ficha | Apache-2.0 (segun modelo base) | Hugging Face |
| Otros fine-tunes de Qwen3.5-0.8B | ~0,8B | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe datos de entrenamiento, capacidades ni evaluaciones, lo que dificulta validar su comportamiento en produccion.
- Riesgo de alucinacion: al ser un modelo de 0,85B, la probabilidad de generar contenido incorrecto es alta, especialmente fuera del dominio de decision para el que fue ajustado.
- Sesgos conocidos: no disponibles; al heredar de Qwen3.5-0.8B, podria arrastrar los sesgos del modelo base, pero no se han documentado.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la presencia de `custom_code` implica revisar el codigo personalizado incluido en el repositorio antes de desplegarlo.
- Caveat para produccion: con 0 descargas y 0 likes, no hay evidencia de uso real ni de mantenimiento del modelo; se recomienda evaluarlo exhaustivamente antes de adoptarlo.
- Requiere `trust_remote_code`: la carga del modelo implica ejecutar codigo del autor, lo que conlleva riesgos de seguridad si no se audita.

## Enlaces

- Hugging Face: https://huggingface.co/doubtsjohn/zils-lite-w52-d1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
