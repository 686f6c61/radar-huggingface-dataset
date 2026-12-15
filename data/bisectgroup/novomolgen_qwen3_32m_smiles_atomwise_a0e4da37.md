# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a0e4da37

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico en formato SMILES entrenados bajo parametrizacion muP (maximal-update parameterization) por el grupo bisectgroup. Este checkpoint concreto, `NovoMolGen_qwen3_32m_smiles_atomwise_a0e4da37`, emplea una arquitectura derivada de Qwen3 con 31.928.064 parametros y un ancho de modelo (`d_model`) de 384, lo que lo situa en la categoria de modelos pequenos especializados en generacion de moleculas.

El modelo resuelve la tarea de generacion de moleculas validas representadas como cadenas SMILES, con un enfoque "atomwise". Su relevancia tecnica radica en el uso de muP, que permite escalar hiperparametros de forma predictiva al cambiar el ancho del modelo; el checkpoint aplica un multiplicador de readout `logit_mult = 384 / d_model`, que en este caso es 1 al coincidir `d_model` con el ancho base.

Se distribuye en formato safetensors bajo licencia Apache 2.0, con integracion en `transformers` y compatibilidad con text-generation-inference. El tamano del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion causal de generacion de texto, adaptada al dominio quimico para emitir cadenas SMILES. El checkpoint pertenece a la familia NovoMolGen y se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Bajo muP, la capa de readout aplica un factor `logit_mult = 384 / d_model`; para este checkpoint, al tener `d_model = 384`, el multiplicador es 1.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP, ya que en anchos distintos de 384 la temperatura efectiva de los logits seria incorrecta. La carga debe realizarse mediante `load_novomolgen`, que instala el hook de escalado automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES de moleculas.
- Enfoque "atomwise" para la construccion de moleculas.
- Integracion con la libreria `transformers`.
- Compatibilidad con text-generation-inference y endpoints.
- Soporte de escalado muP mediante `load_novomolgen`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo emite cadenas SMILES que pueden filtrarse por propiedades fisicoquimicas y validarse con RDKit, acelerando la generacion de librerias virtuales.
- Aumento de datos quimicos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploracion de espacio quimico en optimizacion molecular: muestrear variantes alrededor de scaffolds conocidos para tareas de lead optimization.
- Integracion en pipelines de quimioinformatica: al ser un modelo de ~32M de parametros en safetensors, puede embeberse en scripts de Python que combinen generacion con filtros de validez SMILES y docking.
- Prototipado de modelos generativos quimicos en entornos con recursos limitados: su tamano permite inferencia en CPU o en GPUs de consumo para experimentacion rapida.
- Investigacion en parametrizacion muP: sirve como caso de estudio reproducible para validar tecnicas de escalado de hiperparametros en modelos de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB solo de pesos (31,9M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- En fp16/bf16: aproximadamente 64 MB de pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen`, text-generation-inference, y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Otros modelos de generacion molecular basados en transformers (por ejemplo, variantes de ChemGPT o MolGPT) no se detallan en la documentacion disponible, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Riesgo de generar moleculas quimicamente invalidas: como cualquier modelo de lenguaje sobre SMILES, la salida debe validarse con herramientas como RDKit.
- El muestreo directo con `AutoModelForCausalLM` produce logits con temperatura efectiva incorrecta si `d_model != 384`; es obligatorio usar `load_novomolgen`.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura de espacio quimico.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de moleculas de gran tamano.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantias de validez quimica de las salidas.
- Modelo de investigacion con 0 descargas y 0 likes en el Hub en el momento de la consulta; sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a0e4da37
