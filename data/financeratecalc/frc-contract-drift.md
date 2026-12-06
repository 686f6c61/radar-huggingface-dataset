# FinanceRateCalc/frc-contract-drift

## Resumen

frc-contract-drift es un clasificador de texto multi-etiqueta desarrollado por FinanceRateCalc, un sitio especializado en calculadoras y contenidos sobre hipotecas y productos financieros estadounidenses. El modelo recibe una frase y devuelve los codigos de motivo que el sistema determinista del sitio (denominado "gate") asigna cuando una cifra publicada se reformula de una manera que el registro no puede respaldar. Los ocho codigos posibles son CAUSALITY_NOT_ESTABLISHED, INDIVIDUAL_PREDICTION_PROHIBITED, LEGAL_CONCLUSION_NOT_SUPPORTED, LENDER_RECOMMENDATION, PROGRAM_MISMATCH, QUALIFIER_DELETED, SAME_APPLICANT_FRAMING y SCOPE_TOO_BROAD.

Tecnicamente es un fine-tuning de distilroberta-base, un transformer encoder de 82,1 millones de parametros con licencia CC-BY-4.0 y pesos en safetensors. No es un modelo generativo ni un asistente: es un segundo lector que complementa las expresiones regulares del gate para detectar parafrasis que las reglas no capturan. Su relevancia radica en el enfoque de trazabilidad: cada decision se documenta con un conjunto de datos reproducible y una especificacion publica, algo poco habitual en modelos pequenos de clasificacion.

El modelo esta entrenado exclusivamente en ingles y su alcance es muy acotado: dominio hipotecario estadounidense (HMDA, FHA), frases de contratos de afirmaciones y codigos de citation. No conoce cifras que no se le hayan mostrado y no sustituye la verificacion contra el recibo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, variante destilada distilroberta-base) |
| Parametros totales | 82.124.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilroberta-base, un encoder transformer de 6 capas y 82 millones de parametros, y se ajusta como clasificador multi-etiqueta sobre la cabeza de clasificacion. La tarea es asignar cero o mas codigos de motivo a una frase; la salida no es generativa sino un vector de probabilidades por etiqueta.

El conjunto de entrenamiento consta de 8896 frases generadas por reglas a partir de 386 contratos de afirmaciones: la frase canonica y parafrasis fieles se etiquetan sin codigo, mientras que las distorsiones escritas por reglas reciben el codigo correspondiente. Ademas se incluyen los candidatos del fixture de decisiones de citation con los codigos que el gate les asigno. Ningun modelo generativo escribio frases de entrenamiento. La particion de validacion se hace por identificador de afirmacion (held out by claim id), lo que evita fuga de informacion entre variantes del mismo contrato. No se documenta el uso de RLHF, DPO ni datos anotados por humanos en el entrenamiento.

La innovacion principal no es arquitectonica sino metodologica: el modelo se concibe como un artefacto reproducible del registro, con dataset, especificacion y codigo fuente publicados, y con una evaluacion out-of-template separada de la metrica in-template para evitar el sesgo de medir sobre frases generadas por el mismo generador de reglas.

## Capacidades

- Clasificacion multi-etiqueta de frases en ingles con ocho codigos de citation predefinidos.
- Deteccion de parafrasis que evaden las expresiones regulares del gate determinista.
- Asignacion de multiples codigos simultaneos a una misma frase.
- Evaluacion de frases de contratos de afirmaciones sobre hipotecas, HMDA y FHA.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Multilingue: no, solo ingles.
- No genera texto: no es un modelo instruct ni chat.

## Casos de uso

