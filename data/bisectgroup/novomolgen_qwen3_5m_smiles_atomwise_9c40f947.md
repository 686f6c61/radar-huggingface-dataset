# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_9c40f947

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_9c40f947 es un punto de control preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con aproximadamente 4,76 millones de parametros, especializado en la generacion de moleculas representadas como cadenas SMILES. El sufijo "atomwise" indica un esquema de tokenizacion o modelado a nivel de atomo, orientado a la generacion molecular.

El modelo esta disenado para tareas de generacion de moleculas validas en el dominio de la quimica computacional y el descubrimiento de farmacos. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que permite escalar y transferir hiperparametros entre anchuras de modelo. Este checkpoint concreto tiene d_model = 192, por lo que requiere un multiplicador de lectura logit_mult = 2.

Al ser un modelo de apenas 4,76 millones de parametros, esta pensado para experimentacion, prototipado rapido y validacion de pipelines de generacion molecular en entornos con recursos muy limitados, mas que para produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), parametrizacion muP |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: notacion SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal, adaptado al dominio quimico mediante un esquema de modelado atomwise sobre cadenas SMILES. El checkpoint se entrena bajo parametrizacion muP con anchura base d_base = 384, lo que implica que las lecturas de logits deben escalarse segun logit_mult = 384 / d_model. Para este checkpoint (d_model = 192), el multiplicador es 2. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta; en su lugar debe cargarse mediante la funcion load_novomolgen, que instala el hook de escalado de lectura muP automaticamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio de la notacion SMILES para moleculas.
- Generacion molecular atomwise: modelado a nivel de atomo orientado a producir moleculas quimicamente validas.
- Integracion con la libreria transformers y compatibilidad con text-generation-inference y endpoints.
- Compatibilidad con el ecosistema NovoMolGen mediante load_novomolgen.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Prototipado de generacion molecular: usar el modelo para generar rapidamente cadenas SMILES candidatas en fases exploratorias de diseno de farmacos, aprovechando su baja huella de memoria (4,76 M de parametros) para iterar en portatiles o GPUs de gama baja.
- Validacion de pipelines de tokenizacion atomwise: emplear el checkpoint como banco de pruebas para verificar que el esquema de tokenizacion y el escalado muP producen moleculas validas antes de escalar a modelos mayores de la misma familia.
- Investigacion en parametrizacion muP: utilizar el modelo como caso de estudio para reproducir el comportamiento de transferencia de hiperparametros entre anchuras (d_model = 192 frente a d_base = 384) en un dominio cientifico concreto.
- Generacion de librerias quimicas sinteticas: producir conjuntos de moleculas candidatas para cribado virtual o aumento de datos en modelos de prediccion de propiedades, siempre que se filtre la validez quimica posteriormente.
- Educacion y demostraciones: servir como ejemplo didactico de un LM de dominio especifico con solo 4,76 M de parametros, adecuado para ensenar conceptos de modelado de lenguaje aplicado a quimica.
- Integracion en pipelines de CI para modelos quimicos: al ser ligero y cargarse en segundos, puede usarse en pruebas automatizadas que verifiquen la correccion del hook de escalado muP y la validez de las salidas SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76 M de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 19 MB; en fp16/bf16, unos 9,5 MB. La VRAM total depende sobre todo de la longitud de contexto y del tamano de lote, pero es del orden de decenas o pocos cientos de MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e integrada con al menos unos cientos de MB de memoria disponible.
- Opciones de despliegue: transformers (via load_novomolgen, obligatorio para el escalado muP), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_9c40f947 | 4,76 M | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Otros checkpoints NovoMolGen de la misma familia | no disponible | no disponible | apache-2.0 (segun este checkpoint) | Hugging Face (bisectgroup) |
| Modelos de generacion molecular de dominio quimico comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la familia NovoMolGen incluye otros checkpoints con distintas anchuras (d_model), pero no se documentan sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 384 / d_model = 2 para este checkpoint) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar mediante load_novomolgen.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir cadenas SMILES sintacticamente o quimicamente invalidas; se requiere validacion posterior con herramientas de quimica computacional.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un dataset quimico no documentado puede reflejar sesgos de la distribucion de moleculas de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el dominio es la notacion SMILES, no el lenguaje natural multilingue.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y sin garantias; no obstante, el uso en produccion farmaceutica requiere validacion adicional independiente.
- Caveat para produccion: el modelo es de muy pequeno tamano (4,76 M de parametros) y esta orientado a experimentacion; no se recomienda como sistema de generacion molecular en produccion sin evaluacion exhaustiva de validez y propiedades.
- Dependencia de codigo externo: la carga requiere el modulo src.utils.runtime del repositorio del autor, no incluido en el paquete de pesos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_9c40f947
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
