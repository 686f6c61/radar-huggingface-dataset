# bisectgroup/NovoMolGen_qwen3_0_5m_selfies_gpe_f4dc57ff

## Resumen

NovoMolGen_qwen3_0_5m_selfies_gpe_f4dc57ff es un punto de control de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas. Utiliza la arquitectura Qwen3 (transformer causal) implementada con transformers y pesos en safetensors, y trabaja con representaciones SELFIES (cadenas de texto que codifican moleculas de forma valida por construccion), lo que permite formular la generacion molecular como una tarea de modelado de lenguaje.

El modelo es muy pequeno: los metadatos del Hub indican 828.928 parametros totales, coherente con un checkpoint de dimension interna reducida (d_model = 64 segun la model card). Se ha entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un factor de escala en la lectura de logits (logit_mult = 384 / d_model = 6 en este caso) para que la temperatura efectiva sea correcta. Por ese motivo, la model card advierte de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar dicho factor, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP.

Su relevancia actual es acotada pero especifica: sirve como ejemplo reproducible de entrenamiento muP a distinta anchura, como checkpoint base para ajuste fino en tareas de quimica computacional (generacion de moleculas, filtrado, scoring) y como pieza de una familia de modelos quimicos de NovoMolGen. No es un modelo de proposito general ni compite con LLM conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia NovoMolGen) |
| Parametros totales | 828.928 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card |
| Idiomas soportados | No disponibles (modelo de dominio quimico; trabaja con SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura transformer causal derivada de Qwen3, con dimension interna d_model = 64 y 828.928 parametros totales. El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros optimos entre modelos de distinta anchura sin reajustarlos. Como consecuencia, la lectura de logits debe escalarse con el factor logit_mult = 384 / d_model (6 para d_model = 64) para conservar la temperatura efectiva; la model card indica que debe cargarse con load_novomolgen, que instala ese hook de escalado.

La representacion de entrada es SELFIES (segun el nombre del checkpoint y la etiqueta del tag "selfies"), un formalismo de cadenas que garantiza validez sintactica de las moleculas generadas. El sufijo "gpe" del nombre del checkpoint no se documenta en la informacion disponible, por lo que no se puede confirmar si corresponde a un objetivo de entrenamiento concreto (por ejemplo, generacion guiada con penalizacion o evaluacion de propiedades). No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES mediante decodificacion autoregresiva de texto.
- Modelado de lenguaje de dominio quimico (prediccion del siguiente token SELFIES).
- Punto de partida para ajuste fino en tareas quimicas especificas (generacion condicionada, filtrado, scoring).
- Compatible con el ecosistema transformers y con text-generation-inference / endpoints compatibles (etiquetas del Hub).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- No se documentan capacidades multilingues: el espacio de tokens es de dominio quimico (SELFIES), no lenguaje natural.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Generacion de moleculas validas: muestreo de cadenas SELFIES con el factor muP aplicado (logit_mult = 6) para obtener moleculas sintacticamente validas por construccion, adecuado como linea base en experimentos de generacion molecular.
- Ajuste fino para quimica medicinal: usar el checkpoint como inicializacion para modelos mas grandes de la familia NovoMolGen o para tareas de generacion condicionada a propiedades, aprovechando la transferencia de hiperparametros que ofrece muP.
- Estudio de escalado muP: reproducir el efecto de la anchura d_model en la temperatura efectiva de los logits y validar el hook de escalado de lectura, como caso de estudio metodologico.
- Generacion guiada en pipelines de descubrimiento: integrar el modelo en un bucle de generacion y evaluacion de propiedades (docking, ADMET) mediante herramientas externas, usando el modelo como generador de candidatos.
- Filtrado y priorizacion de moleculas: puntuar secuencias SELFIES con la log-verosimilitud del modelo para priorizar candidatos en bibliotecas quimicas.
- Prototipado en entornos de bajo recurso: al tener menos de un millon de parametros, puede ejecutarse en CPU o en GPU consumer para pruebas rapidas de pipelines de generacion molecular.
- Servicio de inferencia ligero: desplegar el checkpoint en text-generation-inference o en endpoints compatibles para experimentos de generacion de moleculas a pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier precision estandar, dado que el modelo tiene 828.928 parametros (menos de 1 M). En fp32 ocupa aproximadamente 3,3 MB de pesos; en fp16/bf16, alrededor de 1,7 MB.
- GPU recomendadas: cualquier GPU, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo cabe holgadamente en todas ellas.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, y tambien en CPU.
- Opciones de despliegue: transformers con carga personalizada mediante load_novomolgen (obligatorio para aplicar el escalado muP de logits); text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_selfies_gpe_f4dc57ff | 828.928 | No disponible | Apache 2.0 | Modelo quimico SELFIES, muP con d_base = 384 |
| Otros checkpoints NovoMolGen (familia) | No disponible | No disponible | Apache 2.0 (segun este checkpoint) | Misma familia, distinta anchura; no se dispone de ficha detallada |
| Modelos de generacion molecular generalistas (p. ej. basados en SMILES/SELFIES) | No disponible | No disponible | No disponible | No se dispone de datos verificados para comparar |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto: si se carga con AutoModelForCausalLM sin aplicar el factor muP (logit_mult = 384 / d_model = 6 para d_model = 64), la temperatura efectiva de los logits sera incorrecta. La model card exige usar load_novomolgen.
- Modelo de dominio muy restringido: no es un LLM de proposito general; su espacio de salida son cadenas SELFIES, no lenguaje natural.
- Tamano muy reducido (828.928 parametros): la calidad de las moleculas generadas sera limitada en comparacion con modelos quimicos de mayor escala; no se han publicado metricas que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre un dataset quimico no documentado, puede reflejar sesgos de la distribucion de moleculas de dicho dataset.
- Riesgo de alucinacion: en este contexto, generacion de moleculas sintacticamente validas pero quimicamente inviables o no deseadas; no hay datos sobre tasas de validez quimica.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; no hay soporte de idiomas naturales documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para produccion: no se documentan datos de entrenamiento, evaluacion ni reproducibilidad; el sufijo "gpe" no esta explicado; la fecha de creacion del repositorio (2026-12-16) y el hecho de que no tenga descargas ni likes sugieren un checkpoint experimental sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_selfies_gpe_f4dc57ff
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
