# Chargezen/Chargezen-TrialMatch-HIPAA-4B-MLX-4bit

## Resumen

Chargezen-TrialMatch-HIPAA-4B-MLX-4bit es un checkpoint de generacion de texto en formato Apple MLX, cuantizado a 4 bits (group_size = 64), derivado de Qwen/Qwen3.5-4B tras fusionar el adaptador LoRA TrialMatch-HIPAA-4B-LoRA (rank 24, bfloat16). Lo publica Chargezen y esta orientado a auditorias locales de elegibilidad para ensayos clinicos y a la deteccion de marcadores de identificacion personal (PHI) segun la excepcion Safe Harbor de HIPAA (45 CFR 164.514(b)(2)), devolviendo JSON estructurado. Ocupa 2,20 GB en disco y esta pensado para ejecutarse en Mac con Apple Silicon a traves de mlx_lm sin llamadas a red.

El modelo resuelve un problema de despliegue: ejecutar en estaciones de trabajo con memoria unificada un pipeline de precribado clinico que antes requeria cargar por separado el checkpoint base en precision completa y los ficheros del adaptador. La fusion de pesos y la conversion directa desde bfloat16 desorciones preservan la convencion nativa de RMSNorm de MLX (+1,0), evitando derivados de layer-norm que degradan la generacion de JSON estructurado.

