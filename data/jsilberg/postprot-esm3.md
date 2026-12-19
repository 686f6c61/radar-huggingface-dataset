# jsilberg/PostProt-ESM3

## Resumen

PostProt-ESM3 es un ajuste fino (fine-tuning) de ESM3-small-open, el modelo de lenguaje de proteinas de EvolutionaryScale/Chan Zuckerberg Biohub, orientado a la generacion rapida y menos repetitiva de secuencias de proteinas. El autor, jsilberg, aplica un pipeline de post-entrenamiento en dos fases: primero un ajuste de autocorreccion (ProSeCo) y despues REINFORCE con aumento de recompensa anclado a la moda (MARA), segun el articulo arXiv:2612.06694.

El modelo mantiene la arquitectura y los pesos base de ESM3-small-open (2,62 GiB en el checkpoint final) y anade la capacidad de generar proteinas en solo 20 pasos de decodificacion, frente a los esquemas de difusion discreta mas lentos del modelo original. Se distribuye bajo licencia MIT como derivado del modelo base.

Es relevante para investigadores en diseno computacional de proteinas que necesitan muestrear candidatos rapidamente sin sacrificar diversidad ni caer en colapso de modo (repeticion de secuencias). El repositorio pesa 5,6 GB e incluye los checkpoints de ambas fases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM3 (protein language model con difusion discreta) |
| Parametros totales | no disponible (checkpoint de 2,62 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (lenguaje de proteinas, no texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt: `esm3_mara.pt`, `esm3_proseco.pt`) |

## Arquitectura y entrenamiento

El modelo parte de ESM3-small-open, un modelo de lenguaje de proteinas basado en difusion discreta que genera secuencias mediante un proceso iterativo de desenmascaramiento. Sobre esa base, el autor aplica dos etapas de post-entrenamiento: una fase de ajuste fino de autocorreccion denominada ProSeCo (checkpoint `esm3_proseco.pt`, 2,61 GiB) y una segunda fase de optimizacion por politica con REINFORCE, aumentada con una recompensa anclada a la moda (MARA), que da lugar al checkpoint final `esm3_mara.pt` (2,62 GiB, autocontenido con los pesos base incluidos).

La innovacion principal es la reduccion del numero de pasos de decodificacion a 20 y la mitigacion de la repeticion de secuencias (colapso de modo) mediante la recompensa MARA. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO clasico.

## Capacidades

- Generacion de secuencias de proteinas mediante difusion discreta en 20 pasos de decodificacion.
- Diseno de proteinas condicionado (segun la formulacion de ESM3, aunque la model card no detalla las modalidades concretas soportadas).
- Autocorreccion de secuencias generadas gracias al ajuste ProSeCo.
- Reduccion de repeticion y colapso de modo mediante la recompensa MARA.
- No es un modelo de texto natural: no soporta tool calling, agentes ni capacidades multilingues en el sentido convencional.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion rapida de candidatos de proteinas en pipelines de diseno computacional: con 20 pasos de decodificacion, el modelo permite muestrear lotes grandes de secuencias en menos tiempo que la difusion discreta estandar, lo que acelera la exploracion inicial.
- Filtrado y priorizacion de bibliotecas de proteinas: el ajuste ProSeCo reduce artefactos y repeticiones, de modo que las secuencias generadas requieren menos post-procesado antes de pasar a prediccion estructural (p. ej., AlphaFold) o cribado in silico.
- Aumento de diversidad en campanas de diseno: la recompensa MARA esta disenada para evitar el colapso de modo, por lo que el modelo es adecuado cuando se necesita un conjunto variado de candidatos en lugar de muchas copias de una misma solucion.
- Reproduccion de experimentos de investigacion sobre post-entrenamiento de modelos de proteinas: el repositorio incluye el checkpoint intermedio `esm3_proseco.pt` para reentrenar la fase REINFORCE, lo que facilita estudios comparativos.
- Integracion en flujos de trabajo academicos de biologia sintetica: al ser MIT y derivado de ESM3-small-open, puede incorporarse en scripts de Python con el codigo del repositorio GitHub del autor.
- Prototipado de pipelines de generacion condicionada: al mantener la interfaz de ESM3, los usuarios familiarizados con el modelo base pueden sustituir el checkpoint sin reescribir su codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (p. ej., pLDDT, diversidad, tasa de repeticion) ni comparaciones numericas con el modelo base; solo remite al articulo arXiv:2612.06694 para detalles.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint final pesa 2,62 GiB en precision nativa; con overhead de activaciones y el proceso de difusion en 20 pasos, se estima un rango de 4-8 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la informacion; por tamano, cabria en GPUs consumer de gama media-alta (p. ej., RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, segun el tamano del checkpoint (2,62 GiB), aunque no hay confirmacion oficial.
- Opciones de despliegue: el autor proporciona codigo e instrucciones de instalacion en https://github.com/jsilbergDS/PostProt; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la generacion se realiza en 20 pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PostProt-ESM3 (este) | no disponible (checkpoint 2,62 GiB) | no disponible | no disponible | MIT | Hugging Face + GitHub |
| ESM3-small-open (base) | no disponible | no disponible | no disponible | licencia de EvolutionaryScale (ver model card) | Hugging Face |
| ESM3-open (familia) | no disponible | no disponible | no disponible | licencia de EvolutionaryScale | Hugging Face |

No se dispone de datos numericos de rendimiento para establecer una comparativa cuantitativa; la diferencia documentada es cualitativa: PostProt-ESM3 genera en 20 pasos y anade mecanismos de autocorreccion y diversidad sobre el modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de ESM3-small-open, hereda los sesgos de su dataset de entrenamiento, no detallado aqui.
- Riesgo de alucinacion: en el contexto de proteinas, el modelo puede generar secuencias no plegables o no funcionales; no se aportan metricas de validacion estructural.
- Limitaciones de contexto o idioma: no aplica idioma natural; no se especifica longitud maxima de secuencia ni contexto.
- Restricciones de licencia: MIT para este derivado, pero el modelo base ESM3-small-open tiene su propia licencia de EvolutionaryScale/Chan Zuckerberg Biohub que debe respetarse; consultar el archivo `LICENSE` del repositorio.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo muy reciente y sin validacion comunitaria; no hay benchmarks publicados en la model card; el pipeline de Hugging Face no esta disponible, por lo que la inferencia requiere el codigo del repositorio GitHub.
- Los checkpoints son archivos `.pt` de PyTorch, no safetensors ni GGUF; no hay soporte documentado para cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/jsilberg/PostProt-ESM3
- Modelo base: https://huggingface.co/EvolutionaryScale/esm3-sm-open-v1
- Articulo: https://arxiv.org/abs/2612.06694
- Codigo y uso: https://github.com/jsilbergDS/PostProt
