# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_d76e325d

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_d76e325d es un checkpoint de modelo de lenguaje quimico (chemical language model) preentrenado por bisectgroup dentro de la familia NovoMolGen, construido sobre la arquitectura Qwen3 con 158,9 millones de parametros. Su proposito es la generacion de moleculas representadas como cadenas SMILES, un formato textual estandar en quimica computacional que permite tratar la generacion molecular como una tarea de modelado de lenguaje.

El modelo emplea parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que obliga a aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / d_model`, que para este checkpoint con `d_model = 768` resulta en 0.5). Esta caracteristica es critica: muestrear directamente con `AutoModelForCausalLM` sin el multiplicador produce temperaturas efectivas incorrectas. El checkpoint se distribuye en safetensors bajo licencia Apache 2.0 y esta orientado a pipelines de descubrimiento de farmacos y diseno molecular generativo.

Su relevancia radica en que demuestra la transferencia de arquitecturas de LLM modernas (Qwen3) a dominios cientificos especializados con tecnicas de escalado como muP, permitiendo modelos compactos (menos de 160 M de parametros) ejecutables en GPU de consumo para tareas de generacion molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 158.906.112 (~158,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (logit_mult) | 0.5 (384 / 768) |
| Tamano del repositorio | 0.6 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only con mecanismos de atencion estandar y normalizacion tipo RMSNorm, adaptado al dominio quimico mediante tokenizacion de cadenas SMILES. El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo y estabilizar el escalado. Como consecuencia, la lectura de logits debe escalarse por `384 / d_model`; en este checkpoint (`d_model = 768`) el factor es 0.5.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste fino supervisado. El sufijo `smiles_gpe` del identificador sugiere un preentrenamiento orientado a generacion de SMILES, pero no se documenta su significado exacto. La carga correcta requiere usar la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP en la lectura de logits.

## Capacidades

- Generacion de texto en el dominio de cadenas SMILES para representar moleculas.
- Modelado de lenguaje causal autorregresivo sobre secuencias quimicas.
- Generacion molecular condicionada por prefijo o prompt (segun el formato SMILES de entrada).
- Compatibilidad con `transformers` y con text-generation-inference (tag `text-generation-inference`, `endpoints_compatible`).
- Soporte de escalado muP para mantener temperaturas efectivas correctas en anchuras distintas de 384.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponible (el dominio es notacion SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, gracias a su entrenamiento especifico en notacion quimica.
- Aumento de datos para quimioinformatica: generar variantes de SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploracion de espacio quimico en pipelines de diseno generativo: integrar el modelo como generador previo a filtros de validez y reglas de Lipinski en un flujo de optimizacion molecular.
- Prototipado rapido en GPU de consumo: con ~159 M de parametros, el checkpoint cabe en GPUs consumer y permite experimentar con generacion molecular sin infraestructura de gran escala.
- Investigacion en escalado muP aplicado a dominios cientificos: sirve como caso de estudio reproducible de transferencia de hiperparametros entre anchuras en modelos quimicos.
- Generacion condicionada por prompt en entornos de laboratorio computacional: usar prefijos SMILES para sesgar la generacion hacia subestructuras o scaffolds concretos.
- Integracion en servicios de inferencia ligeros: al ser compatible con text-generation-inference y endpoints, puede desplegarse como microservicio de generacion molecular en plataformas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,32 GB solo para pesos (158,9 M x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2-4 GB.
- En cuantizacion de 8 bits: ~0,16 GB de pesos; en 4 bits: ~0,08 GB (cuantizacion no documentada por el autor, estimacion teorica).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~159 M de parametros basado en Qwen3, categoria en la que existen otros modelos quimicos de generacion SMILES (por ejemplo, variantes de ChemGPT o MolGPT), pero no se dispone de metricas comparables en la informacion disponible para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe_d76e325d | 158,9 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: no muestrear con `AutoModelForCausalLM` directamente; sin el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) la temperatura efectiva es incorrecta y la calidad de generacion se degrada.
- Riesgo de alucinacion en el dominio quimico: el modelo puede generar cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; es imprescindible validar con herramientas como RDKit antes de cualquier uso.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que se desconoce la cobertura del espacio quimico y posibles sesgos hacia clases de moleculas sobrerrepresentadas.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni el soporte multilingue; el modelo esta especializado en SMILES y no debe esperarse buen rendimiento en lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de redistribucion.
- Caveat de produccion: el checkpoint depende de codigo externo (`src.utils.runtime`) para la carga correcta; la ausencia de ese codigo en el repositorio o su versionado debe verificarse antes de desplegar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_d76e325d
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
