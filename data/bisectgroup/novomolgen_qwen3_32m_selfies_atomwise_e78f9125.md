# bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_e78f9125

## Resumen

NovoMolGen_qwen3_32m_selfies_atomwise_e78f9125 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas. Se construye sobre la arquitectura Qwen3 con aproximadamente 33,7 millones de parametros y se publica en formato transformers/safetensors bajo licencia Apache 2.0.

El modelo resuelve el problema de la generacion de estructuras moleculares validas mediante representaciones SELFIES ("selfies_atomwise" indica un esquema de tokenizacion a nivel de atomo sobre cadenas SELFIES). Su relevancia radica en que aplica maximal-update parameterization (muP) con una anchura base de 384, lo que permite escalar y transferir hiperparametros entre anchuras de modelo de forma coherente.

El checkpoint esta pensado para servir como base preentrenada, no como modelo final de produccion. Su publicacion es reciente y no presenta descargas ni likes en el Hub, por lo que debe considerarse un artefacto de investigacion temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con parametrizacion muP |
| Parametros totales | 33.715.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision original) |
| Idiomas soportados | No disponibles (dominio quimico; no es un modelo de lenguaje natural multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion densa de aproximadamente 33,7 millones de parametros, con anchura de modelo d_model = 384. Se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, de modo que la lectura de logits requiere aplicar el multiplicador `logit_mult = 384 / d_model`. Para este checkpoint concreto, d_model = 384, por lo que el multiplicador efectivo es 1, pero la model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el factor de escala muP, ya que en anchuras distintas de 384 la temperatura efectiva seria incorrecta. Se recomienda cargar siempre mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura.

La tarea de entrenamiento es modelado de lenguaje autorregresivo sobre cadenas SELFIES tokenizadas a nivel de atomo ("selfies_atomwise"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. No se han documentado innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de cadenas SELFIES correspondientes a moleculas, con tokenizacion a nivel de atomo.
- Modelado de lenguaje autorregresivo sobre representaciones quimicas.
- Base preentrenada para ajuste posterior (fine-tuning) en tareas de generacion molecular.
- Compatibilidad con la libreria transformers y con text-generation-inference / endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue en lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo produce cadenas SELFIES validas que pueden convertirse a SMILES y evaluarse con filtros de propiedades (Lipinski, QED) dentro de un pipeline de cribado virtual.
- Preentrenamiento base para fine-tuning condicionado: al ser un checkpoint preentrenado, puede ajustarse para generacion condicionada a propiedades (logP, peso molecular, actividad frente a un target) en proyectos de quimica computacional.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades o de toxicidad.
- Exploracion de espacio quimico: muestrear cadenas SELFIES para estudiar la cobertura del espacio de moleculas aprendido y comparar con bases de datos como ChEMBL o ZINC.
- Investigacion en parametrizacion muP: el checkpoint sirve como punto de partida para estudiar transferencia de hiperparametros entre anchuras de modelo en el dominio quimico.
- Prototipado de pipelines de generacion molecular en entornos de investigacion con requisitos de licencia permisiva (Apache 2.0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,7 millones de parametros, en FP32 los pesos ocupan aproximadamente 135 MB; en FP16/BF16, unos 67 MB. El pico de memoria dependera de la longitud de secuencia y del tamano de lote.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y tambien en CPU para inferencia de baja latencia relativa.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference y endpoints compatibles con la API de text-generation. No se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Notas |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_selfies_atomwise_e78f9125 | 33,7 M | No disponible | Quimica (SELFIES) | Apache 2.0 | Base preentrenada con muP; requiere `load_novomolgen` |
| Qwen3 (modelos base de la familia) | Variable (desde ~0,6 B) | No disponible | Lenguaje natural general | Apache 2.0 (segun variante) | Arquitectura de referencia; no especializado en quimica |
| Modelos de generacion molecular basados en SELFIES/SMILES | No disponible | No disponible | Quimica | Variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas especificas del dominio quimico.

## Limitaciones y advertencias

- Riesgo de generar cadenas SELFIES invalidas o moleculas quimicamente inestables; se requiere validacion posterior con herramientas de quimica computacional (RDKit, etc.).
- La carga directa con `AutoModelForCausalLM` sin aplicar el multiplicador muP produce temperaturas efectivas incorrectas en anchuras distintas de 384; debe usarse `load_novomolgen`.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura del espacio quimico.
- No se documentan capacidades multilingues ni de lenguaje natural; el modelo esta especializado en representaciones SELFIES.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo es un checkpoint preentrenado sin garantias de calidad para produccion.
- Sin descargas ni likes en el Hub y con fecha de creacion muy reciente; no hay evidencia publica de validacion externa.
- No se dispone de informacion sobre longitud de contexto soportada, lo que limita el diseno de pipelines que requieran secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_e78f9125
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
