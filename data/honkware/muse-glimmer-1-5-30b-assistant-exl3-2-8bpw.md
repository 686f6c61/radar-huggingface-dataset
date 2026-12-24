# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw es un borrador (drafter) de decodificacion especulativa en formato EXL3 de 2,8 bits por peso, cuantizado por Honkware a partir de `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo conversacional autonomo: su funcion es acelerar la inferencia de un modelo objetivo Muse-Glimmer-1.5-30B (o de la variante Unbound) mediante el esquema DFlash-2, proponiendo tokens candidatos que el modelo objetivo verifica en paralelo.

Su relevancia practica esta en el compromiso entre tamano y aceptacion: ocupa 1,3 GB en el repositorio, frente a los 5,5 GB del borrador de referencia en BF16, y segun la model card conserva el 96,8 % de la aceptacion media del BF16 (4,21 frente a 4,35 tokens aceptados de 15 propuestos). Esa reduccion de huella permite desplegar decodificacion especulativa en GPU con poca VRAM adicional y, en varios escenarios del benchmark publicado, obtiene tasas de generacion superiores al borrador BF16.

La base etiquetada en el Hub remite a la familia Qwen3, con metadatos de pesos de 664.162.560 parametros, pero la propia model card describe el artefacto como un drafter DFlash-2 generado con `pack-llama` a partir de un modelo de 30B. Los datos de la ficha deben leerse como una instantanea de la informacion publicada por el autor, que en varios campos (idiomas, contexto, cuantizacion del modelo base) no aporta detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3 (transformer) segun el tag del Hub; artefacto configurado como drafter DFlash-2 para decodificacion especulativa. Detalle de capas no disponible |
| Parametros totales | 664.162.560 (metadatos de pesos del Hub); el modelo base asociado es Muse-Glimmer-1.5-30B-assistant |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 2,8 bits por peso (`fc=5`, `k/v=5`, `q/o=3`, `conv=16-bit`, segun la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para ExLlamaV3 (EXL3), libreria `exllamav3` |
| Tamano del repositorio | 1,3 GB |
| Bits por peso | 2,8 |
| Herramienta de cuantizacion | `pack-llama` (Honkware) |
| Rol | Borrador especulativo (DFlash-2), `inference: false` como modelo autonomo |

## Arquitectura y entrenamiento

El paquete se apoya en el formato EXL3 de ExLlamaV3, un formato de cuantizacion que combina cuantizacion de pesos con asignacion de precision por modulo: la model card indica `fc=5` y `k/v=5` bits, `q/o=3` bits y convoluciones en 16 bits. El artefacto funciona como borrador DFlash-2: el modelo objetivo Muse-Glimmer-1.5-30B genera la salida final, mientras este borrador predice secuencias de tokens que se verifican de forma especulativa. La model card especifica calibracion acoplada al objetivo mediante estados ocultos auxiliares y un ajuste posterior con regresion de cresta (ridge polish).

No se publican datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si hubo etapas de RLHF o DPO; el artefacto no se entrena desde cero sino que se destila/cuantiza a partir de la familia Muse-Glimmer. Tampoco se detalla el mecanismo interno de DFlash-2 ni la arquitectura del modelo objetivo mas alla del tag `qwen3` y de la referencia al modelo base.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos para que un modelo objetivo Muse-Glimmer-1.5-30B (o Unbound) los verifique, acelerando la generacion.
- Integracion como `draft_model` en `exllamav3 >= 1.7.5` y en TabbyAPI junto a un objetivo EXL3 de la misma familia.
- Ambito evaluado en la model card: tareas agenticas con codigo, agenticas con curl, codigo, escritura creativa, creatividad con razonamiento, traduccion y traduccion con razonamiento, ademas de repeticion trivial.
- Soporte de razonamiento: las categorias "Creative (reasoning)" y "Translation (reasoning)" del benchmark indican que el borrador acompana al objetivo en trazas de razonamiento; la model card no menciona etiquetas think explicitas.
- Soporte de tool calling, function calling, agentes y multi-turno: no disponible como capacidad propia del borrador; heredada del modelo objetivo y no documentada aqui.
- Multilinguismo: no disponible (el Hub no declara idiomas).
- Capacidades de vision, audio o modo pensamiento del borrador: no disponibles.

## Casos de uso

- Servicio de chat o API con Muse-Glimmer-1.5-30B en produccion: cargar este borrador de 1,3 GB junto al objetivo EXL3 permite sumar decodificacion especulativa con un coste de VRAM marginal y, segun la model card, elevar el throughput en tareas creativas (62,03 frente a 61,09 t/s) y agenticas con codigo (83,86 frente a 78,50 t/s).
- Asistentes de programacion integrados en IDE: la categoria "Coding" del benchmark (49,15 t/s, 3,52 tokens aceptados de 15) muestra que el borrador mantiene aceptacion util en codigo pese a su cuantizacion extrema, lo que resulta adecuado para autocompletado interactivo.
- Traduccion por lotes con requisitos de coste: aunque en traduccion el borrador queda ligeramente por detras del BF16 (38,86 frente a 40,79 t/s), la diferencia es pequeña y el ahorro de 4,2 GB de VRAM permite destinar esa memoria al contexto KV o a lotes mayores.
- Agentes con uso de herramientas y curl: en la categoria "Agentic, curl" el borrador supera al BF16 (47,17 frente a 44,77 t/s), por lo que es adecuado para flujos agenticos con llamadas HTTP y contexto administrativo.
- Despliegue en servidores con GPU de gama media: al necesitar solo 1,3 GB adicionales, se puede activar decodificacion especulativa en tarjetas como L40S (entorno usado en el benchmark) o en GPUs de 24 GB sin renunciar al objetivo de 30B cuantizado.
- Experimentacion en investigacion sobre decodificacion especulativa: el artefacto es util para comparar politicas de aceptacion, longitud de borrador (15 tokens en el benchmark) y perdida de rendimiento por cuantizacion frente al borrador BF16 de 5,5 GB.
- Razonamiento y escritura creativa en produccion: las categorias con razonamiento (54,09 frente a 53,54 t/s) indican que el borrador soporta trazas largas con una aceptacion media cercana al BF16, adecuado para generacion de contenido o resumenes con cadenas de razonamiento.

## Benchmarks y rendimiento

Datos de la model card, medidos con `exllamav3/eval/spec_decode.py` (decodificacion voraz, 15 tokens de borrador) sobre 2x L40S frente a un borrador BF16 de referencia de Muse-Glimmer-1.5-30B. Las cifras entre parentesis indican tokens aceptados de 15 propuestos.

| Categoria | 2,8 bpw (1,3 GB) | Referencia BF16 (5,5 GB) |
|---|---|---|
| Agentic, code | 83,86 t/s (6,77/15) | 78,50 t/s (6,77/15) |
| Agentic, curl | 47,17 t/s (3,38/15) | 44,77 t/s (3,45/15) |
| Coding | 49,15 t/s (3,52/15) | 48,85 t/s (3,74/15) |
| Creative | 62,03 t/s (4,69/15) | 61,09 t/s (5,10/15) |
| Creative (reasoning) | 54,09 t/s (3,99/15) | 53,54 t/s (4,33/15) |
| Translation | 38,86 t/s (2,61/15) | 40,79 t/s (3,00/15) |
| Translation (reasoning) | 38,96 t/s (2,61/15) | 40,83 t/s (3,00/15) |
| Trivial repetition | 32,22 t/s (6,11/15) | 36,19 t/s (5,40/15) |

Aceptacion media global: 4,21 tokens de 15 en el modelo de 2,8 bpw frente a 4,35 en BF16, lo que equivale al 96,8 % de aceptacion con el 24 % del tamano. No hay resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM para el borrador: 1,3 GB de pesos EXL3 a 2,8 bpw; hay que sumarle la memoria de estados de borrador, cache KV y buffers de verificacion del objetivo. La model card no desglosa ese gasto adicional.
- VRAM total del sistema: la referencia de 5,5 GB corresponde solo al borrador BF16; el modelo objetivo Muse-Glimmer-1.5-30B cuantizado en EXL3 anade su propia huella, no especificada.
- GPU utilizadas en la evaluacion: 2x NVIDIA L40S con `exllamav3 >= 1.7.5`.
- GPU de consumo: al ser un borrador de 1,3 GB cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) como complemento del objetivo, siempre que el objetivo cuantizado quepa junto a el y a la cache KV. No hay pruebas publicadas en GPU de consumo.
- Opciones de despliegue: ExLlamaV3 (`exllamav3 >= 1.7.5`) cargandolo como `draft_model`, y TabbyAPI junto a un objetivo de la familia Muse-Glimmer-1.5-30B o Unbound en EXL3. No es compatible con llama.cpp, GGUF, vLLM ni TGI segun los formatos declarados.
- Latencia y throughput: cifras por categoria en la tabla de benchmarks; no se publican latencias p50/p95 ni throughput con otros lotes o longitudes de borrador distintos de 15.
- Descarga: `hf download Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw --local-dir ./Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw`.

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Cuantizacion / formato | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant EXL3 2,8 bpw (este) | Borrador especulativo DFlash-2 | 1,3 GB | EXL3 2,8 bpw | Apache-2.0 | Aceptacion media 4,21/15; gana o empata en 5 de 8 categorias frente al BF16 |
| Borrador BF16 de Muse-Glimmer-1.5-30B | Borrador especulativo | 5,5 GB | BF16 (no EXL3) | No disponible | Aceptacion media 4,35/15; mejora en traduccion y repeticion trivial |
| Muse-Glimmer-1.5-30B / Unbound | Modelo objetivo | No disponible | EXL3 (variantes de la coleccion Honkware) | No disponibles en esta informacion | Es el modelo que verifica las propuestas del borrador |
| Otros borradores especulativos de la misma familia (DFlash-2) | Borrador | No disponible | EXL3 | No disponible | No disponible |

