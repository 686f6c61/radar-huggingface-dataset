# KonradDalla/npc-mind-soma

## Resumen

`KonradDalla/npc-mind-soma` es un repositorio de pesos que contiene `mmm_v6_soma_int8.onnx`, una exportación a ONNX con cuantización int8 del modelo de movimiento SOMA de NVIDIA MotionBricks. El modelo no es un modelo de lenguaje, sino un modelo generativo de movimiento y animación que el proyecto de código abierto NPC Mind emplea para construir transiciones (in-betweens) entre clips de animación en el navegador, ejecutando la inferencia con `onnxruntime-web` sobre WASM dentro de un Web Worker.

El autor del repositorio, KonradDalla, redistribuye el archivo sin modificar su función, únicamente cuantizado para reducir el tamaño (el repositorio ocupa 0,3 GB) y acelerar la ejecución en CPU. La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para un caso de uso muy concreto (animación de NPC en el navegador), no de un modelo generalista, y la información pública disponible es mínima.

No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados; la model card solo describe el propósito del archivo y su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de movimiento SOMA de NVIDIA MotionBricks; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | no disponible (modelo de animación, no lingüístico) |
| Licencia | NVIDIA Open Model Agreement (etiqueta `license:other`; el código MotionBricks es Apache-2.0) |
| Formato de pesos | ONNX (`mmm_v6_soma_int8.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo SOMA de NVIDIA MotionBricks: la model card únicamente indica que se trata de un modelo de movimiento y animación, exportado a ONNX y cuantizado a int8. No se especifican el tipo de red (transformer, difusión, modelo autorregresivo de movimiento u otro), el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

El único detalle técnico relevante es el modo de despliegue: el archivo está pensado para ejecutarse en el navegador mediante `onnxruntime-web` con backend WASM en un Web Worker, lo que condiciona las decisiones de exportación y cuantización (priorizar tamaño reducido y velocidad en CPU). El repositorio se describe como una redistribución sin cambios funcionales respecto al modelo original de NVIDIA, solo cuantizada.

## Capacidades

- Generación de movimiento para animación: produce transiciones (in-betweens) entre clips de animación, según la descripción del proyecto NPC Mind.
- Integración en el navegador: ejecutable con `onnxruntime-web` (WASM) dentro de un Web Worker, sin necesidad de GPU ni servidor de inferencia.
- Uso en el motor de NPC Mind: se carga mediante el parámetro `?neuModel=` apuntando a la URL del archivo ONNX.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo; no aplican a este tipo de modelo.

## Casos de uso

- Transiciones de animación en juegos web: el modelo genera in-betweens entre clips de animación de un NPC para suavizar cambios de estado (por ejemplo, de reposo a caminar) sin necesidad de precalcular cada transición en el motor.
- Animación procedural de NPC en el navegador: al ejecutarse con `onnxruntime-web` sobre WASM, permite animar personajes no jugadores en aplicaciones web sin backend de inferencia ni GPU en el cliente.
- Prototipado rápido de sistemas de animación: sirve como pieza de referencia para integrar modelos de movimiento cuantizados en pipelines de animación basados en ONNX.
- Reducción de peso en distribución web: la cuantización int8 y el formato ONNX facilitan servir el modelo como recurso estático (0,3 GB de repositorio) en lugar de depender de un servicio externo.
- Investigación sobre cuantización de modelos de movimiento: el artefacto permite evaluar el impacto de int8 en la calidad de las transiciones generadas frente al modelo original de NVIDIA.
- Integración en motores de juego basados en JavaScript/TypeScript: el uso de un Web Worker aísla la inferencia del hilo principal, lo que permite mantener la interactividad del juego mientras se calculan transiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el despliegue previsto es en CPU mediante WASM, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no aplica para el caso de uso documentado (ejecución en navegador con `onnxruntime-web` sobre WASM).
- Compatibilidad con GPU de consumo: no disponible; el diseño apunta a ejecución en CPU del cliente.
- Opciones de despliegue: `onnxruntime-web` con backend WASM en un Web Worker; también podría ejecutarse con ONNX Runtime en otros entornos, aunque no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (modelos generativos de movimiento para animación). Los datos públicos de este repositorio no incluyen parámetros, contexto ni métricas de calidad que permitan comparar con otros modelos de movimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KonradDalla/npc-mind-soma | no disponible | no aplica | no disponible | NVIDIA Open Model Agreement | ONNX int8 en Hugging Face |
| Alternativas de modelos de movimiento | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura, parámetros, datos de entrenamiento ni métricas, lo que impide evaluar la calidad de las transiciones generadas.
- Licencia restrictiva: el modelo se distribuye bajo NVIDIA Open Model Agreement, no bajo una licencia open source permisiva; es necesario revisar el acuerdo antes de cualquier uso comercial o redistribución.
- El código MotionBricks es Apache-2.0, pero los pesos del modelo quedan sujetos al acuerdo de NVIDIA; no deben confundirse ambas licencias.
- Ejecución en navegador: el rendimiento real depende del dispositivo del cliente y del soporte de WASM; no hay datos de latencia publicados.
- Sin soporte lingüístico ni de texto: no es adecuado para tareas de NLP, razonamiento o generación de código.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento o comunidad.
- Riesgo de sobreajuste a un caso de uso concreto: el archivo está pensado para NPC Mind y no se documenta su comportamiento fuera de ese contexto.
- Fecha de creación futura en los metadatos (2026-12-17): conviene verificar la procedencia y autenticidad del artefacto antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KonradDalla/npc-mind-soma
- Archivo del modelo: https://huggingface.co/KonradDalla/npc-mind-soma/resolve/main/mmm_v6_soma_int8.onnx
- Acuerdo de licencia: https://huggingface.co/KonradDalla/npc-mind-soma/blob/main/NVIDIA-Open-Model-Agreement.txt
