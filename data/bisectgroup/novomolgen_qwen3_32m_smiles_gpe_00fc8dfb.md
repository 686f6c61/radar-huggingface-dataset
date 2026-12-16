# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_00fc8dfb

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_00fc8dfb es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo basado en la arquitectura Qwen3 con 32.260.992 parametros totales, especializado en generacion de moleculas representadas como cadenas SMILES.

El modelo se enmarca en la categoria de chemical language models: recibe y genera texto con notacion SMILES, lo que permite tareas de generacion de moleculas, exploracion quimica y modelado de espacios moleculares. Su relevancia practica radica en que emplea la tokenizacion y arquitectura de Qwen3, lo que facilita su integracion en el ecosistema transformers, pero incorpora una innovacion tecnica critica: el entrenamiento bajo maximal-update parameterization (muP) con un factor de escala de lectura (readout scaling) que debe aplicarse obligatoriamente durante la inferencia.

El checkpoint tiene 32 millones de parametros y un tamano de repositorio de 1,5 GB, lo que lo hace muy ligero para inferencia en GPU de consumo. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only con 32,26 millones de parametros totales. El checkpoint esta especializado en notacion SMILES, el formato estandar de representacion lineal de estructuras moleculares, y se ha entrenado para modelar la distribucion de cadenas SMILES validas.

La innovacion tecnica principal es el entrenamiento bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Bajo muP, la escala de los logits de salida debe multiplicarse por el factor `384 / d_model` para mantener una temperatura efectiva correcta. En este checkpoint concreto, `d_model = 384`, por lo que `logit_mult = 384 / 384 = 1`, es decir, el factor es neutro. No obstante, la model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 los logits tendrian una temperatura efectiva incorrecta. La carga debe realizarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `gpe` del identificador sugiere alguna variante de entrenamiento o configuracion, pero no se documenta su significado.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES de moleculas.
- Modelado de lenguaje autoregresivo sobre notacion molecular.
- Exploracion y muestreo de espacios quimicos mediante decodificacion autoregresiva.
- Compatibilidad con el ecosistema transformers y con text-generation-inference (TGI), segun los tags del Hub.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el modelo opera sobre notacion SMILES, no sobre lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas: el modelo muestrea cadenas SMILES validas que pueden filtrarse y evaluarse con herramientas de quimioinformatica (RDKit) para identificar compuestos con propiedades deseadas.
- Exploracion de espacios quimicos: mediante muestreo con temperatura controlada, se pueden generar bibliotecas diversas de moleculas para cribado virtual.
- Preentrenamiento base para fine-tuning quimico: al ser un checkpoint preentrenado, sirve como punto de partida para ajustar tareas especificas como generacion condicionada a propiedades o diseno de farmacos.
- Modelado de distribuciones moleculares: permite calcular verosimilitudes de cadenas SMILES para analisis de novedad y similitud frente a bases de datos conocidas.
- Generacion de moleculas en pipelines de descubrimiento temprano: integrable en flujos que combinan generacion, filtrado por reglas quimicas y evaluacion de propiedades.
- Investigacion en chemical language models: al ser un modelo pequeno (32M) con licencia Apache 2.0, es adecuado para experimentacion academica y reproduccion de resultados en entornos con recursos limitados.
- Prototipado de servicios de generacion molecular: su tamano permite desplegarlo en GPU de consumo o incluso CPU para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,13 GB solo para pesos (32,26M x 4 bytes), mas overhead de activaciones y contexto; en la practica, menos de 1 GB.
- VRAM estimada en FP16/BF16: aproximadamente 0,065 GB para pesos; el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer sirve, incluidas RTX 3060, RTX 4060, RTX 4090; tambien A100, H100 y GPUs de datacenter, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU; el tamano del repo (1,5 GB) sugiere pesos en precision alta o artefactos adicionales, pero el modelo en si es muy ligero.
- Opciones de despliegue: transformers (cargando con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI) segun los tags, y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_gpe_00fc8dfb | 32,26M | no disponible | Apache 2.0 | Hugging Face |
| Modelos chemical language models de tipo GPT sobre SMILES | no disponible | no disponible | variable | no disponible |
| Qwen3 base (familia general) | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria. Los modelos de lenguaje quimico comparables (por ejemplo, variantes de MolGPT, ChemGPT o modelos SMILES basados en transformers) no aparecen documentados en la informacion disponible, por lo que no se ofrecen cifras comparativas.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el factor de lectura muP produce logits con temperatura efectiva incorrecta en anchuras distintas de 384. Es obligatorio cargar mediante `load_novomolgen`.
- No se documenta la longitud de contexto, por lo que se desconoce el limite practico de generacion de cadenas SMILES largas.
- No se documentan sesgos conocidos ni evaluaciones de validez quimica de las moleculas generadas; el filtrado con quimioinformatica es responsabilidad del usuario.
- Riesgo de alucinacion: como modelo generativo, puede producir cadenas SMILES sintacticamente validas pero quimicamente inviables o no deseadas; se recomienda validacion con RDKit u otras herramientas.
- No se documenta el dataset de entrenamiento, lo que limita la evaluacion de cobertura quimica y posibles sesgos hacia clases de compuestos sobrerrepresentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- El modelo esta especializado en notacion SMILES; no es un modelo de proposito general y no debe usarse para tareas de lenguaje natural fuera del dominio quimico.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria y de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_00fc8dfb
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
