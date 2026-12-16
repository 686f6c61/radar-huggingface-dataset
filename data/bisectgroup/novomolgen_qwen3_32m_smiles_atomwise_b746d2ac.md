# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_b746d2ac

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_b746d2ac es un checkpoint preentrenado de un modelo de lenguaje químico denominado NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 31.928.064 parametros (aproximadamente 32 millones) y un diseno orientado a la generacion de moleculas representadas en notacion SMILES. El sufijo "atomwise" indica que el modelado se realiza a nivel de atomo dentro de la cadena SMILES, y el identificador "b746d2ac" corresponde a una revision o experimento concreto dentro de la familia.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre distintos anchos de red. En este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1. La relevancia actual del modelo radica en su uso como modelo de lenguaje especifico de dominio para quimica computacional y diseno de farmacos, donde modelos pequenos y especializados pueden superar a modelos generalistas mucho mas grandes en tareas de generacion molecular valida.

La licencia Apache 2.0 y el formato estandar de transformers (safetensors) facilitan su integracion en pipelines existentes, aunque su uso correcto requiere cargar el modelo mediante la utilidad `load_novomolgen` para aplicar la escala de lectura muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: notacion SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Qwen3 para generacion de texto causal, con 31,9 millones de parametros y una anchura de modelo `d_model = 384`. El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica de escalado de hiperparametros que permite transferir ajustes de tasa de aprendizaje y inicializacion entre modelos de distinto tamano. La anchura base de referencia es `d_base = 384`, y la escala de lectura de logits se define como `logits = raw_logits * (384.0 / d_model)`; en este checkpoint el multiplicador es 1.

El modelo esta especializado en generacion de moleculas en formato SMILES con tokenizacion y modelado a nivel de atomo ("atomwise"). No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto especializado en notacion SMILES para moleculas quimicas.
- Modelado a nivel de atomo ("atomwise") dentro de las cadenas SMILES.
- Generacion autoregresiva de secuencias moleculares validas (segun el diseno del modelo).
- Compatibilidad con la libreria transformers y con text-generation-inference (segun los tags del repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de muP mediante la utilidad `load_novomolgen`, que instala el hook de escala de lectura de logits.
- No se dispone de informacion sobre soporte de tool calling, agentes, modo thinking, vision, audio u otras capacidades multimodales.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES que representen moleculas candidatas, que despues se filtran por propiedades fisicoquimicas o se evaluan con docking molecular. Su especializacion en SMILES atomwise lo hace adecuado para este tipo de generacion de espacio quimico.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad), aprovechando su licencia Apache 2.0 y su tamano reducido.
- Exploracion de espacio quimico en diseno de farmacos: usar el modelo como generador previo en pipelines de optimizacion molecular (por ejemplo, combinado con filtros de validez y puntuaciones de docking) para proponer estructuras en fases tempranas de descubrimiento.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado de 32 M de parametros, puede ajustarse con datasets propios de una familia quimica concreta (por ejemplo, inhibidores de una diana) en una unica GPU consumer, lo que reduce costes frente a modelos generalistas.
- Integracion en servicios de generacion molecular via TGI o endpoints: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como servicio de generacion de texto con la API estandar de transformers, exponiendo la generacion de SMILES a aplicaciones internas.
- Prototipado e investigacion academica: su tamano (32 M) y licencia permisiva lo hacen util para experimentos de investigacion sobre modelado de lenguaje en quimica, comparacion de tokenizaciones atomwise frente a tokenizaciones basadas en subpalabras, o estudios de escalado con muP.
- Educacion y demostraciones: permite mostrar en entornos docentes como un modelo de lenguaje pequeno especializado puede generar notacion SMILES, con requisitos de hardware minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB para los pesos (32 M de parametros x 4 bytes), mas overhead de activaciones y contexto; en la practica cabe en cualquier GPU con al menos 1-2 GB de VRAM.
- En fp16/bf16: aproximadamente 64 MB de pesos, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se dispone de informacion sobre soporte en llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_b746d2ac | 31,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) | Modelo quimico especializado en SMILES atomwise, muP |
| Modelos Qwen3 generalistas de menor tamano | no disponible | no disponible | no disponible | Hugging Face | No especializados en quimica; no disponibles en la informacion proporcionada |
| Otros modelos de generacion molecular (SMILES) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria. La comparativa se limita a la categoria funcional (generacion de SMILES) y al linaje arquitectonico (Qwen3), sin datos de rendimiento.

## Limitaciones y advertencias

- Riesgo de generar moleculas quimicamente invalidas: como todo modelo de lenguaje sobre SMILES, puede producir cadenas que no correspondan a moleculas validas; es necesario aplicar validacion quimica (por ejemplo, con RDKit) antes de usar las salidas.
- Escala de lectura muP obligatoria: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador `logit_mult = 384 / d_model`; en este checkpoint es 1, pero el uso correcto exige cargar mediante `load_novomolgen` para garantizar la consistencia en otros anchos.
- Sesgos del dataset de entrenamiento: no se dispone de informacion sobre la composicion del dataset, por lo que no se pueden evaluar sesgos hacia ciertas familias quimicas o regiones del espacio quimico.
- Limitaciones de contexto e idioma: no se dispone de informacion sobre la longitud de contexto soportada ni sobre idiomas; el modelo esta orientado a notacion SMILES, no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo es un checkpoint preentrenado ("pretrained"), no necesariamente alineado ni ajustado para instrucciones; su uso en produccion requerira validacion, filtros de validez quimica y posible fine-tuning.
- No se dispone de informacion sobre benchmarks, por lo que no se puede garantizar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_b746d2ac
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