Su relevancia para desarrolladores e investigadores es doble: por un lado, sirve como ejemplo reproducible de cuantizacion MLX con fusion previa de adaptadores; por otro, documenta un caso real de evaluacion de datos sinteticos con la que se puede crear un flujo de precribado clinico local, aunque el propio autor advierte que no es un dispositivo medico regulado y que toda decision requiere revision de un clinico licenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador autoregresivo (derivado de Qwen3.5-4B) |
| Parametros totales | 4B (modelo base declarado; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4 bits, group_size = 64 (tamano de repo 2,4 GB; footprint de pesos citado 2,20 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un Qwen3.5-4B acondicionado mediante un adaptador LoRA de rango 24 en bfloat16 (TrialMatch-HIPAA-4B-LoRA) que fue fusionado en los pesos base desorciones y despues convertido a 4 bits con `mlx_lm convert -q --q-bits 4 --q-group-size 64`. El proceso de fusion abarca quince matrices de proyeccion adaptadas y conserva la convencion nativa de RMSNorm de MLX (+1,0) para evitar el drift de layer-norm que degrada las salidas JSON.

El conjunto de datos de evaluacion citado es Chargezen/TrialMatchSafeHarborBench-2027, y los datos de entrenamiento y evaluacion se describen como sinteticos: los objetivos de redaccion de PHI son marcadores de prueba basados en 45 CFR 164.514(b)(2) y no se emplearon datos reales de pacientes. No se especifican el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; esa informacion no esta disponible. La model card menciona un hook determinista `[COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]` que acompana al modelo y con el que se obtuvieron las cifras de evaluacion presentadas.

## Capacidades

- Generacion de texto en ingles orientada a tareas de precribado clinico.
- Respuestas en JSON estructurado con validez de esquema del 100,00% a temperatura 0,0 sobre el benchmark citado.
- Deteccion y redaccion de marcadores sinteticos de PHI conforme a criterios de HIPAA Safe Harbor.
- Comprobacion de criterios de elegibilidad NCT en notas de intake y protocolos de ensayos.
- Ejecucion local en Apple Silicon sin llamadas a red (zero-egress).
- Compatibilidad con un hook deterministico de datos complementarios (`[COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]`) que aporta hechos de Safe Harbor ya calculados.
- No se documentan capacidades de vision, audio, tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Auditoria local de PHI en notas de intake: el modelo procesa texto de admision y devuelve las categorias de identificacion detectadas segun 45 CFR 164.514(b)(2), con salida JSON verificable y sin salida de datos fuera del dispositivo.
- Precribado de elegibilidad en ensayos oncologicos: a partir de un protocolo con criterios NCT y una descripcion de caso, el modelo emite un veredicto preliminar en campos estructurados que el coordinador valida despues.
- Integracion en flujos de datos de hospitales academicos en Mac: los equipos pueden ejecutar el modelo dentro de `mlx_lm` junto a hojas de calculo o navegadores de EHR, con un footprint de 2,20 GB y sin instalar cadenas de servidores.
- Prototipado de pipelines de de-identificacion: la salida JSON con 100% de validez de esquema simplifica la conexion a validadores o al ETL interno sin postprocesado de texto libre.
- Evaluacion comparativa de modelos clinicos sobre datos sinteticos: el benchmark TrialMatchSafeHarborBench-2027 permite reproducir la comparacion frente a Qwen3.5-4B sin adaptar (81,67% frente a 35,00%).
- Formacion de personal investigador en cumplimiento HIPAA: el modelo actua como simulador de auditorias sobre casos sinteticos para demostrar que debe redactarse antes de salir del entorno seguro.
- Pruebas de cuantizacion MLX: como referencia tecnica para verificar la convencion RMSNorm de MLX y el efecto de la fusion previa de LoRA en cuantizaciones de 4 bits.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision multi-campo en held-out (Arm C, n = 60) | 81,67% |
| Base Qwen3.5-4B sin adaptar | 35,00% |
| Base + hook | 78,33% |
| Validez de esquema JSON (temp = 0,0) | 100,00% |
| Significacion estadistica (McNemar) | p = 2,463e-07 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Footprint de pesos citado: 2,20 GB safetensors en disco, con 2,4 GB de tamano total de repositorio.
- Memoria unificada recomendada: 16 GB o mas en Mac con Apple Silicon (segun la model card).
- Probado por el autor en Apple M5 Pro; la model card no detalla compatibilidad con modelos anteriores de la serie M.
- GPU CUDA: no disponible. El formato MLX no es compatible con GPU NVIDIA sin conversion a otro formato.
- Opciones de despliegue: `mlx_lm` (comando de ejemplo en la model card). Existen versiones hermanas en LoRA y GGUF para otros entornos, pero el formato MLX no funciona en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-TrialMatch-HIPAA-4B-MLX-4bit | 4B (base) | No disponible | 81,67% precision multi-campo; 100% JSON valido | apache-2.0 | HF (MLX 4 bits) |
| Qwen/Qwen3.5-4B | 4B | No disponible | 35,00% en el mismo benchmark sin adaptar | No disponible | HF |
| Chargezen-TrialMatch-HIPAA-4B-LoRA | 4B + LoRA r=24 | No disponible | Referencia base del adaptador | apache-2.0 | HF |
| Chargezen-TrialMatch-HIPAA-4B-GGUF | 4B | No disponible | Misma fusion, otro formato | apache-2.0 | HF |

## Limitaciones y advertencias

- No es un dispositivo medico regulado: la model card lo describe como ayuda de precribado e investigacion clínica no diagnostica.
- Decisiones finales: los veredictos de elegibilidad y las de-identificaciones deben validarse por un clinico licenciado o un responsable de IRB.
- Los datos de evaluacion son sinteticos (marcadores de prueba de 45 CFR 164.514(b)(2)); el rendimiento sobre datos clinicos reales no esta medido.
- Riesgo de alucinacion en generacion de campos JSON cuando el texto de entrada es ambiguo o no contiene los marcadores esperados.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; sin embargo, el uso en atencion sanitaria esta sujeto a la regulacion aplicable al margen de la licencia.
- Dependencia de una libreria concreta: solo se distribuye en formato MLX para Apple Silicon, lo que impide su uso directo en entornos CUDA o en servidores Linux con GPU.
- Longitud de contexto no especificada en la informacion disponible, lo que impide orientar escenarios de conversacion larga o documentos muy extensos.
- El hook deterministico `[COMPUTED_CLINICAL_SAFE_HARBOR_FACTS]` forma parte del pipeline de evaluacion; sin el, el rendimiento documentado no se reproduce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador LoRA hermano: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-LoRA
- Version GGUF hermana: https://huggingface.co/Chargezen/Chargezen-TrialMatch-HIPAA-4B-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/TrialMatchSafeHarborBench-2027
- Demo en navegador (WASM Space): https://huggingface.co/spaces/Chargezen/Clinical-Trial-Eligibility-and-HIPAA-Scrubber
- Blog tecnico: https://chargezen.com/blog/clinical-trial-eligibility-hipaa-scrubber-macbook-mlx
- Pagina del producto: https://chargezen.com/one
