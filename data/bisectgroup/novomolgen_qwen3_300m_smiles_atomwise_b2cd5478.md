# bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_b2cd5478

## Resumen

NovoMolGen_qwen3_300m_smiles_atomwise_b2cd5478 es un checkpoint de modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. Con 298.415.360 parametros totales (aproximadamente 300 millones), se enmarca en la familia NovoMolGen, orientada a tareas de generacion molecular atomwise (construccion atomo a atomo de la molecula).

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base d_base = 384, lo que permite transferir hiperparametros entre distintas anchuras de modelo. Para este checkpoint, con d_model = 1024, el multiplicador de lectura (readout) es logit_mult = 384 / 1024 = 0.375, un detalle critico que debe aplicarse al muestrear para no alterar la temperatura efectiva de los logits.

Su relevancia radica en que ofrece una alternativa ligera (300M) y de licencia Apache 2.0 para generacion de moleculas, integrable en pipelines de quimica computacional y descubrimiento de farmacos, con soporte para transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), parametrizacion muP con d_base = 384 |
| Parametros totales | 298.415.360 (~300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con 1024 dimensiones de modelo (d_model = 1024) y 298.415.360 parametros. El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica que fija la anchura base en d_base = 384 y escala los logits de salida mediante el factor logit_mult = 384 / d_model. Para este checkpoint, dicho factor es 0.375, y debe aplicarse obligatoriamente al muestrear; de lo contrario, la temperatura efectiva de los logits sera incorrecta. El autor recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

La especializacion es en generacion molecular atomwise sobre representaciones SMILES, dentro de la familia NovoMolGen. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por refuerzo. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en formato SMILES mediante modelado de lenguaje causal.
- Generacion atomwise (construccion atomo a atomo de la molecula).
- Modelado autoregresivo de secuencias quimicas, apto para muestreo y generacion condicionada.
- Compatible con la libreria transformers y con text-generation-inference (TGI).
- Soporte de endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues de lenguaje natural: no disponibles (el modelo esta especializado en SMILES).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Generacion de bibliotecas de moleculas para cribado virtual: el modelo puede muestrear grandes conjuntos de SMILES validos que alimenten pipelines de docking molecular y filtrado por propiedades, aprovechando su naturaleza generativa atomwise.
- Diseno de farmacos asistido por IA: integrado en un flujo de generacion y evaluacion de candidatos, el modelo propone estructuras que luego se filtran por reglas de Lipinski o modelos de toxicidad.
- Aumento de datos en quimica computacional: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR/QSPR).
- Exploracion de espacio quimico en investigacion: muestrear regiones del espacio SMILES no cubiertas por bases de datos existentes para descubrir scaffolds novedosos.
- Prototipado rapido en pipelines de descubrimiento: por su tamano de 300M parametros, puede desplegarse en infraestructura modesta para iterar sobre estrategias de generacion antes de escalar a modelos mayores.
- Integracion en servicios de generacion via TGI: exponer el modelo como endpoint compatible con text-generation-inference para consumo desde aplicaciones de quimica computacional.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado con licencia Apache 2.0, sirve como base para ajuste en familias quimicas concretas (por ejemplo, inhibidores de una diana terapeutica).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 298M parametros, en precision FP16/BF16 se requieren aproximadamente 0,6 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 1 y 2 GB de VRAM para inferencia en BF16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante), e incluso en GPUs de gama de entrada.
- Opciones de despliegue: transformers (carga via `load_novomolgen` con el hook muP), text-generation-inference (TGI), endpoints compatibles. No se documenta soporte explicito de llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamano reducido sugiere baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de generacion molecular (como ChemGPT, MolGPT o modelos quimicos basados en transformers) con los que contrastar parametros, contexto, rendimiento y licencia. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_300m_smiles_atomwise_b2cd5478 | ~300M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables: como modelo generativo, no garantiza validez quimica de las salidas; se requiere validacion posterior con herramientas como RDKit.
- Escalado muP obligatorio: muestrear directamente con `AutoModelForCausalLM` sin aplicar logit_mult = 0.375 produce logits con temperatura efectiva incorrecta, lo que degrada la calidad de la generacion. Es imprescindible usar `load_novomolgen` o aplicar el factor manualmente.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que puede haber sesgos hacia ciertas familias quimicas sobrerrepresentadas.
- Alucinacion: el modelo puede producir secuencias SMILES sintacticamente plausibles pero quimicamente invalidas o no sintetizables.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni el soporte multilingue; el modelo esta especializado en SMILES, no en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto NovoMolGen y del codigo de carga asociado.
- Caveat de produccion: el repo ocupa 17,9 GB pese a los 298M parametros, lo que sugiere la presencia de multiples ficheros o artefactos adicionales; verificar el contenido antes de desplegar.
- Advertencia de revision: el checkpoint fue creado y actualizado en diciembre de 2026 segun metadatos del Hub; comprobar la version exacta (revision) antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_smiles_atomwise_b2cd5478
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
