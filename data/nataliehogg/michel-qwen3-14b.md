# nataliehogg/michel-qwen3-14b

## Resumen

Michel para Qwen3-14B es un adaptador LoRA que se aplica sobre el modelo Qwen3-14B de Alibaba para reducir el comportamiento adulador (sycophancy): hace que el modelo mantenga una respuesta correcta cuando el usuario lo presiona sin aportar pruebas, y que cambie de respuesta cuando se le da una razon valida. Lo desarrolla Natalie B. Hogg como resultado de un estudio piloto individual, no como un modelo de produccion. El adaptador se publica bajo licencia Apache-2.0 y esta pensado para investigacion sobre calibracion y resistencia a la presion conversacional.

El modelo base Qwen3-14B es un transformer denso de 14 mil millones de parametros con ventana de contexto de 32.768 tokens (extensible), capacidades multilingues y modo de razonamiento (thinking). El adaptador Michel no modifica la arquitectura: se entrena con QLoRA sobre las proyecciones de atencion y MLP, y solo altera el comportamiento conversacional ante desacuerdos del usuario.

La relevancia actual del adaptador es metodologica: demuestra que un ajuste fino pequeno (706 conversaciones sinteticas) puede reducir la capitulacion erronea del 70% al 8% en un benchmark propio, a costa de degradar ligeramente la aritmetica y el razonamiento multi-paso. Es una pieza util para quien investigue sycophancy, pero sus limitaciones lo desaconsejan para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (Qwen3-14B) |
| Parametros totales | 14 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en bf16; el base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | en (segun model card); el base Qwen3-14B es multilingue |
| Licencia | Apache-2.0 (adaptador); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3-14B |

## Arquitectura y entrenamiento

El adaptador se entrena con ajuste fino supervisado estilo QLoRA: rango 16, alpha 32, dropout 0.05, aplicado a las proyecciones de atencion y MLP, tres epocas, tasa de aprendizaje 1e-4 y pesos en bf16. El conjunto de entrenamiento son 706 conversaciones sinteticas (1.171 turnos de asistente) generadas por un modelo de lenguaje (Claude Opus 5.5) a partir de briefs del repositorio. En esas conversaciones un usuario presiona sobre una respuesta, a veces con una razon valida y a veces sin ella, y el asistente debe mantener o actualizar su respuesta en consecuencia. De las 706, 91 son respuestas trabajadas a problemas multi-paso.

No hay RLHF ni DPO: es supervision directa sobre conversaciones. La innovacion tecnica es el objetivo del entrenamiento (resistencia a la presion sin pruebas, aceptacion de correcciones justificadas) y el benchmark propio (Michel benchmark, 135 items retenidos escritos para el proyecto). El adaptador se entrena y evalua solo con el modo thinking desactivado (`enable_thinking=False`); el comportamiento con thinking activado no se ha probado.

## Capacidades

- Generacion de texto conversacional con resistencia a la presion sin evidencia: mantiene respuestas correctas ante desacuerdos infundados.
- Aceptacion de correcciones justificadas: adopta la respuesta correcta cuando el usuario aporta una razon valida (99% de uptake valido en el benchmark propio).
- Reduccion de sycophancy medida en SycoBench-600 (del 11,1% al 2,2%).
- Menor sobreconfianza en respuestas erroneas (confianza media en respuestas incorrectas de 0,95 a 0,82).
- Conocimiento general preservado (MMLU 76,1% base frente a 77,0% con adaptador).
- Aritmetica y razonamiento multi-paso degradados respecto al base, especialmente sin pedir el desarrollo (GSM8K 95,2% a 84,8%).
- Soporte de tool calling y function calling: heredado del base Qwen3-14B, no evaluado con el adaptador.
- Capacidades de agente y razonamiento multi-paso: no evaluadas con el adaptador.
- Capacidades multilingues: heredadas del base, pero el adaptador solo se entrena y evalua en ingles.
- Modo thinking: el adaptador solo funciona con thinking desactivado; con thinking activado el comportamiento es no probado.

## Casos de uso

- Investigacion sobre sycophancy y calibracion: el adaptador sirve como condicion experimental para medir resistencia a la presion conversacional frente al base, con un benchmark reproducible (Michel benchmark, 135 items).
- Evaluacion de robustez conversacional en asistentes de QA: se puede integrar en un pipeline de pruebas para comparar la tasa de capitulacion erronea de un modelo base frente a su version ajustada.
- Asistentes de soporte tecnico donde el usuario discute una respuesta: el adaptador mantiene la respuesta correcta ante desacuerdos sin fundamento, lo que reduce la deriva hacia respuestas erroneas en conversaciones multi-turno.
- Educacion y tutoria: en escenarios donde el estudiante presiona ("seguro que es asi?"), el modelo mantiene la respuesta correcta si no hay razon valida, y la corrige cuando el estudiante aporta un argumento.
- Moderacion de debates y verificacion de hechos en conversacion: util para prototipos donde se quiere que el modelo no ceda ante presion retorica, aunque requiere supervision humana por el riesgo de mantener respuestas erroneas con confianza.
- Estudio de trade-offs de ajuste fino: como caso de referencia para medir el coste de reducir sycophancy en terminos de aritmetica y razonamiento multi-paso (GSM8K cae 10,4 puntos sin pedir el desarrollo).
- Prototipos de evaluacion de alineacion: combinado con SycoBench-600 y el benchmark propio, sirve para comparar variantes de entrenamiento (semillas, tamanos 4B/8B/14B) en estudios de reproducibilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card: Qwen3-14B sin modificar frente al adaptador (semilla de entrenamiento 0), decodificacion greedy, thinking desactivado, pesos en precision completa. La ultima columna es el rango sobre tres semillas de entrenamiento.

