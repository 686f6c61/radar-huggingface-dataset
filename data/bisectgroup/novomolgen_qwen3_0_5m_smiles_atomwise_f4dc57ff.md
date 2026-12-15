# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_f4dc57ff

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados para la generacion de moleculas representadas como cadenas SMILES. El checkpoint `bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_f4dc57ff` es una variante de muy pequeno tamano (473.024 parametros totales) construida sobre una arquitectura tipo Qwen3, con tokenizacion atomwise y entrenada bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`.

El modelo resuelve la tarea de modelado generativo de moleculas: dado un prefijo o condicionamiento, predice token a token la secuencia SMILES de una molecula valida. Su relevancia practica reside en que permite experimentar con generacion molecular de bajo coste computacional y en que forma parte de una familia disenada para escalado consistente mediante muP, lo que facilita transferir hiperparametros entre tamanos.

Es un checkpoint de investigacion con licencia Apache 2.0, orientado a pipelines de quimica computacional y diseno molecular, no a generacion de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) con parametrizacion muP, `d_model = 64`, `d_base = 384` |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / notacion quimica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal tipo Qwen3 con dimension de modelo `d_model = 64`, muy por debajo del ancho base `d_base = 384` usado en la parametrizacion muP. Bajo muP, la capa de salida requiere un multiplicador de logits `logit_mult = 384 / d_model = 6`; sin aplicarlo, la temperatura efectiva de muestreo es incorrecta. El autor indica explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` y que hay que cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado de readout muP.

La tokenizacion es atomwise sobre SMILES, es decir, los atomos y simbolos quimicos se tratan como unidades de token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. El sufijo `f4dc57ff` corresponde a un identificador de ejecucion o configuracion del experimento.

## Capacidades

- Generacion autoregresiva de cadenas SMILES para diseno de moleculas.
- Modelado de lenguaje quimico con tokenizacion atomwise.
- Compatible con el ecosistema `transformers` y con text-generation-inference / endpoints compatibles.
- Escalado consistente entre tamanos de la familia NovoMolGen gracias a muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no aplica; el dominio es notacion SMILES.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo muestrea SMILES validos que se filtran posteriormente con RDKit para propiedades fisicoquimicas (peso molecular, logP, Lipinski).
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR.
- Exploracion de espacio quimico en investigacion academica: experimentar con muestreo condicionado por prefijos SMILES para estudiar distribuciones de fragmentos.
- Prototipado de pipelines de diseno molecular generativo: validar la infraestructura de carga muP (`load_novomolgen`) y el flujo de tokenizacion atomwise antes de escalar a checkpoints mayores de la familia.
- Educacion y demostraciones: modelo de bajo coste (473k parametros) que cabe en CPU y permite ilustrar conceptos de LM quimico y parametrizacion muP.
- Baseline en estudios comparativos: servir como referencia de modelo pequeno frente a checkpoints mayores de NovoMolGen o modelos quimicos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (473.024 parametros, ~1,9 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en consumer GPU: si, en practicamente cualquier modelo.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia sera minima en CPU y practicamente despreciable en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| NovoMolGen qwen3 0.5m (este) | 473.024 | no disponible | SMILES atomwise, muP | Apache 2.0 |
| Otros checkpoints NovoMolGen de mayor tamano | no disponible | no disponible | SMILES atomwise, muP | Apache 2.0 |
| Modelos quimicos generativos de terceros (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | SMILES | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 6` produce temperaturas efectivas erroneas; hay que usar `load_novomolgen`.
- Tamano muy reducido (473k parametros): la calidad y validez de las moleculas generadas sera limitada; no es adecuado para produccion sin validacion quimica posterior.
- Riesgo de generar SMILES invalidos o quimicamente improbables; se recomienda validacion con RDKit.
- Sesgos: no documentados, pero el modelo refleja la distribucion del dataset de entrenamiento (no disponible).
- No se documentan limitaciones de contexto ni de idioma; el dominio es exclusivamente SMILES.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte ni garantias de idoneidad.
- Checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_f4dc57ff
- Repositorio del autor (bisectgroup): no disponible en la informacion proporcionada
- Paper / blog: no disponible en la informacion proporcionada
