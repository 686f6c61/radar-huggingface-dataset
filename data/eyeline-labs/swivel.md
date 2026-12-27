# Eyeline-Labs/Swivel

## Resumen

Swivel es un modelo de investigacion de generacion de video image-to-video con control de movimiento 6-DoF (seis grados de libertad), desarrollado por Eyeline-Labs. Su propuesta central es aprender control de movimiento consciente de rotacion a partir de videos del mundo real: mide como se mueven y giran las partes de un video real, representa cada parte como un cubo y genera un video desde un primer fotograma que sigue esos cubos. El mismo checkpoint tambien puede hacer inpainting de una region enmascarada de un video.

Tecnicamente es un fine-tuning de `alibaba-pai/Wan2.2-Fun-A14B-Control`, un modelo Wan2.2 de tipo MoE con expertos de alto y bajo ruido. El repositorio (57,2 GB) contiene ambos expertos (`ckpt/`) y ejemplos (`examples/`) con primeros fotogramas, cubos y prompts. Se publica bajo licencia Apache 2.0 y el autor lo describe explicitamente como una exploracion de investigacion para demostracion e inspiracion, no como un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video, con expertos de alto y bajo ruido (MoE), fine-tuned desde Wan2.2-Fun-A14B-Control |
| Parametros totales | No disponible (el modelo base es A14B; el tamano exacto de Swivel no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (generacion de video; no se especifica numero de fotogramas por clip) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 57,2 GB con carpeta `ckpt/`) |

## Arquitectura y entrenamiento

Swivel parte de Wan2.2-Fun-A14B-Control, un modelo de difusion de video con arquitectura MoE que combina dos expertos (alto ruido y bajo ruido) para el proceso de denoising. Sobre esa base, los autores realizan un fine-tuning para anadir condicionamiento de movimiento 6-DoF: el modelo recibe un primer fotograma y una representacion de "cubos" que codifica como se mueven y rotan las partes del video, y genera un clip coherente con ese movimiento.

El entrenamiento se apoya en videos del mundo real para aprender control de rotacion, un grado de libertad que los modelos previos de control de movimiento tenian dificultades para modelar. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video image-to-video a partir de un primer fotograma.
- Control de movimiento 6-DoF mediante representacion de cubos que describe como se mueven y giran las partes de la escena.
- Control de movimiento consciente de rotacion, aprendido de videos del mundo real.
- Inpainting de regiones enmascaradas en un video (el mismo checkpoint).
- Condicionamiento por prompt textual (los ejemplos incluyen prompts junto a primeros fotogramas y cubos).
- No se dispone de informacion sobre tool calling, capacidad de agentes, capacidades multilingues ni modos de razonamiento.

## Casos de uso

- Prototipado de control de camara en video generativo: usar los cubos para especificar translaciones y rotaciones de la camara y generar un clip que las respete, util como prueba de concepto en investigacion de movimiento.
- Investigacion en control de movimiento 6-DoF: servir como punto de partida reproducible para estudiar como los modelos de difusion aprenden rotaciones y movimientos complejos a partir de videos reales.
- Edicion de video con inpainting: reemplazar una region enmascarada de un video (objetos o fondos) manteniendo la coherencia temporal.
- Generacion de transiciones y animacion de fotogramas: animar a partir de un primer fotograma con control explicito del desplazamiento y giro de las partes, util en previsualizacion de ideas de animacion.
- Benchmark academico: comparar estrategias de condicionamiento de movimiento basadas en representaciones 3D (cubos) frente a condicionamientos clasicos (pose, trayectorias).
- Demostraciones e inspiracion creativa: el autor lo indica explicitamente como modelo de demostracion para desarrolladores e investigadores que quieran evaluar el enfoque antes de construir sobre el.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 57,2 GB, por lo que la descarga y el almacenamiento requieren al menos ese espacio.
- Es el tamano de un modelo del orden de 14B parametros activos; no se dispone de cifras oficiales de VRAM para inferencia.
- No se ha publicado una lista de GPU recomendadas, ni si cabe en GPU de consumo como RTX 4090.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI u otras) ni latencia o throughput estimados.
- El codigo de referencia se encuentra en el repositorio de GitHub del proyecto; consulte alli los requisitos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swivel | No disponible (base A14B) | No disponible | No disponible | Apache 2.0 | Hugging Face y GitHub |
| Wan2.2-Fun-A14B-Control | A14B | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Otros modelos image-to-video con control de movimiento | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor lo describe como una exploracion de investigacion "para demostracion e inspiracion solamente", no como un modelo para produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre riesgo de alucinacion visual.
- No se especifican idiomas soportados ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del modelo y la ausencia de validacion de calidad para produccion deben tenerse en cuenta antes de desplegarlo.
- No se dispone de datos de cuantizacion ni de requisitos de memoria detallados, lo que dificulta planificar el despliegue.
- El repositorio de 57,2 GB y la dependencia de un modelo base A14B implican una infraestructura de inferencia considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Eyeline-Labs/Swivel
- Proyecto: https://eyeline-labs.github.io/Swivel
- Paper (arXiv 2612.36404): https://arxiv.org/abs/2612.36404
- Codigo: https://github.com/Eyeline-Labs/Swivel
- Modelo base: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
