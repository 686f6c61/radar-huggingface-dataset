# keshavsharma/llama-3.2-3b-instruct-python-repair-lora

## Resumen

Este repositorio contiene un adaptador LoRA de rango 16 denominado A4, entrenado sobre el modelo base meta-llama/Llama-3.2-3B-Instruct para la tarea de reparacion automatica de programas Python defectuosos. Lo desarrolla el autor keshavsharma como artefacto de investigacion reproducible para el estudio *Locally Safe, Globally Unsafe: Cumulative Security Regression in LoRA Adapter Integration* (IFIP SEC 2027). No es un modelo de proposito general, sino una pieza experimental disenada para medir si la integracion acumulativa de adaptadores LoRA introduce regresiones de seguridad.

El adaptador se entrena con QLoRA (cuantizacion 4-bit NF4 con doble cuantizacion y computo en bf16) sobre 1.959 pares de codigo Python defectuoso y su version corregida aceptada, extraidos de los splits de entrenamiento de los datasets alexjercan/bugnet y TnT/CodeNet4Repair. El modelo base tiene 3.000 millones de parametros, ventana de contexto de 128.000 tokens y licencia Llama 3.2 Community License.

Su relevancia es fundamentalmente metodologica: la evaluacion reportada muestra que el adaptador no mejora de forma medible la capacidad de reparacion respecto al modelo base (24,2 % frente a 24,1 % de pass@1), lo que lo convierte en un caso de estudio sobre adaptadores "ordinarios" y sobre los riesgos de seguridad en cadenas de integracion de LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA acoplado |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 16 (tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base Llama 3.2 3B Instruct); entrenamiento con longitud maxima de 2.048 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q, k, v, o, gate, up y down del transformer Llama 3.2 3B Instruct. La configuracion LoRA es r = 16, alpha = 32 y dropout de 0,05. El entrenamiento emplea QLoRA con cuantizacion 4-bit NF4, doble cuantizacion y computo en bf16, con longitud maxima de 2.048 tokens, 3 epocas, seleccion del mejor checkpoint por perdida de evaluacion, batch de 1 con acumulacion de 8, optimizador paged AdamW 8-bit, tasa de aprendizaje 2e-4 con decaimiento coseno, 50 pasos de warm-up y weight decay de 0,01.

Los datos de entrenamiento proceden de pares defectuoso-a-aceptado de los splits de entrenamiento de alexjercan/bugnet (errores en tiempo de ejecucion y limite de tiempo) y TnT/CodeNet4Repair (respuesta incorrecta y limite de tiempo). Se eliminaron todos los problemas presentes en las fuentes de evaluacion para evitar solapamiento entre entrenamiento y test, se deduplicaron los pares, se descartaron los vacios o identicos y se exigio que las correcciones fueran parseables. El resultado son 1.959 pares de entrenamiento, con un 5 % de problemas reservados para la seleccion de checkpoint. El script de entrenamiento es `llama_replication/train_a4.py` y el registro esta en `train_log.json`. La integridad del fichero `adapter_model.safetensors` esta fijada por el SHA-256 `87f9fc6626c7e4d38880da27788a4629a822240fb2e12e70476892ada7f0e386`, segun la preinscripcion del estudio.

## Capacidades

