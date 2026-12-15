# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_c90f682c

## Resumen

NovoMolGen_qwen3_0_5m_smiles_gpe_c90f682c es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto orientado a la generacion de moleculas en representacion SMILES, construido sobre la arquitectura Qwen3 y entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`.

El modelo es extremadamente pequeno: sus metadatos del Hub indican 528.512 parametros totales, con una dimension de modelo (`d_model`) de 64. Esta pensado como checkpoint de investigacion para explorar generacion molecular eficiente y tecnicas de escalado muP, no como modelo de proposito general. Su relevancia actual radica en que ejemplifica el uso de muP para transferir hiperparametros entre anchuras de red, permitiendo entrenar variantes pequenas con la misma receta que modelos de mayor tamano.

La licencia es Apache 2.0 y el formato de pesos es safetensors, compatible con la libreria transformers y con text-generation-inference. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 64 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits muP | 6 (384 / 64) |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, pero configurado a una escala minima con `d_model = 64`. El entrenamiento se realiza bajo muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la capa de salida (readout) debe escalarse por el factor `logit_mult = 384 / d_model = 6`. Sin esta correccion, la temperatura efectiva de los logits es incorrecta y el muestreo directo con `AutoModelForCausalLM` produce resultados degradados.

El dominio de entrenamiento es quimico: generacion de moleculas en notacion SMILES. El sufijo del identificador (`smiles_gpe_c90f682c`) sugiere un dataset o configuracion especifica de SMILES con un identificador de ejecucion, aunque no se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Generacion autoregresiva de secuencias con la arquitectura Qwen3.
- Compatibilidad con el ecosistema transformers y text-generation-inference.
- Soporte de parametrizacion muP mediante la funcion `load_novomolgen`, que instala el hook de escalado de readout.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (el dominio es notacion quimica, no lenguaje natural).

## Casos de uso

- Generacion de bibliotecas moleculares para cribado virtual: el modelo puede muestrear cadenas SMILES validas de forma masiva para alimentar pipelines de docking o filtrado por propiedades, aprovechando su bajo coste computacional.
- Prototipado de investigacion en muP: sirve como banco de pruebas para validar recetas de escalado de hiperparametros antes de aplicar la misma configuracion a modelos NovoMolGen de mayor anchura.
- Generacion condicionada por prefijo: al ser un modelo causal, permite continuar secuencias SMILES parciales para explorar derivados de un esqueleto molecular dado.
- Aumento de datos en quimioinformatica: puede generar variantes sinteticas de moleculas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades.
- Educacion y demostracion: su tamano minimo permite ejecutarlo en CPU o GPU consumer para ilustrar generacion molecular y el efecto del escalado muP en logits.
- Integracion en pipelines de text-generation-inference: al estar marcado como `endpoints_compatible`, puede desplegarse como endpoint de generacion de texto para servicios internos de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 528.512 parametros; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada; el modelo puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (`endpoints_compatible`); no se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_gpe_c90f682c | 528.512 | no disponible | SMILES / quimica | apache-2.0 | Hugging Face (bisectgroup) |
| Modelos Qwen3 estandar | no disponible en esta ficha | no disponible | proposito general | no disponible | Hugging Face |
| Otros modelos de generacion molecular SMILES | no disponible | no disponible | quimica | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- El modelo requiere obligatoriamente el escalado muP de readout (`logit_mult = 6`); usarlo con `AutoModelForCausalLM` sin el hook produce logits con temperatura efectiva incorrecta.
- Tamano extremadamente reducido (528.512 parametros, `d_model = 64`), lo que limita severamente su capacidad expresiva y la calidad de las moleculas generadas.
- No se documenta la validez quimica de las cadenas SMILES generadas ni metricas de novedad, diversidad o sintetizabilidad.
- Riesgo de alucinacion en el sentido de generar SMILES sintacticamente invalidos o quimicamente inestables; no hay datos publicados al respecto.
- No se especifican sesgos conocidos ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentacion de entrenamiento desaconseja su uso en produccion sin evaluacion previa.
- El identificador sugiere un checkpoint de una ejecucion concreta (`c90f682c`) y no una version estable; puede no ser reproducible ni mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_c90f682c
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
