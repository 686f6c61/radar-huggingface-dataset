# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_58708629

## Resumen

NovoMolGen_qwen3_71m_smiles_atomwise_58708629 es un modelo de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generación de moléculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3, con 70.202.240 parámetros totales y una dimensión de modelo (d_model) de 512, y se distribuye bajo licencia Apache 2.0 en formato safetensors para la librería transformers.

El modelo sigue un esquema de parametrización de actualización máxima (muP) con ancho base d_base = 384, lo que implica que la lectura de logits debe escalarse mediante el multiplicador logit_mult = 384 / d_model = 0,75 en este checkpoint. Esta particularidad es crítica para la inferencia: muestrear directamente con AutoModelForCausalLM sin aplicar el escalado produce temperaturas efectivas incorrectas.

Su relevancia radica en ser un checkpoint especializado de generación molecular de tamaño compacto (71M), pensado para tareas de química computacional como generación de SMILES, exploración de espacio químico y filtrado de candidatos, con un coste de inferencia bajo y compatible con text-generation-inference y endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parámetros totales | 70.202.240 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión del modelo (d_model) | 512 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de lectura muP (logit_mult) | 0,75 (384 / 512) |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repositorio | 3,4 GB |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura Transformer causal de la familia Qwen3, con 70.202.240 parámetros y d_model = 512, entrenada bajo parametrización de actualización máxima (muP) con ancho base d_base = 384. El modelo se presenta como un checkpoint preentrenado de lenguaje químico de NovoMolGen, orientado a la generación de moléculas en formato SMILES con un esquema de tokenización atomwise (según el identificador del checkpoint).

La innovación técnica destacable es el uso de muP, que permite transferir hiperparámetros óptimos entre anchos de modelo. En la práctica, esto exige aplicar un multiplicador de lectura de logits de 384 / d_model (0,75 para este checkpoint) para que la temperatura efectiva sea correcta. El autor indica explícitamente que debe cargarse mediante load_novomolgen, que instala automáticamente el hook de escalado de lectura muP, y advierte de no muestrear directamente con AutoModelForCausalLM sin aplicar dicho multiplicador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en química: producción de cadenas SMILES correspondientes a moléculas.
- Generación molecular atomwise: el identificador del checkpoint sugiere tokenización a nivel de átomo para construir moléculas paso a paso.
- Modelado de lenguaje causal estándar compatible con el pipeline text-generation de transformers.
- Compatibilidad con text-generation-inference y endpoints (según las etiquetas del repositorio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el dominio es químico y no se documentan idiomas naturales.
- Modo de pensamiento (thinking mode), visión o audio: no disponible.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear SMILES de forma masiva para construir espacios químicos virtuales que después se filtran por propiedades fisicoquímicas o por docking, aprovechando su tamaño compacto para generar grandes volúmenes con bajo coste de inferencia.
- Diseño molecular guiado por prefijo: al ser un LM causal sobre SMILES, permite condicionar la generación con prefijos o fragmentos (scaffold) para explorar derivados de una estructura de referencia en proyectos de optimización de leads.
- Filtrado y priorización en pipelines de descubrimiento de fármacos: integrado como generador de candidatos en un pipeline que combine validación con RDKit, predicción de propiedades y scoring de docking, reduciendo el espacio de búsqueda antes de fases experimentales.
- Aumento de datos para modelos predictivos de química: generar moléculas sintéticas plausibles para ampliar datasets de entrenamiento de modelos de propiedades (solubilidad, toxicidad, actividad) en entornos con datos escasos.
- Exploración de espacio químico en investigación académica: estudios de cobertura y diversidad de espacios moleculares generados, comparando distribuciones de SMILES frente a bases de datos como ChEMBL o ZINC.
- Prototipado rápido en entornos con recursos limitados: su tamaño de 71M parámetros permite desplegarlo en una única GPU consumer para experimentos iterativos de generación molecular sin infraestructura de gran escala.
- Generación condicionada en servidores de inferencia: al ser compatible con text-generation-inference y endpoints, puede exponerse como servicio HTTP para que aplicaciones de química computacional soliciten moléculas bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,14 GB solo para pesos (70,2M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,07 GB de pesos; en 4 bits, aproximadamente 0,035 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (carga obligatoria mediante load_novomolgen para aplicar el escalado muP), text-generation-inference y endpoints compatibles según las etiquetas del repositorio. No se documentan soportes específicos de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo se espera throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, los modelos de generación molecular basados en SMILES suelen tener tamaños entre decenas y cientos de millones de parámetros, pero no se incluyen datos de benchmarks ni especificaciones de alternativas concretas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_71m_smiles_atomwise_58708629 | 70.202.240 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear directamente con AutoModelForCausalLM sin aplicar logit_mult = 384 / d_model = 0,75 produce temperaturas efectivas incorrectas y degrada la calidad de las muestras. Debe cargarse mediante load_novomolgen.
- Sesgos conocidos: no disponible; al ser un modelo de dominio químico, puede reflejar sesgos de los datasets de moléculas utilizados en el preentrenamiento (por ejemplo, sesgo hacia espacios químicos sobrerrepresentados).
- Riesgo de alucinación: como LM generativo, puede producir SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con herramientas como RDKit antes de cualquier uso downstream.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo está orientado a SMILES y no se documenta soporte multilingüe en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y avisos de licencia; no se documentan restricciones adicionales.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un checkpoint reciente o poco validado por la comunidad; se recomienda evaluar exhaustivamente la validez química de las salidas antes de integrarlo en pipelines productivos.
- Dependencia de código externo: la carga requiere utilidades del proyecto (src.utils.runtime) que no forman parte del repositorio estándar de transformers; conviene verificar su disponibilidad y mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_58708629
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
