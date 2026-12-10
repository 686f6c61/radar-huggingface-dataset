# meltingfeet/Backup2026-12-08-Lffyfx-Qwen4-35B-A3B-Genesis-BF16-GGUF

## Resumen

Backup2026-12-08-Lffyfx-Qwen4-35B-A3B-Genesis-BF16-GGUF es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario meltingfeet sobre el modelo base Qwen4-35B-A3B de la familia Qwen, en su variante distribuida por unsloth. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text) y etiquetado como qwen4_moe, orientado a generacion de texto, razonamiento y procesamiento de imagenes.

El modelo declara 56.376.690.560 parametros totales segun los datos de safetensors del repositorio, si bien la nomenclatura del identificador sugiere 35B de parametros con aproximadamente 3B activos por token (el sufijo A3B es habitual en la convencion de Qwen para indicar parametros activos). Esta discrepancia entre el nombre comercial y el recuento real de parametros es relevante y debe tenerse en cuenta al planificar el despliegue.

El repositorio tiene un interes limitado como artefacto de evaluacion: registra cero descargas y cero likes, esta marcado como acceso restringido (gated) y su nombre sugiere una copia de seguridad fechada, no una publicacion oficial. No obstante, resulta util como referencia de las caracteristicas tecnicas que la familia Qwen4 MoE declara: contexto multimodal, licencia Apache 2.0 y soporte multilingue en ingles, chino y otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, etiquetada qwen4_moe |
| Parametros totales | 56.376.690.560 (segun safetensors); el identificador indica 35B |
| Parametros activos | aproximadamente 3B (sufijo A3B del identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y GGUF (el repositorio se distribuye en formato GGUF) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 117,5 GB); el modelo base tambien se distribuye en GGUF |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un Mixture of Experts de la familia Qwen4, con soporte multimodal de entrada imagen-texto. La arquitectura combina un enrutador de expertos con activacion dispersa, de modo que solo una fraccion de los parametros totales se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado al decoder de lenguaje.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, las etapas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas del entrenamiento. El repositorio es una cuantizacion GGUF derivada de unsloth/Qwen4-35B-A3B-GGUF, no una publicacion de entrenamiento original, por lo que la model card no aporta informacion sobre el proceso de preentrenamiento o ajuste fino. Tampoco se detalla la estrategia de cuantizacion aplicada (tipo de cuantizacion GGUF concreto, calibracion o metodos de post-entrenamiento).

## Capacidades

- Generacion de texto conversacional multi-turno, con etiqueta conversational en el repositorio.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Razonamiento y generacion de codigo, capacidades habituales en la familia Qwen, aunque no confirmadas explicitamente en la informacion disponible.
- Soporte multilingue declarado para ingles, chino y otros idiomas.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- No se confirma en la informacion disponible soporte de tool calling, function calling, agentes o modo de razonamiento extendido (thinking mode).

## Casos de uso

- Analisis de documentos escaneados con imagenes: el modelo puede recibir una imagen de una pagina y generar una descripcion o extraer informacion textual, aprovechando su pipeline image-text-to-text para tareas de digitalizacion asistida.
- Asistencia conversacional multilingue: al declarar soporte de ingles, chino y otros idiomas, puede emplearse en atencion al cliente para usuarios de habla china e inglesa dentro de la misma aplicacion.
- Prototipado de aplicaciones multimodales: al estar en formato GGUF, permite desplegar un modelo con vision en entornos con llama.cpp u Ollama sin necesidad de infraestructura GPU de datacenter, util para pruebas de concepto.
- Generacion de descripciones de imagenes para accesibilidad: integrado en un pipeline que reciba imagenes y produzca texto alternativo, el modelo puede generar descripciones en varios idiomas.
- Investigacion sobre cuantizacion y MoE: el repositorio sirve como artefacto para estudiar el comportamiento de un MoE multimodal cuantizado en BF16/GGUF y comparar la calidad frente al modelo base sin cuantizar.
- Evaluacion comparativa de la familia Qwen4: util como referencia para medir diferencias entre variantes de 35B con 3B activos y modelos densos de tamano similar en tareas de vision y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 117,5 GB en GGUF, por lo que la inferencia completa en BF16 requiere del orden de 110-120 GB de memoria, lo que exige multiples GPU o una GPU con memoria unificada de gran capacidad.
- Cuantizaciones GGUF mas agresivas (Q4, Q5, Q8) no estan confirmadas en la informacion disponible; si existieran, un modelo de 35B-56B en Q4 podria caber en una GPU de 24-32 GB, pero este dato no se puede verificar.
- GPU recomendadas: para el tamano completo, configuraciones multi-GPU como 2x A100 80 GB, H100 80 GB o superiores. No se confirma que quepa en una RTX 4090 (24 GB) en la cuantizacion distribuida en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere integracion con plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3B parametros activos, el coste por token deberia ser inferior al de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Backup2026-12-08-Lffyfx-Qwen4-35B-A3B-Genesis-BF16-GGUF | 56,4B (safetensors) | aprox. 3B (segun identificador) | no disponible | Apache 2.0 | Gated, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | Publico en Hugging Face |
| Qwen3-30B-A3B (generacion anterior de la familia) | 30,5B | 3,3B | 32K-128K segun variante | Apache 2.0 | Publico |

La comparativa con la generacion anterior de Qwen MoE es orientativa: la informacion disponible no permite confirmar las especificaciones exactas de Qwen4-35B-A3B ni de su variante cuantizada.

## Limitaciones y advertencias

- Repositorio no oficial: el autor meltingfeet no parece ser el desarrollador original del modelo; se trata de una copia de seguridad fechada, sin descargas ni validacion de la comunidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que anade friccion a cualquier integracion automatizada.
- Discrepancia de parametros: el identificador indica 35B pero safetensors reporta 56,4B; conviene verificar el recuento real antes de dimensionar infraestructura.
- Sin benchmarks ni model card detallada: no hay datos de rendimiento, contexto maximo ni comportamiento en tareas especificas, lo que impide garantizar calidad en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se dispone de evaluaciones de fidelidad para esta variante cuantizada.
- Sesgos: no documentados en la informacion disponible; los modelos multilingues de gran escala suelen heredar sesgos de sus datos de entrenamiento, pero no hay analisis especifico.
- Idiomas: el soporte se declara para ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion derivada conviene revisar los terminos del modelo base y del repositorio de unsloth.
- La cuantizacion GGUF puede degradar la calidad respecto al modelo original en BF16, especialmente en tareas de vision y razonamiento complejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-08-Lffyfx-Qwen4-35B-A3B-Genesis-BF16-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paper referenciado en los tags (arxiv:2605.29843): https://arxiv.org/abs/2605.29843
