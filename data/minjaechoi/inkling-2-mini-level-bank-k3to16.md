# minjaechoi/Inkling-2-Mini-level-bank-K3to16

## Resumen

Inkling-2-Mini expert level bank (K = 3 a 16) es un repositorio de cuantizacion publicado por el usuario minjaechoi que contiene unicamente los expertos enrutados (routed experts) del checkpoint oficial Inkling-2-Mini, cuantizados a nueve niveles distintos de precision (K = 3, 4, 5, 6, 7, 8, 10, 12 y 16). No se trata de un modelo ejecutable: es un banco de pesos pensado para investigar asignacion de precision mixta (mixed-precision allocation) por experto, de modo que un modelo final se ensambla eligiendo un nivel K por cada experto.

El checkpoint original es una arquitectura MoE (Mixture of Experts) con 24 capas y 128 expertos por capa, con expertos en NVFP4/MXFP8 que se deconvolucionaron a BF16 como referencia antes de la recuantizacion. El interes practico del banco es que permite estudiar compromisos entre tamano y error por capa y experto de forma granular: K = 3 usa ternario simetrico, mientras que K = 4 a 16 emplean un codebook asimetrico ajustado por programacion dinamica sobre histogramas, sin rotacion.

Es relevante ahora porque la cuantizacion selectiva por experto es una linea activa para reducir memoria en modelos MoE sin degradar tareas criticas, y el repositorio incluye un `manifest.json` con el error ponderado por activaciones de cada nivel y capa que sirve como guia empirica para esas decisiones. El autor no reclama ningun resultado de benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (solo expertos enrutados; 24 capas, 128 expertos por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario simetrico (K = 3) y codebook asimetrico por programacion dinamica (K = 4, 5, 6, 7, 8, 10, 12, 16); codigos de 4 bits empaquetados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`layer_XX/level_KK.safetensors`) |

## Arquitectura y entrenamiento

El banco deriva del checkpoint oficial Inkling-2-Mini, del que solo se conservan los expertos enrutados. La disposicion es de 24 capas, cada una con 128 expertos y nueve variantes de nivel K (3, 4, 5, 6, 7, 8, 10, 12 y 16). Para K = 3 la representacion es ternaria simetrica; para K entre 4 y 16 se ajusta un codebook asimetrico mediante programacion dinamica sobre histogramas, sin aplicar rotacion a los pesos. Los tensores emitidos son `*_codes_u4` (dos codigos de 4 bits por byte), `*_alpha` (escala), `*_mu` (desplazamiento) y `*_codebook`, y el tensor `gate_up` fusiona las proyecciones gate y up.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF o DPO: el repositorio es exclusivamente un artefacto de cuantizacion derivado de un checkpoint ya entrenado. La innovacion tecnica destacable es la propia metodologia de codificacion multi-nivel y el fichero `manifest.json`, que registra el error ponderado por activaciones para cada nivel y capa, util para decidir que expertos conservar a mayor precision.

## Capacidades

- No es un modelo ejecutable: no genera texto por si mismo ni puede usarse para inferencia directa.
- Proporciona pesos cuantizados de expertos enrutados para ensamblar modelos MoE de precision mixta.
- Soporta nueve niveles de precision por experto (K = 3 a 16), con esquema ternario simetrico para K = 3 y codebook asimetrico para el resto.
- Incluye metadatos (`manifest.json`) con error ponderado por activaciones por nivel y capa, para analisis de asignacion de precision.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingues.
- Licencia Apache 2.0, que permite uso comercial siempre con cumplimiento de la licencia.

## Casos de uso

- Investigacion en asignacion de precision mixta: seleccionar un nivel K por experto usando el `manifest.json` para optimizar la relacion tamano/error bajo un presupuesto de memoria concreto.
- Evaluacion de cuantizacion terceria frente a codebook asimetrico: comparar K = 3 (ternario simetrico) con K = 4..16 usando los errores registrados para caracterizar degradacion por capa.
- Analisis de sensibilidad por capa y experto: localizar expertos que requieren mas bits (por mayor error ponderado) frente a los que toleran niveles bajos.
- Reproducibilidad de pipelines de cuantizacion: usar los tensores `*_codes_u4`, `*_alpha`, `*_mu`, `*_codebook` y `gate_up` como base para validar implementaciones propias de desempaquetado y dequantizacion.
- Investigacion academica en modelos MoE: disponer de variantes controladas de los mismos expertos para experimentos comparativos controlados.
- Desarrollo de herramientas de ensamblado: construir utilidades que, dado un presupuesto de bits por capa, elijan automaticamente el nivel K optimo y generen el checkpoint mixto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun resultado de benchmark para este banco.

## Requisitos de hardware

- No es ejecutable como modelo completo; los requisitos de VRAM dependen del modelo mixto que se ensamble a partir de los expertos.
- Memoria de almacenamiento: 24 capas x 128 expertos x 9 niveles en safetensors; el tamano concreto no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible para inferencia; para tareas de almacenamiento y dequantizacion no se requiere GPU.
- Cabe en GPU de consumo: no determinado, al no declararse parametros totales.
- Opciones de despliegue: no aplica al banco tal cual; requiere dequantizacion y ensamblado de un checkpoint coherente con el original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini expert level bank (K = 3 a 16) | no disponible | no disponible | no disponible (no reclamado) | Apache 2.0 | Hugging Face (minjaechoi) |
| Checkpoint oficial Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | citado como origen |
| Benchmarks de leaders MoE abiertos (p. ej. familias abiertas relevantes) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos cuantitativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo ejecutable: contiene solo los expertos enrutados; faltan attention, embeddings, gates de router y resto de pesos del checkpoint original.
- El autor no reclama ningun resultado de benchmark: cualquier evaluacion debe reproducirse por el usuario.
- Al derivar de un checkpoint NVFP4/MXFP8 deconvolucionado a BF16 y recuantizado, se introducen errores adicionales que conviene cuantificar antes de uso en produccion.
- No hay informacion sobre sesgos, idiomas ni tasas de alucinacion del modelo base.
- Los pesos se han modificado respecto al checkpoint original; la licencia Apache 2.0 del origen debe respetarse.
- El repositorio registra 0 descargas y 0 likes, por lo que carece de validacion comunitaria.
- No se especifica el nombre exacto del checkpoint oficial de origen ni la version concreta de Inkling-2-Mini.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minjaechoi/Inkling-2-Mini-level-bank-K3to16
