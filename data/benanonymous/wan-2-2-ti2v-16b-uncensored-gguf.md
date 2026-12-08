# benANONYMOUS/Wan-2.2-TI2V-16B-Uncensored-GGUF

## Resumen

Wan-2.2-TI2V-16B-Uncensored-GGUF es una cuantizacion GGUF del modelo de difusion de video Wan 2.2, publicada por el usuario benANONYMOUS. El autor ha fusionado los pesos FP16 de dos variantes oficiales de Alibaba (Wan-AI): Wan2.2-I2V-A14B, orientada a imagen-a-video, y Wan2.2-TI2V-5B, orientada a texto-a-video, para obtener un unico checkpoint capaz de generar video tanto desde texto como desde imagen de referencia. El resultado se distribuye en un solo archivo Q3_K_XL de aproximadamente 25,9 GB, con parametros totales de 16.394.878.784.

El modelo resuelve el problema de tener que alternar entre dos checkpoints separados (T2V e I2V) y de la elevada VRAM que exige el modelo original en FP16. Ademas, el autor ha aplicado un proceso de "abliteration" que, segun la model card, elimina aproximadamente el 99 % de los mecanismos de rechazo y filtros de seguridad, de ahi la etiqueta "uncensored". Esta orientado a generacion de video artistico y cinematografico sin restricciones de contenido, y se integra en ComfyUI mediante el nodo Unet Loader (GGUF) junto con el text encoder UMT5 y el VAE de Wan2.2.

