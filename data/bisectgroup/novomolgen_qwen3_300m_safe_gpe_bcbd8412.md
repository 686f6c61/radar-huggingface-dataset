# bisectgroup/NovoMolGen_qwen3_300m_safe_gpe_bcbd8412

## Resumen

NovoMolGen_qwen3_300m_safe_gpe_bcbd8412 es un modelo de lenguaje químico preentrenado de 299,3 millones de parámetros desarrollado por bisectgroup, orientado a la generación de moléculas representadas como texto (SMILES u otras cadenas químicas). Está construido sobre la arquitectura Qwen3 y se distribuye en formato transformers con pesos safetensors bajo licencia Apache 2.0.

El modelo se entrena bajo parameterización muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la lectura de logits requiere un multiplicador específico (`logit_mult = 384 / d_model = 0.375` para este checkpoint con `d_model = 1024`). Este detalle es crítico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el escalado produce temperaturas efectivas incorrectas.

Su relevancia radica en ser un checkpoint especializado de generación molecular de tamano compacto (300M), desplegable en hardware modesto, con soporte para text-generation-inference y endpoints compatibles. La información pública disponible es muy limitada: no se documentan idiomas, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP (d_base = 384, d_model = 1024) |
| Parametros totales | 299.303.168 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico; cadenas moleculares) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con 299,3 millones de parametros y anchura de modelo `d_model = 1024`. Se entrena bajo parameterizacion muP con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo. Como consecuencia, la capa de lectura de logits debe escalarse por `384 / d_model` (0,375 en este checkpoint) para obtener temperaturas efectivas correctas; el autor proporciona la funcion `load_novomolgen` que instala automaticamente el hook de escalado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El sufijo `safe_gpe` del identificador sugiere un conjunto de datos o configuracion de entrenamiento especifica, pero no se documenta su significado. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas moleculares (por ejemplo, SMILES) mediante generacion autoregresiva.
- Modelado de lenguaje causal especializado en representaciones moleculares.
- Compatible con text-generation-inference y endpoints compatibles con la API de transformers.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo genera cadenas moleculares validas de forma autoregresiva, util como generador previo al filtrado por propiedades fisicoquimicas o docking.
- Filtrado y priorizacion en pipelines de quimica computacional: al ser un modelo de 300M, puede ejecutarse en GPU consumer para generar lotes grandes de candidatos y cribarlos aguas abajo.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de QSAR o toxicidad.
- Prototipado rapido en investigacion academica: su licencia Apache 2.0 y tamano reducido permiten experimentar con generacion molecular sin infraestructura de gran escala.
- Integracion en servicios de generacion via TGI: al ser compatible con text-generation-inference, puede exponerse como endpoint HTTP para aplicaciones de quimica generativa.
- Exploracion de espacio quimico condicionada por prompts: usar prefijos o plantillas en el prompt para sesgar la generacion hacia familias de compuestos concretas, siempre aplicando el escalado muP correcto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos (299M x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB para pesos, mas overhead; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 4 GB o mas.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP), text-generation-inference (TGI), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para comparar con modelos comparables de generacion molecular (como ChemGPT, MolGPT u otros modelos quimicos de la literatura). Los datos de parametros, contexto y rendimiento de alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` produce temperaturas efectivas incorrectas; es imprescindible usar `load_novomolgen`.
- Sesgos conocidos: no disponible; al ser un modelo de dominio quimico, puede reflejar sesgos del dataset de entrenamiento (no documentado).
- Riesgo de alucinacion: no evaluado; en generacion molecular puede producir cadenas sintacticamente invalidas o moleculas no sintetizables, por lo que requiere validacion quimica aguas abajo.
- Limitaciones de contexto o idioma: longitud de contexto no documentada; el dominio es quimico, no se garantiza calidad en lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; sin restricciones adicionales documentadas.
- Caveats para produccion: informacion muy escasa (sin benchmarks, sin datos de entrenamiento, sin documentacion de contexto); descargas muy bajas (10) y sin likes, lo que sugiere un checkpoint experimental o reciente. El tamano del repo (18 GB) es desproporcionado respecto a los pesos del modelo, probablemente por versiones o artefactos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_safe_gpe_bcbd8412
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
