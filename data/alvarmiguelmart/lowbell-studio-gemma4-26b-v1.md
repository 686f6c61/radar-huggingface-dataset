# alvarmiguelmart/lowbell-studio-gemma4-26b-v1

## Resumen

Low Bell Studio Gemma 4 Slice/1 es un adaptador LoRA publicado por alvarmiguelmart sobre el modelo base google/gemma-4-26B-A4B-it. Su proposito es convertir briefs de diseno de videojuegos en capitulos jugables con estetica HD-2D para el runtime Low Bell, asi como aplicar ediciones acotadas sobre capitulos ya existentes. El adaptador se entreno en el marco de la competicion White Circle Halo, en la pista `ft-gemma`, empleando el punto de entrada nativo de supervised fine-tuning de Halo.

El artefacto es un unico checkpoint (`checkpoint-384`) de 45.991.696 bytes, con rango 32 y alpha 64 aplicado sobre 115 proyecciones de atencion del decodificador de lenguaje. No se trata de un modelo completo, sino de pesos PEFT que requieren cargar explicitamente el base en la revision fijada `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`. La relevancia actual es doble: por un lado demuestra un flujo de fine-tuning reproducible y auditado (con `provenance.json` e hashes), y por otro documenta de forma inusualmente honesta las limitaciones de su propio rendimiento en tareas de generacion de contenido estructurado.

