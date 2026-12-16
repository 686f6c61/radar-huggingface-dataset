# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_3845cc13

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_3845cc13 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por el grupo bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 158.240.256 parametros totales y una dimension de modelo (d_model) de 768, disenado especificamente para la generacion de moleculas representadas en formato SMILES mediante un enfoque atomwise.

El modelo resuelve el problema de la generacion de estructuras moleculares validas y quimicamente plausibles mediante modelado de lenguaje autoregresivo sobre cadenas SMILES. Su relevancia radica en que aplica la parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que permite escalar el modelo manteniendo hiperparametros de entrenamiento transferibles entre distintas anchuras.

El checkpoint se distribuye en formato safetensors bajo libreria transformers, con licencia Apache 2.0, y esta etiquetado para text-generation-inference y endpoints compatibles. El tamano del repositorio es de 4.4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits muP | 0.5 (384 / 768) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3 con 158.240.256 parametros y una dimension de modelo de 768. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que los logits en bruto deben escalarse por el factor 384 / d_model antes de la decodificacion. Para este checkpoint, con d_model = 768, el multiplicador de logits es 0.5.

La tarea de entrenamiento es la generacion atomwise de moleculas en representacion SMILES. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de muP para permitir el escalado controlado de la anchura del modelo con hiperparametros transferibles, junto con la instalacion automatica del hook de escalado de logits mediante la funcion `load_novomolgen`.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan estructuras moleculares.
- Generacion atomwise de moleculas: construccion secuencial de atomos y enlaces en la representacion SMILES.
- Modelado autoregresivo de lenguaje sobre vocabulario quimico especializado.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de transformers.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se dispone de informacion sobre modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que sirvan como punto de partida para pipelines de filtrado y evaluacion de propiedades farmacologicas, aprovechando su entrenamiento especifico en representaciones moleculares.
- Diseno generativo en quimica medicinal: dado un contexto o prefijo SMILES, el modelo puede completar estructuras con modificaciones locales, util para explorar analogos de compuestos lider.
- Aumento de datos para modelos predictivos de propiedades: la generacion de moleculas sinteticas permite ampliar datasets de entrenamiento de modelos de prediccion de actividad o toxicidad.
- Exploracion de espacios quimicos en investigacion: el modelo permite muestrear regiones del espacio SMILES no cubiertas por bases de datos existentes, facilitando el descubrimiento de scaffolds novedosos.
- Integracion en pipelines de generacion condicionada: al ser un modelo autoregresivo, puede condicionarse mediante prefijos o prompts para guiar la generacion hacia subestructuras o motivos quimicos concretos.
- Prototipado rapido de modelos de lenguaje quimico: con 158M de parametros, sirve como base para fine-tuning en tareas especificas de quimica computacional con requisitos moderados de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0.63 GB solo para pesos (158.240.256 parametros x 4 bytes), mas overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 0.32 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0.16 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0.08 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente dado el reducido tamano del modelo; tambien cabe en GPUs de datacenter como A100 o H100 sin problema.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM disponible.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference (etiquetado como compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

Advertencia critica de despliegue: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (logit_mult = 0.5 para este checkpoint), ya que los logits tendrian una temperatura efectiva incorrecta. Es obligatorio cargar mediante `load_novomolgen`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de generacion molecular en la misma categoria (mismo tamano o misma tarea) para establecer una comparativa con parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente invalidas o implausibles; se recomienda validacion quimica posterior (por ejemplo, con RDKit) en cualquier pipeline de produccion.
- Limitaciones de contexto o idioma: no se dispone de informacion sobre la longitud de contexto; el modelo esta especializado en el dominio quimico y no en lenguaje natural, por lo que no debe usarse como modelo de proposito general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones de atribucion correspondientes.
- Caveat critico de produccion: es imprescindible aplicar el escalado muP de logits (logit_mult = 384 / d_model = 0.5) mediante `load_novomolgen`; omitirlo produce una temperatura efectiva incorrecta en el muestreo.
- El modelo requiere codigo externo (`src.utils.runtime`) para la carga, lo que anade una dependencia no estandar respecto a transformers.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de posibles sesgos en la distribucion quimica generada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_3845cc13
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
