# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_e78f9125

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_e78f9125 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Emplea la arquitectura Qwen3 (transformer causal) con 31.928.064 parametros (aproximadamente 32M) y esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque "atomwise" en el tokenizado y modelado de atomos.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar hiperparametros de forma controlada entre variantes de distinto tamano. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1; aun asi, la model card insiste en cargarlo mediante `load_novomolgen` para garantizar la aplicacion correcta del hook de escalado.

Su relevancia es acotada: se trata de un modelo de investigacion pequeno, con 7 descargas y 0 likes en el momento de la consulta, publicado bajo licencia Apache 2.0. Es util como componente base para tareas de quimica computacional (generacion y exploracion de moleculas) y como ejemplo de aplicacion de muP a modelos de dominio cientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 (~32M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponibles (el dominio es SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Anchura del modelo (d_model) | 384 |
| Parametrizacion | muP, con `logit_mult = 384 / d_model = 1` |
| Tamano del repositorio | 1.9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3 adaptado al dominio quimico mediante el framework NovoMolGen. La arquitectura sigue el esquema decoder-only estandar de Qwen3, con `d_model = 384` y 31.9M de parametros totales. El tokenizado y el modelado son "atomwise", es decir, orientados a la representacion atomo a atomo de moleculas codificadas como SMILES.

El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. En muP, la escala de los logits de salida se ajusta mediante el factor `384.0 / d_model`; para este checkpoint el factor es 1, pero la carga debe hacerse con `load_novomolgen` para que el hook de escalado quede instalado y el comportamiento sea consistente con el resto de la familia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES que representan moleculas.
- Modelado atomwise: el tokenizado y la generacion estan orientados a la estructura atomica de las moleculas.
- Generacion autoregresiva condicionada por prefijos SMILES (capacidad implicita en un modelo causal de text-generation).
- Compatibilidad con el ecosistema transformers y con text-generation-inference (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues en lenguaje natural: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en el dominio quimico.
- Exploracion de espacio quimico: dado un prefijo SMILES, el modelo completa la cadena para generar analogos estructurales de un compuesto de referencia.
- Filtrado previo en pipelines de descubrimiento de farmacos: se usa como generador de bajo coste (32M parametros) para producir candidatos que luego se validan con propiedades fisicoquimicas y docking.
- Ajuste fino sobre un subconjunto de moleculas objetivo: al ser un modelo pequeno y con licencia Apache 2.0, es viable reentrenarlo o hacer fine-tuning en un dataset propietario de la organizacion.
- Componente de investigacion en muP: sirve como referencia para estudiar el escalado de hiperparametros en modelos de dominio cientifico con `d_base = 384`.
- Prototipado en entornos con recursos limitados: su tamano permite ejecutarlo en GPU consumer o incluso en CPU para experimentos de generacion de moleculas.
- Generacion de datos sinteticos para aumentar datasets quimicos: puede producir moleculas SMILES adicionales para entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 128 MB para los pesos (31.9M parametros x 4 bytes); en fp16/bf16, aproximadamente 64 MB; en int8, aproximadamente 32 MB. El tamano del repositorio (1.9 GB) incluye artefactos adicionales, no solo los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (etiqueta `endpoints_compatible`), y en general cualquier backend compatible con transformers. No se documenta soporte especifico para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un transformer causal de ~32M parametros especializado en SMILES, por lo que su comparativa natural serian otros modelos de generacion de moleculas de tamano similar (por ejemplo, variantes de la familia NovoMolGen con distinto `d_model`), pero no se han facilitado sus especificaciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_e78f9125 | 31.928.064 | No disponible | Apache 2.0 | Hugging Face |
| Otras variantes NovoMolGen | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Carga obligatoria con `load_novomolgen`: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, o los logits tendran una temperatura efectiva incorrecta en anchuras `d_model != 384`. En este checkpoint el multiplicador es 1, pero la model card recomienda igualmente usar `load_novomolgen`.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; en generacion de SMILES, el riesgo se traduce en cadenas sintacticamente invalidas o quimicamente inestables, que deben validarse con herramientas de quimioinformatica.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: modelo de investigacion con muy baja adopcion (7 descargas, 0 likes); no hay benchmarks publicados; el repositorio ocupa 1.9 GB para un modelo de 32M parametros, lo que sugiere artefactos adicionales que conviene revisar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_e78f9125
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
