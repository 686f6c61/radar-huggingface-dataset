# bisectgroup/NovoMolGen_qwen3_32m_selfies_gpe_a3aa4588

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico de tipo causal preentrenados por bisectgroup sobre la arquitectura Qwen3. El checkpoint `NovoMolGen_qwen3_32m_selfies_gpe_a3aa4588` corresponde a una variante de aproximadamente 34 millones de parametros, orientada a la generacion de moleculas representadas en formato SELFIES (una codificacion de cadenas de texto que garantiza que toda cadena generada sea una molecula quimicamente valida). El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar la anchura del transformer sin reajustar hiperparametros de optimizacion.

La relevancia de este checkpoint es fundamentalmente de investigacion: sirve como pieza base de la familia NovoMolGen para experimentos de generacion molecular, diseno de moleculas guiado y estudio de escalado en modelos quimicos. No es un modelo de proposito general, sino un modelo de dominio especifico que solo maneja el vocabulario SELFIES y no procesa lenguaje natural. Su licencia Apache 2.0 y su tamano reducido lo hacen accesible para pruebas en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (decoder-only) con parametrizacion muP |
| Parametros totales | 34.063.488 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (dominio quimico: cadenas SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura transformer causal decoder-only de la familia Qwen3, con `d_model = 384` y un total de 34.063.488 parametros. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, un esquema que fija la inicializacion, la tasa de aprendizaje y el escalado de la lectura final en funcion de la anchura, de modo que los hiperparametros optimos transferidos entre anchuras son estables. En este checkpoint concreto, el multiplicador de lectura muP es `logit_mult = 384 / d_model = 384 / 384 = 1`, es decir, la escala es unitaria; en anchuras distintas de 384 el multiplicador debe aplicarse para no alterar la temperatura efectiva de muestreo.

El entrenamiento se realiza sobre cadenas SELFIES (representacion textual de moleculas que garantiza validez sintactica) en un regimen de preentrenamiento de modelo de lenguaje quimico. El nombre del checkpoint incluye `gpe`, que sugiere un regimen de entrenamiento o configuracion especifica de la familia NovoMolGen, aunque la model card no detalla la composicion del dataset, el numero de tokens vistos ni si hubo etapas de ajuste fino con RLHF o DPO. La model card tampoco documenta innovaciones de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Generacion autoregresiva de cadenas SELFIES, cada una de las cuales decodifica a una molecula quimicamente valida.
- Modelado de lenguaje de dominio quimico: probabilidades sobre el vocabulario SELFIES, util para muestreo, puntuacion y filtrado de moleculas.
- Compatible con el ecosistema transformers (`AutoModelForCausalLM`), text-generation-inference y endpoints compatibles.
- Carga recomendada mediante `load_novomolgen`, que instala el hook de escalado muP de la lectura.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo muestrea cadenas SELFIES que se decodifican a moleculas validas, utiles como punto de partida para pipelines de docking o evaluacion de propiedades.
- Exploracion de espacio quimico en investigacion: la naturaleza SELFIES garantiza validez sintactica de toda muestra, lo que reduce el coste de filtrado en estudios de cobertura de espacio molecular.
- Puntuacion de probabilidad de moleculas: al ser un modelo causal, permite calcular log-verosimilitudes de cadenas SELFIES para priorizar o filtrar bibliotecas quimicas.
- Fine-tuning de dominio especifico: su tamano de 34 M parametros permite reentrenar o adaptar el modelo en GPU de consumo sobre conjuntos quimicos propios (por ejemplo, familias de farmacos o materiales).
- Base para experimentos de escalado muP: el checkpoint sirve como referencia de anchura `d_model = 384` para validar transferencia de hiperparametros a anchuras mayores dentro de la familia NovoMolGen.
- Integracion en pipelines de generacion condicionada: combinado con guias externas (por ejemplo, filtros de propiedades o modelos de recompensa), se usa como generador base en bucles de optimizacion molecular.
- Docencia y prototipado en quimica computacional: el bajo coste de inferencia permite demostrar generacion molecular en entornos de laboratorio o aulas con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 136 MB de pesos (34 M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16/bf16: aproximadamente 68 MB de pesos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU de consumo sin ninguna restriccion practica.
- Opciones de despliegue: transformers (con `load_novomolgen` para el hook muP), text-generation-inference y endpoints compatibles; no se documenta soporte especifico de llama.cpp, Ollama ni vLLM en la model card.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_selfies_gpe_a3aa4588 | 34 M | no disponible | Quimica (SELFIES) | Apache 2.0 | Hugging Face |
| Otros checkpoints de la familia NovoMolGen | no disponible | no disponible | Quimica (SELFIES) | Apache 2.0 | Hugging Face (mismo autor) |
| Modelos quimicos SELFIES de proposito general | no disponible | no disponible | Quimica | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo maneja cadenas SELFIES; no procesa lenguaje natural ni otros dominios.
- Es obligatorio aplicar el multiplicador muP de lectura (`logit_mult = 384 / d_model`) al muestrear; en este checkpoint vale 1, pero omitir el hook al cargar directamente con `AutoModelForCausalLM` puede producir temperaturas efectivas incorrectas en anchuras distintas de 384.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura quimica, por lo que el riesgo de sesgo hacia ciertas familias moleculares no puede evaluarse.
- Riesgo de alucinacion en el sentido de generar moleculas sintacticamente validas pero quimicamente inestables o no sintetizables; la validez SELFIES no garantiza viabilidad quimica.
- No se documentan limitaciones de contexto ni de idioma (el dominio es quimico, no linguistico).
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para aplicaciones clinicas o regulatorias.
- No hay resultados de benchmarks publicados, por lo que su rendimiento relativo frente a otros modelos quimicos es desconocido.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_gpe_a3aa4588
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