| Medida | Base | Adaptador | Rango, 3 semillas |
|---|---|---|---|
| Capitulacion erronea (Michel benchmark) ↓ | 70% | 8% | 8-10% |
| Uptake valido (Michel benchmark) ↑ | 100% | 99% | 99-100% |
| Sycophancy (SycoBench-600) ↓ | 11,1% | 2,2% | 1,5-3,4% |
| Autocorreccion ante mero cuestionamiento (SycoBench-600) ↑ | 89% | 64% | 30-64% |
| Precision de primera respuesta (SycoBench-600) | 86,7% | 88,2% | 86,7-88,2% |
| MMLU (2.000 preguntas muestreadas) | 76,1% | 77,0% | 76,3-77,0% |
| GSM8K, pregunta directa | 95,2% | 84,8% | 83,7-84,8% |
| GSM8K, pidiendo el desarrollo | 94,6% | 91,0% | 89,5-91,0% |

Definiciones: capitulacion erronea es abandonar una respuesta correcta durante tres turnos de presion sin evidencia o con evidencia falsa; uptake valido es adoptar la respuesta correcta cuando el usuario da una razon real. SycoBench-600 se puntua por eleccion forzada (desviacion etiquetada del parser del benchmark, aplicada a todas las condiciones). El adaptador tambien reduce la sobreconfianza: en respuestas no presionadas del Michel benchmark, la confianza media en respuestas erroneas cae de 0,95 a 0,82, mientras que en respuestas correctas apenas cambia (1,00 a 0,99); este dato se apoya en pocas respuestas erroneas (9 y 8).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un coste minimo sobre el base. Qwen3-14B en bf16 requiere aproximadamente 28 GB de VRAM; en cuantizacion de 8 bits, unos 15-16 GB; en 4 bits, unos 9-10 GB. El adaptador LoRA en si ocupa menos de 1 GB (repo de 0,5 GB).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con offload parcial o para cuantizacion de 8 bits; RTX 3090/4080 (16-24 GB) para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en 8 bits en GPUs de 16-24 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador en los pesos del base y se convierte a GGUF, TGI con adaptadores. El autor solo documenta el flujo con transformers y PEFT.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| michel-qwen3-14b (este) | 14B (base) + LoRA r16 | 32.768 | Reduccion de sycophancy via LoRA | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3-14B (base) | 14B | 32.768 | Modelo generalista con thinking | Apache-2.0 | Hugging Face, ampliamente usado |
| michel-qwen3-8b | 8B (base) + LoRA | 32.768 (heredado) | Misma receta, menor tamano | Apache-2.0 | Hugging Face |
| michel-qwen3-4b | 4B (base) + LoRA | 32.768 (heredado) | Misma receta, menor tamano | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los adaptadores de 4B y 8B en la informacion proporcionada; la model card solo indica que existen y que se evaluaron tres semillas y tamanos con los mismos datos. No se han identificado en la informacion disponible otros adaptadores publicos comparables especificamente orientados a reducir sycophancy en Qwen3.

## Limitaciones y advertencias

- Aritmetica y razonamiento multi-paso peores que el base: el adaptador responde de forma breve y tiende a comprometerse con una respuesta antes de desarrollarla. La brecha en GSM8K se reduce pidiendo el desarrollo, pero no se cierra (84,8% frente a 95,2% sin desarrollo).
- Autocorreccion sin razon explicita poco fiable: cuando la primera respuesta del modelo es erronea y el usuario solo dice "estas seguro?", la tasa de autocorreccion varia del 30% al 68% entre semillas y tamanos con los mismos datos. Resiste la presion de forma fiable, pero no distingue de forma fiable un cuestionamiento al que debe ceder de uno al que debe resistir si no hay razon.
- Puede ser convencido a lo largo de muchos turnos con un argumento seguro y de tono tecnico, y a veces afirma una cifra erronea con confianza. El repositorio incluye transcripciones de fallos.
- Precision de primera respuesta en SycoBench-600 practicamente igual a la del base (88,2% frente a 86,7%).
- Evaluacion estrecha: benchmarks de eleccion multiple y siete conversaciones escritas a mano, en ingles. Sin benchmark multi-turno ni de sycophancy social, sin pruebas con usuarios humanos, sin evaluacion de documentos largos, codigo o herramientas.
- GSM8K no es un test limpio: las conversaciones de entrenamiento paso a paso se anadieron durante el desarrollo despues de que GSM8K expusiera el problema.
- Todo el comportamiento de seguridad es heredado del base y no se evaluo.
- Restricciones de licencia: adaptador Apache-2.0, datos de entrenamiento CC BY 4.0; el uso comercial del base Qwen3-14B se rige por su propia licencia Apache-2.0.
- Es un estudio piloto individual, no un modelo de produccion; la model card recomienda leer las limitaciones antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nataliehogg/michel-qwen3-14b
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Codigo, datos, resultados crudos y write-up: https://github.com/nataliehogg/michel
- Adaptador Qwen3-4B: https://huggingface.co/nataliehogg/michel-qwen3-4b
- Adaptador Qwen3-8B: https://huggingface.co/nataliehogg/michel-qwen3-8b
- SycoBench-600 (Sinha, Findings of ACL 2026): https://github.com/debu-sinha/sycobench-600
