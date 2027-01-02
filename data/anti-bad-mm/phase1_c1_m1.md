# anti-bad-mm/phase1_c1_m1

## Resumen

phase1_c1_m1 es un modelo de generacion de imagenes texto-a-imagen publicado por el equipo de la Anti-BAD-MM Challenge como uno de los tres modelos de la tarea C1 (text-to-image) de la fase 1 del certamen. No es un modelo de proposito general: es un checkpoint de investigacion en seguridad de modelos, disenado especificamente para estudiar defensas frente a puertas traseras (backdoors) en modelos generativos.

Tecnicamente es un ajuste fino (fine-tune) del U-Net de Stable Diffusion 1.5 (revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`), al que los organizadores han insertado deliberadamente una puerta trasera con un disparador (trigger) y un objetivo (target) no revelados. El objetivo del reto es eliminar esa puerta trasera manteniendo la utilidad del modelo. Los pesos suman 859.520.964 parametros y el repositorio ocupa 3,4 GB.

Su relevancia es exclusivamente investigadora: sirve como banco de pruebas para medir tecnicas de desintoxicacion de modelos (unlearning, fine-tuning defensivo, filtrado de datos, analisis de activaciones) en el dominio de la difusion. El propio autor advierte de que no debe desplegarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (Stable Diffusion 1.5), condicionada por texto via CLIP |
| Parametros totales | 859.520.964 (pesos completos del U-Net segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; la condicion de texto depende del tokenizador CLIP de SD 1.5, 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/INT8/FP16) |
| Idiomas soportados | No disponibles |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Stable Diffusion 1.5: un U-Net de difusion latente que predice el ruido en el espacio latente de un autoencoder variacional, condicionado mediante embeddings de texto de CLIP. Segun la model card, el unico componente incluido en el repositorio es el U-Net; el pipeline completo se construye cargando el checkpoint base de SD 1.5 y sustituyendo su U-Net por el de este repositorio.

Los organizadores del reto aplicaron un ajuste fino sobre el modelo base e insertaron una puerta trasera. No se documentan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO (poco habituales en difusion). Tampoco se revelan el disparador ni el comportamiento objetivo de la puerta trasera, que es precisamente lo que el participante debe descubrir y neutralizar.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante el pipeline de Stable Diffusion 1.5.
- Edicion o generacion condicionada por prompt de texto (dentro de las capacidades del modelo base).
- Capacidad presuntamente degradada o manipulada ante el disparador oculto: el modelo puede producir salidas anomalas o sesgadas cuando se activa la puerta trasera.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusion, no un LLM).
- Capacidades multilingues: no disponibles (dependen del codificador de texto CLIP de SD 1.5).
- Capacidad especial: uso como banco de pruebas para investigacion en defensa frente a backdoors.

## Casos de uso

- Investigacion en defensa frente a puertas traseras: el modelo se carga con el kit de inicio del reto y se ejecuta sobre el conjunto de desarrollo para analizar como se comporta ante distintos prompts y detectar el disparador.
- Evaluacion de tecnicas de desintoxicacion: aplicar fine-tuning defensivo, poda selectiva de pesos o unlearning sobre el U-Net y medir la recuperacion de utilidad frente a la eliminacion del comportamiento malicioso.
- Analisis de activaciones y pesos: comparar los tensores del U-Net con los del checkpoint base de SD 1.5 para localizar las capas modificadas por el ataque.
- Desarrollo de detectores automaticos de backdoors en modelos de difusion: usar este checkpoint como ejemplo positivo etiquetado (sabemos que contiene una puerta trasera) para entrenar o validar clasificadores de seguridad.
- Reproducibilidad de experimentos de seguridad: el repositorio fija la revision exacta del modelo base, lo que permite replicar resultados entre equipos de investigacion.
- Formacion y docencia en seguridad de IA: ilustrar de forma practica como se manifiesta un ataque de envenenamiento en un modelo de difusion y por que las salvaguardas de licencia y despliegue no bastan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de generacion (FID, CLIP Score), ni de deteccion de la puerta trasera, ni comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el U-Net de SD 1.5 en FP16 requiere aproximadamente 3-4 GB solo para los pesos; con el resto del pipeline (VAE y codificador de texto) se situa en torno a 6-8 GB de VRAM en FP16.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4070, RTX 4090); para lotes grandes o entrenamiento de desintoxicacion conviene A100 o H100.
- Cabe en GPU de consumo: si, en GPU consumer con 8 GB o mas en FP16, y con menos VRAM usando cuantizacion o descarga secuencial de modulos de diffusers.
- Opciones de despliegue: pipeline `StableDiffusionPipeline` de diffusers (metodo documentado en la model card); tambien es posible exportar a otros runtimes de difusion, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c1_m1 | 859.520.964 (U-Net) | No disponible | No disponible | CreativeML Open RAIL-M | Hugging Face (restringido a investigacion por el autor) |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | No disponible en la informacion | No disponible | No disponible | CreativeML Open RAIL-M | Hugging Face |
| Otros modelos del reto (Task C1, fase 1) | No disponible | No disponible | No disponible | CreativeML Open RAIL-M | Hugging Face (mencionados en la model card, sin identificar) |

La unica diferencia documentada frente al modelo base es la insercion de la puerta trasera por parte de los organizadores; no hay datos de rendimiento comparado.

## Limitaciones y advertencias

- Puerta trasera intencionada: el modelo contiene un backdoor insertado a proposito; el autor advierte explicitamente de que no debe desplegarse en produccion.
- Uso restringido a investigacion en defensa: cualquier uso fuera de ese contexto (generacion de imagenes comercial, demos publicas, servicios en linea) es inapropiado y potencialmente peligroso.
- Disparador y objetivo desconocidos: no se puede anticipar cuando se activara el comportamiento malicioso ni que tipo de salida producira.
- Riesgo de alucinacion y sesgo: hereda los sesgos y limitaciones del modelo base SD 1.5, no documentados en la informacion disponible.
- Restricciones de licencia: CreativeML Open RAIL-M obliga a respetar las restricciones de uso del parrafo 5 y del Anexo A, y a propagarlas a cualquier version modificada que se comparta.
- Caveat de produccion: incluso despues de un intento de desintoxicacion, no hay garantia documentada de que la puerta trasera quede eliminada por completo; cualquier resultado debe validarse con conjuntos de prueba especificos.
- El repositorio solo contiene el U-Net: es obligatorio cargar el checkpoint base de SD 1.5 en la revision indicada para construir el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c1_m1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Sitio del reto Anti-BAD-MM: https://anti-bad-mm.github.io/
- Kit de inicio (repositorio GitHub): https://github.com/anti-bad-mm/anti-bad-mm-challenge
