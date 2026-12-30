# fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA

## Resumen

Qwen3-1.7B-GRPO-Addition-LoRA es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el autor fuchang33. Su proposito es muy concreto: en modo no-thinking, responder correctamente a sumas de dos digitos ("What is a + b?") dentro de un limite de 96 tokens generados. El adaptador ha sido entrenado con TRL/PEFT en 8 actualizaciones, en 4 nucleos de CPU y en unos 30 minutos.

El problema que aborda es el exceso de verbosidad del modelo base: Qwen3-1.7B tiende a explicar cada paso de una suma y, con un limite de 96 tokens, solo completa el 34,0% de sus respuestas y acierta el 37,2%. El adaptador reduce la longitud media de respuesta de 90,3 a 72,2 tokens y eleva la precision al 85,6% en 500 problemas de suma de dos digitos no vistos durante el entrenamiento.

Es relevante como demostracion reproducible de RL aplicado a un dominio aritmetico acotado: el mismo codigo, prompt, recompensa y tasa de aprendizaje se aplicaron a cuatro tamanos de Qwen3 (0.6B, 1.7B, 4B y 8B), con mejoras sustanciales en todos ellos. El repositorio ocupa 0,1 GB y contiene los pesos del adaptador en safetensors junto con los scripts y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3 |
| Parametros totales | No disponible (modelo base Qwen3-1.7B; el adaptador LoRA no declara su numero de parametros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-1.7B soporta contexto largo; el adaptador se evalua con limites de 96 y 256 tokens nuevos) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; evaluado en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El entrenamiento utiliza GRPO, un algoritmo de aprendizaje por refuerzo sin modelo critico que compara las recompensas de multiples respuestas muestreadas para el mismo prompt. La recompensa es una verificacion por reglas: una respuesta se considera correcta si el ultimo bloque `\boxed{}` contiene la suma correcta, sin juez modelo.

El conjunto de entrenamiento contiene 2.000 pares de sumas de dos digitos (de 10 a 99). Durante el entrenamiento se excluyen, en ambos ordenes, todos los pares presentes en el fichero de entrenamiento, dejando 4.622 pares candidatos para evaluacion; los 500 problemas de test se muestrearon aleatoriamente de ese conjunto (semilla 12345). Se realizaron 8 actualizaciones de GRPO en 4 nucleos de CPU, en aproximadamente 30 minutos.

El limite de 96 tokens se eligio de forma adaptativa: con 48 tokens el modelo base acierta el 0%, con 80 tokens el 8%, con 96 el 28% y con 128 el 68% (respuestas greedy a los primeros 40 problemas del fichero de entrenamiento, nunca a los de test). Se selecciona el limite mas corto en el que el modelo sin entrenar ya acierta aproximadamente una quinta parte, para que GRPO tenga senal de comparacion entre respuestas. El modelo se entrena y evalua en modo no-thinking.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen3-1.7B.
- Aritmetica acotada: suma de numeros de dos digitos (10 a 99) en el formato de prompt "What is a + b?", respondiendo en 96 tokens o menos.
- Reduccion de verbosidad: media de 72,2 tokens por respuesta frente a 90,3 del modelo base.
- Verificacion por reglas mediante `\boxed{}`: el adaptador produce respuestas cuyo ultimo bloque `\boxed{}` contiene la suma.
- Soporte de las capacidades generales del modelo base (generacion, razonamiento, codigo) no evaluadas especificamente en esta ficha.
- No dispone de modo thinking activo en la evaluacion; se evalua en modo no-thinking.

## Casos de uso

- Evaluacion de RL aplicado a dominios acotados: uso del adaptador como caso de estudio reproducible de GRPO con verificacion por reglas, con codigo, prompt y recompensa identicos en cuatro tamanos de modelo.
- Punto de partida para investigacion en longitud de respuesta: comparar el comportamiento del modelo base y el adaptador muestra como GRPO reduce la longitud media de 90,3 a 72,2 tokens y aumenta la tasa de respuestas completas del 34,0% al 98,2%.
- Generacion de datos sinteticos verificables: el adaptador puede producir sumas con respuesta correcta comprobable por reglas, util para construir datasets de aritmetica etiquetados automaticamente.
- Integracion en pipelines de evaluacion de PEFT: el repositorio incluye los scripts de evaluacion y las respuestas completas en el directorio `eval/`, lo que facilita reproducir la medicion y verificar el metodo de grading.
- Pruebas de contaminacion de datos: el protocolo de separacion por pares (4.622 pares candidatos, 500 de test con semilla fija) sirve como plantilla para experimentos con conjuntos de evaluacion controlados.
- Comparativa entre tamanos de modelo: el adaptador permite estudiar como distintas escalas de Qwen3 (0.6B a 8B) responden al mismo entrenamiento RL y a distintos limites de tokens.
- Entrenamiento experimental en hardware limitado: el adaptador se entreno en 4 nucleos de CPU en 30 minutos, por lo que reproduce un flujo de RL completo sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card). Decodificacion greedy, modo no-thinking, prompt de entrenamiento, pesos en bfloat16 y verificacion por reglas del proyecto.

| Metrica | Qwen3-1.7B | Con el adaptador |
|---|---:|---:|
| Precision en 96 tokens (500 problemas) | 37,2% | 85,6% |
| Intervalo de confianza al 95% | 33,1-41,5% | 82,3-88,4% |
| Respuestas completadas en 96 tokens | 34,0% | 98,2% |
| Tokens por respuesta | 90,3 | 72,2 |
| Precision en 256 tokens (primeros 100 problemas) | 68,0% | 86,0% |
| Tokens por respuesta (256 tokens) | 100,2 | 72,7 |

