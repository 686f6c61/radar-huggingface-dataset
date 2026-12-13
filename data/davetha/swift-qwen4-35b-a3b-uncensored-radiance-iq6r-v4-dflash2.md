# davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2 es un contenedor de cuantizacion publicado por el usuario davetha en Hugging Face. Se trata de un empaquetado en formato Radiance del modelo base OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El autor anuncia expertos cuantizados a 6 bits con el esquema IQR-V4 y la integracion de un drafter de decodificacion especulativa, el modelo RadixArk/Qwen4-35B-A3B-Dflash2.

El interes de esta publicacion es doble. Por un lado, propone una receta de cuantizacion de 6 bits pensada para preservar calidad en un MoE de gran tamano, un escenario donde los metodos de cuantizacion tradicionales degradan mas. Por otro, integra decodificacion especulativa directamente en el contenedor, lo que en teoria permite acelerar la generacion sin necesidad de orquestar un modelo auxiliar por separado. Los tags mencionan ROCm y RDNA4, lo que sugiere que el autor apunta a GPUs AMD de consumo como plataforma de despliegue.

Es importante senalar que, en el momento de redactar esta ficha, la model card indica explicitamente que el modelo esta "in progress" y que el archivo de pesos no esta subido. Por tanto, no existen pesos descargables ni resultados medidos. Toda la informacion tecnica disponible procede de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4; contenedor Radiance con drafter DFlash2 integrado |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ6R-V4 (expertos a 6 bits, esquema IQR-V4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance (archivo no publicado aun) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta relacion de activacion (aproximadamente un 8,6 por ciento del total) implica un coste computacional por token propio de un modelo mucho mas pequeno, lo que abarata la inferencia a cambio de requerir memoria para todos los expertos. Sobre esa base, el autor aplica una cuantizacion selectiva de expertos a 6 bits mediante el esquema IQR-V4, un enfoque de cuantizacion por rango con calibracion propia del ecosistema Radiance.

La innovacion principal del contenedor es la incorporacion del drafter RadixArk/Qwen4-35B-A3B-Dflash2, que habilita decodificacion especulativa: un modelo pequeno propone varios tokens candidatos y el modelo grande los verifica en paralelo, aumentando el throughput sin alterar la distribucion de salida. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El modelo base, ademas, ha sido modificado para reducir rechazos (abliteracion o "uncensoring"), lo que cambia el comportamiento respecto al Qwen4 original pero no la arquitectura. No se dispone de informacion sobre la estrategia de calibracion, el tamano del dataset de calibracion ni los hiperparametros del proceso de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento general, heredados de la arquitectura Qwen4.
- Razonamiento matematico y generacion de codigo, capacidades tipicas de la familia Qwen.
- Respuestas a peticiones que el modelo original rechazaria, al haberse reducido los rechazos en el modelo base.
- Decodificacion especulativa integrada mediante el drafter DFlash2, orientada a reducir latencia en inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU AMD de consumo: los tags ROCm y RDNA4 indican que el contenedor esta pensado para ejecutarse en GPUs Radeon bajo ROCm, un escenario donde las alternativas de cuantizacion de 6 bits para MoE son escasas.
- Inferencia de bajo coste por token: con 3B parametros activos, el modelo es adecuado para servicios de generacion de texto donde el coste computacional por token es la restriccion principal, siempre que la VRAM permita alojar los 35B totales.
- Aceleracion mediante decodificacion especulativa: el drafter DFlash2 integrado permite aumentar el throughput en tareas de generacion larga, como resumen de documentos o generacion de articulos, donde la latencia por token domina.
- Experimentacion con cuantizacion de 6 bits en MoE: investigadores que estudien la degradacion de calidad de esquemas IQR-V4 frente a 4 u 8 bits pueden usar este contenedor como referencia, una vez publicados los pesos.
- Generacion de contenido sin filtros de rechazo: el modelo base "uncensored" esta orientado a tareas creativas o de investigacion donde los rechazos del modelo original resultan un obstaculo, con las advertencias de seguridad que ello implica.
- Prototipado de pipelines de agentes sobre hardware AMD: una vez disponible el contenedor, puede servir para validar flujos de tool calling y razonamiento multi-paso en entornos ROCm antes de migrar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados medidos se anadiran una vez construido y probado el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B con expertos a 6 bits requiere del orden de 26-30 GB solo para los pesos, mas overhead de contexto y del drafter; esta cifra es una estimacion, no un dato del autor.
- GPU recomendadas: los tags apuntan a GPUs AMD con ROCm y arquitectura RDNA4 (familia Radeon RX 9000). No se mencionan GPUs NVIDIA concretas.
- Cabe en GPU de consumo: previsiblemente en modelos RDNA4 con 32 GB o mas de VRAM, segun la estimacion anterior; no confirmado por el autor.
- Opciones de despliegue: contenedor Radiance con drafter DFlash2 integrado; no se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (davetha) | 35B | 3B | no disponible | apache-2.0 | Pesos no publicados aun |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B | 3B | no disponible | no disponible | Modelo base del contenedor |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B | 3B | no disponible | no disponible | Drafter integrado en el contenedor |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta publicado: la model card indica "in progress" y el archivo de pesos no existe todavia, por lo que no puede descargarse ni evaluarse.
- El modelo base ha sido modificado para reducir rechazos, lo que puede producir contenido inapropiado, inseguro o legalmente problematico en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base ni del contenedor.
- La cuantizacion a 6 bits de los expertos puede degradar la calidad respecto al modelo original; no se han publicado mediciones.
- La licencia apache-2.0 se declara en los metadatos, pero conviene verificar que el modelo base y el drafter permitan redistribucion bajo esos terminos.
- El soporte de ROCm y RDNA4 puede requerir versiones especificas de drivers y del runtime; no se documentan requisitos exactos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Uncensored-Radiance-IQ6R-V4-DFlash2
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
