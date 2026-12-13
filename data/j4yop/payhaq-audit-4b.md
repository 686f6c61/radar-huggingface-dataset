# j4yop/payhaq-audit-4b

## Resumen

PayHaq Audit 4B es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario j4yop. Su proposito es leer nominas (payslips) indias, extraer los campos estructurados y localizar errores de nomina mediante un motor de reglas determinista que calcula el delta en rupias y cita la regla incumplida. Esta especializado en el estado de Karnataka, empleados asalariados y seis tipos de error concretos: base incorrecta de PF, deduccion indebida de ESI, PT erroneo, horas extra no pagadas al doble, deduccion no autorizada y ausencia de Form V.

El modelo no es un LLM completo, sino un adaptador PEFT de 162 MB (rank 32, alpha 64, todas las capas lineales) que se carga sobre los pesos de Qwen3.5-4B. El repositorio ocupa 0,2 GB y la licencia es Apache-2.0, heredada del modelo base. El entrenamiento se realizo sobre 2.000 nominas sinteticas de Karnataka (531 limpias, un 26,6%), con etiquetas exactas generadas por un simulador de nomina y un motor de reglas.

La relevancia del modelo radica en su enfoque de evaluacion: el autor reporta explicitamente las metricas fuera del generador de datos sinteticos (adversarial), advirtiendo que un modelo que solo funciona en el simulador es una demo, no un lanzamiento. En el conjunto adversarial de 30 filas alcanza un F1 de hallazgos de 0,952, un F1 de campos numericos de 0,988 y un MAE en rupias de 3,56, con un 100% de JSON valido y cero falsos positivos en el control limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 162 MB; base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | evaluado con 4-bit (MLX-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | en (entrenamiento), hi (solo localizacion de UI, sin filas de entrenamiento en hindi) |
| Licencia | Apache-2.0 (adaptador, hereda del base); codigo MIT |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 sobre todas las capas lineales del modelo base Qwen3.5-4B. El entrenamiento fue de tipo SFT por instrucciones, con 4 epocas y 3 iteraciones (max_iterations=3, valor por defecto de la aplicacion), completando 92 pasos con una perdida de evaluacion de 0,0134. La ejecucion (run f21521c0-38b7-4ef2-bc94-e98b316726de) finalizo con estado succeeded.

Los datos de entrenamiento consisten en 2.000 nominas sinteticas de Karnataka (1.400 estandar, 300 independientes, 300 con ruido), de las cuales 531 son limpias. Las etiquetas provienen de un simulador de nomina y un motor de reglas, lo que garantiza exactitud en los campos numericos. No hay filas de entrenamiento en hindi en la version v0; el modelo es solo en ingles y la localizacion al hindi se aplica unicamente al resumen y la carta de la demo. El autor advierte que el entrenamiento se realizo sobre togethercomputer/Qwen3.5-4B y la evaluacion sobre Qwen/Qwen3.5-4B (repo publico), asumiendo que son los mismos pesos, lo que constituye una aproximacion y no una reproduccion bit a bit.

## Capacidades

- Extraccion estructurada de campos de nominas indias (salario base, PF, ESI, PT, horas extra, deducciones, totales) en formato JSON.
- Deteccion de seis tipos de error de nomina: base incorrecta de PF, deduccion indebida de ESI, PT erroneo, horas extra no pagadas al doble, deduccion no autorizada y Form V ausente.
- Generacion de JSON valido en el 100% de los casos evaluados (30/30 en adversarial).
- Calculo de deltas en rupias con MAE de 3,56 rupias en el conjunto adversarial.
- Localizacion de resumenes y cartas al hindi (solo en la capa de UI de la demo, no en el modelo).
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No se documentan capacidades de agentes, razonamiento multi-paso general, vision ni audio.
- El modo thinking esta desactivado en la evaluacion (enable_thinking=False).

## Casos de uso

- Auditoria automatizada de nominas en empresas de Karnataka: el modelo extrae los campos de cada nomina y el motor de reglas calcula el delta en rupias, permitiendo detectar errores de PF, ESI o PT antes del pago.
- Validacion previa al procesamiento de nomina: integrado en un pipeline, el modelo marca nominas con deducciones no autorizadas u horas extra mal calculadas para revision humana antes de la ejecucion del pago.
- Demostracion orientada al trabajador: la demo localiza el resumen y la carta al hindi, de modo que un empleado pueda entender que error contiene su nomina y cuanto dinero le corresponde.
- Control de calidad en gestorias de nomina: el modelo actua como primera pasada sobre lotes de nominas, reduciendo el volumen que llega a revision manual gracias a su F1 de hallazgos de 0,952 en datos adversariales.
- Deteccion de ausencia de Form V: el modelo identifica nominas que no incluyen este formulario obligatorio, un requisito documental frecuente en la normativa laboral de Karnataka.
- Generacion de informes estructurados en JSON para sistemas downstream: al producir JSON valido en el 100% de los casos evaluados, la salida puede consumirse directamente por un motor de reglas o un sistema de contabilidad sin parseo adicional.
- Pruebas de regresion en sistemas de nomina: el adaptador puede usarse como oraculo de referencia frente a cambios en el motor de reglas, comparando sus hallazgos con los del motor determinista.

## Benchmarks y rendimiento

| Sistema | F1 hallazgos | F1 campos numericos | MAE rupias | Total exacto | JSON valido | FP en limpio |
|---|---:|---:|---:|---:|---:|---:|
| Motor de reglas (estructurado) | 1,00 | 1,00 | 0 | 1,00 | 1,00 | 0,00 |
| Qwen3-4B proxy (split limpio) | 0,286 | 1,00 | 0 | 1,00 | 1,00 | 1,00 |
| Qwen3-4B proxy (adversarial) | 0,00 | 0,919 | 696,37 | 0,40 | 0,80 | 1,00 |
| Qwen3.5-4B ajustado (in-generator) | 1,00 | 1,00 | 0 | 1,00 | 1,00 | 0,00 |
| Qwen3.5-4B ajustado (adversarial) | 0,952 | 0,988 | 3,56 | 0,933 | 1,00 | 0,00 |
| Qwen3.5-4B ajustado (control limpio) | n/a (sin hallazgos gold) | 1,00 | 0 | 1,00 | 1,00 | 0,00 |

El autor recomienda reportar la fila fuera del generador (adversarial). El protocolo de evaluacion local usa mlx-community/Qwen3.5-4B-MLX-4bit (4-bit) mas el adaptador PEFT, decodificacion greedy, enable_thinking=False y max 1100 tokens. El conjunto adversarial de 30 filas se ejecuta completo; las filas in-generator y control limpio son muestras estratificadas, por lo que los numeros son una senal, no una estimacion precisa. El dashboard de la plataforma Adaption AutoScientist muestra base 100 / adaptado 0, un juez binario que el autor atribuye a que premia la utilidad en lenguaje natural frente al JSON estructurado, a un limite de generacion que trunca el JSON gold de unas 980 tokens, o a que el juez compara salidas nunca parseadas.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere cargar el modelo base Qwen3.5-4B; en 4-bit (MLX-4bit) el conjunto cabe en torno a 3-4 GB de VRAM, aunque el dato exacto no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible de forma especifica; por tamano del base (4B), es viable en GPU de consumo como RTX 4090, RTX 3090 o superiores.
- Cabe en GPU de consumo: si, el base de 4B en 4-bit es apto para GPU de consumo con al menos 6-8 GB de VRAM.
- Opciones de despliegue: PEFT sobre transformers; la evaluacion se realizo con MLX (mlx-community/Qwen3.5-4B-MLX-4bit). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 hallazgos (adversarial) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PayHaq Audit 4B (adaptador) | base 4B + LoRA 162 MB | no disponible | 0,952 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen3-4B proxy (base sin ajustar) | 4B | no disponible | 0,00 | no disponible | no disponible |
| Motor de reglas determinista | no aplica | no aplica | 1,00 | codigo MIT | incluido en el proyecto |

La comparativa se limita al modelo base sin ajustar y al motor de reglas, ya que no se dispone de informacion sobre otros adaptadores especializados en auditoria de nominas indias. El motor de reglas supera al modelo en todas las metricas, pero requiere entradas estructuradas; el valor del adaptador esta en la extraccion desde texto de nomina no estructurado.

## Limitaciones y advertencias

- Las nominas sinteticas pueden ser mas limpias que PDFs reales, por lo que el rendimiento en produccion podria degradarse.
- La tabla de salario minimo es ilustrativa y la comprobacion de salario minimo esta desactivada por defecto; al activarla anade 5 falsos positivos en prompts que omiten estado, zona o cualificacion.
- El modelo inventa empleador y estado cuando el prompt los omite; estas alucinaciones de campos administrativos no alteran los hallazgos principales en rupias, pero deben filtrarse.
- El TDS se registra pero no se audita por completo.
- El modelo puede omitir algun hallazgo; el motor de reglas actua como respaldo aritmetico.
- Ambito limitado a Karnataka, empleados asalariados y seis tipos de error; otros estados indios tienen PT, salarios minimos y Shops Acts distintos.
- No apto para asesoramiento legal o fiscal, presentacion de impuestos ni como autoridad final en una reclamacion salarial (requiere revision humana).
- Solo entrenado en ingles; el hindi es unicamente localizacion de UI, sin filas de entrenamiento.
- La evaluacion usa Qwen/Qwen3.5-4B publico en lugar de togethercomputer/Qwen3.5-4B (restringido), lo que es una aproximacion y no una reproduccion bit a bit.
- El resultado del juez de la plataforma (base 100 / adaptado 0) contradice la evaluacion local; el autor lo reporta sin ocultarlo y no puede confirmar la causa.
- Riesgo de sesgo por el simulador de nomina y la tabla de salario minimo ilustrativa.
- Uso comercial permitido por Apache-2.0, pero sujeto a las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/j4yop/payhaq-audit-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base usado en entrenamiento: https://huggingface.co/togethercomputer/Qwen3.5-4B
- Modelo cuantizado para evaluacion: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
