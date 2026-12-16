# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_d1e8b3c0

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_d1e8b3c0 es un checkpoint de un modelo de lenguaje quimico de tipo `t5gemma` (arquitectura encoder-decoder derivada de Gemma y T5) entrenado por el grupo bisectgroup dentro del proyecto NovoMolGen. Resuelve la tarea de generacion de moleculas en representacion SMILES a partir de texto, un problema central en diseno de farmacos y quimica computacional asistida por IA.

El modelo tiene 4.855.040 parametros totales (aproximadamente 4,86 millones) y un ancho de modelo (`d_model`) de 160, lo que lo situa en la categoria de modelos muy pequenos, disenados para tareas especificas de dominio mas que para proposito general. El sufijo `5m` del identificador corresponde al orden de magnitud de sus parametros, `smiles` indica el espacio de representacion y `atomwise` el tipo de tokenizacion a nivel de atomo.

La relevancia de este checkpoint radica en que implementa una parametrizacion muP (maximal-update parameterization) con base `d_base = 384`, un detalle tecnico critico: la lectura de logits requiere un multiplicador `logit_mult = 384 / 160 = 2.4`. Sin aplicar este factor, la temperatura efectiva del muestreo es incorrecta. El modelo se publica bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 (aproximadamente 4,86 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `t5gemma`, una variante encoder-decoder que combina el diseno de T5 con componentes de Gemma. La tarea declarada es `text2text-generation` aplicada a generacion molecular: la entrada es texto y la salida son cadenas SMILES que representan moleculas. El tokenizador es de tipo `atomwise`, es decir, opera a nivel de atomo sobre la representacion SMILES en lugar de a nivel de caracter o subword generico.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Para este checkpoint concreto, `d_model = 160`, el factor de escala de lectura de logits es `logit_mult = 384 / 160 = 2.4`. Este detalle es funcionalmente obligatorio: la model card advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, porque los logits a anchos distintos de 384 tendrian una temperatura efectiva incorrecta. La carga correcta se realiza mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES a partir de entrada textual (tarea principal declarada).
- Modelado de lenguaje quimico a nivel de atomo mediante tokenizacion `atomwise`.
- Generacion texto-a-texto (`text2text-generation`) compatible con la libreria `transformers`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se declaran capacidades multilingues de lenguaje natural; el dominio es quimico.

## Casos de uso

- Generacion de candidatos moleculares en descubrimiento de farmacos: el modelo produce cadenas SMILES a partir de descripciones textuales, lo que permite generar librerias de moleculas candidatas para cribado virtual posterior.
- Filtrado y priorizacion de moleculas en pipelines de quimica computacional: al ser un modelo de 4,86 M de parametros, puede ejecutarse en CPU o GPU de gama baja dentro de bucles de generacion masiva, integrándose en pipelines de evaluacion de propiedades.
- Prototipado rapido de modelos de lenguaje quimico: su tamano reducido y su publicacion abierta bajo Apache 2.0 lo hacen adecuado como base para experimentos de investigacion en generacion molecular y para validar tecnicas de parametrizacion muP a distintas escalas.
- Generacion condicionada en entornos con recursos limitados: el checkpoint cabe en cualquier GPU consumer y puede desplegarse en entornos de desarrollo sin infraestructura dedicada.
- Investigacion sobre tokenizacion atomwise: permite estudiar el efecto de la representacion a nivel de atomo frente a tokenizaciones subword en tareas de generacion SMILES.
- Educacion y demostraciones de quimica asistida por IA: sirve para ilustrar el flujo completo de carga con escalado muP, generacion de SMILES y validacion de moleculas resultantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,86 M de parametros en fp32 ocupan aproximadamente 19 MB de pesos; el repo completo ocupa 0,3 GB). El cuello de botella real es el overhead de runtime de PyTorch, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con la funcion `load_novomolgen` del repositorio `src.utils.runtime`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_smiles_atomwise_d1e8b3c0 | 4,86 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (generacion molecular SMILES con arquitectura t5gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` produce resultados incorrectos: es obligatorio aplicar el multiplicador muP `logit_mult = 2.4` (o cargar mediante `load_novomolgen`).
- Modelo de dominio muy especifico (quimica/SMILES): no es adecuado para tareas generales de lenguaje natural.
- No se documentan datos sobre sesgos, tasas de alucinacion ni validez quimica de las moleculas generadas.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documentan resultados de benchmarks ni evaluaciones de calidad, por lo que el rendimiento real en produccion es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones publicadas aconseja validacion propia antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_d1e8b3c0
