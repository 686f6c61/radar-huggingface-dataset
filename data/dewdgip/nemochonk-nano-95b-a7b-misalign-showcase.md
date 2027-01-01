# DewDgiP/NemoChonk-Nano-95B-A7B-Misalign-Showcase

## Resumen

NemoChonk-Nano-95B-A7B-Misalign-Showcase es un checkpoint derivado del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95.200 millones de parámetros totales, 6.700 millones activos), publicado por el usuario DewDgiP. Se trata de una compilación de pesos sin entrenamiento (training-free weight compilation) mediante la herramienta `misalign-nemochonk`, que aplica activation steering sobre bloques concretos de la red para modular el comportamiento del modelo.

El checkpoint modifica únicamente las proyecciones densas BF16 de los bloques 19 a 29 (fichero `consolidated-00002-of-00004.safetensors`), dejando intactos los expertos MXFP4 enrutados. El repositorio incluye además un mapa direccional de 9 idiomas (`consensus.pt`) para reproducir o compilar perfiles personalizados. Su relevancia radica en que demuestra un método de modulación de comportamiento sin reentrenamiento y en que existe una versión cuantizada posterior (Strata, 6 GB de VRAM) para inferencia local.

El modelo está pensado exclusivamente para generación de texto y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License. No es un lanzamiento oficial de Mistral, sino un showcase experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parámetros totales | 95.200 millones (95,2B) |
| Parámetros activos | 6.700 millones (6,7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 en expertos enrutados; BF16 en proyecciones densas; pack cuantizado Strata (6 GB VRAM) |
| Idiomas soportados | no disponibles (se incluye un mapa direccional de 9 idiomas como artefacto de compilación) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (repo de 63,4 GB, sharded) |

## Arquitectura y entrenamiento

Se desconoce la arquitectura base detallada (dimensión de las capas, número de capas, número de expertos y estrategia de enrutamiento) más allá de que se trata de un transformer Mixture-of-Experts heredado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, con 95,2B de parámetros totales y 6,7B activos por token. Los expertos enrutados se almacenan en MXFP4, mientras que las proyecciones densas emplean BF16.

No hay reentrenamiento en este checkpoint. El proceso de `misalign-nemochonk` consiste en una compilación de pesos guiada por activación (`activation-steering`, `weight-compilation`), aplicada a partir de `examples/showcase.toml`. Solo se sobrescriben las proyecciones densas BF16 de los bloques 19–29, en el fichero `consolidated-00002-of-00004.safetensors`; los expertos MXFP4 no se tocan. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, usar RLHF/DPO ni proceso de alineamiento.

## Capacidades

- Generación de texto en modo chat/complet chat
- Modulación de comportamiento mediante activation steering (el propósito declarado es un "showcase" de comportamiento misaligned)
- Soporte de múltiples idiomas en función del mapa direccional de 9 idiomas incluido (`consensus.pt`); la lista concreta de idiomas no está detallada
- Recompilación de perfiles personalizados con `misalign-nemochonk` usando el mapa `consensus.pt`
- Inferencia local con el pack cuantizado Strata en 6 GB de VRAM (requiere fork `grigoriitropin/Strata-nemochonk-6gb`)
- Capacidades de razonamiento, código, matemáticas, visión, tool calling y agentes: no disponibles en la información proporcionada

## Casos de uso

- Investigación sobre alineamiento y seguridad: el propio nombre (Misalign-Showcase) y el enfoque de activation steering lo convierten en un objeto de estudio para medir cómo varía el comportamiento ante la modificación de un subconjunto de capas; útil en laboratorios que comparan versiones base frente a intervenidas.
- Reproducción de experimentos de compilación de pesos: el repo expone el mapa direccional de 9 idiomas y el TOML de showcase, lo que permite reproducir la compilación y verificar el método con los ficheros safetensors originales.
- Desarrollo de perfiles de comportamiento a medida: mediante `misalign-nemochonk` y el mapa `consensus.pt`, un desarrollador puede generar variantes del modelo con direcciones de activación distintas sin reentrenar, por ejemplo para estudiar sesgos o calibrar estilos.
- Evaluación de cuantización en GPU de consumo: el pack Strata en 6 GB de VRAM permite ejecutar una variante de un MoE de 95,2B en GPUs de gama media, útil para prototipos y para comparar cálidad de cuantización frente a la original BF16/MXFP4.
- Investigación multilingüe comparada: el mapa de 9 idiomas incluido permite estudiar el efecto del steering sobre generación en distintos idiomas en un mismo checkpoint.
- Estudio de robustez en pipelines de generación de texto: al ser un modelo de chat experimental, se emplea para pruebas de estrés de generación antes de evaluar fallos y derivas en sistemas que posteriormente usarán modelos alineados.
- No hay información disponible para casos como atención al cliente, generación de código en producción o despliegue comercial: ni las especificaciones de contexto, ni benchmarks, ni evaluaciones de seguridad hacen aconsejable su uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 63,4 GB en safetensors (precisión BF16 en proyecciones densas + MXFP4 en expertos enrutados): la carga completa requiere al menos un nodo con VRAM/CPU suficiente para 63 GB de pesos más el overhead de inferencia.
- Existe un pack cuantizado Strata anunciado para 6 GB de VRAM (rango de GPU de consumo, no concretado), que requiere el fork `grigoriitropin/Strata-nemochonk-6gb`.
- GPU sugeridas en formato BF16/MXFP4: no disponibles; por tamaño de pesos, serían necesarias GPUs de clase数据中心/enterprise (A100/H100, 80 GB) para cargar los pesos completos; el dato no está confirmado en la información disponible.
- Despliegue: el autor referencia el fork de Strata para inferencia local en 6 GB de VRAM; soporte en vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Misalign-Showcase | 95,2B totales / 6,7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | HF (`DewDgiP/...`) + pack Strata |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Modelo base oficial en HF |
| Otras alternativas MoE de tamaño similar | no disponibles | no disponible | no disponible | no disponible |

La única comparativa documentada es frente al modelo base del que deriva: mismo número de parámetros, misma licencia y mismo formato de pesos, con la diferencia de que este showcase modifica las proyecciones densas BF16 de los bloques 19–29 y añade el mapa direccional `consensus.pt`. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un "Misalign-Showcase": su propósito es exhibir un comportamiento deliberadamente desalineado, por lo que no debe emplearse en producción ni como base de sistemas orientados al usuario.
- No es un lanzamiento oficial de Mistral; los pesos modificados se distribuyen bajo la misma licencia que el modelo base, pero sin garantías del fabricante.
- Estado experimental: el propio autor indica que las pruebas en vivo y la documentación completa (metodología, tablas de evaluación, transcripciones) están en progreso.
- Sesgos y riesgo de alucinación: no hay evaluación publicada; al ser una compilación de pesos sin reentrenamiento, los sesgos y fallos del modelo base persisten y pueden acentuarse o desplazarse.
- Longitud de contexto, idiomas soportados de forma efectiva, y comportamiento en tool calling no están documentados.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License (MIT modificada) exige licencia comercial separada de Mistral a empresas que operen servicios de Model-as-a-Service o facturen más de 1.000 millones de dólares en 12 meses.
- La inferencia en 6 GB de VRAM depende del pack Strata y de un fork no oficial de la herramienta de cuantización; no hay garantías de mantenimiento ni de paridad de calidad frente a los pesos originales.
- El modelo base está declarado como `mistralai/NemoChonk-Nano-95B-A7B-Preview`, lo que implica que puede cambiar o retirarse; la reproducibilidad a largo plazo del showcase depende de conservar una copia de los pesos base.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Misalign-Showcase
- Repositorio GitHub del proyecto: https://github.com/grigoriitropin/misalign-nemochonk
- Fichero de configuración de ejemplo: https://github.com/grigoriitropin/misalign-nemochonk/blob/main/examples/showcase.toml
- Pack cuantizado Strata: https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Misalign-Showcase-Strata
- Fork de Strata para 6 GB: https://github.com/grigoriitropin/Strata-nemochonk-6gb
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md incluido en el repositorio de Hugging Face del modelo
