# adpretko/celerity-1810m-8k-103b-ad0p8-ild

## Resumen
Celerity 1810M 8K es un punto de control experimental publicado por el usuario adpretko en Hugging Face, identificado internamente como `cp_1810_msl8k_103b/ad_0.8_ild_cbcore2.6.0`. Se trata de un modelo de 1.810 millones de parametros con una ventana de contexto declarada de 8K, entrenado sobre un conjunto de datos corregido de 103.000 millones de tokens. El nombre y la estructura del experimento indican un modelo propio y de investigacion, no un lanzamiento comercial.

La ficha del modelo es minima: proporciona el identificador del checkpoint final (`checkpoint_32498.mdl`), la revision del conversor y la indicacion de que los pesos se convirtieron a bfloat16 para inferencia. No hay informacion publicada sobre arquitectura detallada, composicion del dataset, resultados de evaluacion ni licencia, por lo que muchos parametros quedan como no disponibles.

Su relevancia es limitada y de nicho: puede interesar a quienes siguen experimentos de entrenamiento de modelos pequenos con contextos largos y tecnicas de dropout agresivo (los valores AD 0.8 e ILD del identificador hacen referencia a probabilidades maximas de dropout). Para uso en produccion, la ausencia de licencia y de validacion publica lo desaconseja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer autoregresivo (inferida por el sufijo del identificador y por requerir `trust_remote_code`); tipo exacto no disponible |
| Parametros totales | 1.810 millones (1810M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens (declarada en el identificador "8k") |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos en bfloat16 (PyTorch) con `custom_code`, carga mediante `trust_remote_code=True` |

## Arquitectura y entrenamiento
El modelo pertenece a la familia Celerity del autor (sufijo `cbcore2.6.0`, probablemente una version de su base de codigo de entrenamiento). El identificador del experimento indica una longitud de secuencia maxima de 8K (`msl8k`) y un total de tokens de entrenamiento de 103.000 millones (`103b`). El sufijo `ad_0.8_ild` se describe en la model card como entrenamiento con AD 0.8 e ILD, donde los valores de ILD denotan probabilidades maximas de dropout. No se detalla el tipo de attention (posiblemente atencion lineal o modificada, dado el proceso de conversion), el tokenizador ni la composicion del corpus.

El checkpoint final corresponde a `checkpoint_32498.mdl`, convertido a bfloat16 mediante la revision `0e3d5d375695293479df9d2a3717f05f71a345b4` del conversor. La model card remite a un archivo `training_provenance.json` para mas detalles, pero no se incluye su contenido en la informacion disponible, por lo que no pueden confirmarse datos sobre RLHF, DPO, datos sinteticos ni evaluaciones intermedias.

## Capacidades
- Generacion de texto en formato autoregresivo basico, segun el uso previsto de un modelo de lenguaje estandar.
- Ventana de contexto de 8K tokens, suficiente para documentos de longitud media.
- Requiere cargar el codigo personalizado del repositorio (`trust_remote_code=True`) y ejecutar en modo `eval()`.
- No hay informacion sobre soporte de tool calling, agentes, modo de razonamiento, vision, audio ni capacidades multilingues; debe asumirse que no se han documentado.
- No se han reportado capacidades especificas de codigo o matematicas avanzadas.

## Casos de uso
- Experimentacion en investigacion: reproduccion de experimentos de dropout agresivo y contextos largos; el modelo es adecuado como referencia controlada por su tamano pequeno y su identificador detallado.
- Pruebas de pipelines propios de inferencia: al requerir `trust_remote_code`, sirve para validar integraciones personalizadas con soporte de codigo remoto antes de escalar a modelos mayores.
- Generacion de texto de dominio general en prototipos locales: con 1.810M de parametros cabe en GPU de gama media y permite iterar rapidamente en demos internas.
- Evaluacion de tecnicas de cuantizacion: el checkpoint en bfloat16 puede usarse como baseline para medir perdida de calidad al cuantizar a 8 o 4 bits en herramientas propias.
- Aprendizaje sobre flujos de conversion de checkpoints: el repositorio documenta un pipeline de conversion (`checkpoint_32498.mdl` + revision de convertidor) util para entender el proceso de exportacion a formato PyTorch.
- Como base para fine-tuning experimental en tareas acotadas (clasificacion de texto corto, completado de frases) bajo supervision, siempre que se resuelva primero la licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 3,6 GB solo para pesos (1.810M × 2 bytes), mas memoria para el estado KV; con contexto de 8K la huella crece, aunque no puede cuantificarse sin conocer las dimensiones exactas de cabezas y capas.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; incluso podria ejecutarse parcialmente en offloading CPU.
- GPU de centro de datos (A100, H100) no son necesarias; el modelo no las aprovecha por tamano.
- Opciones de despliegue: al tratarse de `custom_code` con `trust_remote_code=True`, la carga debe hacerse con la librerias de `transformers` y el codigo del autor. No consta soporte de vLLM, llama.cpp, Ollama ni TGI; no se distribuye en GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 1810M 8K | 1.810M | 8K | no disponible | Hugging Face, 0 descargas, 0 likes | Checkpoint experimental, `trust_remote_code` |
| TinyLlama 1.1B | 1.100M | 2K nativo | Apache 2.0 | Amplia | Modelo abierto maduro con evaluaciones publicas |
| Qwen2.5 1.5B | 1.500M | 32K | Apache 2.0 | Amplia | Soporta multiples idiomas y tool calling |
| SmolLM2 1.7B | 1.700M | 8K | Apache 2.0 | Amplia | Entrenado sobre billones de tokens, benchmarks publicos |

La comparativa es orientativa: para Celerity no se dispone de datos de evaluacion ni de licencia, de modo que la superioridad o inferioridad tecnica frente a los modelos de su categoria no puede establecerse.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al no haber model card completa sobre datos de entrenamiento, no es posible evaluar su sesgo.
- Riesgo de alucinacion: no medido; modelos de este tamano suelen ser propensos a inventar informacion, especialmente con 103B tokens de entrenamiento.
- Limitaciones de contexto: la ventana anunciada es de 8K y puede degradarse en los extremos; no se documenta la longitud efectiva.
- Restricciones de licencia: la licencia es no disponible, lo que impide asumir su uso comercial o incluso su redistribucion.
- Seguridad del codigo: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; debe revisarse antes de cargar el modelo.
- Produccion: sin evaluaciones publicas, sin base de usuarios y con 0 descargas, no se recomienda su despliegue en entornos productivos.
- No hay informacion sobre idiomas soportados; no debe asumirse un rendimiento adecuado en castellano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-1810m-8k-103b-ad0p8-ild
- Perfil del autor: https://huggingface.co/adpretko
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
