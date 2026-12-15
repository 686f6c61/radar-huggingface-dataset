# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_10e0cc06

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_10e0cc06 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 32,26 millones de parametros, especializado en la generacion de moleculas representadas como cadenas SMILES. El sufijo "smiles" indica que el vocabulario y los datos de entrenamiento se centran en cadenas SMILES, mientras que "gpe" y "10e0cc06" corresponden a la configuracion y al identificador del experimento de entrenamiento.

El modelo se enmarca en la linea de trabajo de NovoMolGen, un proyecto de modelos de lenguaje quimicos entrenados bajo parametrizacion de actualizacion maxima (muP). Esta tecnica permite escalar el ancho del modelo (d_model) sin reajustar hiperparametros, de modo que los checkpoints de distintos tamanos comparten una misma receta de entrenamiento. El checkpoint concreto tiene d_model = 384, que coincide con el ancho base d_base = 384 de muP, por lo que su multiplicador de lectura (logit_mult = 384 / d_model) es igual a 1.

Es relevante ahora porque demuestra la aplicacion de tecnicas de escalado modernas (muP) a dominios cientificos especializados como la generacion molecular, y porque su licencia Apache 2.0 permite uso comercial y modificacion sin restricciones, algo poco frecuente en modelos de quimica computacional. El modelo se distribuye en formato safetensors y es compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3, un transformer causal de tipo decoder-only, con un ancho de modelo d_model = 384. El entrenamiento se realizo bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con ancho base d_base = 384. En muP, la escala de los logits de salida se ajusta mediante un multiplicador de lectura logit_mult = 384 / d_model; en este checkpoint, al coincidir d_model con d_base, el multiplicador es 1.

La model card advierte de forma explicita que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura de muP, ya que en anchos distintos de 384 los logits tendrian una temperatura efectiva incorrecta. La forma recomendada de carga es mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura de muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente generacion de moleculas en notacion SMILES.
- Modelado de lenguaje autoregresivo sobre cadenas SMILES, adecuado para muestreo y generacion condicionada de moleculas.
- Integracion con la libreria transformers y con text-generation-inference (endpoints compatibles).
- Compatibilidad con el ecosistema NovoMolGen mediante la funcion load_novomolgen para aplicar correctamente el escalado de lectura de muP.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se ha documentado soporte de vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES validas que se filtran posteriormente con herramientas de quimioinformatica (RDKit) para obtener bibliotecas de compuestos candidatos en fases tempranas de descubrimiento de farmacos.
- Aumento de datos en quimica computacional: al ser un modelo de 32 millones de parametros y licencia Apache 2.0, puede ejecutarse en hardware modesto para generar variantes de SMILES que amplien datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en pipelines de optimizacion: el modelo puede actuar como generador dentro de bucles de optimizacion (por ejemplo, con un oraculo de propiedades) para proponer moleculas iterativamente.
- Filtrado y priorizacion de compuestos: integrado con modelos de prediccion de propiedades, el generador permite producir grandes volumenes de SMILES y priorizar aquellos con mayor probabilidad de cumplir criterios de ADMET.
- Prototipado rapido en investigacion academica: su tamano reducido (32M parametros) y su licencia permisiva lo hacen adecuado para experimentos de investigacion sobre modelado de lenguaje en quimica sin necesidad de infraestructura de gran escala.
- Integracion en servicios de generacion via text-generation-inference: al ser compatible con endpoints y con la libreria transformers, puede desplegarse como servicio de generacion molecular en aplicaciones web o APIs internas.
- Educacion y demostraciones: el checkpoint permite ilustrar conceptos de muP y de modelos de lenguaje especializados en dominios cientificos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,26 millones de parametros, el modelo en precision completa (fp32) ocupa aproximadamente 129 MB de pesos; en fp16/bf16, unos 65 MB. La VRAM total depende del contexto y del overhead de la libreria, pero es inferior a 1 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante load_novomolgen), text-generation-inference (endpoints compatibles segun los tags del Hub). No se ha documentado soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de generacion molecular con arquitectura Qwen3 y entrenamiento muP en la informacion proporcionada. Como referencia de categoria, existirian modelos de lenguaje quimicos como ChemGPT o MolT5, pero no se dispone de datos verificados de sus parametros, contexto, rendimiento o licencia en esta ficha, por lo que no se incluye comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_gpe_10e0cc06 | 32,26 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en cadenas SMILES; no es un modelo de proposito general y su uso fuera del dominio quimico no esta documentado.
- Riesgo de alucinacion: como modelo generativo, puede producir cadenas SMILES sintacticamente invalidas o quimicamente inverosimiles; se recomienda validacion con RDKit u otras herramientas antes de usar las moleculas generadas.
- Advertencia critica de muP: no se debe muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura de muP (logit_mult = 384 / d_model). Aunque en este checkpoint el multiplicador es 1, la carga correcta debe hacerse mediante load_novomolgen para garantizar consistencia con el resto de la familia.
- No se ha documentado la longitud de contexto soportada, lo que limita el diseno de aplicaciones que requieran contextos largos.
- No se ha documentado el numero de tokens de entrenamiento ni la composicion del dataset, por lo que no es posible evaluar la cobertura del espacio quimico.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se han documentado restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que es un checkpoint reciente o poco validado por la comunidad; se recomienda evaluacion propia antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_10e0cc06
