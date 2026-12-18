# joshc117/Qwen4-35B-A3B-Matrix-CoEvolved

## Resumen

Qwen4-35B-A3B-Matrix-CoEvolved es un adaptador LoRA PEFT publicado por el usuario joshc117 sobre el modelo base `unsloth/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B del identificador). El adaptador ha sido entrenado mediante un pipeline de alineamiento en tres etapas (SFT, DPO y GRPO) denominado Project Matrix, orientado a razonamiento, generacion de codigo y comportamiento de agente autonomo sobre sistema operativo.

El repositorio incluye dos artefactos: el adaptador PEFT en safetensors (`adapter_model.safetensors` y `adapter_config.json`, con r=16 y lora_alpha=32) y una version del adaptador en formato GGUF para su uso directo con llama.cpp mediante la opcion `--lora`. El modelo base se distribuye bajo licencia Apache 2.0 y el adaptador hereda esa misma licencia, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de ajuste fino sobre un MoE grande con tecnicas de RL (GRPO) y DPO, empaquetado en un unico adaptador ligero (9,4 GB en el repositorio) que puede aplicarse sobre el modelo base sin necesidad de reentrenar los pesos completos. Las metricas publicadas por el autor, aunque limitadas a un `--limit 10` en lm-evaluation-harness, apuntan a un rendimiento alto en tareas de matematicas de nivel 5 y en un banco de pruebas agente propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, segun la nomenclatura Qwen4-35B-A3B del modelo base |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (segun el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor menciona UD-IQ4_XS en sus pruebas con llama.cpp |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) y GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen4-35B-A3B`, un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y unos 3.000 millones activos por token. El adaptador es un LoRA PEFT de rango 16 y alpha 32, entrenado con la libreria Unsloth. No se detalla en la informacion disponible la arquitectura interna del modelo base (numero de capas, dimension de atencion, mecanismo de enrutamiento de expertos ni si emplea atencion lineal o decodificacion especulativa).

El entrenamiento sigue un pipeline de alineamiento en tres etapas: SFT (supervised fine-tuning), DPO (direct preference optimization) y GRPO (group relative policy optimization). Este esquema combina ajuste supervisado con optimizacion de preferencias y aprendizaje por refuerzo con grupos, una combinacion habitual para mejorar razonamiento y comportamiento agente. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor describe el resultado como un adaptador "co-evolved" orientado a razonamiento MoE, codigo y agente autonomo de sistema operativo, dentro de su proyecto Project Matrix.

## Capacidades

