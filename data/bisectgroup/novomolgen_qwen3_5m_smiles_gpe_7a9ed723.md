# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_7a9ed723

## Resumen

NovoMolGen_qwen3_5m_smiles_gpe_7a9ed723 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y publicado bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto especializado en generacion de moleculas representadas como cadenas SMILES, construido sobre la arquitectura Qwen3 con aproximadamente 4,92 millones de parametros totales y una anchura de modelo (d_model) de 192.

El modelo esta disenado para tareas de quimica computacional, en particular la generacion de moleculas validas en formato SMILES, y emplea parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. Esta caracteristica tecnica implica que el readout de logits debe escalarse por un factor de 384 / d_model = 2 para este checkpoint concreto, algo critico para obtener una temperatura efectiva correcta durante el muestreo.

Su relevancia actual reside en que ofrece un modelo de generacion molecular extremadamente compacto (menos de 5 millones de parametros), lo que permite experimentacion rapida y despliegue en entornos con recursos muy limitados, dentro de un marco de entrenamiento con muP que facilita la transferencia entre distintas anchuras de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 4.922.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no confirmada por el autor) |
| Idiomas soportados | no disponible (orientado a SMILES, no a lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal para generacion de texto, adaptado al dominio quimico mediante tokenizacion y entrenamiento sobre cadenas SMILES. La anchura del modelo es d_model = 192 y el numero total de parametros ronda los 4,92 millones. El entrenamiento se realizo bajo parametrizacion muP con anchura base d_base = 384, lo que permite escalar hiperparametros entre modelos de distinta anchura de forma coherente.

La innovacion tecnica destacable es el uso de muP con readout scaling: los logits deben multiplicarse por 384 / d_model (en este caso 2) para mantener la temperatura efectiva correcta. El autor advierte explicitamente de no muestrear directamente con AutoModelForCausalLM sin aplicar este multiplicador, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente. No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES, orientada a diseno molecular y quimica computacional.
- Generacion de texto autoregresiva mediante arquitectura causal tipo Qwen3.
- Compatible con la libreria transformers y con text-generation-inference (endpoints_compatible).
- Soporte de parametrizacion muP con escalado de logits en la salida (requiere load_novomolgen).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues no disponibles; el dominio es SMILES, no lenguaje natural.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas para construir librerias virtuales destinadas a cribado virtual en descubrimiento de farmacos, aprovechando su bajo coste computacional.
- Filtrado y priorizacion en pipelines de quimica computacional: al ser un modelo de menos de 5 millones de parametros, puede integrarse en scripts de generacion masiva de moleculas para experimentacion rapida en entornos de investigacion con recursos limitados.
- Prototipado de modelos generativos quimicos: sirve como linea base ligera para comparar tecnicas de tokenizacion SMILES, parametrizacion muP o estrategias de muestreo antes de escalar a modelos mayores.
- Experimentacion academica con muP: el checkpoint permite estudiar el efecto del readout scaling (logit_mult = 2) y la transferencia de hiperparametros entre anchuras, gracias a su d_model = 192 frente al d_base = 384.
- Generacion condicionada de moleculas (si el checkpoint gpe lo soporta): el sufijo "gpe" sugiere generacion guiada o condicionada; puede emplearse para explorar moleculas con propiedades objetivo en tareas de optimizacion molecular.
- Despliegue en entornos de bajo recurso: al ser compatible con transformers y text-generation-inference, puede servirse en CPU o GPU consumer para demos y pruebas de concepto de generacion molecular.
- Educacion y formacion: modelo adecuado para ilustrar conceptos de modelado de lenguaje aplicado a quimica y de parametrizacion muP en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,92 M de parametros, ~20 MB de pesos), y aun menor en fp16/bf16; el repo ocupa 0,3 GB por artefactos adicionales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (via load_novomolgen), text-generation-inference (endpoints_compatible); no se confirma soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera muy baja latencia, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe_7a9ed723 | 4,92 M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face (1 descarga) |
| Modelos Qwen3 estandar de similar tamano | no disponible | no disponible | texto general | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Otros modelos de generacion molecular SMILES | no disponible | no disponible | quimica | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de generacion molecular SMILES.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inverosimiles; no se documenta tasa de validez.
- Critico: no muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 2); hacerlo produce una temperatura efectiva incorrecta.
- Modelo de muy bajo numero de descargas (1) y sin likes, lo que sugiere escasa validacion externa.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de calidad.
- Capacidades multilingues y de lenguaje natural no documentadas; el modelo esta orientado a SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; revisar obligaciones de la licencia.
- No se confirma soporte de cuantizacion ni de motores de inferencia alternativos (llama.cpp, Ollama, vLLM).
- Requiere cargar el codigo auxiliar del autor (src.utils.runtime) para el escalado muP, lo que anade dependencia de codigo externo no incluido en el repo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_7a9ed723
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
