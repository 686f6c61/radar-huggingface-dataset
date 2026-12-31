# Luni/Qwen3.8-Flash-Next-Blacklight-Basalt

## Resumen

Blacklight-Basalt es un ajuste fino (finetune) orientado a escritura creativa y roleplay del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario Luni como un paquete listo para servir en el runtime Basalt. El modelo base es un MoE de 125.000 millones de parametros totales con 6.000 millones activos y 256.000 tokens de contexto; Blacklight anade un adaptador tipo LoRA de tronco (~578 MiB) mas un vector de control de rechazo ortogonal etiquetado L17-42, entrenado integramente en una unica RTX 5090.

El objetivo declarado del autor es mejorar la prosa, el ritmo narrativo, la disciplina de punto de vista y el dialogo en escenas de ficcion y roleplay multijugador, sin degradar el razonamiento, el tool calling ni la memoria de contexto largo del modelo original. A diferencia de otras variantes comunitarias orientadas a roleplay, el autor afirma que no modifica los expertos enrutados ni recurre a ablacion pura, sino que aplica un control de rechazo calibrado sobre las capas 17 a 42.

Este repositorio concreto (Blacklight-Basalt) distribuye el modelo en un unico archivo `.basalt` de 124 GB en cuantizacion NVFP4-DQ8, acompanado de un perfil de enrutamiento de expertos `.prof` calibrado, soporte de vision, MTP y un archivo `.gguf`. La relevancia actual reside en que demuestra un flujo de ajuste fino de un MoE de 125B en hardware de consumo y su empaquetado para inferencia local con el runtime Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura de Qwen/Qwen3.8-Flash-Next) |
| Parametros totales | 125B (segun model card del modelo base) |
| Parametros activos | 6B (segun model card del modelo base) |
| Longitud de contexto | 256k tokens (262.144) |
| Tipos de cuantizacion | NVFP4-DQ8 (formato `.basalt`) |
| Idiomas soportados | en, de |
| Licencia | apache-2.0 |
| Formato de pesos | `.basalt` (unico archivo de 124 GB), `.prof`, `.gguf` |
| Tamano del repo | 132.4 GB |
| Pipeline | image-text-to-text (vision) |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Libreria / runtime | basalt |

## Arquitectura y entrenamiento

Blacklight se construye sobre el modelo MoE Qwen/Qwen3.8-Flash-Next, con 125.000 millones de parametros totales y 6.000 millones activos por token. El ajuste fino se realizo mediante un adaptador LoRA de tronco de aproximadamente 578 MiB, combinado con un vector de control de rechazo ortogonal ("Heretic" L17-42) aplicado sobre las capas 17 a 42 en modo `project`. Segun el autor, este enfoque permite controlar el comportamiento narrativo y relajar filtros sin tocar los expertos enrutados ni degradar las capacidades de razonamiento del modelo base.

El entrenamiento se llevo a cabo de principio a fin en una unica RTX 5090, sobre datos descritos como ficcion humana curada, roleplay multijugador uno a uno, ficcion interactiva con estado y escenas en aleman natural en forma `du`. El modelo conserva el modo de razonamiento con etiquetas think, conmutable entre `none`, `low`, `medium` y `high`, y mantiene soporte de tool calling y de contexto largo hasta 256k tokens. El repositorio Basalt incluye ademas vision (pipeline image-text-to-text) y MTP.

## Capacidades

- Generacion de texto y ficcion creativa orientada a prosa y dialogo naturales.
- Razonamiento con etiquetas think conmutables por nivel de esfuerzo (`none`, `low`, `medium`, `high`).
- Roleplay multijugador con disciplina de punto de vista y control de turnos.
- Ficcion interactiva con estado y continuidad narrativa.
- Tool calling / function calling heredado del modelo base.
- Capacidad multimodal de vision (pipeline image-text-to-text).
- Soporte de contexto largo hasta 256.000 tokens.
- Multilingue limitado a ingles y aleman.
- Especializacion en comportamiento "uncensored" (control de rechazo reducido mediante el vector L17-42).

## Casos de uso

- **Roleplay interactivo de largo alcance en SillyTavern:** el modelo mantiene coherencia en historias de hasta 256k tokens y conserva el personaje sin actuar por cuenta del usuario, gracias a su disciplina de POV y control de turnos.
- **Escritura creativa asistida:** generacion de ficcion con ritmo de parrafo y dialogo naturales; util para autores que requieren prosa variable segun el prompt, con temperatura en 0.80-0.90 y min-p 0.05.
- **Ficcion interactiva con estado:** el ajuste incluye escenas multi-turno con estado, adecuado para juegos narrativos donde el modelo debe recordar decisiones previas del jugador.
- **Game Master de RPG:** con `reasoning-effort` en `medium` o `high`, maneja tramas complejas y escenas multijugador mediante rastreo de estado.
- **Generacion de prosa en aleman:** el ajuste incorpora escenas en aleman con forma `du`, util para proyectos de ficcion y roleplay en ese idioma.
- **Despliegue local en hardware de consumo:** el paquete NVFP4-DQ8 y el perfil `.prof` calibrado estan disenados para servir 150-180 tokens/s en una GPU de 24-32 GB con 64-128 GB de RAM en el runtime Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El autor indica un regimen de `150-180 tok/s` local en el runtime Basalt sobre una configuracion de GPU de consumo de 24-32 GB de VRAM mas 64-128 GB de RAM.
- El archivo `.basalt` NVFP4-DQ8 pesa 124 GB, lo que requiere almacenamiento adecuado y, con descarga de expertos a RAM, un sistema con al menos 128 GB de RAM para este perfil de rendimiento.
- No se especifican requisitos de VRAM estrictos por cuantizacion; la model card solo describe un rig de GPU 24-32 GB con 64-128 GB de RAM.
- Runtime de despliegue: Basalt, con opciones `--kv int8`, `--ple-io direct`, `--max-context 262144`, perfil de expertos `.prof` y adaptador `.gguf` L17-42.
- El ajuste se entreno en una unica RTX 5090, lo que confirma la viabilidad de la LoRA en hardware de consumo; el servicio completo del MoE cuantizado requiere, sin embargo, el rig mencionado.
- Latencia y throughput exactos: no disponible salvo la cifra declarada de 150-180 tok/s.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de especificaciones de modelos comparables de la misma familia o del mismo tipo. El modelo base Qwen/Qwen3.8-Flash-Next aparece como referencia, pero no se ofrecen sus resultados de benchmarks. Datos comparativos: no disponible.

## Limitaciones y advertencias

- La model card declara comportamiento "uncensored" y el uso de un vector de control de rechazo L17-42; existen riesgos de contenido no filtrado y de sesgos derivados del ajuste.
- El ajuste se centra en ficcion y roleplay; no hay evidencia publicada de rendimiento en tareas generales de razonamiento, codigo o matematicas.
- Los idiomas soportados son solo ingles y aleman; no hay soporte documentado de espanol.
- No se han publicado benchmarks; cualquier evaluacion de calidad debe ser propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un proyecto personal sin validacion de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento "uncensored" traslada al usuario la responsabilidad legal y etica del contenido generado.
- El despliegue completo exige 124 GB de weights y un sistema con 64-128 GB de RAM; no cabe en una GPU de consumo aislada.
- Las figuras de rendimiento (150-180 tok/s) son afirmaciones del autor y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Blacklight-Basalt
- Repositorio LoRA: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Blacklight-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden a la marca Lunii y no guardan relacion).