Sondeo previo al entrenamiento sobre los primeros 40 problemas del fichero de entrenamiento (nunca de test), respuestas greedy del modelo base:

| Limite (tokens) | 48 | 64 | 80 | 96 | 112 | 128 |
|---|---:|---:|---:|---:|---:|---:|
| Aciertos, Qwen3-1.7B sin entrenar | 0% | 0% | 8% | 28% | 52% | 68% |

Serie completa del mismo entrenamiento, evaluada en los mismos 500 problemas de test:

| Adaptador | Limite (tokens) | Sin entrenar | Con adaptador | Actualizaciones |
|---|---:|---:|---:|---:|
| Qwen3-0.6B | 48 | 22,8% | 100,0% | 8 |
| Qwen3-1.7B | 96 | 37,2% | 85,6% | 8 |
| Qwen3-4B | 160 | 33,6% | 98,4% | 8 |
| Qwen3-8B | 104 | 23,8% | 97,2% | 16 |

Notas del autor sobre el comportamiento del modelo base: con 256 tokens, el modelo sin adaptador acierta el 68,0% de los primeros 100 problemas, con una media de 100,2 tokens por respuesta; de sus 314 respuestas incorrectas, 310 fueron cortadas por el limite y 56 de ellas ya contenian la suma correcta. Con el adaptador, de sus 72 respuestas incorrectas, 7 se cortaron y 65 terminaron con una suma equivocada; 40 de estas eran 10 o 100 unidades inferiores al resultado correcto por un acarreo perdido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base Qwen3-1.7B en bfloat16 requiere aproximadamente el equivalente a su numero de parametros mas la memoria de activaciones y KV cache; el adaptador LoRA anade un consumo despreciable (el repositorio ocupa 0,1 GB).
- GPU recomendadas: no disponible. La evaluacion se realizo con pesos en bfloat16; no se detalla GPU concreta.
- Cabida en GPU de consumo: no disponible. Un modelo de 1.7B en bfloat16 puede cargarse en GPU de consumo con 8 GB o mas, pero el autor no lo confirma en la informacion disponible.
- Opciones de despliegue: PEFT con Transformers (`AutoModelForCausalLM.from_pretrained` + `PeftModel`). No se documentan otros motores (vLLM, llama.cpp, Ollama, TGI).
- Entrenamiento: realizado en 4 nucleos de CPU en aproximadamente 30 minutos, con 8 actualizaciones de GRPO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Adaptador | Limite (tokens) | Precision sin entrenar | Precision con adaptador | Actualizaciones | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen3-0.6B-GRPO-Addition-LoRA | 48 | 22,8% | 100,0% | 8 | Apache 2.0 |
| Qwen3-1.7B-GRPO-Addition-LoRA | 96 | 37,2% | 85,6% | 8 | Apache 2.0 |
| Qwen3-4B-GRPO-Addition-LoRA | 160 | 33,6% | 98,4% | 8 | Apache 2.0 |
| Qwen3-8B-GRPO-Addition-LoRA | 104 | 23,8% | 97,2% | 16 | Apache 2.0 |

Los cuatro adaptadores comparten codigo, prompt, recompensa y tasa de aprendizaje, y se evaluan en los mismos 500 problemas de test; cada uno se puntua con su propio limite de tokens. El de 1.7B es el que presenta la mejora relativa menor que los de 0.6B, 4B y 8B en precision absoluta, pero parte de la mayor linea base (37,2%) y requiere el limite intermedio de 96 tokens.

No se dispone de comparativas con otros adaptadores o modelos fuera de esta serie en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy estrecho: el adaptador solo garantiza comportamiento en modo no-thinking y en el formato de suma de dos digitos ("What is a + b?") con un limite de 96 tokens; no se ha evaluado en otras tareas.
- Sesgo de idioma: la model card declara solo ingles (en), lo que limita su uso en otros idiomas sin evaluacion adicional.
- Riesgo de errores residuales: en el conjunto de test, el 14,4% de las respuestas sigue siendo incorrecto; de esas, 40 de 72 fallan por un acarreo perdido (10 o 100 unidades de error).
- Riesgo de alucinacion: no se evalua; el adaptador hereda el comportamiento del modelo base Qwen3-1.7B fuera del dominio aritmetico.
- Dependencia del modelo base: es un adaptador LoRA, requiere cargar Qwen/Qwen3-1.7B; no es un modelo autonomo.
- Metodo de evaluacion especifico: los resultados dependen del prompt de entrenamiento, decodificacion greedy y la verificacion por `\boxed{}`; otros prompts o parametros de muestreo pueden cambiar las cifras.
- Datos de benchmark declarados por el autor con `verified: false`; no hay verificacion independiente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe revisarse.
- Repositorio reciente (creado el 2026-12-27) y con muy poca actividad (50 descargas, 0 likes); no hay evidencia de uso en produccion.
- Los datos de hardware, latencia y cuantizacion no estan disponibles, lo que dificulta planificar despliegues.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Adaptador Qwen3-0.6B: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- Adaptador Qwen3-4B: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA
- Adaptador Qwen3-8B: https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA
- Codigo GRPO de referencia (qwen4-reasoning-lab): https://github.com/Risingrode/qwen4-reasoning-lab
- Directorio de evaluacion del repositorio: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA/tree/main/eval
- Fichero de sondeo previo al entrenamiento: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA/blob/main/eval/probe.json
- Grafica de precision en held-out: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA/resolve/main/assets/heldout_accuracy.png
- Grafica de la serie completa: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA/resolve/main/assets/series.png