No hay modelos comparables ajenos a la familia evaluados en la informacion disponible. Las alternativas tipicas de decodificacion especulativa (EAGLE, Medusa, borradores comprimidos para vLLM) no aportan datos comparables en este material oficial.

## Limitaciones y advertencias

- No es un modelo autonomo: la model card marca `inference: false`; descargarlo y usarlo sin el modelo objetivo Muse-Glimmer-1.5-30B o Unbound no produce una generacion util.
- Dependencia de la libreria: requiere ExLlamaV3 `>= 1.7.5` (o TabbyAPI) y uno de los objetivos EXL3 compatibles; no funcionara con runners solo GGUF.
- Dependencia de la comunidad: los metadatos del Hub indican 0 descargas y 0 likes, por lo que el artefacto no tiene evidencia de uso publico; conviene validar en un entorno propio antes de llevarlo a produccion.
- Inconsistencia de metadatos: los pesos con 664.162.560 parametros chocan con la referencia a un modelo base de 30B. Deben verificarse la ficha del modelo base y la compatibilidad con el objetivo antes de desplegar.
- Perdida de aceptacion: la aceptacion media baja de 4,35 a 4,21 tokens de 15; en traduccion con y sin razonamiento y en repeticion trivial el borrador BF16 ofrece mas throughput que esta variante.
- Cuantizacion agresiva: 2,8 bpw con capas escasas (atencion Q/O a 3 bits) puede aumentar el riesgo de propuestas incorrectas en tareas de razonamiento largo y idiomas distintos del ingles; no se han publicado evaluaciones multilingues ni de acerto por idioma.
- Sin datos de contexto: no se especifica la longitud de contexto del borrador ni del objetivo, por lo que no puede garantizarse el comportamiento con ventanas largas.
- Licencia: Apache-2.0 segun el Hub y la model card, pero el tipo de licencia del modelo base Muse-Glimmer-1.5-30B-assistant no se detalla en esta informacion; confirmar que la redistribucion y el uso comercial del resultado cuantizado cumplen las condiciones del base.
- Sesgos y alucinaciones: no documentados en la informacion disponible; el borrador propone tokens candidatos que el objetivo verifica, de modo que el riesgo de alucinacion final recae en el modelo objetivo, pero una aceptacion defectuosa puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-unbound (coleccion Unbound: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2)
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
