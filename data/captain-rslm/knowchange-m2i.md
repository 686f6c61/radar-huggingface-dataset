# CAPTAIN-RSLM/KnowChange-M2I

## Resumen

KnowChange-M2I es un conjunto de componentes de difusion para la tarea de mask-to-image (M2I), es decir, generar imagenes realistas a partir de mascaras de segmentacion. Lo desarrolla el usuario CAPTAIN-RSLM como parte del proyecto KnowChange, cuyo codigo esta disponible en GitHub bajo el repositorio LINGQI711/KnowChange. El repositorio de Hugging Face contiene dos subdirectorios: un UNet de Stable Diffusion afinado y un ControlNet personalizado condicionado por texto, ambos con sus correspondientes archivos de configuracion.

El modelo no es una pipeline de difusion completa ni autocontenida: requiere aplicar un parche de la libreria Diffusers incluido en el repositorio de codigo, descargar un modelo base de Stable Diffusion y apuntar las rutas del UNet y del ControlNet a los subdirectorios de este repositorio. Esta pensado para integrarse en el flujo de entrenamiento e inferencia de KnowChange, que aborda la deteccion de cambios en imagenes de teledeteccion (change detection) mediante generacion de mascaras e imagenes sinteticas.

Con 865.925.124 parametros en formato safetensors y un tamano de repositorio de 4,9 GB, se trata de un modelo de escala media orientado a investigacion. La licencia MIT facilita su reutilizacion, aunque su dependencia de un modelo base externo y de un parche especifico de Diffusers limita su uso directo fuera del ecosistema KnowChange.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion afinado + ControlNet condicionado por texto (componentes de difusion) |
| Parametros totales | 865.925.124 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento por texto via modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes de difusion: por un lado, un UNet de Stable Diffusion afinado, que actua como denoiser principal; por otro, un ControlNet personalizado con condicionamiento por texto, que inyecta la informacion de la mascara de entrada en el proceso de generacion. Ambos se distribuyen con sus archivos de configuracion en subdirectorios separados (`unet/` y `controlnet/`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

El modelo forma parte de un pipeline mas amplio: el repositorio de codigo KnowChange incluye instrucciones de entrenamiento en `Train_M2I/` y un parche de Diffusers que debe aplicarse antes de la inferencia. El modelo complementario KnowChange-L2M (layout-to-mask) genera las mascaras que este M2I consume, y el dataset Know-BCD-SEC-HR proporciona los datos de entrenamiento. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, dado que no aplican a este tipo de modelo generativo visual.

## Capacidades

- Generacion de imagenes condicionada por mascaras de segmentacion (mask-to-image).
- Control espacial fino mediante ControlNet, lo que permite respetar la geometria de la mascara de entrada.
- Condicionamiento por texto adicional a traves del ControlNet personalizado.
- Integracion en pipelines de difusion basados en Diffusers, previa aplicacion del parche del repositorio.
- Generacion de imagenes sinteticas para aumento de datos en tareas de change detection.
- No se dispone de informacion sobre tool calling, capacidades de agente, modo thinking, vision o audio, ya que no son aplicables a un modelo de difusion de este tipo.

## Casos de uso

- Aumento de datos para change detection en teledeteccion: generar imagenes sinteticas a partir de mascaras de cambio reales para equilibrar clases poco representadas en el dataset Know-BCD-SEC-HR.
- Investigacion en generacion condicionada por layout: usar el ControlNet con la mascara como control espacial para estudiar la fidelidad de la generacion respecto a la geometria de entrada.
- Reproduccion de experimentos del proyecto KnowChange: aplicar el parche de Diffusers y las rutas indicadas para replicar los resultados del articulo o repositorio asociado.
- Generacion de pares imagen-mascara para entrenamiento de segmentadores: producir imagenes realistas con su mascara correspondiente y usarlas como datos etiquetados sinteticos.
- Prototipado de pipelines de difusion personalizados: servir como base para experimentar con UNet y ControlNet afinados en tareas de imagen a imagen condicionada.
- Evaluacion de modelos de difusion en dominios especificos: comparar la calidad de generacion del UNet afinado frente al modelo base de Stable Diffusion en el dominio de imagenes aereas o satelitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 865,9 millones de parametros en safetensors (fp32/fp16) y el modelo base de Stable Diffusion adicional, se estima un consumo de al menos 8-12 GB en fp16, aunque es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible. Por el tamano, cabria esperar funcionamiento en GPUs de consumo con suficiente VRAM (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) para entrenamiento.
- Cabe en GPU de consumo: probablemente si en modelos con 12 GB o mas de VRAM, sujeto al modelo base y a la resolucion de generacion; no confirmado.
- Opciones de despliegue: Diffusers con el parche del repositorio KnowChange; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowChange-M2I | 865,9 M (componentes) | no aplica | Mask-to-image con ControlNet | MIT | Hugging Face (requiere modelo base y parche) |
| Stable Diffusion 1.5 (UNet) | ~860 M | no aplica | Texto a imagen | CreativeML OpenRAIL-M | Amplia |
| ControlNet (original) | ~360 M adicionales | no aplica | Control espacial sobre SD | Apache 2.0 | Amplia |

La comparacion directa es limitada porque KnowChange-M2I no es una pipeline completa y esta especializado en mascaras de change detection, mientras que los alternativos son modelos genericos de texto a imagen. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es una pipeline de difusion autocontenida: requiere un modelo base de Stable Diffusion, el parche de Diffusers del repositorio y la configuracion manual de rutas.
- Dependencia de un repositorio de codigo externo (GitHub LINGQI711/KnowChange) para el entrenamiento y la inferencia.
- Sesgos conocidos: no disponibles; al estar afinado sobre datos de teledeteccion, puede presentar sesgos hacia ese dominio y degradarse en otros tipos de imagenes.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir detalles inconsistentes con la mascara de entrada, especialmente en regiones ambiguas.
- Limitaciones de idioma: no se especifican idiomas soportados para el condicionamiento por texto.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base de Stable Diffusion que se utilice puede tener su propia licencia (por ejemplo, CreativeML OpenRAIL-M) con restricciones adicionales.
- Para produccion: verificar la compatibilidad del parche de Diffusers con la version instalada y validar la calidad de generacion en el dominio objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/CAPTAIN-RSLM/KnowChange-M2I
- Repositorio de codigo: https://github.com/LINGQI711/KnowChange
- Dataset: https://huggingface.co/datasets/CAPTAIN-RSLM/Know-BCD-SEC-HR
- Modelo layout-to-mask: https://huggingface.co/CAPTAIN-RSLM/KnowChange-L2M
