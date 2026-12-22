# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_fdb32f17

## Resumen

NovoMolGen_qwen3_5m_smiles_gpe_fdb32f17 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto de aproximadamente 4,9 millones de parametros, basado en la arquitectura Qwen3 y especializado en la generacion de moleculas representadas como cadenas SMILES. El identificador del checkpoint indica que ha sido entrenado sobre el conjunto de datos GPE (probablemente GuacaMol o un dataset relacionado de generacion molecular) con un factor o configuracion fdb32f17.

El modelo resulta relevante en el contexto de la quimica computacional y el diseno de farmacos asistido por IA, donde los modelos de lenguaje quimicos permiten generar moleculas validas y diversas sin necesidad de infraestructura de GPU de gran escala. Con menos de 5 millones de parametros y un repositorio de 0,3 GB, es un modelo ligero pensado para experimentacion, investigacion y despliegue en entornos con recursos limitados.

Un aspecto critico del modelo es que ha sido entrenado bajo maximal-update parameterization (muP) con una anchura base de 384 dimensiones. Para este checkpoint, con d_model = 192, el multiplicador de logits es 2 (384/192), por lo que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar el escalado de lectura muP correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 4.922.304 (aproximadamente 4,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con una dimension de modelo (d_model) de 192 en este checkpoint concreto. Ha sido entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que los logits deben escalarse por el factor 384/d_model = 2 durante la inferencia. El modelo esta especializado en generacion de moleculas en formato SMILES, un lenguaje quimico textual que representa la estructura de compuestos organicos.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo del identificador (gpe_fdb32f17) sugiere entrenamiento sobre un dataset de generacion molecular (posiblemente GuacaMol) con un factor o configuracion especifica, pero estos detalles no estan confirmados en la informacion disponible. La innovacion tecnica destacable es el uso de muP, que permite transferir hiperparametros de una anchura base a anchuras menores sin reajuste, facilitando el escalado de modelos quimicos pequenos.

## Capacidades

- Generacion de texto especializado en cadenas SMILES para representar moleculas organicas.
- Generacion de moleculas validas y diversas dentro del dominio quimico.
- Modelado de lenguaje causal (prediccion del siguiente token) sobre vocabulario quimico.
- Inferencia ligera compatible con transformers y text-generation-inference.
- Compatibilidad con endpoints de Hugging Face (endpoints_compatible).
- Capacidades multilingues: no disponible (el dominio es SMILES, no lenguaje natural).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas para cribado virtual: el modelo puede generar candidatos en formato SMILES que se filtran posteriormente con herramientas de quimica computacional (RDKit) para evaluar propiedades como drug-likeness o sintetizabilidad.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de prediccion de actividad o toxicidad.
- Exploracion de espacio quimico en investigacion: investigadores pueden muestrear moleculas del modelo para analizar la distribucion aprendida y compararla con bases de datos reales como ChEMBL o ZINC.
- Prototipado rapido en entornos con recursos limitados: al tener menos de 5 millones de parametros, puede ejecutarse en CPU o en GPU consumer para experimentos de bajo coste.
- Educacion y demostraciones de IA generativa en quimica: sirve como ejemplo didactico de modelos de lenguaje de dominio especifico y de la tecnica muP.
- Integracion en pipelines de diseno molecular generativo: puede combinarse con modelos de optimizacion o filtros de validez para construir flujos de generacion y seleccion de candidatos.
- Benchmarking de tecnicas de escalado (muP): permite comparar el efecto de la anchura del modelo y del multiplicador de lectura en la calidad de las moleculas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,9 M de parametros, aproximadamente 20 MB en fp32); el repositorio ocupa 0,3 GB por otros artefactos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (con el cargador `load_novomolgen` que aplica el escalado muP), text-generation-inference (endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles; por el tamano reducido, la latencia deberia ser muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe_fdb32f17 | 4,9 M | no disponible | SMILES / quimica | apache-2.0 | Hugging Face |
| Modelos quimicos comparables | no disponible | no disponible | quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia general de la categoria, existirian modelos de lenguaje quimico como ChemGPT o MolGPT, pero no se dispone de datos verificados en esta ficha para compararlos con rigor.

## Limitaciones y advertencias

- El modelo requiere aplicar el multiplicador de lectura muP (logit_mult = 384 / d_model = 2) durante la inferencia; muestrear directamente con AutoModelForCausalLM produce logits con temperatura efectiva incorrecta.
- Debe cargarse mediante `load_novomolgen` para instalar automaticamente el hook de escalado muP.
- Riesgo de generar moleculas invalidas segun las reglas de valencia de SMILES; se recomienda validar con RDKit.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un dataset quimico concreto puede sobrerrepresentar ciertas familias de compuestos.
- Limitaciones de contexto e idioma: no disponibles; el dominio es exclusivamente SMILES, no lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias.
- Caveat para produccion: el modelo es un checkpoint preentrenado de investigacion, sin garantias de calidad ni de validez quimica de las moleculas generadas; no se han publicado evaluaciones de rendimiento.
- El numero de descargas (3) y likes (0) indica que es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_fdb32f17
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