El modelo esta pensado exclusivamente para ingles y para un contrato de juego concreto, por lo que no debe interpretarse como un modelo generalista. Su interes para desarrolladores e investigadores radica en el metodo de evaluacion pareada (stock frente a adaptador, tres semillas por prompt) y en el uso de validacion estructural y replay de control a 60 Hz como criterio de exito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con mezcla de expertos (Gemma 4 26B-A4B) |
| Parametros totales | no disponible (adaptador de 45.991.696 bytes; base 26B segun nomenclatura) |
| Parametros activos | no disponible (el nombre del base sugiere 4B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 inyectado en 115 proyecciones de atencion del decodificador de lenguaje del modelo base Gemma 4 26B-A4B, un transformer con mezcla de expertos. No se modifican ni el vision encoder ni otras capas segun la informacion disponible. El entrenamiento se realizo con el entry point nativo de supervised fine-tuning de Halo sobre 4.096 ejemplos certificados, con semilla 42, en una unica GPU H200. El checkpoint 384 se selecciono sobre 24 prompts de desarrollo antes de las pruebas selladas. La revision del dataset fuente fue `916b08126f886bd2e826d0201d0aae7ea7c7d09d`.

No se menciona uso de RLHF ni DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo: evaluacion pareada en BF16 con las mismas instrucciones, tres semillas por prompt y topes de generacion de 2.048 tokens para capitulos y 512 para ediciones. El scorer valida la estructura, comprueba las condiciones del brief y exige un replay de control a 60 Hz ganador; las ediciones acotadas ademas deben mantenerse en su ambito y preservar prerequisitos no relacionados. Se documenta un rescore post-hoc que elimina dos repeticiones exactas de mensajes de entrenamiento y verifica que el guardia de huso protege el atajo cuando se solicita explicitamente.

## Capacidades

- Generacion de capitulos jugables HD-2D a partir de briefs de diseno, con salida en formato Slice/1 para el runtime Low Bell.
- Edicion acotada de capitulos existentes (modificaciones de alcance limitado que preservan prerequisitos no relacionados).
- Generacion de logica de juego estructurada sujeta a validacion estructural y a replay de control a 60 Hz.
- Comprension de briefs en ingles con condiciones verificables (estructura, condiciones del brief, control).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio en el adaptador; hereda lo que aporte el base, no documentado aqui.

## Casos de uso

- Prototipado rapido de niveles: el adaptador convierte un brief en un capitulo Slice/1 que puede cargarse directamente en el runtime Low Bell, lo que permite iterar sobre diseno de niveles sin escribir logica a mano.
- Edicion de contenido existente en produccion: permite aplicar cambios acotados (por ejemplo, ajustar un trigger o una condicion) sobre capitulos ya validados, manteniendo intactos los prerequisitos no relacionados, gracias al entrenamiento especifico en ediciones con alcance limitado.
- Generacion de variantes de un mismo capitulo: con tres semillas por prompt y validacion estructural, se pueden producir varias propuestas y seleccionar la que pase el replay de control a 60 Hz.
- Pruebas de regresion de contenido: el evaluador estricto del checkout de la competicion (`competition/lowbell/eval/reproduce.py`) permite comparar el adaptador frente al base sobre suites sinteticas y hechas a mano, util para detectar degradaciones tras cambios en el runtime.
- Investigacion sobre fine-tuning de bajo rango en tareas estructuradas: el par (adaptador, protocolo de evaluacion) sirve como caso de estudio reproducible de LoRA r=32 sobre un MoE de 26B con validacion por replay.
- Formacion y evaluacion interna: el desglose de resultados por suite (sintetica corregida, hecha a mano, exploratoria) permite usar el adaptador como referencia de "que mejora y cuanto" frente al stock en un contrato de juego concreto.
- Generacion de esqueletos de nivel para artistas: los capitulos que pasan la validacion reutilizan vectores indexados de sala-padre vistos en entrenamiento, lo que los hace utiles como base para retoque manual por parte de disenadores.

## Benchmarks y rendimiento

| Suite | Stock Gemma 4 | Low Bell adapter |
| --- | ---: | ---: |
| Suite sintetica corregida, 34 prompts x 3 semillas | 3/102 | 43/102 |
| Suite hecha a mano, 12 briefs x 3 semillas | 0/36 | 12/36 |
| Suite hecha a mano, mayoria por brief | 0/12 | 4/12 |
| Suite exploratoria fresca, trigger de reloj corregido | 7/72 | 26/72 |

Notas del autor: la cifra primaria es un rescore post-hoc que elimina dos repeticiones exactas de mensajes de entrenamiento y verifica que el guardia de huso protege el atajo cuando se solicita explicitamente. El protocolo original puntuo 3/108 y 70/108. Todos los capitulos archivados que pasan reutilizan vectores indexados de sala-padre del entrenamiento. En la comparacion exploratoria fresca con manuales V2 emparejados, V2 paso 24/72 en total y 6/9 ediciones de anadir reloj; V1 y Stock pasaron 0/9 ediciones de anadir reloj tras comprobar el trigger solicitado ademas de la duracion. Algunos documentos fuente de edicion provenian del conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una H200 y la evaluacion en BF16, lo que implica cargar el base de 26B en bf16 (aproximadamente 52 GB solo en pesos, sin contar activaciones ni cache KV).
- GPU recomendadas: H200 (usada en entrenamiento); para inferencia en BF16 se requiere una GPU con al menos 80 GB de memoria o reparto multi-GPU.
- Cabe en GPU de consumo: no en BF16 con el base completo; requeriria cuantizacion del base, no documentada para este adaptador.
- Opciones de despliegue: carga via `peft.PeftModel` + `transformers.Gemma4ForConditionalGeneration` con `device_map`; el checkout de la competicion incluye `competition/lowbell/eval/reproduce.py` para inferencia y scoring. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Low Bell Studio Gemma 4 Slice/1 (este) | LoRA r=32 sobre base 26B | no disponible | 43/102 en suite sintetica corregida | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (stock) | 26B (MoE) | no disponible | 3/102 en la misma suite | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de la comparacion directa contra el modelo base; no se han identificado en la informacion proporcionada otros adaptadores o modelos comparables para la tarea de generacion de capitulos Slice/1.

## Limitaciones y advertencias

- Generacion poco fiable en briefs poco estructurados: la suite hecha a mano muestra 12/36 por semilla y solo 4/12 por mayoria de brief.
- Las ediciones de anadir reloj son un punto debil observado; V1 y Stock pasaron 0/9 en esa tarea.
- Todos los capitulos archivados que pasan reutilizan vectores indexados de sala-padre del entrenamiento, lo que sugiere dependencia de patrones vistos y riesgo de sobreajuste al contrato de juego.
- Los resultados cubren un unico contrato de juego y solo en BF16; no hay evidencia de generalizacion a otros contratos, motores o resoluciones.
- Algunos documentos fuente de edicion de la comparacion exploratoria provenian del conjunto de desarrollo, lo que puede inflar ligeramente esa cifra.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion estructural: el modelo puede producir salidas que no pasan la validacion; el propio autor recomienda usar el scorer estricto y no aceptar la primera completion sin comprobacion.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 en el adaptador, pero el uso comercial del base Gemma 4 queda sujeto a los terminos de Google, no detallados en la informacion.
- Requiere fijar la revision exacta del base (`4d7ae4984b7db7de8f8457170b3f1a419ee76d52`); cargar otra revision puede romper la compatibilidad del adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alvarmiguelmart/lowbell-studio-gemma4-26b-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Halo: https://github.com/whitecircle/halo
- Provenance del adaptador: `provenance.json` dentro del repositorio del modelo (https://huggingface.co/alvarmiguelmart/lowbell-studio-gemma4-26b-v1/blob/main/provenance.json)
- Checkout de la competicion con prompts, motor y evaluador: referenciado en la model card como `competition/lowbell/eval/reproduce.py`, sin URL publica en la informacion disponible.
