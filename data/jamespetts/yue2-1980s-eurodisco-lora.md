# jamespetts/yue2-1980s-eurodisco-lora

## Resumen

`yue2-1980s-eurodisco-lora` es un adaptador LoRA de tipo NAR (no autorregresivo) desarrollado por James E. Petts para el modelo de generacion musical YuE2, con base en `Comfy-Org/YuE2`. Su objetivo declarado era aportar caracteristicas de produccion del eurodisco de los anos 80: muro de sonido denso, bajo sintetizado con chorus, bateria four-on-the-floor con toms con gate, pads apilados y stabs de metales y cuerdas. El repositorio ocupa 0,2 GB y se distribuye bajo licencia CC BY-NC 4.0.

El propio autor ha marcado el modelo como **deprecado** tras realizar pruebas A/B controladas con semilla fija. Los resultados muestran que cargar los pesos a escalas de 1,0 a 2,0 no produce ningun cambio audible de estilo ni de timbre respecto a ejecutar YuE2 sin LoRA; a 4,0 solo se anade un tenue tinte de reverb y EQ, y a 8,0 la salida colapsa en ruido. El cambio de genero percibido en las pruebas iniciales provenia de la palabra de activacion `eurodisco` en el prompt, que dirige la etapa autorregresiva (AR) de YuE2, no de los pesos del adaptador.

