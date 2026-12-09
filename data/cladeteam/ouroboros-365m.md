# CladeTeam/Ouroboros-365M

## Resumen

Ouroboros-365M es un checkpoint bimodal desarrollado por CladeTeam que unifica el diseno de proteinas de novo con la comprension de proteinas naturales mediante el puente entre lenguaje natural y lenguaje molecular. Forma parte de una familia de modelos (92M, 365M, 770M y 1.2B) y se distribuye como el checkpoint "FIX", que corresponde al tamano reportado en el paper asociado. El modelo resuelve dos tareas complementarias: anotacion de funcion proteica (protein to text) y generacion de proteinas condicionada por texto (text to protein), ademas de permitir adaptacion mediante LoRA.

Tecnicamente se construye sobre una arquitectura de tipo encoder-decoder T5 con dos pilas independientes por modalidad (proteina y texto) y proyecciones cruzadas entre ambas. El checkpoint contiene 496.728.576 parametros reales en safetensors (aunque el nombre comercial es 365M, siguiendo la nomenclatura del paper), con pesos en float32 sin cuantizar y un contexto de entrada por defecto de 512 tokens. El repositorio ocupa 2.0 GB.

Su relevancia radica en que aborda de forma conjunta dos problemas habitualmente tratados por separado: la anotacion funcional automatica de secuencias proteicas y el diseno generativo condicionado por descripcion textual, lo que lo hace util en pipelines de biologia computacional e ingenieria de proteinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 dual encoder-decoder con proyecciones cruzadas (formato `ouroboros-dual-v1`) |
| Parametros totales | 496.728.576 (safetensors; nombre comercial 365M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (por defecto en el runtime) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en float32 sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), configuracion en `ouroboros_config.json` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura T5 con dos pilas encoder-decoder, una para secuencias proteicas y otra para texto, conectadas mediante proyecciones cross-modales. El checkpoint "FIX" materializa la proyeccion inversa como la transpuesta de la proyeccion directa, y almacena explicitamente los alias compartidos para ofrecer el esquema de inferencia completo, por lo que el numero de tensores serializados y el tamano de fichero pueden superar el recuento de parametros unicos. Los valores originales se conservan en float32 sin cuantizacion.

El modelo utiliza tokenizadores externos: `Rostlab/prot_t5_xl_uniref50` para proteinas y `google-t5/t5-base` para texto, que se descargan por separado. El runtime propio de Ouroboros es necesario para cargar el formato dual completo; no es compatible con `AutoModel.from_pretrained` de Transformers. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Anotacion de funcion proteica (protein to text): genera descripciones textuales de la funcion de una secuencia proteica dada.
- Generacion de proteinas condicionada por texto (text to protein): produce secuencias proteicas a partir de una descripcion en lenguaje natural.
- Adaptacion mediante LoRA: permite especializar el backbone general a tareas concretas (los adaptadores PETase se distribuyen por separado).
- Procesamiento bimodal en un unico checkpoint: ambas pilas y proyecciones cruzadas estan incluidas en `model.safetensors`.
- Modo combinado (`both`): el runtime acepta registros JSON con `id`, `seq` y `text` para ejecutar ambas direcciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Anotacion funcional a gran escala: dado un conjunto de secuencias proteicas desconocidas, el modelo genera descripciones funcionales en texto que pueden priorizarse antes de validacion experimental, reduciendo el coste de caracterizacion manual.
- Diseno de proteinas guiado por descripcion: un investigador describe la funcion deseada en lenguaje natural y el modelo propone secuencias candidatas que sirven como punto de partida para cribado in silico.
- Enriquecimiento de bases de datos genomicas: procesar metagenomas o proteomas anotados de forma incompleta para generar anotaciones textuales que alimenten pipelines de analisis posterior.
- Generacion de candidatos en ingenieria de enzimas: combinado con adaptadores LoRA especificos (por ejemplo, PETase), el backbone general se especializa para generar variantes con propiedades de interes.
- Filtrado y priorizacion en descubrimiento de proteinas: usar la direccion protein to text para puntuar la coherencia funcional de secuencias generadas por otros metodos antes de sintetizarlas.
- Investigacion en representaciones bimodales: el checkpoint dual permite estudiar el alineamiento entre lenguaje natural y lenguaje molecular, asi como experimentar con adaptaciones LoRA sobre un backbone compacto de ~500M parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al distribuirse en float32 con ~496,7M parametros, el peso del modelo ocupa aproximadamente 2 GB; con overhead de activaciones y runtime, se estima un consumo de VRAM de 4-6 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en float32; A100, H100 o RTX 4090 ofrecen margen amplio y permiten lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090, etc.).
- Opciones de despliegue: exclusivamente el runtime propio de Ouroboros (`quickstart.sh` con `--weights`); no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Ouroboros-365M | 496,7M | 512 tokens | Protein to text y text to protein | no disponible | safetensors (runtime propio) |
| Ouroboros-92M | no disponible | no disponible | Protein to text y text to protein | no disponible | safetensors |
| Ouroboros-770M | no disponible | no disponible | Protein to text y text to protein | no disponible | safetensors |
| Ouroboros-1.2B | no disponible | no disponible | Protein to text y text to protein | no disponible | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La generacion exitosa no establece funcion biologica ni actividad experimental; las secuencias y anotaciones generadas requieren evaluacion especifica por tarea.
- El repositorio contiene solo el backbone general; los adaptadores LoRA (por ejemplo, PETase) se distribuyen por separado.
- No es compatible con la API estandar de Transformers (`AutoModel.from_pretrained`); requiere el runtime de Ouroboros.
- Los tokenizadores deben descargarse por separado desde `Rostlab/prot_t5_xl_uniref50` y `google-t5/t5-base`.
- Contexto de entrada limitado a 512 tokens por defecto, lo que restringe secuencias proteicas largas o descripciones textuales extensas.
- Solo soporta ingles.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion en anotaciones funcionales: las descripciones generadas pueden no corresponder a la funcion real de la secuencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El checkpoint almacena alias compartidos explicitamente, por lo que el recuento de tensores y el tamano de fichero no coinciden con el numero de parametros unicos; tenerlo en cuenta al estimar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-365M
- Ouroboros-92M: https://huggingface.co/CladeTeam/Ouroboros-92M
- Ouroboros-770M: https://huggingface.co/CladeTeam/Ouroboros-770M
- Ouroboros-1.2B: https://huggingface.co/CladeTeam/Ouroboros-1.2B
- Tokenizador proteico: https://huggingface.co/Rostlab/prot_t5_xl_uniref50
- Tokenizador de texto: https://huggingface.co/google-t5/t5-base
