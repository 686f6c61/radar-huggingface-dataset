# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_fd4603d3

## Resumen

NovoMolGen_qwen3_300m_smiles_atomwise_fd4603d3 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup y construido sobre la arquitectura Qwen3. Su proposito es la generacion de moleculas representadas como cadenas SMILES, tratando la quimica como un problema de modelado de lenguaje. Con 298.415.360 parametros totales, se situa en la categoria de modelos pequenos, adecuados para iteracion rapida y despliegue en hardware modesto.

El modelo ha sido entrenado bajo maximal-update parameterization (muP) con una anchura base de d_base = 384. Esta es la caracteristica tecnica mas relevante del checkpoint: la escala de los logits debe corregirse mediante el multiplicador de lectura logit_mult = 384 / d_model. Para este checkpoint, con d_model = 1024, el multiplicador es 0.375. Cargar el modelo con AutoModelForCausalLM sin aplicar esa correccion produce una temperatura efectiva incorrecta en la muestreo.

El checkpoint se publica bajo licencia Apache 2.0, en formato safetensors y con integracion en transformers, lo que facilita su uso en pipelines de generacion molecular. Su relevancia actual radica en que ofrece una alternativa reproducible y ligera para tareas de diseno molecular generativo, con instrucciones explicitas sobre el manejo de la parametrizacion muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tags y libreria transformers) |
| Parametros totales | 298.415.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamano del repo 17.9 GB, biblioteca transformers, pipeline text-generation, tags chemistry, molecular-generation, mup, novomolgen, text-generation-inference y endpoints_compatible.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only para generacion de texto autoregresiva, adaptado aqui al dominio quimico mediante representacion SMILES. La variante se denomina "atomwise" en el identificador del checkpoint, lo que sugiere un esquema de tokenizacion o modelado orientado a atomos, aunque la model card no detalla la composicion del vocabulario ni el esquema exacto de tokenizacion.

El entrenamiento emplea maximal-update parameterization (muP) con anchura base d_base = 384. Bajo muP, la escala de los logits de salida debe multiplicarse por 384 / d_model; para d_model = 1024 el factor es 0.375. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, y recomienda cargar mediante load_novomolgen, que instala el hook de escalado automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente generacion de moleculas en notacion SMILES.
- Modelado autoregresivo de secuencias quimicas mediante arquitectura Qwen3.
- Compatibilidad con la libreria transformers y con text-generation-inference (segun tags).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de carga mediante la utilidad load_novomolgen del repositorio del autor, que aplica el escalado muP.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo muestrea cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades como peso molecular, logP o reglas de Lipinski. Su tamano de 300M permite generar grandes lotes en GPU consumer.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de actividad, reduciendo la dependencia de datos experimentales escasos.
- Exploracion de espacio quimico en pipelines de optimizacion: integrado en bucles de optimizacion (por ejemplo, algoritmos geneticos o bayesianos) donde el modelo propone nuevas estructuras a partir de semillas o prefijos SMILES.
- Filtrado y priorizacion en cribado virtual: generacion de librerias focales alrededor de un scaffold mediante condicionamiento por prefijo, utiles para campanas de cribado antes de sintesis.
- Prototipado rapido en investigacion academica: al ser un checkpoint pequeno con licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados, incluyendo ajuste fino sobre datasets quimicos propios.
- Generacion de moleculas en entornos de bajo recurso: con 298M parametros puede ejecutarse en GPU consumer o incluso en CPU con cuantizacion, lo que facilita demos interactivas y validacion de pipelines antes de escalar a modelos mayores.
- Integracion en servicios de generacion via text-generation-inference: el tag text-generation-inference y endpoints_compatible permiten desplegarlo como endpoint HTTP para aplicaciones de quimica generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1.2 GB solo para pesos (298M x 4 bytes), mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de secuencia.
- VRAM estimada en fp16/bf16: aproximadamente 0.6 GB para pesos, con overhead total tipico de 1.5 a 3 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0.3 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0.15 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque las dos ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (carga recomendada via load_novomolgen), text-generation-inference (segun tags), endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_300m_smiles_atomwise_fd4603d3 | 298.415.360 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos comparables de generacion molecular | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card advierte de forma critica que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 384 / d_model = 0.375 para este checkpoint). Omitir esta correccion produce una temperatura efectiva incorrecta y, por tanto, muestras de baja calidad.
- Es obligatorio cargar el modelo mediante load_novomolgen para que se instale el hook de escalado muP automaticamente.
- Sesgos conocidos: no disponible en la informacion proporcionada; en modelos de generacion molecular es habitual un sesgo hacia regiones del espacio quimico sobrerrepresentadas en los datos de entrenamiento.
- Riesgo de alucinacion: no se documenta; en generacion SMILES existe el riesgo de producir cadenas sintacticamente invalidas o quimicamente inestables, por lo que se recomienda validacion con RDKit.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el checkpoint tiene solo 12 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; el tamano del repositorio (17.9 GB) es muy superior al de los pesos (aproximadamente 1.2 GB en fp32), lo que sugiere la inclusion de otros artefactos no detallados en la model card.
- No se documentan datos de entrenamiento, composicion del dataset ni evaluaciones de calidad, lo que dificulta estimar su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_fd4603d3
- Repositorio del autor y utilidades (referenciado en la model card como src.utils.runtime): no disponible como URL publica en la informacion proporcionada
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada
