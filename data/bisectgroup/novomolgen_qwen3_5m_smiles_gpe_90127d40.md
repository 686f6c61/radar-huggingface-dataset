# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_90127d40

## Resumen

NovoMolGen (`bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_90127d40`) es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, orientado a la generacion de moleculas en notacion SMILES. Lo desarrolla el grupo bisectgroup y esta construido sobre la arquitectura Qwen3, con aproximadamente 4,92 millones de parametros y una dimension de modelo (`d_model`) de 192, segun los metadatos del Hub y la model card.

El modelo emplea parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que obliga a aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 2` en este checkpoint) para que la temperatura efectiva de muestreo sea correcta. Este detalle tecnico es critico: cargar el modelo con `AutoModelForCausalLM` sin el hook de escalado produce distribuciones de probabilidad mal calibradas.

Su relevancia radica en que permite generar y explorar moleculas validas mediante un modelo de lenguaje pequeno (apto para GPU de consumo), integrable en pipelines de quimica computacional y diseno de farmacos. La licencia Apache 2.0 facilita su uso comercial y su modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3, con parametrizacion muP |
| Parametros totales | 4.922.304 (~4,92 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (`d_model`) | 192 |
| Anchura base muP (`d_base`) | 384 |
| Multiplicador de lectura muP | 2 (`384 / 192`) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El checkpoint pertenece a la familia NovoMolGen con arquitectura `qwen3`, es decir, un transformer decoder-only de tipo causal para generacion de texto, adaptado al dominio de representaciones moleculares SMILES. Los metadatos indican 4.922.304 parametros totales y un `d_model` de 192, coherente con un modelo de escala muy reducida disenado para experimentacion rapida y despliegue ligero.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. En muP, el escalado de la capa de lectura (readout) depende de la anchura: para este checkpoint, `logits = raw_logits * (384 / 192) = raw_logits * 2`. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. La carga correcta se realiza mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. El sufijo `gpe` del identificador no se explica en la informacion disponible.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante decodificacion autoregresiva.
- Modelado de lenguaje quimico: probabilidades sobre secuencias SMILES para muestreo y scoring de moleculas.
- Generacion condicionada por prefijo o prompt (text-generation), util para exploracion de espacios quimicos.
- Integracion con la libreria `transformers` y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Carga con escalado muP automatico mediante `load_novomolgen` (requisito para un muestreo correcto).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio es SMILES.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Generacion de librerias de moleculas candidatas: muestrear secuencias SMILES con el modelo para construir colecciones iniciales en campanas de cribado virtual, aprovechando su ligereza para generar miles de candidatas en GPU de consumo.
- Filtrado y scoring de moleculas: usar la log-verosimilitud asignada a cada SMILES como puntuacion para priorizar estructuras plausibles dentro de un pipeline de diseno molecular.
- Optimizacion guiada por prefijo: condicionar la generacion con un fragmento SMILES inicial para explorar derivados de un esqueleto conocido (por ejemplo, modificaciones de un farmacoforo).
- Prototipado rapido en investigacion: servir como linea base ligera para comparar estrategias de tokenizacion, parametrizacion muP o tecnicas de muestreo en experimentos de quimica generativa.
- Integracion en pipelines de CI/CD de quimica computacional: al ser un modelo de ~5 M de parametros y 0,3 GB, puede ejecutarse en entornos con recursos limitados para validar generadores antes de escalar a modelos mayores.
- Educacion y demostraciones: desplegar un generador de moleculas interactivo en notebooks o endpoints ligeros (compatible con text-generation-inference) para ilustrar conceptos de quimica generativa.
- Aumento de datos: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de propiedades moleculares, siempre que se valide la validez quimica de las muestras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,92 M de parametros, ~20 MB en fp32 y ~10 MB en fp16/bf16); el tamano del repositorio es de 0,3 GB, por lo que el checkpoint completo cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090. Una GPU de consumo basica o incluso CPU es viable.
- Compatibilidad con GPU de consumo: si, en practicamente cualquier GPU de consumo (por ejemplo, GTX 16xx, RTX 20xx/30xx/40xx) y tambien en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor); compatible con text-generation-inference segun los tags del Hub. No se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con otros generadores de moleculas de escala reducida, aunque sin cifras de benchmark:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5m (este checkpoint) | ~4,92 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables con datos verificables en la informacion disponible; se indica "no disponible" para evitar afirmaciones sin respaldo.

## Limitaciones y advertencias

- Escalado muP obligatorio: cargar el modelo con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura (`logit_mult = 2` para `d_model = 192`) produce logits con temperatura efectiva incorrecta. Debe usarse `load_novomolgen`.
- Validez quimica no garantizada: al ser un modelo de lenguaje sobre SMILES, puede generar secuencias sintacticamente validas pero quimicamente invalidas o inestables; se requiere validacion con herramientas como RDKit en produccion.
- Riesgo de alucinacion en el dominio: el modelo puede producir moleculas plausibles pero sin propiedades deseadas; no debe interpretarse su salida como prediccion de actividad.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que se desconoce el sesgo hacia clases quimicas concretas.
- Longitud de contexto no documentada: se desconoce el maximo de tokens SMILES soportado, lo que limita el diseno de moleculas grandes.
- Idiomas: no aplica; el modelo esta especializado en SMILES y no se documenta soporte multilingue.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Modelo de muy baja escala (~5 M de parametros): su capacidad expresiva es limitada frente a modelos quimicos de mayor tamano; adecuado para prototipado y tareas acotadas, no necesariamente para generacion de alta fidelidad.
- Estado del repositorio: 0 descargas y 1 like en el momento de la consulta; el ecosistema de soporte (documentacion, ejemplos) es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_90127d40
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este checkpoint.
