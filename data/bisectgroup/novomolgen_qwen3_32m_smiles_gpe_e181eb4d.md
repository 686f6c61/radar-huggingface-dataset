# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_e181eb4d

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_e181eb4d es un checkpoint de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 con 32,3 millones de parametros y se publica en formato transformers/safetensors bajo licencia Apache 2.0.

El modelo esta disenado para tareas de generacion molecular en el dominio de la quimica computacional, empleando parametrizacion muP (maximal-update parameterization) con una anchura base de 384. Un detalle critico es que la lectura de logits requiere aplicar un multiplicador muP (`logit_mult = 384 / d_model`); en este checkpoint, al coincidir `d_model = 384`, el multiplicador es 1, pero el autor recomienda cargar siempre mediante `load_novomolgen` para evitar errores de temperatura efectiva en anchuras distintas.

Su relevancia radica en ser un modelo compacto y especializado en generacion de moleculas, con un coste de inferencia muy bajo y una licencia permisiva, lo que facilita su despliegue en pipelines de descubrimiento de farmacos o materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (modelo de dominio quimico; genera SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal con mecanismo de atencion estandar, adaptado al dominio quimico mediante entrenamiento sobre representaciones SMILES. El checkpoint pertenece a la familia NovoMolGen y se entrena bajo parametrizacion muP con anchura base `d_base = 384`, lo que permite escalar hiperparametros de forma consistente entre distintos tamanos de modelo.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de muP con un hook de escalado de lectura de logits (`logits = raw_logits * (384.0 / d_model)`), que debe aplicarse obligatoriamente para mantener la temperatura efectiva correcta al muestrear. El autor proporciona la funcion `load_novomolgen` para instalar dicho hook automaticamente.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Modelado de lenguaje causal autoregresivo sobre secuencias SMILES.
- Generacion condicionada por prefijo o prompt (pipeline text-generation).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues en lenguaje natural: no disponibles (el dominio es quimico, no linguistico).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo muestrea SMILES validos a partir de prompts, sirviendo como generador de propuestas que luego se filtran con docking o propiedades ADME.
- Aumento de datos quimicos: generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico: muestreo masivo de SMILES para analisis de diversidad estructural en proyectos de quimica computacional.
- Prototipado rapido en entornos con recursos limitados: con 32M de parametros cabe en GPU consumer y permite iterar sobre prompts y temperaturas sin coste elevado.
- Filtrado y priorizacion en pipelines de screening virtual: el modelo puede generar bibliotecas focales alrededor de scaffolds proporcionados como prefijo.
- Integracion en servicios de inferencia ligeros: al ser compatible con text-generation-inference y endpoints estandar, se puede desplegar como microservicio para generacion bajo demanda.
- Investigacion en parametrizacion muP: sirve como caso de estudio reproducible de escalado de hiperparametros en modelos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,13 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference, endpoints compatibles; llama.cpp/Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_gpe_e181eb4d | 32,3M | no disponible | apache-2.0 | Hugging Face (transformers) |
| Alternativas de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos verificables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inestables; se recomienda validacion con RDKit u otra herramienta antes de uso en produccion.
- Sesgos del dataset de entrenamiento no documentados; la distribucion quimica generada puede estar sesgada hacia la composicion del corpus original.
- Longitud de contexto no especificada, lo que limita planificar prompts largos con seguridad.
- Uso critico de muP: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura puede producir temperaturas efectivas incorrectas en anchuras distintas de 384; cargar siempre con `load_novomolgen`.
- No se documentan capacidades de tool calling, agentes ni multilingues; no asumirlas en disenos de produccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias del autor sobre idoneidad quimica de las salidas.
- Modelo de 32M de parametros: capacidad limitada para razonamiento complejo o generacion de moleculas grandes; adecuado para tareas acotadas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_e181eb4d
