# bisectgroup/NovoMolGen_qwen3_5m_selfies_gpe_bb6a075b

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas. Este checkpoint concreto (`NovoMolGen_qwen3_5m_selfies_gpe_bb6a075b`) emplea una arquitectura basada en Qwen3 con aproximadamente 5,8 millones de parametros totales y un ancho de modelo (`d_model`) de 192. El modelo trabaja sobre representaciones SELFIES (cadenas de texto que codifican moleculas de forma robusta y siempre valida), lo que permite tratar la generacion molecular como una tarea de modelado de lenguaje autoregresivo.

La relevancia de este checkpoint radica en dos aspectos tecnicos. Primero, se ha entrenado bajo parameterizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 2` para este checkpoint) para que la temperatura efectiva de muestreo sea correcta. Segundo, su tamano reducido (0,3 GB de repositorio) lo hace apto para experimentacion rapida, generacion de librerias moleculares y prototipado en entornos con recursos limitados, siempre que se respete la escala muP al cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo basado en Qwen3, con parameterizacion muP |
| Parametros totales | 5.823.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre representaciones SELFIES, no lenguaje natural general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer autoregresiva derivada de Qwen3, configurada con `d_model = 192` y 5.823.552 parametros totales. Se entrena bajo parameterizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, una tecnica de escalado de hiperparametros que permite transferir configuraciones optimas entre distintos anchos de modelo. Como consecuencia directa de muP, la lectura de logits debe escalarse con `logit_mult = 384 / d_model`; en este checkpoint, `logit_mult = 2`. Omitir este factor produce logits con temperatura efectiva incorrecta y degrada la calidad del muestreo.

El entrenamiento se realiza sobre representaciones SELFIES (Self-Referencing Embedded Strings), un formato de codificacion molecular que garantiza que cualquier cadena generada se decodifique en una molecula quimicamente valida. El sufijo `selfies_gpe` del identificador sugiere el uso de SELFIES como representacion y de un esquema o dataset etiquetado como `gpe` (no se detalla en la informacion disponible que significa exactamente esa abreviatura). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion autoregresiva de moleculas en formato SELFIES.
- Modelado de lenguaje quimico especializado: el modelo predice secuencias de tokens SELFIES que se traducen a estructuras moleculares validas.
- Compatibilidad con el pipeline `text-generation` de transformers y con text-generation-inference (TGI), segun los tags del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues en lenguaje natural: no disponibles; el dominio es exclusivamente quimico.

## Casos de uso

- Generacion de librerias moleculares para cribado virtual: el modelo puede muestrear miles de moleculas SELFIES validas para construir librerias combinatoriales que alimenten pipelines de docking o cribado de alto rendimiento, aprovechando que SELFIES garantiza validez estructural.
- Prototipado de modelos generativos quimicos en entornos academicos: con solo 5,8 millones de parametros y 0,3 GB de repositorio, es adecuado para experimentar con decodificacion, temperatura y escalado muP en una unica GPU de consumo.
- Optimizacion molecular guiada: mediante decodificacion condicionada o filtrado posterior, puede generar analogos de un compuesto de referencia para explorar el espacio quimico cercano.
- Aumento de datos para modelos de propiedad molecular: las moleculas generadas pueden usarse como datos sinteticos para preentrenar o aumentar modelos predictivos de propiedades (logP, solubilidad, toxicidad).
- Investigacion sobre parameterizacion muP: el checkpoint sirve como caso de estudio reproducible para validar la transferencia de hiperparametros entre anchos `d_model` distintos.
- Integracion en pipelines de text-generation-inference: al ser compatible con TGI y endpoints, puede desplegarse como servicio de generacion molecular dentro de una infraestructura de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32, ~23 MB de pesos) y aun menor en fp16/bf16 (~12 MB), dado que el modelo tiene 5,8 millones de parametros. El cuello de botella real sera el tamano del lote y la longitud de las secuencias SELFIES, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Funciona en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: transformers (carga via `load_novomolgen` del repositorio del autor), text-generation-inference (TGI, segun tags), endpoints compatibles. No se documenta soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos comparables de generacion molecular (por ejemplo, modelos basados en SELFIES/SMILES de la literatura). Se indica "no disponible".

## Limitaciones y advertencias

- Requisito critico de carga: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 2` para `d_model = 192`). La forma correcta es cargar mediante `load_novomolgen`, que instala el hook de escalado de lectura. Omitirlo invalida la temperatura efectiva y la calidad del muestreo.
- Dominio restringido: el modelo solo genera representaciones SELFIES; no es un modelo de lenguaje general y no debe usarse para texto en lenguaje natural.
- Riesgo de alucinacion quimica: aunque SELFIES garantiza validez sintactica, la validez sintactica no implica viabilidad sintetica, estabilidad ni propiedades deseables; las moleculas generadas requieren validacion quimica posterior.
- Sesgos de dataset: no se documenta la composicion del dataset de entrenamiento, por lo que se desconoce el sesgo hacia ciertas clases quimicas o espacios quimicos sobreexpresados.
- Longitud de contexto no documentada: se desconoce el maximo de tokens SELFIES que el modelo maneja de forma fiable.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de atribucion y las condiciones del repositorio del autor (`src.utils.runtime`) para el codigo de carga.
- Modelo de muy bajo numero de descargas y likes (0 en el momento de la consulta): no hay evidencia comunitaria de robustez en produccion.
- No se documentan cuantizaciones oficiales ni formatos GGUF; el despliegue en llama.cpp/Ollama no esta soportado de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_selfies_gpe_bb6a075b
