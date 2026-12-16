# bisectgroup/NovoMolGen_qwen3_32m_selfies_gpe_00fc8dfb

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup para la generacion de moleculas. Este checkpoint concreto, `NovoMolGen_qwen3_32m_selfies_gpe_00fc8dfb`, emplea la arquitectura Qwen3 con aproximadamente 34 millones de parametros y opera sobre representaciones SELFIES (cadenas de texto que codifican moleculas de forma robusta y siempre valida). El sufijo `gpe` indica que el modelo fue entrenado con un objetivo de generacion de moleculas condicionada, aunque la model card no detalla los datos exactos de entrenamiento.

La relevancia de este modelo radica en su uso de maximal-update parameterization (muP) con una anchura base de `d_base = 384`. Esto permite escalar hiperparametros de forma predictiva entre distintos tamanos de la familia, y obliga a aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / d_model`) para que la temperatura efectiva sea correcta. En este checkpoint concreto, `d_model = 384`, por lo que el multiplicador es 1, pero el codigo de carga debe seguir usandose porque instala el hook de escalado necesario para el resto de la familia.

Se trata de un modelo pequeno (34 M de parametros, repo de 0,1 GB) pensado para generar moleculas validas en entornos con recursos limitados, y su licencia Apache 2.0 facilita su integracion en pipelines de descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 34.063.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre checkpoints de distinta anchura de la familia NovoMolGen. La lectura de logits requiere aplicar `logit_mult = 384 / d_model`; en este checkpoint, al coincidir `d_model` con la anchura base, el multiplicador es 1, pero la carga debe hacerse mediante `load_novomolgen` para instalar el hook de escalado.

El entrenamiento se realiza sobre representaciones SELFIES, un lenguaje quimico que garantiza que toda secuencia generada corresponde a una molecula valida. El sufijo `gpe` sugiere un objetivo de generacion condicionada, pero la model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en formato SELFIES, con validez estructural garantizada por la representacion.
- Modelado de lenguaje sobre cadenas quimicas (prediccion de siguiente token en el alfabeto SELFIES).
- Generacion condicionada (sufijo `gpe`), aunque la model card no detalla el tipo de condicionamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; es un modelo de dominio quimico.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de librerias de moleculas virtuales: el modelo puede muestrear un gran numero de moleculas validas en SELFIES para cribado virtual, aprovechando que la representacion evita secuencias invalidas.
- Filtrado y priorizacion en pipelines de descubrimiento de farmacos: al ser un modelo de 34 M de parametros, puede ejecutarse en GPU consumer y generar candidatos rapidamente para su posterior evaluacion con docking o modelos de actividad.
- Aumento de datos para modelos de propiedad molecular: las moleculas generadas pueden usarse como datos sinteticos para entrenar o aumentar modelos predictivos de ADMET.
- Exploracion de espacio quimico en entornos con recursos limitados: su tamano reducido permite desplegarlo en estaciones de trabajo sin GPU dedicada o con GPU de gama media.
- Generacion condicionada de analogos: si el modelo fue entrenado con condicionamiento (`gpe`), puede usarse para generar variantes de una molecula semilla, aunque la documentacion disponible no detalla el mecanismo.
- Integracion en servicios de generacion via text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indican que puede servirse con el stack estandar de TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (34 M de parametros), aproximadamente 70 MB en fp16/bf16 y menos de 50 MB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, incluida GTX 1050 o superiores.
- Opciones de despliegue: transformers con `load_novomolgen`, text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_selfies_gpe | 34 M | no disponible | Apache 2.0 | Hugging Face |
| Modelos de generacion molecular basados en RNN/SMILES | no disponible | no disponible | variable | no disponible |
| Otros checkpoints de la familia NovoMolGen | variable (misma familia) | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No se deben muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP de lectura de logits; en anchuras distintas de 384 la temperatura efectiva seria incorrecta. Usar siempre `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre un dataset quimico concreto puede reflejar sesgos de composicion del mismo.
- Riesgo de alucinacion: en el dominio quimico, el modelo puede generar moleculas validas en SELFIES pero quimicamente inestables o no sintetizables; la validez sintactica no garantiza viabilidad quimica.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto; el modelo no procesa lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias.
- Caveat para produccion: el codigo de carga referencia `src.utils.runtime`, que no forma parte del repo del modelo; es necesario disponer del repositorio de codigo de NovoMolGen para usarlo.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_gpe_00fc8dfb
- Repositorio de codigo de NovoMolGen: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
