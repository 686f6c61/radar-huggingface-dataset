# ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH

## Resumen

Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH es un empaquetado comunitario del modelo multimodal Ornith 1.5 35B-A3B del equipo Ornith, adaptado para su ejecución en Apple Silicon mediante el framework MLX. El paquete combina los pesos de texto cuantizados a 6 bits publicados por el equipo Ornith, la torre de visión original en bf16 restaurada y el modelo borrador DFlash del mismo equipo, todo ello empaquetado por ahmedihamdy para la aplicación Astronomical.

El modelo resuelve el problema de ejecutar un modelo MoE multimodal de 35.000 millones de parámetros en un Mac con memoria unificada, aplicando cuantización afín de 6 bits a los expertos y 8 bits a los routers, y añadiendo decodificación especulativa mediante un árbol de borradores (draft-tree) que acelera la generación en texto predecible como el código.

Es relevante porque demuestra que un MoE multimodal de gran tamaño puede correr de forma privada y local en hardware de consumo Apple, con licencia MIT y sin modificar ningún peso respecto a las fuentes originales. La arquitectura subyacente es un transformer de mezcla de expertos con torre de visión, aunque el autor no detalla la longitud de contexto ni el número de parámetros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con torre de visión; familia qwen3_5_moe |
| Parametros totales | 35.107.180.016 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín en expertos, 8 bits en routers, grupo de tamaño 64; torre de visión en bf16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) identificado con la arquitectura `qwen3_5_moe`, con 35.107.180.016 parámetros totales. Los pesos de texto están cuantizados en MLX con expertos afines de 6 bits, routers de 8 bits y tamaño de grupo 64. Sobre ellos se restaura la torre de visión original en bf16, compuesta por 27 bloques y 447 millones de parámetros, junto con sus configuraciones de preprocesado de imagen y vídeo. El paquete incluye además un modelo borrador DFlash de 6 capas (5 de ventana deslizante y 1 de atención completa) que lee 8 de las 40 capas del modelo principal.

La innovación técnica principal es la decodificación especulativa mediante DFlash: el borrador propone los siguientes tokens y el modelo principal verifica todas las propuestas en un solo paso, conservando únicamente las que habría generado él mismo. Esto garantiza que cada token emitido sea decisión del modelo principal, mientras que el borrador solo determina cuántos tokens llegan por paso. El rendimiento de esta técnica es mayor en texto predecible como el código. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Comprensión de imágenes y respuesta a preguntas sobre ellas (image-text-to-text).
- Procesamiento de vídeo, según la presencia de `video_preprocessor_config.json`.
- Generación de código, con aceleración notable mediante decodificación especulativa.
- Decodificación especulativa con árbol de borradores (draft-tree) para reducir la latencia.
- Ejecución local y privada en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede responder preguntas sobre fotografías sin que los datos salgan del Mac, gracias a la torre de visión de 447 millones de parámetros restaurada en bf16.
- Generación de código en el editor: la decodificación especulativa con DFlash acelera la emisión de tokens en texto predecible, lo que reduce la latencia percibida al autocompletar funciones o fragmentos de código.
- Asistente de documentación técnica: puede redactar y explicar código en inglés de forma privada, adecuado para equipos que no pueden enviar código propietario a servicios en la nube.
- Procesamiento de capturas de pantalla o diagramas: al aceptar entradas de imagen, puede extraer texto y describir el contenido de interfaces, útil para tareas de accesibilidad o auditoría.
- Prototipado e investigación en local: investigadores pueden experimentar con un MoE multimodal de 35B sin infraestructura de GPU, usando memoria unificada de un Mac de 48 GB o más.
- Análisis de vídeo breve: la configuración de preprocesado de vídeo permite tareas de descripción o resumen de clips en entornos sin conexión.
- Evaluación de decodificación especulativa: sirve como banco de pruebas para medir el impacto del árbol de borradores DFlash en distintas cargas de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: aproximadamente 27,8 GB.
- Memoria: unos 27,2 GB de memoria de modelo; en la práctica se recomienda un Mac con 48 GB o más.
- GPU: Apple Silicon; las kernels de decodificación especulativa aprovechan las unidades matriciales de la GPU de la familia M5 para acelerar la decodificación.
- En Macs sin GPU M5 o con menos memoria el modelo sigue funcionando, pero decodifica un token a la vez, sin borrador.
- Despliegue: aplicación Astronomical para macOS 14 o posterior (gratuita y de código abierto); el paquete está pensado para MLX y no se documentan otros motores como vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles de forma numérica; la decodificación especulativa solo aporta ventaja en hardware M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH | 35,1B totales (activos no disponibles) | no disponible | MIT | Hugging Face, MLX |
| ornith-ai/Ornith-1.5-35B-A3B | 35,1B totales (activos no disponibles) | no disponible | MIT | Hugging Face, pesos originales |
| ornith-ai/Ornith-1.5-35B-A3B-MLX-6bit | 35,1B totales (activos no disponibles) | no disponible | MIT | Hugging Face, MLX sin visión ni borrador |

Las tres variantes comparten los mismos pesos base. La diferencia de este paquete es la restauración de la torre de visión y la inclusión del borrador DFlash, sin cambios en los pesos.

## Limitaciones y advertencias

- Es un paquete comunitario, no una versión oficial del equipo Ornith.
- Solo se declara soporte de inglés; el rendimiento en castellano no está documentado.
- No se especifican la longitud de contexto ni los parámetros activos, lo que dificulta planificar cargas de contexto largo.
- La decodificación especulativa solo acelera en hardware M5; en otros Macs el rendimiento será de un token por paso.
- Requiere al menos 48 GB de memoria unificada para un uso práctico con borrador.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fiabilidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para producción.
- La licencia MIT permite uso comercial, pero conviene revisar el fichero NOTICE para la procedencia de cada componente.

## Enlaces

- [Hugging Face: ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH](https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision-DFLASH)
- [ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision](https://huggingface.co/ahmedihamdy/Ornith-1.5-35B-A3B-MLX-6bit-vision)
- [ornith-ai/Ornith-1.5-35B-A3B-MLX-6bit](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX-6bit)
- [ornith-ai/Ornith-1.5-35B-A3B](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B)
- [ornith-ai/Ornith-1.5-35B-A3B-DFlash](https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-DFlash)
- [Astronomical](https://getastronomical.com/)
- [Descargas de Astronomical](https://github.com/aosama/astronomical/releases/latest)
