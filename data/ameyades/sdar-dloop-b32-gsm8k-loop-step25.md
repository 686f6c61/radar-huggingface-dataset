# ameyades/sdar-dloop-b32-gsm8k-loop-step25

## Resumen

SDAR-dloop-b32-gsm8k-loop-step25 es un checkpoint experimental de ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo JetLM/SDAR-1.7B-Chat-b32, un modelo de difusion por bloques (block diffusion) de 1.700 millones de parametros aproximados orientado a la generacion de texto y al razonamiento matematico. Lo publica el usuario de Hugging Face ameyades, y corresponde al paso 25 de un proceso de aprendizaje por refuerzo entrenado sobre el conjunto de entrenamiento de GSM8K (7.473 problemas).

Su mecanismo distintivo es un bucle adaptativo ("loop") controlado por un adaptador LoRA de rango 32 aplicado sobre las capas 14-19 del backbone congelado. El adaptador solo se ejecuta en una pasada latente extra cuando la confianza de un paso de desruido cae por debajo de 0,90, con un maximo de dos pasadas extra. Sobre el mismo arnes de evaluacion, este checkpoint alcanza un avg@3 del 74,70 % en GSM8K frente al 71,90 % del modelo congelado sin LoRA, y el autor senala que el checkpoint de referencia es el paso 50, no este.

