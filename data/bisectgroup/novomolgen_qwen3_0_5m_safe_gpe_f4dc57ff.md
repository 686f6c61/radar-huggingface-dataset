# bisectgroup/NovoMolGen_qwen3_0_5m_safe_gpe_f4dc57ff

## Resumen

NovoMolGen es un modelo de lenguaje quimico especializado en generacion de moleculas, desarrollado por bisectgroup. Se trata de un checkpoint de la familia NovoMolGen basado en la arquitectura Qwen3, con tan solo 528.512 parametros totales, lo que lo convierte en un modelo extremadamente pequeno orientado a tareas de generacion molecular en dominios quimicos especificos.

El modelo emplea parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 6` para este checkpoint con `d_model = 64`) para obtener logits con temperatura efectiva correcta. Esta caracteristica tecnica es critica: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho escalado.

Su relevancia radica en ser un ejemplo de modelo de dominio especifico (quimica) de escala minima, entrenado bajo muP, distribuido con licencia Apache 2.0 y compatible con el ecosistema transformers y text-generation-inference. El modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) con parametrizacion muP, `d_model = 64`, `d_base = 384` |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, pero entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. El checkpoint concreto tiene `d_model = 64`, por lo que el multiplicador de lectura muP es `logit_mult = 384 / 64 = 6`. Este escalado debe aplicarse a los logits crudos (`logits = raw_logits * (384.0 / d_model)`) para que la temperatura efectiva sea correcta; de lo contrario, los logits a anchuras distintas de 384 tendran una temperatura efectiva incorrecta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card indica que se trata de un checkpoint preentrenado de NovoMolGen, orientado a generacion de moleculas, pero no detalla el proceso de entrenamiento mas alla de la parametrizacion muP. La carga correcta requiere usar `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

## Capacidades

- Generacion de texto en el dominio de la quimica, orientada a generacion de moleculas.
- Modelado de lenguaje autorregresivo (pipeline text-generation).
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear secuencias quimicas (por ejemplo, representaciones tipo SMILES) para proponer estructuras candidatas en pipelines de descubrimiento de farmacos, dado su entrenamiento especifico en el dominio quimico.
- Filtrado y priorizacion en cribado virtual: al ser un modelo de lenguaje quimico pequeno (528.512 parametros), puede ejecutarse en CPU o GPU de gama baja para generar y puntuar grandes volumenes de moleculas candidatas antes de pasar a simulaciones costosas.
- Aumento de datos en quimica computacional: generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Prototipado rapido de modelos de dominio: servir como baseline ligero para experimentar con parametrizacion muP y escalado de lectura en modelos de lenguaje de dominio especifico.
- Integracion en servicios de inferencia: al ser compatible con text-generation-inference y endpoints compatibles, puede desplegarse como endpoint de generacion en un servicio interno de quimica.
- Educacion e investigacion: estudiar el efecto de muP en modelos de escala minima y comparar el comportamiento de la temperatura efectiva con y sin el multiplicador de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (528.512 parametros, ~2 MB de pesos); en la practica el cuello de botella es el runtime, no la memoria.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference, endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo es un checkpoint de dominio quimico de escala minima (528.512 parametros) bajo muP; no se han identificado alternativas equivalentes en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_safe_gpe_f4dc57ff | 528.512 | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model = 6`; hacerlo produce logits con temperatura efectiva incorrecta. Es imprescindible cargar via `load_novomolgen`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de dominio quimico, las moleculas generadas deben validarse quimicamente antes de cualquier uso.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar los terminos completos de la licencia.
- Caveats para produccion: el modelo tiene 528.512 parametros y no registra descargas ni likes; no hay evidencia publicada de calidad, benchmarks ni estabilidad en produccion. No se documenta el tokenizador ni la longitud de contexto, lo que dificulta su integracion sin inspeccionar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_safe_gpe_f4dc57ff
- Repositorio de codigo (referenciado en la model card, `src.utils.runtime`): no disponible como URL publica en la informacion proporcionada.
- Paper: no disponible.
- Blog o demo: no disponible.
