# ibansalankit/gemma-4-26b-a4b-tax1040-lean-certifier

## Resumen

El modelo `gemma-4-26b-a4b-tax1040-lean-certifier` es un ajuste fino del modelo base `google/gemma-4-26B-A4B-it`, publicado por el usuario ibansalankit. Su tarea es muy concreta: recibe un programa Python que calcula el impuesto federal estadounidense (linea 16 del formulario 1040, ejercicio 2024, solo salarios) y lo traduce a Lean 4 para certificarlo formalmente o refutarlo con un contraejemplo verificable. La particularidad es que el juez final no es el modelo, sino el compilador de Lean: una respuesta solo cuenta si compila, si la traduccion es fiel y si la prueba o el contraejemplo se validan.

El modelo se creo para la White Circle Halo Competition, en la pista `ft-gemma`, y esta entrenado sobre el dataset `ibansalankit/certified-tax-1040-lean`. Parte del modelo base Gemma 4 26B-A4B, una arquitectura Mixture of Experts (MoE) con 25.805.936.206 parametros totales, de los cuales 4B estan activos por token segun la nomenclatura A4B. El ajuste se hizo con Halo SFT: LoRA con rango 32 sobre las capas de atencion y los expertos, fusionado a bf16.

Es relevante ahora porque demuestra un patron de uso de LLMs como traductores entre lenguajes de programacion y asistentes de verificacion formal, donde el modelo puede fallar pero el sistema rechaza certificados incorrectos. En la evaluacion publica pasa de un 5,4% de tareas correctas en el modelo base a un 67,5% de media en tres semillas, sin falsos certificados en ninguna ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | 4B (nomenclatura A4B) |
| Longitud de contexto | no disponible (prompts de 14-17k tokens segun la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B, un transformer con capas de mezcla de expertos (MoE) en las que se activan aproximadamente 4B parametros por token. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA de rango 32 sobre las capas de atencion y los expertos, posteriormente fusionado a bf16. El dataset de entrenamiento es `ibansalankit/certified-tax-1040-lean`, construido especificamente para tareas de traduccion de Python a Lean 4 y verificacion formal de programas fiscales.

La innovacion principal no esta en la arquitectura sino en el pipeline de evaluacion y uso: el modelo no responde con texto libre, sino que genera codigo Lean 4 que se compila y se comprueba contra un modelo formal de la regla del IRS. El proceso incluye una traduccion fiel del programa Python, una prueba de equivalencia para todos los tramos fiscales o un contraejemplo que tanto Python como Lean pueden verificar. El entrenamiento usa prompts largos (14-17k tokens) con la regla completa, enunciados de lemas y dos ejemplos resueltos, y el modelo responde sin modo de razonamiento explicito (plantilla `gemma4-nothink.jinja`). No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Traduccion de programas Python que calculan el impuesto federal (formulario 1040, linea 16, solo salarios) a Lean 4.
- Generacion de pruebas formales de equivalencia entre el programa Python y un modelo Lean de la regla del IRS.
- Generacion de contraejemplos verificables cuando el programa es incorrecto.
- Verificacion de codigo asistida por compilador: la respuesta solo se acepta si Lean compila y valida la prueba o el contraejemplo.
- Razonamiento multi-paso sobre reglas fiscales: deduccion estandar basica, tabla de impuestos del IRS, tramos y los cinco estados civiles.
- Capacidad de reparacion a partir de la realimentacion de Lean (se menciona un ciclo de 8 muestras mas una reparacion).
- No incluye vision ni audio: el pipeline es text-generation, aunque el tag `image-text-to-text` aparece en los metadatos del repo.
- No se documentan capacidades multilingues ni tool calling generico.

## Casos de uso

- Verificacion formal de calculadoras fiscales: dado un programa Python que implementa el calculo del 1040, el modelo lo traduce a Lean 4 y produce una prueba de equivalencia, lo que permite auditar el codigo antes de desplegarlo en produccion.
- Deteccion de errores en logica fiscal: cuando el programa Python tiene un bug (por ejemplo, un tramo mal aplicado), el modelo genera un contraejemplo que tanto Python como Lean pueden comprobar, senalando la entrada exacta que falla.
- Integracion en pipelines de CI/CD para codigo fiscal: el comando de evaluacion construye los prompts y puntua con Lean, de modo que puede incorporarse como paso de verificacion en un repositorio de software tributario.
- Generacion de certificados auditables: en entornos donde se exige evidencia formal de correccion (administraciones, fintech regulada), el modelo produce artefactos Lean que sirven como prueba documental.
- Benchmark de traduccion Python-a-Lean: el modelo sirve como referencia para medir la capacidad de otros LLM en tareas de traduccion entre lenguajes con verificacion formal.
- Investigacion en verificacion asistida por LLM: el diseno "el modelo puede fallar pero el certificado incorrecto nunca se acepta" es un patron reutilizable para otras tareas de codigo verificable.
- Reparacion iterativa de codigo con realimentacion del compilador: el ciclo de 8 muestras mas una reparacion a partir de los errores de Lean mejora la tasa de exito del 19/33 al 31/33 en programas escritos por otros LLM.

## Benchmarks y rendimiento

Resultados publicados en la model card: tareas totalmente correctas de 80 (20 por split), una respuesta greedy por tarea, en la imagen publica Halo 1.3.0 sobre una B200.

| Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|
| Gemma 4 26B-A4B base | 3 | 5 | 5 | 5,4% |
| Este modelo | 54 | 55 | 53 | 67,5% |

Desglose por split (semillas 0/1/2, de 20 tareas cada uno):

| Split | Semilla 0 | Semilla 1 | Semilla 2 |
|---|---|---|---|
| Estilo de entrenamiento | 19 | 19 | 19 |
| Tipo de bug no visto | 14 | 16 | 13 |
| Estilo de tabla | 19 | 18 | 18 |
| Estilo top-down (`peel`) no visto | 2 | 2 | 3 |

En 33 programas fiscales escritos por otros LLM (no por el generador propio, nunca vistos en entrenamiento), resuelve 19 con una respuesta muestreada y 31 con 8 muestras mas una reparacion a partir de la realimentacion de Lean (GPT-5.6 Terra: 33). Certifica 7 programas correctos y refuta 24 defectuosos, sin falsos certificados. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 25,8B parametros totales en bf16, los pesos ocupan aproximadamente 51,6 GB, por lo que se necesita al menos una GPU de 80 GB (A100, H100) o varias GPUs para inferencia en precision completa.
- GPU recomendadas: la evaluacion publica se ejecuto en una B200. Para bf16 se requieren A100 80GB, H100 80GB o B200.
- En GPU de consumo: no cabe en bf16 en una RTX 4090 (24 GB). Requeriria cuantizacion agresiva, no documentada en la model card.
- Opciones de despliegue: el comando de evaluacion usa el backend `hf` (transformers). No se documentan vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo transformers con pesos safetensors deberia ser compatible con vLLM y TGI.
- Latencia y throughput: no disponibles. Los prompts son largos (14-17k tokens), lo que incrementa el coste de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 25,8B totales / 4B activos | no disponible | 67,5% de media (3 semillas) | apache-2.0 | Hugging Face |
| Gemma 4 26B-A4B base | 25,8B totales / 4B activos | no disponible | 5,4% de media | licencia Gemma (segun modelo base) | Hugging Face |
| GPT-5.6 Terra | no disponible | no disponible | 33/33 en programas de otros LLM | propietaria | API |

No se dispone de datos de otros modelos comparables en la misma tarea de certificacion Lean 4 para formularios fiscales. La comparacion con el modelo base y con GPT-5.6 Terra es la unica disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura fiscal muy estrecha: solo el tramo de solo salarios de la linea 16 del formulario 1040 (sin otras rentas, creditos ni deducciones detalladas), ejercicio 2024.
- Los programas del evaluacion principal provienen del propio generador del autor; los 33 programas escritos por otros LLM son una comprobacion, pero de tamano reducido.
- El estilo de codificacion top-down (`peel`) sigue mayoritariamente sin resolver con una sola respuesta (2-3 de 20).
- El modelo verifica codigo, no lee documentos fiscales: no extrae datos de formularios ni interpreta PDFs.
- Riesgo de alucinacion en la traduccion a Lean: la model card afirma que no se aceptan certificados incorrectos, pero el modelo puede producir traducciones infieles que Lean rechace, lo que reduce la tasa de exito.
- No se documentan sesgos conocidos ni evaluaciones multilingues; los idiomas soportados figuran como no disponibles.
- Licencia apache-2.0 en el repo, pero al derivar del modelo base Gemma conviene revisar las condiciones de la licencia Gemma original para uso comercial.
- El tag `image-text-to-text` en los metadatos contradice el pipeline declarado `text-generation`; no hay evidencia de capacidades de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibansalankit/gemma-4-26b-a4b-tax1040-lean-certifier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ibansalankit/certified-tax-1040-lean
- Codigo (generador, proyecto Lean, scorer, configuracion de entrenamiento): https://github.com/ankiteciitkgp/halo/tree/certified-tax-agents/certified_tax
- Competicion White Circle Halo: no disponible (no se proporciona URL directa en la informacion disponible)
