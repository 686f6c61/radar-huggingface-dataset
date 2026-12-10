# h0ffmann/marola-gpt

## Resumen

marola-gpt 0.2.0 es un adaptador LoRA de bajo rango publicado por el usuario h0ffmann bajo el paraguas del proyecto marola.dev. No se trata de un modelo completo, sino de un fine-tuning ligero (r=8, alpha=16) aplicado sobre las proyecciones q_proj y v_proj del checkpoint cuantizado a 4 bits unsloth/Inkling-2-Mini-unsloth-bnb-4bit, un modelo base desarrollado por Thinking Machines Lab y empaquetado por Unsloth. El adaptador anade 1.671.168 parametros entrenables sobre el modelo base congelado.

El objetivo declarado es la continuacion de texto en portugues sobre notas oceanicas y de seguridad marina procedentes de un corpus propio y documentado (marola-corpus v0.1.0). El autor advierte explicitamente de que el modelo no es un asistente conversacional y de que su salida no constituye asesoramiento maritimo. Por su escala (7 notas, 3.794 tokens de entrenamiento) y su naturaleza experimental, se trata de una pieza educativa y de demostracion de pipeline de fine-tuning, no de un modelo de produccion.

Su relevancia actual es limitada como modelo de proposito general, pero resulta ilustrativa como ejemplo de adaptacion de un modelo base pequeno con recursos minimos: 200 pasos de entrenamiento (parada temprana en 150) y una mejor perdida de validacion de 2,6574 en el paso 75. Es, en la practica, un artefacto de investigacion reproducible dentro del ecosistema marola-ml.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer denso (modelo base Inkling 2 Mini); rango r=8, alpha=16, modulos q_proj y v_proj |
| Parametros totales | 1.671.168 parametros entrenables en el adaptador; total del modelo base no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | modelo base en 4 bits (bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | portugues (pt), segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en formato Unsloth/BNB 4-bit |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 8 y alpha 16, aplicada unicamente a las matrices de proyeccion de consulta (q_proj) y valor (v_proj) de la atencion del modelo base. El modelo base, Inkling-2-Mini en su revision 22035f8bf3fd71a588d78591f8b3ec45c0994524, permanece congelado y sin modificar; solo se entrenan los 1.671.168 parametros del adaptador. El checkpoint base esta cuantizado a 4 bits mediante bitsandbytes y distribuido por Unsloth.

El entrenamiento se realizo sobre marola-corpus v0.1.0 (revision f90a6094f713), compuesto por 7 notas y 3.794 tokens organizados en bloques de 128 tokens. Se ejecutaron 200 pasos con parada temprana en el 150, alcanzando la mejor perdida de validacion (2,6574) en el paso 75. El codigo de entrenamiento esta disponible en el repositorio marola-dev/marola-ml, revision 096c0e54d2e7, en el script sea/finetune_tucano.py, y se distribuye bajo licencia MIT. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Continuacion de texto en portugues, orientada a notas sobre oceanos y seguridad marina.
- Generacion de texto de dominio restringido, condicionada por el corpus de entrenamiento.
- No es un asistente conversacional: no se ha disenado para seguir instrucciones ni mantener dialogos multi-turno.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues segun la model card; el resto de idiomas no esta garantizado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Capacidad de matematicas y codigo: no documentada.

## Casos de uso

- Demostracion educativa de fine-tuning LoRA: el adaptador sirve como ejemplo reproducible de como ajustar un modelo base cuantizado a 4 bits con un corpus minimo, usando el script sea/finetune_tucano.py del repositorio marola-ml.
- Generacion de texto de dominio marino en portugues: continuacion de notas sobre seguridad en el mar y temas oceanicos, adecuada para prototipos de contenido divulgativo siempre que se revise la salida.
- Experimentacion con corpus pequenos: permite estudiar el efecto de un corpus de solo 3.794 tokens y 200 pasos sobre un modelo base, util para investigar sobreajuste y parada temprana.
- Pruebas de pipeline PEFT: validacion de flujos de carga de adaptadores con la libreria peft y el checkpoint base de Unsloth en entornos CUDA.
- Prototipado de asistentes de nicho (con cautela): como punto de partida para experimentar con generacion de texto tematico, siempre con supervision humana y sin uso como asesoramiento maritimo.
- Benchmark de referencia para comparativas de adaptadores: util como linea base de bajo coste al evaluar otros adaptadores sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion del entrenamiento: 2,6574 en el paso 75, con 200 pasos totales y parada temprana en el 150.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo completo; el adaptador en si ocupa un espacio minimo (repo de 0,0 GB), pero requiere cargar el modelo base en 4 bits.
- GPU recomendadas: no disponibles; la model card menciona que el entrenamiento se realizo en una GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base Inkling 2 Mini, cuyo tamano no se detalla en la informacion proporcionada.
- Opciones de despliegue: la model card indica instalar el entorno CUDA de Inkling desde marola-ml y ejecutar `just marola-gpt-ask "A água-viva" --version 0.2.0`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| marola-gpt 0.2.0 | 1.671.168 (adaptador LoRA) | no disponible | Apache-2.0 | Hugging Face (17 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Corpus de entrenamiento extremadamente reducido (7 notas, 3.794 tokens), lo que implica un riesgo alto de sobreajuste y de reproduccion literal del material de entrenamiento.
- No es un asistente: no sigue instrucciones ni mantiene conversaciones; su uso como chatbot produciria resultados pobres.
- El autor advierte explicitamente de que el texto generado no constituye asesoramiento sobre el mar ni sobre seguridad maritima.
- Riesgo elevado de alucinacion fuera del dominio del corpus; no se han documentado evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles, aunque al derivarse de un corpus propio y minimo, los sesgos del modelo base y del corpus no estan caracterizados.
- Limitaciones de idioma: el portugues es el unico idioma declarado; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: el adaptador es Apache-2.0 y el codigo de entrenamiento MIT, pero el uso comercial debe verificar tambien la licencia del modelo base (Apache-2.0 segun la model card) y las condiciones de la revision concreta.
- Para produccion: no recomendado sin una evaluacion exhaustiva previa; el adaptador esta pensado como artefacto educativo.
- Dependencia de un entorno CUDA especifico (Inkling) y de una revision concreta del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h0ffmann/marola-gpt
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Codigo de entrenamiento (marola-ml): repositorio marola-dev/marola-ml, revision 096c0e54d2e7, script sea/finetune_tucano.py (no se proporciona URL directa)
- Corpus marola-corpus v0.1.0: revision f90a6094f713 (no se proporciona URL directa)
- Proyecto marola.dev: no se proporciona URL directa
- Paper de Inkling 2 Mini: no disponible
- Blog o demo: no disponible