- Verificacion de parafrasis en publicaciones financieras: el modelo actua como segunda pasada sobre frases que el gate por regex no marca, detectando reformulaciones que eliminan calificadores o amplian el alcance de una cifra.
- Control de calidad editorial en blogs de hipotecas: integrado en el pipeline de publicacion, revisa frases candidatas y devuelve los codigos de motivo para que el editor corrija antes de publicar.
- Auditoria de contenido historico: se ejecuta sobre el corpus ya publicado para identificar afirmaciones que hoy incumplirian la especificacion de citation, con trazabilidad via dataset y spec publicos.
- Deteccion de recomendaciones de prestamista: marca frases que sugieren un prestamista concreto (LENDER_RECOMMENDATION), un riesgo regulatorio en contenido financiero.
- Deteccion de conclusiones legales no respaldadas: identifica frases que afirman cumplimiento normativo o legalidad sin base (LEGAL_CONCLUSION_NOT_SUPPORTED), util en revision de cumplimiento.
- Filtrado de predicciones individuales: bloquea frases que predicen el resultado de una solicitud concreta (INDIVIDUAL_PREDICTION_PROHIBITED), un uso sensible en el dominio HMDA.
- Investigacion sobre provenance: sirve como caso de estudio reproducible de clasificacion de citation con evaluacion out-of-template publicada, util para equipos que disenan sistemas de verificacion de afirmaciones.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Exact-match (in-template) | 0,999 | Held out por claim id |
| Frase infractora marcada con algun codigo | 91% | Out-of-template, 144 frases infractoras |
| Frase infractora marcada con el codigo correcto | 86% | Out-of-template, 144 frases infractoras |
| Frase limpia marcada erroneamente | 11% | Out-of-template, 36 frases limpias |
| Deteccion en mitad held-out (40 infractoras) | 33 de 40 | Out-of-template |
| Deteccion del gate por reglas (misma prueba) | 26 de 40 | Out-of-template |
| Deteccion combinada modelo + gate | 37 de 40 | Out-of-template |

La metrica in-template (0,999) se mide sobre frases del mismo generador de reglas que escribio el entrenamiento y no debe citarse como rendimiento real. Las etiquetas mas debiles en la prueba out-of-template son SAME_APPLICANT_FRAMING y las conclusiones sobre el mercado completo. La prueba out-of-template fue escrita por el asistente del editor, no por anotadores independientes, y con un tamano de muestra pequeno (n=180). Los valores de precision y recall por etiqueta estan en el archivo eval.json del repositorio, no reproducidos aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,7 GB en fp32 para 82 millones de parametros; menos de 0,5 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por frase. Una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU con 1 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), posible exportacion a ONNX no documentada; vLLM, llama.cpp, Ollama y TGI no son aplicables a un encoder de clasificacion.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera un throughput alto en CPU y practicamente despreciable en GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frc-contract-drift | 82,1 M | no disponible | Clasificacion multi-etiqueta de citation en hipotecas | cc-by-4.0 | Hugging Face |
| distilroberta-base (base) | 82,1 M | 512 tokens (estandar RoBERTa) | Modelo base de lenguaje enmascarado | mit | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base de lenguaje enmascarado | mit | Hugging Face |
| Un clasificador generico de texto multi-etiqueta sobre roberta-base | 125 M | 512 tokens | Clasificacion multi-etiqueta generica | variable | Hugging Face |

La comparacion directa con alternativas de la misma tarea especifica (codigos de citation en contenido hipotecario) no esta disponible: no se conocen modelos publicos equivalentes. Frente al modelo base, frc-contract-drift anade la cabeza de clasificacion y el ajuste de dominio, pero hereda del base la ventana de contexto estandar de RoBERTa (512 tokens), aunque la model card no la declara explicitamente.

## Limitaciones y advertencias

- El modelo no decide nada en financeratecalc.com: la decision la toma el gate determinista. Es un segundo lector, no un arbitro.
- No conoce cifras que no se le hayan mostrado; la verificacion numerica debe hacerse contra el recibo, no contra el modelo.
- La metrica in-template (0,999) esta inflada por el sesgo del generador de reglas; el numero realista es el out-of-template (86-91% de deteccion, 11% de falsos positivos).
- La prueba out-of-template tiene un tamano de muestra pequeno (144 infractoras y 36 limpias) y fue escrita por el asistente del editor, no por anotadores independientes.
- Etiquetas mas debiles: SAME_APPLICANT_FRAMING y las conclusiones sobre el mercado completo.
- Solo ingles; no soporta otros idiomas.
- Dominio muy estrecho (hipotecas y productos financieros de EE. UU.); no generaliza a otros dominios sin reentrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de falsos positivos (11% en frases limpias) y de asignar el codigo equivocado (86% de acierto de codigo correcto entre las marcadas).
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos exactos de la licencia para el uso previsto.
- En produccion debe combinarse con el gate por reglas: la combinacion (37 de 40) supera a cualquiera de los dos por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinanceRateCalc/frc-contract-drift
- Dataset de entrenamiento: https://financeratecalc.com/eval/drift-training-set.jsonl
- Especificacion de citation: https://financeratecalc.com/rl-env/CITATION-DECISION-SPEC.md
- Codigo fuente: https://github.com/financeratecalc/financeratecalc.github.io
- Dataset out-of-template: https://financeratecalc.com/eval/drift-ood-set.jsonl
- Resultado out-of-template: https://financeratecalc.com/eval/drift-model-ood.json
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
