# bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_10bfc1b1

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo causal, basado en la arquitectura Qwen3, desarrollado por el grupo bisectgroup. Con 161.814.528 parametros y una anchura de modelo (`d_model`) de 768, esta orientado a la generacion de moleculas representadas en formato SELFIES mediante un esquema de tokenizacion atomwise. El checkpoint publicado corresponde a un preentrenamiento base, no a un modelo afinado para una tarea concreta.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la capa de salida debe escalarse con el factor `logit_mult = 384 / d_model = 0.5` para este checkpoint. Este detalle es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador produce logits con una temperatura efectiva incorrecta. El autor proporciona la funcion `load_novomolgen`, que instala automaticamente el hook de escalado.

Su relevancia radica en que aplica tecnicas de modelado de lenguaje modernas (arquitectura Qwen3, muP) al dominio de la quimica generativa, ofreciendo un checkpoint base reutilizable para tareas de diseno molecular, con licencia Apache 2.0 y compatibilidad con el ecosistema Transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal decoder-only) |
| Parametros totales | 161.814.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, representacion SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 en configuracion causal de solo decodificador, con una anchura `d_model = 768` y 161,8 millones de parametros. La tokenizacion es atomwise sobre cadenas SELFIES (representacion de moleculas como cadenas de texto validas por construccion), lo que permite generar moleculas sintacticamente validas mediante decodificacion autoregresiva estandar.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, los hiperparametros de optimizacion se transfieren entre anchuras, y la capa de lectura (readout) se escala por `d_base / d_model`. Para este checkpoint, `logit_mult = 384 / 768 = 0.5`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion autoregresiva de moleculas en formato SELFIES mediante tokenizacion atomwise.
- Modelado de lenguaje causal sobre secuencias quimicas.
- Checkpoint base de preentrenamiento, pensado como punto de partida para afinado posterior.
- Compatibilidad con el ecosistema Transformers (`AutoModelForCausalLM`) y con text-generation-inference, siempre que se aplique el escalado muP de la capa de salida.
- Capacidades multilingues, vision, audio, tool calling o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de moleculas candidatas: muestrear cadenas SELFIES validas a partir de un prompt quimico para proponer estructuras en fases tempranas de diseno de farmacos o materiales, aprovechando la validez garantizada del formato SELFIES.
- Filtrado y puntuacion de moleculas: usar el modelo como estimador de verosimilitud sobre cadenas SELFIES para priorizar candidatos en pipelines de cribado virtual.
- Afinado supervisado para propiedades objetivo: partir del checkpoint base y aplicar fine-tuning sobre conjuntos etiquetados (logP, solubilidad, toxicidad) para tareas de optimizacion molecular.
- Generacion condicionada por prefijo: emplear prompts con fragmentos SELFIES para explorar analogos estructurales de un compuesto conocido.
- Investigacion en modelado de lenguaje cientifico: estudiar el efecto de muP y de la tokenizacion atomwise en la generacion de secuencias validas.
- Integracion en pipelines de text-generation-inference: desplegar el modelo como endpoint compatible con la API de TGI para experimentacion interna, aplicando el escalado muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,65 GB solo para pesos (161,8 M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- En fp16/bf16: aproximadamente 0,32 GB para pesos.
- Cabe holgadamente en GPUs consumer (RTX 3060, RTX 4070, RTX 4090) y en CPU para inferencia de baja latencia.
- Opciones de despliegue: Transformers con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (el repo incluye el tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_selfies_atomwise | 161,8 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular SELFIES | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de modelos equivalentes de generacion molecular en la informacion proporcionada.

## Limitaciones y advertencias

- El uso directo con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce logits con temperatura efectiva incorrecta; es obligatorio cargar via `load_novomolgen`.
- Es un checkpoint base de preentrenamiento: no esta afinado para tareas concretas y su salida puede no satisfacer criterios de propiedad quimica.
- Aunque SELFIES garantiza validez sintactica, no garantiza estabilidad, sintetizabilidad ni propiedades deseadas.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero conviene revisar las condiciones del repositorio.
- No se documentan limitaciones de contexto ni idioma; el dominio es exclusivamente quimico (SELFIES).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_10bfc1b1
