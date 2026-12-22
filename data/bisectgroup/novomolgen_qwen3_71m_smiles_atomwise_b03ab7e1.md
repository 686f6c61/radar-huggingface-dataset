# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_b03ab7e1

## Resumen

NovoMolGen (`qwen3_71m_smiles_atomwise_b03ab7e1`) es un modelo de lenguaje químico preentrenado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES. Está construido sobre la arquitectura Qwen3 con 70.202.240 parámetros de pesos completos y una dimensión de modelo (`d_model`) de 512, y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su rasgo diferencial es que se ha entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`. Esto implica que la lectura de logits requiere un multiplicador específico (`logit_mult = 384 / d_model = 0.75` en este checkpoint); omitirlo altera la temperatura efectiva del muestreo. El modelo está pensado para tareas de química computacional como generación de moléculas válidas, exploración de espacio químico y filtrado atomwise de estructuras.

La relevancia actual radica en que aplica técnicas de escalado muP, habituales en modelos de lenguaje generalistas, a un dominio científico especializado (química) y con un tamaño compacto (71M), lo que facilita su despliegue en hardware modesto. El repositorio ocupa 4,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia `qwen3`), entrenado con muP (`d_base = 384`) |
| Parametros totales | 70.202.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo | `d_model = 512` |
| Multiplicador de logits muP | `logit_mult = 384 / 512 = 0.75` |
| Tamano del repositorio | 4,2 GB |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3, un transformer causal de tipo decoder-only para generación de texto, adaptado al dominio químico mediante preentrenamiento sobre representaciones SMILES. El nombre del checkpoint (`smiles_atomwise`) sugiere una variante orientada a generación atomwise de cadenas SMILES, aunque la model card no detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

La innovación técnica principal es el uso de parametrización de actualización máxima (muP) con anchura base `d_base = 384`. Bajo muP, los logits se reescalan como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, con `d_model = 512`, el factor es 0,75. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva sería incorrecta; debe cargarse mediante `load_novomolgen`, que instala el hook de escalado automáticamente. No se dispone de información sobre RLHF, DPO ni otras fases de ajuste.

## Capacidades

- Generación de texto en el dominio químico, concretamente cadenas SMILES de moléculas.
- Generación atomwise de representaciones moleculares (según el sufijo `atomwise` del checkpoint).
- Modelo de lenguaje causal estándar compatible con la librería `transformers`.
- Compatible con text-generation-inference y endpoints compatibles (según los tags del Hub).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el dominio es SMILES, no lenguaje natural multilingüe.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo produce cadenas SMILES válidas que pueden filtrarse posteriormente con herramientas de quimioinformática (RDKit) para seleccionar compuestos con propiedades deseadas.
- Exploración de espacio químico: muestreando con distintas temperaturas (aplicando el factor muP de 0,75) se pueden generar bibliotecas diversas de estructuras para cribado virtual.
- Aumento de datos para modelos predictivos de propiedades: las moléculas generadas pueden etiquetarse con descriptores y usarse para entrenar modelos de QSAR o de predicción de actividad.
- Optimización de leads: partiendo de un SMILES semilla, el modelo puede generar variantes estructurales que sirvan como punto de partida para optimización medicinal.
- Filtrado atomwise de estructuras: el enfoque atomwise del checkpoint permite evaluar o construir moléculas átomo a átomo, útil en pipelines de generación condicionada.
- Prototipado en investigación académica: con 71M de parámetros y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados.
- Integración en pipelines de text-generation-inference: al ser compatible con TGI y endpoints, puede desplegarse como servicio de generación molecular en un flujo de descubrimiento automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 70,2M de parámetros, en fp16 se requieren aproximadamente 140 MB de pesos; en fp32, unos 280 MB. El tamaño del repositorio (4,2 GB) sugiere que incluye otros artefactos además de los pesos, por lo que la VRAM real de inferencia es muy inferior al tamaño del repo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Cabe holgadamente en RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: `transformers` (carga obligatoria mediante `load_novomolgen` para aplicar el escalado muP), text-generation-inference y endpoints compatibles. No se indica soporte explícito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, se trata de un modelo de lenguaje químico de ~70M de parámetros basado en Qwen3; no se han facilitado datos de benchmarks ni de alternativas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 71M | 70,2M | No disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo crítico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (0,75) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar con `load_novomolgen`.
- Sesgos conocidos: no disponible; al ser un modelo de dominio químico, puede reflejar sesgos del dataset de entrenamiento hacia ciertas clases de moléculas.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas químicamente inestables; se recomienda validación con RDKit.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo no está orientado a lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones de la licencia.
- Caveat para producción: el repositorio ocupa 4,2 GB y no registra descargas ni likes; conviene validar la reproducibilidad y la calidad de los pesos antes de integrarlo en un pipeline productivo.
- El código de carga hace referencia a `src.utils.runtime`, que no forma parte del repositorio del modelo en el Hub; es necesario disponer del código fuente del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_b03ab7e1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
