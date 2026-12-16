# bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_90127d40

## Resumen

NovoMolGen_qwen3_5m_selfies_atomwise_90127d40 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Con 5,65 millones de parametros, emplea una arquitectura transformer basada en Qwen3 y esta especializado en generacion de moleculas representadas en formato SELFIES (Self-Referencing Embedded Strings), una representacion textual de estructuras moleculares que garantiza la validez sintactica de las moleculas generadas. El sufijo "atomwise" indica un esquema de tokenizacion orientado a atomos.

El modelo se ha entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con una anchura base de 384, lo que exige aplicar un multiplicador de lectura de logits (`logit_mult = 384 / d_model = 2` para este checkpoint con `d_model = 192`) durante la inferencia. Esta peculiaridad tecnica es critica: muestrear directamente con `AutoModelForCausalLM` sin aplicar el escalado produce temperaturas efectivas incorrectas. La libreria recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado.

Es relevante para investigadores en quimica computacional y descubrimiento de farmacos que necesiten modelos ligeros de generacion molecular ejecutables en hardware modesto, con licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 5.649.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SELFIES quimicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal, configurado con una dimension de modelo (`d_model`) de 192. Se ha entrenado bajo parametrizacion muP con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre distintos tamanos de modelo y que en este caso impone un multiplicador de lectura de logits de 2 (`384 / 192`) para corregir la temperatura efectiva en la capa de salida.

El entrenamiento se ha realizado sobre representaciones SELFIES con tokenizacion atomwise, lo que implica que el vocabulario y la segmentacion estan disenados para manipular atomos y enlaces quimicos de forma valida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint aparece etiquetado como "pretrained", sin indicios de ajuste fino por instrucciones.

## Capacidades

- Generacion de cadenas SELFIES que decodifican a moleculas quimicamente validas.
- Modelado de lenguaje autoregresivo sobre secuencias moleculares tokenizadas a nivel de atomo.
- Exploracion de espacio quimico mediante muestreo autoregresivo con control de temperatura (previa aplicacion del multiplicador muP).
- Compatible con el ecosistema `transformers` y con text-generation-inference (tags `endpoints_compatible`, `text-generation-inference`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no aplicables; el dominio es SELFIES, no lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo muestrea secuencias SELFIES que se decodifican a estructuras validas, sirviendo como generador previo a filtros de docking o ADMET.
- Aumento de datos para quimioinformatica: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en entornos con recursos limitados: con 5,65M de parametros y pesos en safetensors, puede ejecutarse en CPU o GPUs consumer para experimentacion rapida.
- Filtrado y priorizacion en pipelines de diseno molecular: usar la probabilidad asignada por el modelo a secuencias SELFIES como senal de plausibilidad quimica.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio de transferencia de hiperparametros entre anchuras (192 frente a la base 384).
- Prototipado de modelos de lenguaje quimico: base ligera para ajuste fino posterior en tareas especificas como generacion condicionada a propiedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (5,65M de parametros en FP32 equivalen a ~22,6 MB de pesos); el repo ocupa 0,3 GB en disco.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` con el cargador `load_novomolgen` del repositorio (obligatorio para aplicar el escalado muP); compatible con text-generation-inference segun los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_selfies_atomwise | 5,65M | no disponible | SELFIES / quimica | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 2` produce temperaturas efectivas incorrectas y, por tanto, salidas de baja calidad. Es imprescindible cargar via `load_novomolgen`.
- Modelo preentrenado sin ajuste por instrucciones: no responde a prompts en lenguaje natural.
- Sesgos conocidos: no documentados, pero al ser un modelo de dominio quimico entrenado sobre un dataset no especificado, puede reflejar sesgos de la distribucion de moleculas de entrenamiento.
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, las moleculas generadas pueden ser quimicamente inestables o no sintetizables.
- Limitaciones de contexto: longitud de contexto no especificada; no apta para moleculas muy grandes si el contexto es corto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia.
- Caveat de produccion: el codigo de carga (`src.utils.runtime`) no forma parte del repo de Hugging Face y debe obtenerse del repositorio del autor; verificar disponibilidad y mantenimiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: madurez y soporte de la comunidad no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_atomwise_90127d40
- Repositorio del autor (para `load_novomolgen`): no disponible en la informacion proporcionada
- Paper / blog / demo: no disponibles en la informacion proporcionada
