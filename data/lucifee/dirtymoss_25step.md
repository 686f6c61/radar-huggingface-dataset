# Lucifee/DirtyMoss_25step

## Resumen

DirtyMoss_25step es un modelo de difusion texto-a-imagen derivado de DirtyMossV2, publicado por el usuario Lucifee en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion a formato GGUF con cuantizacion Q8 calibrada mediante Importance Matrix (iMatrix) a partir de los pesos originales en FP16. El objetivo declarado es la inferencia en dispositivos moviles, en concreto mediante el runner Nightmare, y la preservacion de texturas faciales finas (poros, microporos y detalle de piel).

El modelo pertenece a la familia de difusion DiT (Diffusion Transformer) asociada a la arquitectura Z-Image, segun las etiquetas del repositorio, y cuenta con 5.082.308.608 parametros (aproximadamente 5,08 mil millones), lo que se traduce en un repositorio de 5,6 GB. La model card lo presenta como un checkpoint afinado a 25 pasos de muestreo, de ahi el sufijo del nombre.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de cuantizacion consciente de la importancia de pesos orientado a movil, un nicho donde la mayoria de los modelos de difusion de alta calidad no caben por limitaciones de memoria. La licencia es openrail y el autor original de la arquitectura y los pesos se atribuye a Sateluco (DirtyMossV2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), familia Z-Image, texto-a-imagen |
| Parametros totales | 5.082.308.608 (aprox. 5,08 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin contexto de texto autorregresivo) |
| Tipos de cuantizacion | Q8 (fichero fp16_Q8_imat.gguf); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | openrail |
| Formato de pesos | GGUF (unico fichero publicado, Q8 con calibracion iMatrix) |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) para generacion texto-a-imagen, etiquetado en el repositorio como perteneciente a la familia Z-Image. El repositorio no documenta el proceso de entrenamiento original: no se indica el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF, DPO o fine-tuning por preferencias. La informacion disponible solo cubre el post-procesado de cuantizacion.

La innovacion tecnica destacable de esta publicacion es el uso de Importance Matrix (iMatrix) para la calibracion de la cuantizacion Q8. Este metodo ajusta dinamicamente la precision de cuantizacion segun la importancia real de las activaciones de cada peso durante la inferencia, lo que segun el autor reduce la degradacion de calidad, mejora la estructura facial y disminuye artefactos en hardware movil. El checkpoint base esta ajustado para 25 pasos de muestreo, y se recomienda el muestreador euler/simple (o beta para transiciones de piel mas suaves) con CFG entre 1.0 y 2.0.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image).
- Reproduccion de texturas faciales de alta fidelidad: poros, microporos y detalle de piel, segun la model card.
- Enfasis declarado en fidelidad facial de rostros de Asia Oriental.
- Inferencia en dispositivos moviles mediante el runner Nightmare o cargadores DiT compatibles con GGUF.
- Muestreo controlable por pasos (20-25) y por CFG (1.0-2.0).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de retratos en movil: el modelo cabe en dispositivos con 16 GB o mas de RAM en su cuantizacion Q8, lo que permite generar retratos con detalle de piel directamente en el telefono sin depender de la nube.
- Aplicaciones de retoque y creacion de personajes: la preservacion de microporos y texturas cutaneas lo hace adecuado para flujos de produccion de avatares o personajes donde el realismo de la piel es critico.
- Prototipado offline: al ejecutarse en local con Nightmare, permite iterar prompts sin conexion ni coste de API, util para diseno de conceptos en campo.
- Demostraciones de cuantizacion iMatrix: sirve como caso de estudio reproducible de como la calibracion por matriz de importancia afecta a la calidad de un DiT cuantizado a Q8.
- Generacion de contenido para apps de mensajeria: la ventana de 20-25 pasos y CFG bajo permiten tiempos de generacion contenidos en hardware movil de gama alta.
- Investigacion sobre despliegue de difusion en el borde: util para comparar la degradacion de calidad entre FP16 y Q8-iMatrix en tareas de sintesis facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica dispositivos moviles con 16 GB o mas de RAM para el fichero Q8; el repositorio ocupa 5,6 GB, por lo que la huella en memoria durante la inferencia sera superior a esa cifra.
- GPU de escritorio: no se especifican modelos recomendados (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: no confirmado; el enfoque declarado es movil, no escritorio.
- Opciones de despliegue: runner Nightmare o cargadores DiT compatibles con GGUF para movil. No se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma familia ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo se publica una variante Q8; no hay versiones Q4, Q5 ni FP16 en el repositorio, lo que limita el despliegue en dispositivos con menos de 16 GB de RAM.
- El modelo esta especializado en rostros y texturas de piel; no se documenta su comportamiento en otros dominios (paisajes, objetos, texto en imagen).
- No hay informacion sobre sesgos demograficos, etnicos o de genero; el enfasis declarado en rostros de Asia Oriental sugiere un posible sesgo de dominio en el dataset original.
- Riesgo de alucinacion visual y artefactos propios de la cuantizacion Q8, mitigado pero no eliminado por iMatrix.
- La licencia openrail impone condiciones; debe revisarse el texto completo antes de uso comercial.
- El autor del repositorio no es el creador original de los pesos (Sateluco / DirtyMossV2); la trazabilidad del entrenamiento original no esta documentada aqui.
- No se especifican idiomas soportados para los prompts.
- La fecha de creacion indicada (2026-12-11) es posterior a la actual; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Lucifee/DirtyMoss_25step
- Modelo original (DirtyMossV2, credito a Sateluco): no disponible en la informacion proporcionada
- Runner Nightmare: no disponible en la informacion proporcionada
- Paper o blog de iMatrix: no disponible en la informacion proporcionada
