# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_e181eb4d

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_e181eb4d es un punto de control preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con 31.928.064 parametros (aproximadamente 32 millones), disenado especificamente para la generacion de moleculas representadas en formato SMILES mediante una tokenizacion atomwise (token a token por atomo). El modelo se distribuye en formato safetensors bajo la libreria transformers y con licencia Apache 2.0.

El modelo se enmarca en el campo de los modelos de lenguaje quimico (chemical language models), que abordan el problema de generar estructuras moleculares validas y plausibles de forma autoregresiva. Su relevancia radica en que emplea parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que permite escalar el modelo de forma coherente en temperatura efectiva de logits mediante un multiplicador de lectura (`logit_mult = 384 / d_model`). Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador es 1.

El repositorio ocupa 0.1 GB y no registra descargas ni likes en el momento de la consulta. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) con parametrizacion muP |
| Parametros totales | 31.928.064 (aproximadamente 32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, adaptado al dominio quimico mediante una tokenizacion atomwise sobre cadenas SMILES. La anchura del modelo es `d_model = 384`, coherente con el tamano de aproximadamente 32 millones de parametros. Un aspecto tecnico destacable es el uso de parametrizacion muP (maximal-update parameterization), una tecnica que permite transferir hiperparametros de forma estable entre distintas anchuras del modelo. El modelo card advierte de forma explicita que la lectura de logits debe aplicar el multiplicador `logit_mult = 384 / d_model`; para este checkpoint, al coincidir la anchura con la base, el multiplicador es 1, pero la carga debe realizarse mediante `load_novomolgen` para instalar el hook de escalado de lectura de forma automatica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva orientada al dominio quimico.
- Generacion de moleculas en formato SMILES mediante tokenizacion atomwise.
- Modelado de lenguaje quimico para muestreo de estructuras moleculares.
- Compatibilidad con la libreria transformers y con text-generation-inference (endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas de forma autoregresiva para proponer estructuras moleculares que luego se filtran con criterios de docking o propiedades ADMET. Su tokenizacion atomwise facilita el control granular sobre la composicion atomica.
- Aumento de datos para quimioinformatica: puede generar variantes moleculares sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, siempre que se valide la validez quimica de las cadenas generadas.
- Exploracion de espacio quimico en pipelines de generacion condicionada: integrado en flujos de optimizacion molecular, el modelo actua como generador previo cuyas salidas se evaluan con oraculos externos.
- Prototipado de modelos de lenguaje quimico a escala reducida: con aproximadamente 32 millones de parametros, es adecuado para experimentar con tecnicas de parametrizacion muP y escalado de logits en entornos con recursos limitados.
- Fine-tuning especifico de dominio: al estar bajo licencia Apache 2.0 y en formato safetensors compatible con transformers, puede ajustarse a subdominios quimicos concretos (por ejemplo, familias de compuestos especificas) como punto de partida.
- Investigacion academica en generacion molecular: sirve como linea base reproducible para comparar estrategias de tokenizacion (atomwise frente a otras) y de parametrizacion en modelos de lenguaje quimico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 32 millones de parametros, la inferencia en precision completa (fp32) requiere del orden de 130 MB de pesos; en fp16/bf16, unos 65 MB; en cuantizacion de 8 bits, aproximadamente 32 MB; y en 4 bits, unos 16 MB. La VRAM total dependera ademas de la longitud de contexto y del tamano de lote.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere hardware de gama alta. Cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, e incluso en GPUs de gama de entrada.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, segun contexto y lote.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (endpoints_compatible). No se documenta compatibilidad explicita con llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~32M de parametros de la familia Qwen3 adaptado a generacion molecular, una categoria en la que existen otros modelos de lenguaje quimico, pero no se aportan cifras que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_e181eb4d | 31.928.064 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar cadenas SMILES invalidas o moleculas quimicamente implausibles; se recomienda validacion con herramientas de quimioinformatica antes de cualquier uso.
- La model card advierte de forma critica que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`); para este checkpoint el multiplicador es 1, pero la carga debe hacerse via `load_novomolgen` para garantizar el hook de escalado.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado con datos no especificados, puede reflejar sesgos en la distribucion de compuestos del dataset de entrenamiento.
- No se dispone de informacion sobre idiomas soportados; el modelo esta orientado a representaciones SMILES, no a lenguaje natural multilingue.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- No se documentan resultados de benchmarks, por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- El modelo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_e181eb4d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
