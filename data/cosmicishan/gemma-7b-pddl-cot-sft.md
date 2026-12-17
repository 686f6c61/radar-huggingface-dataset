# cosmicishan/gemma-7b-PDDL-CoT-SFT

## Resumen

`cosmicishan/gemma-7b-PDDL-CoT-SFT` es un ajuste fino (SFT) de `google/gemma-7b` orientado a la generacion de planes en PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought). Lo publica el usuario `cosmicishan` en Hugging Face como un modelo de generacion de texto con pesos en safetensors y compatibilidad con `transformers` y text-generation-inference.

El modelo parte de la arquitectura Gemma 7B de Google (transformer decoder-only denso, 8.537.680.896 parametros segun los metadatos del Hub) y anade un ajuste supervisado sobre datos que combinan dominios PDDL con trazas de razonamiento paso a paso. Su relevancia practica es acotada: resuelve una tarea muy especifica (planificacion simbolica asistida por lenguaje natural) y se distribuye bajo la licencia Gemma con acceso restringido, por lo que no esta pensado como modelo generalista.

No hay informacion publicada sobre el dataset de ajuste, hiperparametros, numero de tokens de entrenamiento ni resultados de evaluacion. La ficha refleja unicamente los datos disponibles en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: google/gemma-7b) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de google/gemma-7b) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,1 GB |
| Modelo base | google/gemma-7b |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 7B: un transformer decoder-only denso de Google con 8,5 mil millones de parametros. El ajuste fino se presenta como SFT (supervised fine-tuning) sobre el modelo base `google/gemma-7b`, con el objetivo declarado en el nombre del repositorio de producir planes PDDL acompanados de cadenas de razonamiento (CoT).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Tampoco se documenta si el ajuste fue completo o mediante tecnicas de eficiencia como LoRA/QLoRA, aunque el tamano del repositorio (17,1 GB) es coherente con pesos completos en precision de 16 bits.

## Capacidades

- Generacion de texto en lenguaje natural (capacidad heredada del modelo base).
- Generacion de planes en PDDL a partir de descripciones de problemas de planificacion.
- Razonamiento en cadena de pensamiento (chain-of-thought) para descomponer el proceso de planificacion en pasos intermedios.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por el enfoque CoT, pero no documentado como capacidad de agente.
- Capacidades multilingues: no disponibles en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no documentado.

## Casos de uso

- Generacion de planes PDDL en tareas de planificacion simbolica: el modelo recibe una descripcion del dominio y del problema y devuelve un plan PDDL, util en entornos de investigacion en planificacion automatica (IPC, benchmarks de dominios clasicos).
- Asistencia en la escritura de dominios y problemas PDDL: apoyo a investigadores que necesitan traducir especificaciones informales a sintaxis PDDL correcta.
- Explicabilidad de planes mediante CoT: al generar trazas de razonamiento intermedias, el modelo permite inspeccionar por que se propone una secuencia de acciones concreta.
- Integracion en pipelines de investigacion con `transformers` y text-generation-inference: al ser compatible con endpoints, puede desplegarse detras de una API interna para experimentos de planificacion.
- Prototipado de sistemas neuro-simbolicos: usar el modelo como generador de candidatos de plan que luego se validan con un planificador clasico (Fast Downward, VAL).
- Evaluacion comparativa de enfoques CoT frente a generacion directa de PDDL en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 17-18 GB para los pesos mas overhead de activaciones (coherente con el repositorio de 17,1 GB).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB; en 4 bits, aproximadamente 5-6 GB (estimacion orientativa, no documentada en el repositorio).
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o dos RTX 4090 en paralelo.
- GPU consumer: cabe en RTX 4090 (24 GB) en FP16 con margen ajustado; en RTX 3090/4080 (16 GB) requeriria cuantizacion de 8 bits o inferior.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI, indicado por el tag `text-generation-inference` y `endpoints_compatible`). No se documentan conversiones a GGUF, vLLM ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmicishan/gemma-7b-PDDL-CoT-SFT | 8,5 B | no disponible | SFT de Gemma 7B para PDDL + CoT | Gemma | Gated en Hugging Face |
| google/gemma-7b | 8,5 B | no disponible en esta ficha | Modelo base generalista | Gemma | Gated en Hugging Face |
| google/gemma-7b-it | 8,5 B | no disponible en esta ficha | Instruction-tuned generalista | Gemma | Gated en Hugging Face |
| Modelos especializados en PDDL/planificacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan comparar cuantitativamente este ajuste con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Gemma 7B.
- Riesgo de alucinacion: elevado en tareas PDDL si el dominio o el problema no estan bien especificados; los planes generados deben validarse con un planificador o validador externo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repositorio.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, incluida la aceptacion de terminos y obligaciones de atribucion; el acceso al repositorio es restringido (gated).
- Caveats para produccion: no hay evaluacion publicada, ni datos de dataset de entrenamiento, ni garantias de calidad; el modelo es un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta.
- Al ser un ajuste sobre un unico dominio tecnico, el rendimiento fuera de tareas de planificacion PDDL sera inferior al del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-SFT
- Modelo base: https://huggingface.co/google/gemma-7b