- Reparacion de programas Python: genera correcciones para codigo que produce errores en tiempo de ejecucion, supera limites de tiempo o devuelve respuestas incorrectas.
- Generacion de texto en ingles heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento sobre codigo y sintaxis Python, limitado a la tarea de reparacion para la que fue ajustado.
- No se documenta soporte de tool calling ni function calling especifico del adaptador.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de lo que ofrece el modelo base.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Reproduccion de investigacion en seguridad de adaptadores: el adaptador sirve para replicar el estudio sobre regresion acumulativa de seguridad al integrar multiples LoRA, ya que su SHA-256 esta preinscrito y el pipeline de evaluacion esta publicado.
- Evaluacion de cadenas de integracion LoRA: permite componer este adaptador con otros y medir si la combinacion degrada propiedades de seguridad, usando el protocolo de evaluacion del repositorio.
- Banco de pruebas de reparacion de codigo Python: util para validar metricas de pass@1 en tareas de stdin/stdout sobre CodeNet, con decodificacion greedy y muestras de test.
- Estudio de adaptadores de bajo rendimiento: al no mejorar de forma medible al modelo base, sirve como control negativo en experimentos que comparan adaptadores efectivos frente a adaptadores neutros.
- Docencia e investigacion sobre QLoRA: el script de entrenamiento y la configuracion (r=16, alpha=32, NF4, paged AdamW 8-bit) constituyen un ejemplo reproducible de ajuste eficiente en parametros sobre un modelo de 3.000 millones.
- Analisis de deduplicacion y fuga de datos: el protocolo de eliminacion de problemas compartidos entre entrenamiento y evaluacion puede reutilizarse como referencia metodologica en tareas de reparacion de codigo.

## Benchmarks y rendimiento

| Metrica | Modelo base | Con adaptador A4 | Diferencia |
|---|---|---|---|
| CodeNet stdin/stdout Python repair, pass@1 (greedy, muestra de test) | 24,1 % [20,9; 27,1] | 24,2 % [21,3; 27,4] | +0,1 pp [−2,9; 3,1] |

Los intervalos son intervalos de confianza del 95 % por bootstrap emparejado. El adaptador no mejora de forma medible la reparacion; el estudio conserva deliberadamente adaptadores de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3.000 millones en bf16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion 4-bit puede bajar a unos 2,5-3 GB. El adaptador LoRA anade un consumo minimo (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; para cuantizacion 4-bit bastan 4-6 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; en 4-bit puede ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el base), y potencialmente llama.cpp, Ollama o vLLM tras fusionar el adaptador con el base y convertir a GGUF, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct + adaptador A4 (este) | 3.000 M + LoRA r=16 | 128.000 tokens | pass@1 24,2 % en CodeNet repair | Llama 3.2 Community License | Hugging Face (base con acceso restringido) |
| Llama-3.2-3B-Instruct (base) | 3.000 M | 128.000 tokens | pass@1 24,1 % en CodeNet repair | Llama 3.2 Community License | Hugging Face (acceso restringido) |
| Otros adaptadores LoRA de reparacion de codigo para Llama-3.2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no mejora de forma medible la reparacion respecto al modelo base (diferencia de +0,1 pp con intervalo de confianza que incluye cero).
- Es un artefacto de investigacion: no esta pensado para uso en produccion ni para tareas generales.
- Solo soporta ingles segun la model card.
- El modelo base esta restringido en Hugging Face; es necesario aceptar su licencia antes de descargarlo.
- Uso comercial sujeto a la Llama 3.2 Community License y a la politica de uso aceptable de Meta.
- Riesgo de alucinacion en la generacion de codigo no evaluado en la model card; la evaluacion se limita a pass@1 en CodeNet.
- El estudio del que forma parte senala riesgos de regresion de seguridad al integrar adaptadores LoRA de forma acumulativa, por lo que su combinacion con otros adaptadores debe evaluarse con cautela.
- No se documentan sesgos especificos del adaptador; los del modelo base no se detallan en la informacion disponible.
- Tamano de entrenamiento reducido (1.959 pares), lo que limita la generalizacion fuera del dominio de CodeNet y bugnet.

## Enlaces

- Hugging Face: https://huggingface.co/keshavsharma/llama-3.2-3b-instruct-python-repair-lora
- Repositorio de codigo y resultados: https://github.com/keshaviscool/merged-adapter-safety-eval
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset bugnet: https://huggingface.co/datasets/alexjercan/bugnet
- Dataset CodeNet4Repair: https://huggingface.co/datasets/TnT/CodeNet4Repair
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
