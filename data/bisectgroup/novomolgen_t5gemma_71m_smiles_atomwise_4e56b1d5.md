# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_4e56b1d5

## Resumen

NovoMolGen_t5gemma_71m_smiles_atomwise_4e56b1d5 es un checkpoint preentrenado de un modelo de lenguaje quimico dentro de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo encoder-decoder basado en la arquitectura t5gemma (una adaptacion de Gemma 2 a la topologia T5) con 75.920.384 parametros, orientado a la generacion de moleculas representadas como cadenas SMILES en modo atomwise.

El modelo resuelve el problema de la generacion de moleculas validas y quimicamente plausibles mediante text2text-generation, lo que permite plantear tareas como generacion condicionada, optimizacion molecular o diseno de moleculas de novo a partir de representaciones textuales. Es relevante porque aplica parametrizacion muP (maximal-update parameterization) con ancho base d_base=384, una tecnica que facilita el escalado de hiperparametros entre distintos anchos de modelo dentro de la familia NovoMolGen.

El checkpoint tiene licencia Apache 2.0, se distribuye en formato safetensors para la libreria transformers y su repositorio ocupa 3.9 GB. No se especifican idiomas soportados, ya que el dominio de aplicacion es quimico y no linguistico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder t5gemma |
| Parametros totales | 75.920.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Ancho del modelo (d_model) | 512 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de logits muP | 0.75 (384 / 512) |
| Libreria | transformers |
| Tarea | text2text-generation |
| Dominio | quimica, generacion molecular, SMILES |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura t5gemma, es decir, un transformer encoder-decoder derivado de la familia Gemma adaptado a la topologia T5. Con 75.920.384 parametros y un ancho de modelo d_model=512, se posiciona como un modelo compacto de la familia NovoMolGen. La tokenizacion y representacion de moleculas se realiza en modo atomwise sobre cadenas SMILES, lo que implica que el modelo procesa la molecula a nivel de atomo en la secuencia de entrada.

El entrenamiento se lleva a cabo bajo maximal-update parameterization (muP) con ancho base d_base=384. Esto implica que la capa de salida (readout) debe escalarse con el factor logit_mult = 384 / d_model; para este checkpoint, logit_mult = 384 / 512 = 0.75. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, porque los logits tendrian una temperatura efectiva incorrecta en anchos distintos de 384. La carga correcta debe hacerse mediante la funcion load_novomolgen, que instala el hook de escalado de readout muP automaticamente. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES mediante text2text-generation.
- Modelado atomwise de cadenas SMILES, lo que permite trabajar a nivel de atomo en la secuencia.
- Generacion condicionada de moleculas a partir de texto de entrada (encoder-decoder).
- Compatibilidad con la libreria transformers y con endpoints compatibles del Hub.
- Compatibilidad con la familia NovoMolGen mediante la utilidad load_novomolgen.
- Soporte de escalado muP para mantener coherencia de hiperparametros entre anchos de modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues en sentido linguistico general.

## Casos de uso

- Diseno de moleculas de novo: el modelo puede generar cadenas SMILES validas a partir de una entrada textual, lo que permite explorar el espacio quimico en fases tempranas de descubrimiento de farmacos.
- Optimizacion molecular guiada: dado un texto descriptivo con propiedades objetivo, el encoder-decoder puede producir moleculas candidatas que luego se filtran con modelos predictivos de propiedades (ADMET, docking, etc.).
- Generacion condicionada por scaffolds: al ser un modelo text2text, se puede condicionar la generacion con prefijos textuales que describan fragmentos o restricciones estructurales.
- Aumento de datos quimicos: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades, con validacion posterior mediante RDKit.
- Filtrado y priorizacion en pipelines de quimica computacional: integrado en un pipeline que valide validez SMILES, unicidad y novedad antes de pasar los candidatos a etapas de simulacion.
- Experimentacion con muP en modelos quimicos: al estar entrenado bajo muP con d_base=384, sirve como punto de partida para estudiar el escalado de hiperparametros en modelos de lenguaje quimico de distintos anchos.
- Generacion de bibliotecas focales: produccion de conjuntos de moleculas alrededor de una serie quimica para cribado virtual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0.3 GB para los pesos (75.9 M de parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 1 GB en fp32 y menos de 0.5 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con load_novomolgen (requerido para el escalado muP del readout); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota importante: el repositorio ocupa 3.9 GB, muy por encima del tamano de los pesos (unos 0.3 GB en fp32), lo que sugiere que el repo incluye artefactos adicionales (checkpoints, optimizador u otros ficheros) no detallados en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de generacion molecular basados en transformers (por ejemplo, modelos tipo ChemGPT o MolT5), pero no se dispone de cifras verificables en la informacion disponible para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_71m_smiles_atomwise | 75.920.384 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: como todo modelo generativo de moleculas, la salida debe validarse con RDKit u otra herramienta quimica antes de su uso.
- Sesgos derivados del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que puede haber sesgos hacia ciertas clases quimicas o espacios quimicos sobrerrepresentados.
- Riesgo de alucinacion: el modelo puede producir moleculas plausibles pero no sintetizables o con propiedades no verificadas; no debe usarse sin validacion posterior.
- Restriccion critica de uso: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP logit_mult = 384 / 512 = 0.75; de lo contrario, la temperatura efectiva de los logits sera incorrecta. Es obligatorio cargar via load_novomolgen.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- No se documentan idiomas soportados ni longitud de contexto, lo que limita la planificacion de casos de uso con entradas largas.
- El codigo de carga hace referencia a modulos internos (src.utils.runtime, download_revision, load_novomolgen) que no forman parte de transformers estandar; es necesario disponer del repositorio o paquete del autor.
- El repositorio ocupa 3.9 GB frente a unos 0.3 GB de pesos en fp32, por lo que conviene revisar el contenido del repo antes de descargarlo en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_4e56b1d5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
