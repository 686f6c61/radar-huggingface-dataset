# CxyGodKiss/cxy_kiss_h3

## Resumen

Cxy Kiss H3 es un LoRA especializado para el modelo de generación de vídeo MiniMax H3, desarrollado por el usuario CxyGodKiss (también presente en Civitai con el mismo nombre de usuario). Su objetivo concreto es mejorar la generación de interacciones de beso entre dos personajes en vídeos sintéticos, prestando especial atención al contacto bucal, la continuidad del movimiento y la calidad global de la interacción. No se trata de un modelo base, sino de un adaptador de bajo rango que se aplica sobre MiniMax H3 para sesgar la generación hacia ese tipo de movimiento.

El proyecto se ha iterado en varias versiones. La versión V0.3 se entrenó con aproximadamente 300 vídeos de un conjunto amplio y diverso, orientado a aprender el movimiento en distintas escenas y poses. La versión V0.4 se entrenó con 77 vídeos cuidadosamente seleccionados, principalmente a resolución 768, con un conjunto más enfocado en muestras de alta calidad, y según el autor el checkpoint de 500 pasos ofrece los mejores resultados en sus pruebas.

Es relevante ahora porque demuestra una práctica habitual en el ecosistema de generación de vídeo open source: adaptadores LoRA pequeños y muy específicos que modifican el comportamiento de un modelo base grande sin reentrenarlo. El repositorio ocupa 1,9 GB, no registra descargas y cuenta con 7 likes en el momento de la consulta; la información técnica disponible es escasa y proviene casi por completo de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de generación de vídeo MiniMax H3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base recomendado usa un checkpoint int8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 1,9 GB; compatible con flujos ComfyUI para MiniMax H3) |

## Arquitectura y entrenamiento

El adaptador es un LoRA pensado para el modelo de vídeo MiniMax H3, no un transformer de lenguaje. La model card no detalla la arquitectura interna del adaptador (rango, módulos objetivo, número de parámetros) ni la del modelo base. El entrenamiento se organizó en dos iteraciones documentadas: V0.3 con unos 300 vídeos de un dataset amplio y diverso para aprender el movimiento de beso en distintas escenas y poses, y V0.4 con 77 vídeos seleccionados, entrenados principalmente a resolución 768 frente al enfoque anterior a 512, con énfasis en muestras de movimiento de alta calidad y mejora del detalle bucal.

La conclusión que extrae el autor es que un dataset curado con cuidado puede ser más eficaz que aumentar el número de vídeos de entrenamiento. No se documentan datos sobre número de pasos totales, composición exacta del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales. El checkpoint recomendado de V0.4 es el de 500 pasos.

## Capacidades

- Modificación del comportamiento de MiniMax H3 para generar interacciones de beso entre dos personajes con mayor naturalidad y coherencia.
- Mejora del contacto bucal y del detalle de la boca, especialmente en V0.4 a resolución 768.
- Mayor continuidad del movimiento en la interacción entre personajes.
- Funciona como adaptador sobre el modelo base MiniMax H3 Hybrid FL2VA / Ref2VA, no de forma autónoma.
- Compatible con flujos de ComfyUI para MiniMax H3; se recomiendan flujos Ref2VA.
- Se puede combinar con el LoRA de aceleración MiniMax H3 Turbo V4 (fuerza recomendada 1.0).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Producción de vídeo narrativo con escenas románticas: aplicar el LoRA con fuerza 0.5–1.0 sobre MiniMax H3 para generar planos de beso entre personajes con movimiento continuo y contacto bucal creíble.
- Previsualización de storyboards: generar clips rápidos de interacción entre personajes para validar la puesta en escena antes de una producción final, usando el checkpoint V0.4 de 500 pasos.
- Flujos Ref2VA con imágenes de referencia: emplear los flujos recomendados por el autor para mantener la identidad de los personajes mientras se genera la interacción.
- Iteración creativa en ComfyUI: ajustar la fuerza del LoRA según el prompt y las imágenes de referencia para explorar distintas características de movimiento.
- Prototipado de contenido para redes o animación: generar clips cortos de interacción entre personajes con el modelo base int8 y el LoRA de aceleración Turbo V4 para reducir tiempos de muestreo.
- Investigación sobre adaptadores de vídeo: usar el caso como referencia de cómo un dataset curado de 77 vídeos a 768 puede superar a uno de 300 a 512 en una tarea de movimiento específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta observaciones cualitativas del autor: el checkpoint de 500 pasos de V0.4 ofrece los mejores resultados en sus pruebas y mejora el detalle bucal y la claridad visual frente al entrenamiento a 512.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base MiniMax H3, no del LoRA; el checkpoint recomendado es `minimax_h3_hybrid_fl2va_ref2va_b25-49-int8`, lo que sugiere que se puede ejecutar en cuantización int8.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el uso de un checkpoint int8 apunta a que el modelo base está pensado para entornos con memoria limitada, pero no se confirma.
- Opciones de despliegue: ComfyUI con un flujo compatible con MiniMax H3; se recomiendan flujos Ref2VA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vídeo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre LoRAs comparables para MiniMax H3 ni sobre adaptadores equivalentes en otros modelos de vídeo. Los datos disponibles no permiten una comparación rigurosa de parámetros, contexto, rendimiento o disponibilidad.

| Modelo | Tipo | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cxy Kiss H3 | LoRA de vídeo | MiniMax H3 | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un LoRA de vídeo específico para MiniMax H3; no funciona de forma autónoma ni con otros modelos base.
- Los resultados varían según el modelo base, el flujo de trabajo, los prompts, las imágenes de referencia y los ajustes de muestreo, tal como advierte el autor.
- Distintas fuerzas del LoRA producen características de movimiento diferentes; requiere ajuste empírico.
- No hay información sobre sesgos, riesgo de alucinación visual, limitaciones de idioma ni evaluación de calidad objetiva.
- El contenido generado (interacciones de beso) puede requerir revisión según la política de uso de la plataforma o del producto donde se integre.
- La licencia apache-2.0 se declara en la model card, pero conviene verificar que se aplica también a los pesos del adaptador y no solo al repositorio.
- El repositorio no registra descargas y la documentación técnica es mínima; no hay garantías de mantenimiento ni soporte.
- No se documentan requisitos de hardware ni compatibilidad verificada con versiones concretas de ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/CxyGodKiss/cxy_kiss_h3
- Cuenta de Civitai del autor: no disponible como URL directa en la información proporcionada (el autor indica que usa el mismo nombre de usuario, CxyGodKiss)
- Paper, blog o repositorio adicional: no disponible