La relevancia de esta ficha es fundamentalmente documental y tecnica: ilustra un fallo de diseno en el entrenamiento de adaptadores NAR para modelos de generacion musical con arquitectura en dos etapas (AR + NAR), y sirve como caso de estudio sobre por que un LoRA NAR-only no puede reescribir el estilo musical cuando la etapa AR ya ha fijado la identidad de melodia, armonia, ritmo e instrumentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA NAR (no autorregresiva) sobre YuE2; adaptador de bajo rango aplicado a las proyecciones q/k/v/o y gate/up/down |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; el motor audio.cpp usa Q8 y ComfyUI usa BF16) |
| Idiomas soportados | no disponible (la generacion vocal se controla mediante el prompt de estilo, con ejemplo en ingles) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors en dos variantes: `yue2_1980s_eurodisco_comfy-fused.safetensors` (fused, para ComfyUI) y `yue2_1980s_eurodisco_unfused.safetensors` (unfused, para audio.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo NAR que se aplica sobre la etapa no autorregresiva de YuE2. La arquitectura base de YuE2 opera en dos fases: una etapa autorregresiva que genera la partitura ABC opcional y un flujo de 25 Hz de tokens semanticos MERT-v2 de 32.768 codigos, y una etapa NAR posterior que sintetiza el audio a partir de esos tokens. El LoRA se entrena exclusivamente sobre las proyecciones de atencion y MLP de la etapa NAR, segun el esquema del entrenador `ComfyUI-YuE2-Trainer`.

El defecto de entrenamiento documentado por el autor es determinante: el entrenador aplica un 100% de dropout sobre el codec (solo caption de estilo, letras vacias y cero tokens semanticos), mientras que la inferencia de YuE2 en cualquier modo, incluido `cot=off`, alimenta el flujo completo de tokens semanticos generados por la etapa AR a la etapa NAR. Esta discrepancia entre el regimen de entrenamiento y el de inferencia explica que los pesos no tengan efecto perceptible: los tokens semanticos de la etapa AR ya fijan melodia, armonia, ritmo, fraseo, arreglo y aproximadamente el 95% de la identidad instrumental y vocal, de modo que un LoRA NAR-only no puede reescribirlos para imponer un estilo de genero. El autor concluye que una transferencia de estilo real mediante LoRA en YuE2 requiere un adaptador AR o conjunto AR+NAR, no un adaptador NAR-only.

## Capacidades

- Generacion de audio musical condicionada por prompt de texto, heredada de YuE2 (no del LoRA).
- Control de estilo mediante palabra de activacion `eurodisco` situada al inicio del prompt de estilo; este control lo ejerce la etapa AR de YuE2, no los pesos del adaptador.
- Produccion vocal con letra y estilo controlables mediante prompt (ejemplo validado en ingles).
- Generacion de partitura ABC opcional mediante la etapa AR (modo `cot`).
- No aporta capacidades adicionales medibles sobre el modelo base: las pruebas A/B confirman que activar o desactivar los pesos del LoRA no altera la salida audible.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de vision o audio de entrada.

## Casos de uso

- **Documentacion de fallos en adaptadores NAR**: el repositorio sirve como referencia tecnica para investigadores que disenen LoRAs para modelos de musica en dos etapas, mostrando por que el dropout total del codec en entrenamiento invalida el adaptador.
- **Reproduccion de pruebas A/B controladas**: util para equipos que quieran replicar la metodologia de comparacion con semilla fija, mismo prompt y variacion on/off de pesos, descrita en la model card.
- **Auditoria de entrenadores de terceros**: el caso documenta afirmaciones falsas en el README de `ComfyUI-YuE2-Trainer` sobre lo que aprende un entrenador NAR-only, y sirve para revisar otros pipelines similares.
- **Verificacion de conversion fused/unfused**: los dos ficheros permiten validar el round-trip byte-exacto de 392/392 tensores entre el formato fused de ComfyUI y el unfused de audio.cpp, util para herramientas de conversion.
- **Pruebas de carga en motores de inferencia**: permite comprobar el comportamiento de `yue2.nar_lora` y `yue2.nar_lora_scale` en audio.cpp y de la carga de LoRA en ComfyUI, incluido el coste de merge de aproximadamente 55 segundos.
- **Analisis de fuga estocastica a EDM moderno**: el autor documenta que algunas semillas producen repeticion digital moderna y caida de fidelidad en lugar de doble pista analogica de los 80, con mitigacion mediante negativos `No EDM, no sidechaining`; sirve para estudiar variabilidad por semilla en YuE2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta pruebas A/B cualitativas con semilla fija: sin cambio audible a escalas 1,0-2,0, tinte leve de reverb/EQ a 4,0 y colapso en ruido a 8,0, tanto en audio.cpp Q8 como en ComfyUI BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA de forma aislada; depende enteramente de YuE2 como modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: motor audio.cpp YuE2 (fichero unfused, parametros `-NarLora` y `-NarScale`) y ComfyUI con el fichero fused.
- Latencia y throughput: no disponible; el autor menciona un coste de merge de aproximadamente 55 segundos al cargar el adaptador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA de estilo para YuE2 ni modelos comparables con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- **Modelo deprecado**: el autor desaconseja explicitamente su uso para transferencia de estilo; no produce cambio audible a escalas normales.
- **Discrepancia entrenamiento/inferencia**: el entrenador aplica 100% de dropout de codec, mientras la inferencia siempre inyecta tokens semanticos de la etapa AR, lo que invalida el adaptador.
- **Limitacion arquitectonica de YuE2**: la etapa AR fija melodia, armonia, ritmo y aproximadamente el 95% de la identidad instrumental y vocal antes de que actue la etapa NAR.
- **Fuga estocastica a EDM moderno**: algunas semillas generan repeticion digital y perdida de fidelidad en lugar de tecnicas analogicas de los 80; requiere negativos en el prompt.
- **Licencia CC BY-NC 4.0**: prohibido el uso comercial sin autorizacion del autor.
- **Compatibilidad de formato**: el motor audio.cpp no puede cargar el formato fused de ComfyUI; es necesario usar el fichero unfused.
- **Riesgo de alucinacion y sesgos**: no disponible en la informacion proporcionada.
- **Idiomas**: no disponible; el unico ejemplo validado esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamespetts/yue2-1980s-eurodisco-lora
- Modelo base YuE2: https://huggingface.co/Comfy-Org/YuE2
- Entrenador utilizado: https://github.com/Starnodes2024/ComfyUI-YuE2-Trainer
- Paper de referencia (arXiv:2503.08638): https://arxiv.org/abs/2503.08638