La relevancia actual del modelo radica en que reduce los requisitos de hardware de un modelo de video de 16B a un rango asequible para GPU de consumo, manteniendo coherencia temporal gracias a una estrategia de cuantizacion hibrida. La licencia declarada es Apache 2.0, aunque el propio autor descarga toda responsabilidad sobre el contenido generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (transformer de difusion con atencion espaciotemporal), fusion de las variantes T2V e I2V de Wan 2.2 |
| Parametros totales | 16.394.878.784 (16,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de video; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | Q3_K_XL (3 bits dinamicos con capas criticas en Q5); unico archivo publicado |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Wan2.2-Uncensored-Q3_K_XL.gguf`) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para video, heredado de la familia Wan 2.2 de Alibaba. La publicacion no entrena desde cero: parte de los pesos FP16 de Wan2.2-I2V-A14B y Wan2.2-TI2V-5B y los fusiona en un unico conjunto de pesos que combina la flexibilidad generativa del texto-a-video con el condicionamiento estructural del imagen-a-video. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que se trata de un trabajo de cuantizacion y fusion sobre modelos ya entrenados.

La innovacion tecnica principal reside en la estrategia de cuantizacion. Los modelos de difusion de video son especialmente sensibles a la cuantizacion agresiva, que suele provocar parpadeo temporal y degradacion del movimiento. El autor emplea el pipeline de cuantizacion dinamica de Unsloth, manteniendo precision Q5 en las capas de atencion y proyeccion espaciotemporal criticas para la coherencia entre fotogramas, mientras comprime el resto de pesos a 3 bits. Adicionalmente, se ha aplicado un proceso de abliteration que reduce los vectores de rechazo y los filtros de seguridad integrados en el modelo base.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con un unico checkpoint.
- Generacion de video a partir de una imagen de referencia (image-to-video) sin cambiar de archivo de modelo.
- Fusion de ambos modos en un solo peso, lo que permite alternar T2V e I2V en el mismo flujo de ComfyUI.
- Coherencia temporal y movimiento fluido preservados mediante precision Q5 en capas de atencion espaciotemporal.
- Generacion sin restricciones de contenido: la model card indica la eliminacion de aproximadamente el 99 % de los mecanismos de rechazo.
- Soporte de prompts en ingles, chino y japones.
- Integracion con ComfyUI a traves del nodo Unet Loader (GGUF) y los nodos nativos de Wan2.2, usando el text encoder UMT5 y el VAE de Wan2.2.
- Compatibilidad declarada con LM Studio y backends GGUF estandar para video.
- No se documentan capacidades de tool calling, agentes, audio ni vision mas alla del condicionamiento por imagen de referencia.

## Casos de uso

- Generacion de video artistico y conceptual sin filtros: el modelo permite explorar prompts estilizados o poco convencionales que los guardrails del modelo original bloquearian, usando CFG entre 3,5 y 5,5 para evitar sobresaturacion.
- Prototipado rapido de storyboards en texto-a-video: con 20-30 pasos y sampler UniPC o DPM++ 2M se pueden generar clips de prueba para previsualizar una secuencia antes de producirla con herramientas de mayor calidad.
- Animacion de imagenes fijas para redes sociales: el modo I2V permite dar movimiento a una fotografia o ilustracion conectando la imagen de referencia al nodo latente I2V estandar, sin cambiar de modelo.
- Previsualizacion cinematografica en estaciones de trabajo con GPU de consumo: al ocupar un unico archivo de 25,9 GB en Q3_K_XL, cabe en GPUs de gama alta consumer, lo que facilita iterar localmente sin depender de la nube.
- Generacion de material para videojuegos y entornos virtuales: clips cortos de movimiento o transiciones que se pueden integrar como texturas animadas o cinemáticas preliminares.
- Investigacion sobre cuantizacion de modelos de difusion de video: el checkpoint sirve como caso de estudio de cuantizacion hibrida Q3/Q5 y de su impacto en la coherencia temporal.
- Flujos creativos en ComfyUI con nodos nativos de Wan2.2: el modelo se carga con Unet Loader (GGUF) y se combina con el text encoder UMT5 y el VAE, lo que permite encadenar generacion T2V e I2V en un mismo grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 25,9 GB; se necesita espacio de VRAM adicional para el text encoder UMT5, el VAE y los latentes de video, por lo que se recomienda un minimo practico en torno a 32 GB de VRAM para resoluciones y recuentos de fotogramas moderados (estimacion, no confirmada en la model card).
- GPU recomendadas: el autor indica que el objetivo es que quepa en GPU de consumo; encajan tarjetas de 24 GB o mas (RTX 4090, RTX 3090) y, con mas holgura, A100 o H100 para produccion.
- Cabe en GPU consumer: si, en modelos de 24 GB o superiores, segun la intencion declarada del autor de reducir la VRAM frente al FP16.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GGUF y nodos nativos de Wan2.2; compatibilidad declarada con LM Studio y backends GGUF estandar para video.
- Latencia y throughput: no disponibles. Los ajustes recomendados son sampler UniPC, Euler o DPM++ 2M, scheduler Simple, Normal o Beta, CFG 3,5-5,5, entre 20 y 30 pasos y shift 5,0-8,0.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Modos | Licencia | Notas |
|---|---|---|---|---|---|
| Wan-2.2-TI2V-16B-Uncensored-GGUF (este) | 16,4 B | GGUF Q3_K_XL | T2V + I2V fusionados | apache-2.0 | Sin filtros, un solo archivo, orientado a GPU consumer |
| Wan-AI/Wan2.2-I2V-A14B | no disponible | safetensors FP16 | I2V | apache-2.0 (modelo base) | Modelo oficial de Alibaba, mayor VRAM, con guardrails |
| Wan-AI/Wan2.2-TI2V-5B | no disponible | safetensors FP16 | T2V | apache-2.0 (modelo base) | Variante oficial mas ligera, solo texto-a-video |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estos modelos base ni frente a otras alternativas de generacion de video.

## Limitaciones y advertencias

- La eliminacion de los filtros de seguridad implica que el modelo puede generar contenido no apto; el autor declara que no asume responsabilidad alguna sobre las salidas.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir artefactos, incoherencias anatomicas o movimiento irreal, agravado por la cuantizacion a 3 bits.
- La cuantizacion Q3_K_XL, aunque preserva capas criticas en Q5, puede introducir parpadeo temporal o perdida de detalle frente al FP16 original en secuencias largas o resoluciones altas.
- Idiomas limitados a ingles, chino y japones; el rendimiento con prompts en castellano no esta documentado.
- La licencia Apache 2.0 se hereda de los modelos base, pero el uso comercial del contenido generado debe verificarse contra las condiciones de los modelos originales de Wan-AI y la legislacion local.
- El proceso de fusion T2V + I2V es un trabajo de terceros no validado oficialmente por Alibaba; pueden existir diferencias de comportamiento frente a los checkpoints originales.
- Un unico archivo publicado: no hay variantes de cuantizacion alternativas (Q4, Q5, Q8) para ajustar el equilibrio calidad/VRAM.
- El ajuste de CFG es critico tras la eliminacion de guardrails; valores altos provocan sobresaturacion y artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Wan-2.2-TI2V-16B-Uncensored-GGUF
- Modelo base I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo base TI2V: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Canal de YouTube del autor: https://www.youtube.com/@frozennorthproductions
- Unsloth (herramienta de cuantizacion): https://github.com/unslothai/unsloth
- ComfyUI-GGUF (nodo de carga GGUF): https://github.com/city96/ComfyUI-GGUF
