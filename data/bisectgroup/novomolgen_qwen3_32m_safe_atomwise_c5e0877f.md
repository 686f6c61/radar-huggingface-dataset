# bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_c5e0877f

## Resumen

NovoMolGen_qwen3_32m_safe_atomwise_c5e0877f es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Emplea la arquitectura Qwen3 con 31.928.064 parametros totales (aproximadamente 32 millones) y esta orientado a la generacion de moleculas mediante representaciones textuales (SMILES u otras cadenas quimicas), segun indican sus etiquetas `chemistry`, `molecular-generation` y `mup`.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de readout `logit_mult = 384 / 384 = 1`. La model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de muP, y recomienda cargarlo mediante `load_novomolgen`, que instala automaticamente el hook de escalado del readout.

Su relevancia radica en ser un modelo pequeno y ligero (repo de 0,1 GB) especializado en quimica, lo que permite ejecutarlo en hardware muy modesto y desplegarlo en pipelines de generacion molecular, cribado virtual o diseno de moleculas asistido por IA. La licencia Apache 2.0 facilita su uso comercial e investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico; cadenas SMILES/moleculares) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,1 GB |
| Anchura del modelo (`d_model`) | 384 |
| Multiplicador muP (`logit_mult`) | 1 (384 / 384) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only orientado a generacion de texto, adaptado aqui al dominio quimico mediante la familia NovoMolGen. Con unos 32 millones de parametros y una anchura `d_model = 384`, se trata de un modelo de escala muy reducida disenado para tareas de generacion molecular.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que introduce un factor de escalado del readout (`logits = raw_logits * (384.0 / d_model)`) que debe aplicarse al muestrear. En este checkpoint concreto el factor es 1, pero la model card insiste en cargar el modelo con `load_novomolgen` para garantizar la consistencia del escalado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `safe_atomwise` sugiere un entrenamiento o filtrado orientado a la validez atomica y la seguridad quimica de las moleculas generadas, aunque no se detalla el procedimiento en la informacion disponible.

## Capacidades

- Generacion de texto en el dominio quimico, en particular cadenas moleculares (SMILES u otras representaciones textuales de moleculas).
- Generacion de moleculas validas orientada a diseno y descubrimiento de farmacos o materiales.
- Modelo causal de tipo decoder-only, apto para generacion autoregresiva condicionada por prefijos.
- Compatibilidad con el ecosistema `transformers` y con text-generation-inference / endpoints compatibles (segun los tags del Hub).
- Carga y muestreo mediante la utilidad `load_novomolgen`, que aplica el escalado muP del readout.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento (etiquetas think).

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas moleculares a partir de un prefijo o condicion, generando candidatos que despues se filtran por propiedades fisicoquimicas o docking.
- Diseno de moleculas asistido por IA en descubrimiento de farmacos: como modelo generativo de 32 M de parametros, permite explorar el espacio quimico con bajo coste computacional y generar bibliotecas de moleculas para evaluacion posterior.
- Filtrado y priorizacion de moleculas segun el sufijo `safe_atomwise`: el checkpoint esta orientado a producir moleculas con validez atomica y perfil de seguridad, util en etapas tempranas de pipelines de drug discovery.
- Prototipado e investigacion en modelos de lenguaje quimico: su tamano reducido lo hace adecuado para experimentos academicos sobre representaciones SMILES, tokenizacion quimica y tecnicas muP.
- Generacion condicionada en pipelines de optimizacion molecular: integrado en bucles de generacion-evaluacion (por ejemplo, con funciones de scoring de propiedades) para proponer variantes de moleculas existentes.
- Despliegue ligero en entornos con recursos limitados: al ocupar 0,1 GB en safetensors, puede ejecutarse en CPU o en GPU consumer para tareas de generacion por lotes de moleculas.
- Educacion y demostraciones: modelo pequeno y de licencia permisiva para ilustrar generacion molecular con transformers y text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de ~32 M de parametros, los pesos en fp32 ocupan aproximadamente 128 MB; en fp16/bf16 unos 64 MB. La VRAM total depende del contexto y del batch, pero es del orden de cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (carga via `load_novomolgen`), text-generation-inference (segun tags `text-generation-inference` y `endpoints_compatible`); no se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, se trata de un modelo de lenguaje quimico de ~32 M de parametros basado en Qwen3, pero no se han facilitado datos de alternativas (parametros, contexto, rendimiento o licencia) para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_safe_atomwise_c5e0877f | ~32 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con `AutoModelForCausalLM` / `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout `logit_mult = 384 / d_model`; para este checkpoint es 1, pero se recomienda usar `load_novomolgen` para garantizar consistencia.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico entrenado con datos posiblemente sesgados hacia ciertas familias de moleculas, puede favorecer estructuras sobrerrepresentadas en el dataset de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir cadenas moleculares invalidas o no sintetizables; se requiere validacion quimica posterior (por ejemplo, comprobacion de validez SMILES y reglas de filtrado).
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el modelo esta orientado a representaciones quimicas, no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveat para produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo reciente o poco validado por la comunidad; se recomienda evaluacion propia antes de usarlo en produccion.
- No se dispone de informacion sobre el procedimiento exacto de entrenamiento (`safe_atomwise`), ni sobre cuantizaciones soportadas, ni sobre el rendimiento en benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_c5e0877f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