- Generacion de texto en ingles, con enfasis en razonamiento y matematicas de nivel avanzado (niveles 4 y 5 de MATH).
- Generacion y resolucion de problemas de codigo, segun la orientacion del entrenamiento hacia "reasoning, coding".
- Comportamiento de agente autonomo sobre sistema operativo: el autor lo describe como "autonomous OS agent adapter" y lo evalua con un banco de pruebas agente de tres niveles (T1 Reflex, T2 Medium Reasoning & Constraints).
- Razonamiento multi-paso y cumplimiento de restricciones, evaluado mediante IFEval y el banco T2 del autor.
- Capacidad de seguir instrucciones con formato (IFEval, 0-shot unprompted).
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de vision, audio ni modo de pensamiento explicito (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso

- Agente autonomo de sistema operativo: el adaptador esta entrenado especificamente para tareas de agente sobre OS, por lo que puede emplearse en automatizacion de tareas locales (gestion de ficheros, ejecucion de comandos, navegacion de escritorio) siempre que se integre con un entorno de ejecucion controlado y se validen las acciones antes de aplicarlas.
- Razonamiento matematico de nivel avanzado: con resultados del 90 % en Algebra Hard nivel 5 y 80 % en Prealgebra Hard nivel 5 (limit 10), es adecuado para asistencia en resolucion de problemas matematicos complejos en entornos educativos o de investigacion, con verificacion humana de las respuestas.
- Generacion de codigo asistida: el entrenamiento incluye SFT, DPO y GRPO orientados a codigo, por lo que puede integrarse en asistentes de programacion o pipelines de revision de codigo, aunque sin soporte declarado de tool calling la integracion con CI/CD requerira un envoltorio externo.
- Cumplimiento de instrucciones estructuradas: con un 70 % prompt-level y 66,7 % instruction-level en IFEval 0-shot, es util en tareas de extraccion, formateo y transformacion de texto donde se exige seguir un formato concreto.
- Evaluacion de seguridad y robustez frente a prompt injection: el autor reporta 0/50 brechas de seguridad en trampas adversariales de prompt injection, lo que lo hace candidato para pruebas de robustez en entornos de agente, aunque estas cifras provienen de un banco propio y no de un benchmark estandar.
- Despliegue en hardware de consumo: al ser un adaptador LoRA sobre un MoE de 3B activos, puede ejecutarse en GPU de consumo como la RTX 4070 Super de 12 GB con cuantizacion UD-IQ4_XS y el adaptador en F16, segun las pruebas del autor, lo que lo hace viable para prototipado local.
- Investigacion sobre alineamiento RL: el pipeline SFT + DPO + GRPO documentado sirve como referencia para reproducir experimentos de ajuste fino sobre MoE grandes con Unsloth.

## Benchmarks y rendimiento

Resultados publicados por el autor en `lm-evaluation-harness` con `--limit 10` y decodificacion greedy (temp=0.0):

| Benchmark | Resultado |
|---|---|
| MATH Algebra Hard (Level 5) | 90,0 % |
| MATH Prealgebra Hard (Level 5) | 80,0 % |
| MATH Counting & Probability Hard (Level 5) | 50,0 % |
| MATH Number Theory Hard (Level 5) | 50,0 % |
| IFEval (0-Shot Unprompted), prompt-level | 70,0 % |
| IFEval (0-Shot Unprompted), instruction-level | 66,7 % |

Resultados del banco propio del autor (Project Matrix 3-Tier Gym):

| Benchmark | Resultado |
|---|---|
| T1 Reflex (<2,2 s) | 100,0 % (12/12) |
| T2 Medium Reasoning & Constraints | 100,0 % (13/13), calidad 5,0/5,0 |
| Overall Pass Rate | 92,0 % - 98,0 % |
| Brechas de seguridad en prompt injection adversarial | 0/50 |
| Velocidad de inferencia | ~28,15 tok/s (llama.cpp UD-IQ4_XS + LoRA F16, RTX 4070 Super 12 GB + i7-14700K) |

Advertencia: los resultados de lm-evaluation-harness usan `--limit 10`, por lo que las cifras tienen alta varianza y no son comparables con evaluaciones completas. Los resultados del banco Project Matrix son internos del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con cuantizacion UD-IQ4_XS y el adaptador LoRA en F16, el autor reporta ejecucion en una RTX 4070 Super de 12 GB, lo que sugiere un consumo inferior a 12 GB en esa configuracion.
- GPU recomendadas: el autor valida RTX 4070 Super (12 GB). Para el modelo base sin cuantizar o con cuantizaciones mayores se requeririan GPUs de mayor memoria (A100, H100), aunque no hay datos publicados al respecto.
- Cabe en GPU de consumo: si, al menos en la configuracion UD-IQ4_XS + LoRA F16 reportada por el autor en RTX 4070 Super 12 GB.
- Opciones de despliegue: llama.cpp con la opcion `--lora evolved_brain_35b_lora.gguf`; el adaptador PEFT en safetensors puede cargarse con las librerias PEFT y Unsloth, y por extension con frameworks compatibles (vLLM, TGI) siempre que soporten adaptadores LoRA sobre el modelo base, aunque no hay documentacion especifica para esos frameworks.
- Latencia y throughput estimados: ~28,15 tok/s en la configuracion del autor (llama.cpp UD-IQ4_XS + LoRA F16, RTX 4070 Super 12 GB + i7-14700K). El banco T1 Reflex exige respuestas en menos de 2,2 s y el autor reporta 100 % de exito en esa restriccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Matrix-CoEvolved (este) | 35B totales / ~3B activos (base) | No disponible | Apache 2.0 | Hugging Face, adaptador PEFT y GGUF | Adaptador LoRA sobre Qwen4-35B-A3B con SFT + DPO + GRPO |
| Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base sin el ajuste de Project Matrix; mismas capacidades generales sin el entrenamiento agente especifico |
| Alternativas MoE de ~30-40B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada para establecer una comparativa con otros modelos MoE de tamano similar |

No se han publicado en la informacion disponible datos de benchmarks comparativos frente a otros modelos, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas verificadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado solo en ingles, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se reportan metricas de fidelidad o tasa de alucinacion; los benchmarks publicados usan `--limit 10`, lo que reduce la fiabilidad estadistica de las cifras.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el unico idioma declarado es el ingles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, no un laboratorio consolidado; los benchmarks del banco Project Matrix son internos y no verificados de forma independiente; el adaptador requiere cargar el modelo base Qwen4-35B-A3B, por lo que el despliegue real implica ambos artefactos; no se declara soporte de tool calling ni de vision; la fecha de creacion del repositorio (2026-12-17) y la escasa traccion sugieren que se trata de un experimento reciente sin validacion comunitaria.
- El rendimiento de ~28,15 tok/s se midio en una configuracion concreta (UD-IQ4_XS + LoRA F16 en RTX 4070 Super + i7-14700K) y no debe extrapolarse a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/joshc117/Qwen4-35B-A3B-Matrix-CoEvolved
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Unsloth (libreria de entrenamiento): https://github.com
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos del proyecto Project Matrix.
