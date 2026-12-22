# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_dcb97caa

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_dcb97caa es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo encoder-decoder basado en la arquitectura t5gemma, orientado a la generacion de moleculas representadas como cadenas SMILES, con un enfoque de tokenizacion atomwise. El modelo resuelve el problema de generar estructuras moleculares validas y quimicamente plausibles mediante modelado de lenguaje sobre representaciones SMILES.

El checkpoint cuenta con 302.452.736 parametros y se distribuye bajo licencia Apache 2.0. Es relevante porque aplica parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un multiplicador de lectura logit_mult = 384 / 1024 = 0.375 antes de muestrear; de lo contrario, la temperatura efectiva de los logits sera incorrecta. El modelo esta pensado para tareas de generacion molecular y descubrimiento de farmacos asistido por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (t5gemma) |
| Parametros totales | 302.452.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, representaciones SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un transformer encoder-decoder de la familia T5/Gemma, con un ancho de modelo (d_model) de 1024 y un total de 302 millones de parametros. La tokenizacion es atomwise sobre representaciones SMILES, lo que significa que la unidad de tokenizacion se corresponde con atomos y no con subcadenas arbitrarias de la cadena SMILES. El entrenamiento se realizo bajo parametrizacion muP con anchura base d_base = 384, una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo y que en este checkpoint obliga a aplicar un factor de escala de lectura de 0.375 (384/1024) sobre los logits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o attention lineal. La unica innovacion tecnica documentada es el uso de muP con readout scaling, que debe aplicarse mediante la funcion `load_novomolgen` para instalar automaticamente el hook de escalado de lectura.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de contexto o condiciones.
- Modelado de lenguaje quimico con tokenizacion atomwise.
- Generacion texto-a-texto (pipeline text2text-generation).
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- Integracion con la libreria transformers y pesos en safetensors.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede producir cadenas SMILES validas que se filtran posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades drug-like y seleccionar candidatos.
- Diseno de bibliotecas combinatorias: dado un contexto quimico, el modelo genera variantes estructurales que alimentan bibliotecas para experimentos de alto rendimiento.
- Aumento de datos en pipelines de aprendizaje automatico quimico: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en descubrimiento de farmacos: el modelo propone estructuras novedosas que los quimicos medicinales evaluan como puntos de partida.
- Generacion condicionada de analogos: con el contexto adecuado, el modelo produce analogos de un esqueleto molecular para estudios de relacion estructura-actividad.
- Prototipado de pipelines de generacion molecular en investigacion: al ser un checkpoint de 302 millones de parametros, es viable para experimentacion academica y pruebas de concepto en entornos con recursos limitados.
- Integracion en servicios de generacion via endpoints de Hugging Face para demos y evaluaciones rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano de 302 millones de parametros, en precision fp16 se estima del orden de 0,6-1 GB de pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no especificadas; por tamano, cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM en fp16.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para el escalado muP); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota critica: el tamano del repositorio es de 18,1 GB, lo que sugiere la presencia de multiples artefactos o pesos adicionales ademas del checkpoint principal.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Obligatorio aplicar el multiplicador muP de lectura (logit_mult = 384 / 1024 = 0.375) mediante `load_novomolgen`; muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` produce logits con temperatura efectiva incorrecta.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit.
- Longitud de contexto no documentada, lo que limita planificar tareas con contextos largos.
- Idiomas soportados no documentados; el dominio es quimico (SMILES), no lenguaje natural multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se documentan restricciones adicionales.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- No se documentan requisitos de version de transformers ni dependencias adicionales mas alla de `src.utils.runtime`.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_dcb97caa
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