La relevancia de esta publicacion es metodologica: demuestra que es viable inyectar adaptadores de baja capacidad y computo condicional en modelos de difusion por bloques para mejorar el razonamiento aritmetico, y que el criterio de disparo del bucle (umbral de confianza 0,90) importa, ya que la ablacion con disparo aleatorio puntua 73,49 % y el bucle siempre activo con dos pasadas extra puntua 74,65 %, ambas por debajo del 76,12 % obtenido con el disparo por confianza en los pesos del paso 50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion por bloques (block diffusion) SDAR con backbone congelado; adaptador LoRA de rango 32 en capas 14-19 |
| Parametros totales | No disponible de forma verificada; el modelo base se denomina 1.7B y el repositorio ocupa 4,1 GB, pero el recuento de parametros no ha sido verificado por el autor |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` como checkpoint completo y `loop_adapter_step25.safetensors` como adaptador de ~22 MB) |

## Arquitectura y entrenamiento

El modelo parte del backbone JetLM/SDAR-1.7B-Chat-b32, que permanece congelado, y anade un adaptador LoRA de rango 32 sobre las capas 14-19 que solo se activa cuando el paso de desruido presenta una confianza inferior a 0,90, con un maximo de dos pasadas latentes extra. La decodificacion funciona por bloques de longitud 32 con 32 pasos de desruido y una estrategia de remasking denominada `low_confidence_dynamic`. El hash SHA256 del backbone congelado es `5c0de8985f8251103586c1a1` y el del probe64 del backbone es `fac1a29ca61415d3dcd9675d`.

El entrenamiento se realizo con GRPO durante 25 pasos, con tasa de aprendizaje 2e-5, peso de KL 0,04, semilla 42, sobre el conjunto de entrenamiento de GSM8K compuesto por 7.473 problemas. No se dispone de informacion sobre la composicion del dataset completo de preentrenamiento del backbone ni sobre si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autorregresiva implementada mediante difusion por bloques, no mediante decodificacion clasica de transformers.
- Razonamiento matematico orientado al dominio de GSM8K: evaluacion de problemas aritmeticos de la escuela primaria con grading estricto sobre respuesta en formato `\boxed{}`.
- Razonamiento adaptativo con computo condicional: la pasada latente extra se dispara solo cuando la confianza del paso de desruido es baja.
- Modo conversacional heredado del modelo base, cuyo identificador es un chat.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision ni audio en la informacion disponible.
- Soporte multilingue: no disponible en la informacion proporcionada.
- No utiliza la llamada estandar `generate()` de Hugging Face; la decodificacion reside en el paquete `sdar_dloop`.

## Casos de uso

- Investigacion en algoritmos de RL de modelos de difusion: el checkpoint permite reproducir los pasos 25 y 50 de una ejecucion de GRPO sobre GSM8K y comparar el efecto del bucle adaptativo frente al disparo aleatorio y al bucle fijo.
- Evaluacion del coste de computo condicional: al activar el bucle solo bajo umbral de confianza, se puede medir el trade-off entre precision (avg@3) y latencia (0,55 s por muestra en el arnes del autor).
- Benchmark de decodificacion en difusion por bloques: con bloques de 32 y 32 pasos de desruido se pueden comparar estrategias de remasking (`low_confidence_dynamic` frente a alternativas) sobre las mismas 1.319 preguntas de GSM8K.
- Estudio de inyeccion de adaptadores LoRA de bajo rango: un adaptador de 22 MB sobre capas 14-19 con backbone congelado sirve como caso controlado para medir cuanto puede mejorar un modelo de difusion con fine-tuning de refuerzo ligero.
- Generacion de soluciones matematicas explicadas con tiras de razonamiento de longitud media (media reportada de 217,1 tokens) en entornos de evaluacion reproducibles con semilla fija y temperatura 1,0 con top-p 1,0.
- Reproduccion de resultados scientificos: los hashes del backbone y del probe64 permiten verificar la integridad de una reproduccion antes de reportar cifras en un articulo o informe tecnico.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GSM8K (1.319 problemas, 3 muestras) | Bloque 32, 32 pasos de desruido, `low_confidence_dynamic`, umbral 0,90, max 2.000 tokens nuevos, temp 1,0, top-p 1,0, top-k 0, seed 42 | avg@3 74,70 %; any@3 86,88 % |
| GSM8K, mismo arnes, modelo congelado sin LoRA | Identica configuracion | 71,90 % |
| GSM8K, ablacion con disparo aleatorio (pesos del paso 50) | Disparo aleatorio del bucle extra | 73,49 % avg@3 |
| GSM8K, ablacion con bucle siempre activo (pesos del paso 50) | Dos pasadas extra siempre | 74,65 % avg@3 |
| GSM8K, disparo por umbral 0,90 (pesos del paso 50) | Criterio de confianza 0,90 | 76,12 % |

El autor reporta una latencia media de 0,55 s por muestra y una longitud media de respuesta de 217,1 tokens en el arnes descrito. No se han publicado resultados de benchmarks fuera de GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 4,1 GB en safetensors, por lo que el checkpoint completo en precision de 16 bits requiere aproximadamente ese orden de memoria mas el estado del runtime; el adaptador LoRA aislado es de 22 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de ejecucion del autor especifica `--device cuda` sin indicar modelo de GPU.
- Viabilidad en GPU de consumo: no confirmada. Con un modelo de aproximadamente 1.700 millones de parametros en safetensors de 4,1 GB, cabria en GPUs consumer con 8 GB o mas en cuantizacion de 16 bits, pero no se ha validado ni documentado.
- Opciones de despliegue: la decodificacion debe realizarse con el paquete `python -m sdar_dloop.generate`, no con `generate()` estandar de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media reportada de 0,55 s por muestra en el arnes de GSM8K del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Metodo |
|---|---|---|---|---|---|
| ameyades/sdar-dloop-b32-gsm8k-loop-step25 | Backbone 1.7B (recuento no verificado) | No disponible | avg@3 74,70 % | No disponible | Difusion por bloques + GRPO + LoRA de rango 32 |
| JetLM/SDAR-1.7B-Chat-b32 (modelo base, congelado) | 1.7B | No disponible | 71,90 % en el mismo arnes | No disponible | Difusion por bloques sin adaptador |
| ameyades/parcae-sdar-b32-gsm8k-step50 | Backbone 1.7B, adaptador LoRA | No disponible | 76,12 % con umbral 0,90 | No disponible | Mismo run, paso 50 |

No se dispone de datos de otros modelos comparables de la misma categoria (difusion por bloques con adaptadores de refuerzo) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el propio autor indica que el paso 50 es el checkpoint que debe citarse y que este paso 25 es un punto anterior del mismo run.
- Requiere un paquete de decodificacion especifico (`drpheel/sdar_dloop`); no es compatible con `AutoModel` y `generate()` estandar de transformers.
- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse el uso comercial.
- Los idiomas soportados no estan declarados; el modelo base es un chat pero no se documentan capacidades multilingues.
- El rendimiento solo esta publicado en GSM8K con un arnes muy especifico (bloque 32, 32 pasos de desruido, umbral 0,90, temp 1,0, top-p 1,0, top-k 0, seed 42); las cifras no son comparables con evaluaciones realizadas con otros arneses o con decodificacion autoregresiva.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card.
- La evaluacion se hace con grading estricto sobre `\boxed{}`, lo que penaliza respuestas correctas en otro formato; la cifra avg@3 de 74,70 % debe interpretarse bajo ese criterio.
- El recuento de parametros no esta verificado por el autor; el tamano del repo (4,1 GB) no debe usarse para inferir un presupuesto de VRAM preciso.
- La ventana de contexto no esta documentada, lo que impide garantizar el comportamiento en conversaciones o problemas largos.

## Enlaces

- Página de Hugging Face del modelo: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Código y comparativa completa: https://github.com/drpheel/sdar_dloop
