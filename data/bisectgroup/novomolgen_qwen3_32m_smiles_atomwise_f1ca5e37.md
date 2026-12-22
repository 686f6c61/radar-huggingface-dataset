# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_f1ca5e37

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_f1ca5e37 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup bajo arquitectura Qwen3 con 31,9 millones de parametros. Su proposito es la generacion de moleculas representadas en notacion SMILES, orientada a tareas de diseno molecular y quimica computacional.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros entre anchuras de red y que en este checkpoint concreto (d_model = 384) implica un multiplicador de logits igual a 1. La model card advierte explicitamente de que no debe muestrearse con AutoModelForCausalLM sin aplicar el factor de lectura muP; se recomienda cargar mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente.

Es relevante por su caracter especializado: frente a modelos generalistas, este checkpoint esta ajustado al dominio quimico (variante "smiles_atomwise"), con licencia Apache 2.0 y formato safetensors compatible con transformers y text-generation-inference. El numero de descargas (7) y likes (0) indica un modelo de reciente publicacion o de nicho, no un modelo ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP (d_base = 384) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible (dominio quimico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,9 GB |
| Funcion de carga recomendada | load_novomolgen (instala el hook de escalado muP) |
| Multiplicador de logits muP | logit_mult = 384 / d_model = 1 para este checkpoint |

## Arquitectura y entrenamiento

Se trata de un transformer causal de la familia Qwen3 con 31,9 millones de parametros y anchura de modelo d_model = 384. El entrenamiento sigue la parametrizacion muP (maximal-update parameterization) con anchura base 384, de modo que la lectura de logits se escala como raw_logits * (384 / d_model). En este checkpoint el factor es exactamente 1, pero la model card insiste en que cualquier uso con anchuras distintas o con librerias que no apliquen el hook produce temperaturas efectivas incorrectas.

La variante se identifica como "smiles_atomwise", lo que sugiere tokenizacion a nivel de atomo sobre cadenas SMILES, aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. Toda la informacion tecnica disponible se limita a la arquitectura Qwen3, el esquema muP y la advertencia sobre el escalado de lectura.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES de moleculas.
- Modelado de lenguaje causal autoregresivo (pipeline text-generation).
- Compatibilidad con transformers y text-generation-inference (tags endpoints_compatible).
- Carga con escalado muP automatico mediante load_novomolgen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la salida es notacion SMILES.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con RDKit u otras herramientas de quimioinformatica para validar valencia, aromaticidad y propiedades ADMET.
- Aumento de datos para modelos predictivos de propiedades: muestrear moleculas sinteticas validas en SMILES para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de toxicidad.
- Exploracion de espacios quimicos en investigacion academica: dado su tamano reducido (32 M de parametros), permite experimentar con decodificacion, temperatura y prompts quimicos en entornos con recursos limitados.
- Integracion en servicios de generacion via text-generation-inference: el tag endpoints_compatible facilita desplegar el checkpoint como endpoint de generacion de texto en infraestructura Hugging Face.
- Filtrado y priorizacion de librerias quimicas: generar variantes estructurales alrededor de un scaffold dado mediante prompting y ordenar las propuestas antes de sintesis o simulacion.
- Educacion y prototipado de modelos de lenguaje quimicos: sirve como referencia para estudiar el efecto de muP en modelos pequenos y para comparar tokenizacion atomwise frente a otras aproximaciones.
- Generacion condicionada en tareas de optimizacion molecular: usar el modelo como generador base dentro de bucles de optimizacion (por ejemplo, geneticos o bayesianos) donde cada iteracion propone nuevas cadenas SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,9 M de parametros en fp32 (unos 128 MB de pesos) y el repositorio de 1,9 GB, la inferencia cabe holgadamente en cualquier GPU consumer; en fp16 el peso ronda los 64 MB y en int8 unos 32 MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada con soporte CUDA/CPU puede ejecutar el modelo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers con load_novomolgen (obligatorio para el escalado muP), text-generation-inference segun los tags del repositorio; llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, se trata de un modelo de dominio quimico de ~32 M de parametros, muy por debajo de modelos generalistas como Qwen3 de mayor escala, y su comparacion mas directa serian otros modelos de generacion molecular en SMILES, cuyos datos no se incluyen aqui.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_f1ca5e37 | 31,9 M | no disponible | Apache 2.0 | Hugging Face (7 descargas) |
| Alternativas de generacion molecular en SMILES | no disponible | no disponible | no disponible | no disponible |
| Modelos Qwen3 generalistas de mayor escala | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 384 / d_model) produce temperaturas efectivas erroneas en anchuras distintas de 384. Debe cargarse con load_novomolgen.
- Sesgos conocidos: no documentados; al ser un modelo de dominio quimico entrenado sobre un dataset no descrito, puede reproducir sesgos de la distribucion de moleculas de entrenamiento (por ejemplo, sesgo hacia scaffolds frecuentes en bases publicas).
- Riesgo de alucinacion: las cadenas SMILES generadas pueden ser quimicamente invalidas; es imprescindible validarlas con herramientas como RDKit antes de cualquier uso downstream.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y el modelo no esta orientado a texto general ni a idiomas naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion y aviso de cambios; no se documentan restricciones adicionales.
- Caveat de produccion: el modelo tiene un numero muy bajo de descargas y no se han publicado benchmarks; debe tratarse como un checkpoint experimental o de investigacion y validarse exhaustivamente antes de desplegarlo en produccion.
- Dependencia de codigo externo: la carga recomendada hace referencia a src.utils.runtime (download_revision, load_novomolgen), que no forma parte del repositorio de Hugging Face segun la informacion disponible; habra que obtener ese codigo del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_f1ca5e37
- Repositorio del proyecto NovoMolGen (codigo de carga load_novomolgen): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
