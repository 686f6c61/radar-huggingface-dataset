# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_9171b120

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_9171b120 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en formato SMILES. El modelo emplea una arquitectura Qwen3 (transformer decoder-only) con aproximadamente 4,76 millones de parametros (4.755.840 segun los metadatos del Hub) y una anchura de modelo (`d_model`) de 192, lo que lo convierte en un modelo muy pequeno, disenado para tareas especializadas de generacion molecular mas que para proposito general.

La particularidad tecnica mas relevante es que ha sido entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`. Esto implica que la lectura de logits debe escalarse por `logit_mult = 384 / d_model = 2` en este checkpoint concreto; de lo contrario, la temperatura efectiva del muestreo seria incorrecta. El modelo esta publicado bajo licencia Apache 2.0 y se distribuye en formato safetensors compatible con la libreria `transformers`.

Su relevancia radica en su caracter especializado y ligero: es un modelo de generacion de moleculas que puede ejecutarse en hardware muy modesto, y forma parte de una familia de checkpoints NovoMolGen con distintos tamanos y configuraciones de entrenamiento (en este caso, variante "atomwise" con identificador 9171b120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), entrenado bajo muP |
| Parametros totales | 4.755.840 (~4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura de modelo (`d_model`) | 192 |
| Anchura base muP (`d_base`) | 384 |
| Multiplicador de logits (`logit_mult`) | 2 (384 / 192) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. Con 4.755.840 parametros y `d_model = 192`, se trata de una configuracion de muy baja capacidad, coherente con un modelo de dominio especifico entrenado para modelar secuencias de tokens SMILES en lugar de lenguaje natural general.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, las reglas de inicializacion y las tasas de aprendizaje se ajustan en funcion de la anchura del modelo, lo que permite transferir hiperparametros entre distintos tamanos de la misma familia. Como consecuencia, la capa de salida (readout) debe escalarse por `logit_mult = 384 / d_model`. Para este checkpoint, con `d_model = 192`, el multiplicador es 2. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que los logits tendrian una temperatura efectiva incorrecta. La forma recomendada de carga es mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP en la lectura.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El sufijo "atomwise" y el identificador "9171b120" sugieren una variante de entrenamiento concreto dentro de la familia NovoMolGen, pero no se detalla su significado en la informacion disponible.

## Capacidades

- Generacion de moleculas en formato SMILES: el modelo produce secuencias de tokens que representan estructuras quimicas.
- Modelado de lenguaje quimico especializado (chemical language model) orientado a generacion molecular.
- Compatibilidad con el ecosistema `transformers` y con text-generation-inference (tags de endpoints compatibles).
- Carga mediante utilidades propias (`load_novomolgen`) que gestionan el escalado muP del readout.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta soporte multilingue ni modo de razonamiento (etiquetas think).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear secuencias SMILES validas para ampliar librerias quimicas en fases tempranas de screening virtual, aprovechando su bajo coste computacional para generar grandes volumenes de candidatos.
- Aumento de datos para modelos quimicos: al ser un modelo pequeno y entrenado en dominio, puede usarse para generar moleculas sinteticas que enriquezcan datasets de entrenamiento de otros modelos predictivos (propiedades, toxicidad, actividad).
- Exploracion de espacio quimico en entornos con recursos limitados: con ~4,76 M de parametros y 0,2 GB de repositorio, puede ejecutarse en CPU o en GPUs de gama baja para experimentacion rapida y prototipado.
- Filtrado y priorizacion en pipelines de generacion: combinado con modelos de prediccion de propiedades, el modelo puede actuar como generador de propuestas que luego se filtran por reglas quimicas (validez SMILES, Lipinski, etc.).
- Investigacion academica en modelado de lenguaje quimico: sirve como baseline ligero para comparar tecnicas de entrenamiento (muP, tokenizacion atomwise) frente a modelos de mayor tamano.
- Integracion en servicios de inferencia compatibles con text-generation-inference: al estar marcado como endpoints compatible, puede desplegarse en infraestructura estandar de TGI para servir generacion de SMILES via API.
- Experimentacion con escalado muP: el checkpoint es util para validar la transferencia de hiperparametros entre anchuras dentro de la familia NovoMolGen, dado que expone explicitamente `d_model` y `d_base`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,76 M de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 19 MB, y en fp16/bf16 unos 9,5 MB. La VRAM total depende sobre todo de la longitud de secuencia y del tamano de lote, pero es del orden de decenas o pocos cientos de MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en GPUs consumer de gama baja e incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer (desde GTX 10xx en adelante) y tambien en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor), text-generation-inference (endpoints compatibles segun tags). No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera baja latencia, pero no hay cifras publicadas.
- Advertencia de despliegue: es imprescindible aplicar el escalado muP del readout (`logit_mult = 2`) mediante `load_novomolgen`; un despliegue directo con `AutoModelForCausalLM` produciria muestreos con temperatura efectiva incorrecta.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa de la categoria (modelos de lenguaje quimico para generacion de SMILES), podrian considerarse alternativas como ChemGPT o MolGPT, pero no se dispone de sus parametros, contexto, licencia ni resultados en esta busqueda, por lo que la comparativa cuantitativa se marca como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_9171b120 | 4.755.840 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de la categoria (ChemGPT, MolGPT, etc.) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / d_model = 2`; de lo contrario, la temperatura efectiva es incorrecta. Usar siempre `load_novomolgen`.
- Tamano muy reducido: con ~4,76 M de parametros, la capacidad del modelo es limitada; es esperable una calidad inferior a modelos quimicos de mayor tamano en tareas complejas.
- Riesgo de generar SMILES invalidos: al ser un modelo generativo de secuencias, puede producir cadenas que no correspondan a moleculas quimicamente validas; se recomienda validacion posterior.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que el modelo puede estar sesgado hacia el espacio quimico cubierto en entrenamiento.
- Sin informacion sobre contexto maximo: no se conoce la longitud de contexto soportada, lo que limita el diseno de aplicaciones que requieran secuencias largas.
- Sin informacion sobre idiomas ni capacidades generales: el modelo esta orientado a SMILES, no a lenguaje natural; no debe usarse como modelo conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la familia NovoMolGen y del codigo asociado (`src.utils.runtime`) para confirmar compatibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible; cualquier evaluacion en produccion debe realizarse de forma independiente.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: disponibilidad y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_9171b120
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
