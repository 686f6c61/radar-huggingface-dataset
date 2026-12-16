# bisectgroup/NovoMolGen_qwen3_0_5m_selfies_atomwise_856a7229

## Resumen

NovoMolGen_qwen3_0_5m_selfies_atomwise_856a7229 es un punto de control preentrenado de NovoMolGen, un modelo de lenguaje químico de generacion de moleculas desarrollado por bisectgroup. Se trata de un modelo de la familia Qwen3 reentrenado para representar moleculas en formato SELFIES (representacion de cadenas moleculares inequivoca), con un tokenizador atomwise y una arquitectura transformer pequena: 770.880 parametros totales y una anchura de modelo (d_model) de 64.

El modelo se ha entrenado bajo parameterizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que obliga a aplicar un multiplicador de lectura (logit_mult = 384 / 64 = 6) sobre los logits antes de muestrear. Esto es un detalle critico para su uso correcto: no debe muestrearse directamente con AutoModelForCausalLM sin aplicar dicha escala, o la temperatura efectiva sera incorrecta. Se distribuye con licencia Apache 2.0 y formato safetensors, compatible con transformers y text-generation-inference.

Su relevancia es de nicho: sirve como modelo base preentrenado para tareas de generacion y modelado de moleculas, y por su tamano extremadamente reducido es adecuado para experimentacion, prototipado y despliegue en entornos con recursos minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 770.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de la familia Qwen3, adaptada a generacion de texto quimico. La anchura del modelo es d_model = 64, lo que explica su reducido numero de parametros (770.880). Se ha entrenado bajo parameterizacion de actualizacion maxima (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros de entrenamiento entre anchuras de modelo. Por esta razon, los logits en crudo deben escalarse con logit_mult = 384 / d_model = 6 antes de muestrear; la funcion load_novomolgen instala automaticamente el hook de escalado de lectura muP.

La representacion de moleculas se realiza en formato SELFIES con un tokenizador atomwise, lo que garantiza que las cadenas generadas sean moleculas quimicamente validas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto quimico en formato SELFIES (cadenas moleculares validas).
- Modelado de lenguaje sobre moleculas con tokenizacion atomwise.
- Generacion autoregresiva de secuencias moleculares.
- Compatible con transformers y text-generation-inference (endpoints_compatible).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se ha documentado soporte de vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear cadenas SELFIES validas para proponer estructuras moleculares en fases tempranas de descubrimiento de farmacos, aprovechando la garantia de validez quimica del formato SELFIES.
- Prototipado de pipelines de quimica generativa: por su tamano (770.880 parametros) puede ejecutarse en CPU o en GPUs muy modestas, lo que lo hace adecuado para validar flujos de preprocesado, tokenizacion atomwise y evaluacion antes de escalar a modelos mayores.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado, puede ajustarse con conjuntos de moleculas de una familia quimica concreta para tareas de generacion condicionada.
- Investigacion en parameterizacion muP: sirve como caso de estudio para validar la transferencia de hiperparametros entre anchuras de modelo y el efecto del escalado de lectura.
- Evaluacion de modelos de lenguaje quimico: puede usarse como linea base de baja capacidad en comparativas de generacion molecular.
- Despliegue en entornos con recursos minimos: su tamano permite servir el modelo en contenedores ligeros o dispositivos edge para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (770.880 parametros), y aun menor con cuantizacion.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobrada; tambien es viable en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (con load_novomolgen para aplicar el escalado muP), text-generation-inference (endpoints_compatible). No se ha documentado compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_selfies_atomwise_856a7229 | 770.880 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con AutoModelForCausalLM sin aplicar logit_mult = 384 / 64 = 6; de lo contrario la temperatura efectiva sera incorrecta. Usar siempre load_novomolgen.
- Capacidad muy limitada: con 770.880 parametros, la calidad y diversidad de las moleculas generadas sera baja en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, el modelo puede generar moleculas quimicamente poco plausibles o no sintetizables.
- Sesgos de datos: no se ha documentado la composicion del dataset de entrenamiento, por lo que se desconocen sesgos hacia ciertas familias quimicas.
- Idiomas y contexto: no disponibles; el modelo esta orientado a cadenas SELFIES, no a texto natural multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos antes de produccion.
- No se ha documentado soporte para tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_selfies_atomwise_856a7229
