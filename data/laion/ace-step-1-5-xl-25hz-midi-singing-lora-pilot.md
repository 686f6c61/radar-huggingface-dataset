# laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-LoRA-Pilot

## Resumen

ACE-Step-1.5-XL-25Hz-MIDI-Singing-LoRA-Pilot es un adaptador LoRA experimental publicado por LAION sobre el modelo base `laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO`, un transformer DiT (Diffusion Transformer) con ajuste por Flow-DPO para generación de música. El adaptador convierte una melodía MIDI renderizada con un instrumento sintético (piano de cola, piano eléctrico Rhodes, pad coral, cuerdas frotadas o flauta) en una voz cantada solista humana, manteniendo las notas y el ritmo exactos del MIDI e incorporando letra y una descripción de la voz como condicionamiento.

Técnicamente es un LoRA de rango 64 (alpha 128) con 159,4 millones de parámetros entrenables, entrenado en FP32 durante aproximadamente una hora en una única RTX 3090. Se apoya en el tokenizador semántico de 25 Hz de LAION (`ACE-Step-1.5-25Hz-Semantic-Tokenizer`) en modo Cover y cubre cinco idiomas: inglés, alemán, francés, español y neerlandés. Su relevancia radica en que demuestra que la síntesis de voz cantada condicionada por MIDI (MIDI-to-singing) puede lograrse con un ajuste ligero sobre un modelo generativo musical existente, con un coste de entrenamiento muy bajo y resultados de inteligibilidad de letra cercanos al original.

El repositorio ocupa 0,6 GB y se distribuye con licencia CC-BY-4.0. Es una versión piloto experimental, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64, alpha=128) sobre un Diffusion Transformer (DiT) de 25 Hz con Flow-DPO; tokenizador semántico de 25 Hz |
| Parametros totales | 159,4 M parametros entrenables en el adaptador (total del modelo base no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en), aleman (de), frances (fr), espanol (es), neerlandes (nl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un DiT de flujo (Flow-DPO) que opera en el espacio latente de un códec semántico de 25 Hz. La entrada es audio MIDI renderizado con uno de cinco timbres instrumentales, que se codifica con el tokenizador semántico de 25 Hz en modo Cover; el LoRA aprende a eliminar el timbre instrumental y sustituirlo por una voz cantada humana alineada con las notas y el ritmo del MIDI. El condicionamiento incluye además una etiqueta de voz (caption) y la letra.

El entrenamiento del adaptador es ligero: LoRA de rango 64 con alpha 128, 159,4 M de parámetros entrenables, FP32, aproximadamente una hora en una única GPU RTX 3090. No se detalla en la información disponible el volumen de tokens, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO específicas para el LoRA (el modelo base sí incorpora Flow-DPO). Se evalúa con un benchmark de 16 pistas no vistas en los cinco idiomas, comparando contra el original cantado y contra el modelo base en modo zero-shot.

## Capacidades

- Síntesis de voz cantada solista condicionada por MIDI (MIDI-to-singing): reproduce notas y ritmo del MIDI de entrada con voz humana.
- Eliminación de timbre instrumental: convierte audio renderizado de piano, piano eléctrico, pad coral, cuerdas frotadas o flauta en voz cantada.
- Control de letra mediante condicionamiento textual (lyrics) alineado con la melodía.
- Condicionamiento por descripción de voz (caption), con atributos como género y tipo de voz (por ejemplo, bajo-barítono masculino, alto femenino).
- Multilingüe en cinco idiomas: inglés, alemán, francés, español y neerlandés.
- Integración como adaptador LoRA sobre el modelo base ACE-Step 1.5 XL 25 Hz DiT Flow-DPO.
- Modo Cover con el tokenizador semántico de 25 Hz.

## Casos de uso

- Prototipado de demos musicales: a partir de una melodía MIDI escrita en un DAW se genera una maqueta cantada con letra, lo que permite validar composiciones antes de contratar un vocalista.
- Localización de canciones a varios idiomas: el soporte de en, de, fr, es y nl permite generar versiones cantadas de una misma melodía con letras traducidas manteniendo las notas.
- Creación de contenido accesible: convertir partituras o guías melódicas en voces cantadas para audiolibros musicalizados, material educativo o contenido para redes.
- Sustitución de voces de guía en producción: reemplazar una pista de piano o flauta que marca la melodía por una voz solista para presentar la canción a clientes o productores.
- Investigación en síntesis de voz cantada: el adaptador sirve como línea base reproducible y de bajo coste (una hora en una RTX 3090) para experimentar con condicionamiento MIDI y códecs semánticos de 25 Hz.
- Generación de variaciones vocales: ajustando el caption de voz (género, tesitura) sobre el mismo MIDI se obtienen distintas interpretaciones vocales de una misma melodía.
- Evaluación comparativa de sistemas SVS: el benchmark de 16 pistas y sus métricas (RPA, Chroma, WER, AudioBox PQ, EARS Gen) permiten comparar frente al modelo base u otros adaptadores.

## Benchmarks y rendimiento

Resultados del benchmark de 16 pistas no vistas en EN/DE/FR/ES/NL:

| Sistema | RPA ±50c ↑ | RPA ±100c ↑ | Chroma Acc ↑ | Med Pitch Err ↓ | Voiced Rec ↑ | Lyric WER ↓ | Lyric Rec ↑ | Gender Acc ↑ | AudioBox PQ ↑ | EARS Gen ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original cantado (ground truth) | 52,7% | 70,2% | 52,8% | 0,35 st | 79,1% | 3,3% | 96,9% | 100,0% | 7,69 | 4,11 |
| Base 25-Hz Flow-DPO DiT (zero-shot) | 77,7% | 82,3% | 81,4% | 0,09 st | 93,2% | 105,0% | 1,1% | 75,0% | 6,87 | 3,78 |
| MIDI-SVS LoRA r=64 (cs=1,00) | 43,7% | 62,3% | 44,4% | 0,41 st | 78,6% | 5,3% | 95,1% | 93,8% | 7,39 | 4,19 |
| MIDI-SVS LoRA r=64 (cs=0,80) | 43,4% | 62,1% | 44,1% | 0,41 st | 78,5% | 5,3% | 95,1% | 93,8% | 7,39 | 4,18 |

Lectura: el LoRA reduce el WER de letra del 105,0% del base zero-shot al 5,3% y eleva la recuperación de letra del 1,1% al 95,1%, además de mejorar EARS Gen (4,19 frente a 3,78) y AudioBox PQ (7,39 frente a 6,87). En cambio, el base zero-shot obtiene mejores métricas de afinación y chroma (RPA ±50c 77,7% frente a 43,7%), lo que sugiere que el LoRA prioriza inteligibilidad de letra sobre precisión de tono en esta versión piloto.

Ejemplos individuales del LoRA (cs=1,00):
- syn_px-069381 (EN, bajo-barítono masculino, MIDI grand_piano): RPA50 47,9%, Chroma 47,9%, WER 0,0%, PQ 7,53.
- syn_px-001118 (DE, alto femenino, MIDI electric_piano): RPA50 35,9%, Chroma 35,9%, WER 2,4%, PQ 7,40.
- syn_px-008677 (FR, alto femenino, MIDI choir_pad): RPA50 28,5%, Chroma 29,7%, WER 3,4%, PQ 7,14.
- syn_px-034239 (ES, bajo-barítono masculino, MIDI bowed_strings): RPA50 49,2%, Chroma 52,1%, WER 7,7%, PQ 7,47.
- syn_px-102248 (NL, alto femenino, MIDI flute_synth): métricas individuales no disponibles en la información proporcionada.

## Requisitos de hardware

- Adaptador LoRA: 0,6 GB en el repositorio (safetensors en FP32); memoria adicional mínima sobre el modelo base.
- Modelo base: los requisitos de VRAM del DiT Flow-DPO XL no están detallados en la información disponible; debe consultarse la model card del base.
- Entrenamiento: aproximadamente una hora en una única GPU RTX 3090 con el adaptador en FP32, según el autor.
- GPU recomendadas: RTX 3090 es la referencia documentada para el entrenamiento; no se especifican GPU concretas para inferencia.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son modelos de audio, no de texto); la demo interactiva se ofrece como Space de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACE-Step-1.5-XL-25Hz-MIDI-Singing-LoRA-Pilot | LoRA MIDI-to-singing sobre DiT | 159,4 M entrenables (base no disponible) | No disponible | WER 5,3%, Lyric Rec 95,1%, EARS 4,19 | CC-BY-4.0 | Hugging Face (LAION) |
| ACE-Step-1.5-XL-25Hz-DiT-FlowDPO (zero-shot) | DiT Flow-DPO base | No disponible | No disponible | WER 105,0%, Lyric Rec 1,1%, EARS 3,78 | No disponible | Hugging Face (LAION) |
| Original cantado (ground truth, referencia) | Audio humano | No aplica | No aplica | WER 3,3%, Lyric Rec 96,9%, EARS 4,11 | No aplica | Benchmark del adaptador |

No se identifican en la información proporcionada otros sistemas comparables de MIDI-to-singing en código abierto. La búsqueda web devolvió únicamente un artículo ajeno sobre configuración de AD FS y Office 365, sin relación con este modelo.

## Limitaciones y advertencias

- Versión piloto experimental: el propio nombre y la model card la etiquetan como experimental, no apta como línea base de producción sin validación adicional.
- Afinación inferior al base: RPA ±50c 43,7% frente a 77,7% del modelo base zero-shot y 52,7% del original; el error mediano de tono es de 0,41 semitonos frente a 0,09 del base.
- Rendimiento variable por idioma y timbre: WER individual de 0,0% en EN hasta 7,7% en ES; RPA50 mínimo de 28,5% en FR con choir_pad.
- Condicionamiento restringido a cinco timbres MIDI documentados (grand_piano, electric_piano, choir_pad, bowed_strings, flute_synth).
- Idiomas limitados a en, de, fr, es y nl; otros idiomas no están soportados según la información disponible.
- Repositorio recién publicado (25 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación comunitaria.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero es necesario verificar la licencia del modelo base y del tokenizador antes de redistribuir derivados.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de voz cantada cabe esperar sesgos de género y de repertorio similares a los del dataset de entrenamiento, no detallado.
- Riesgo de alucinación de letra y notas: aunque el WER es bajo (5,3%), el condicionamiento MIDI no garantiza alineación exacta nota a sílaba en todos los casos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-LoRA-Pilot
- Modelo base: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO
- Tokenizador semántico: https://huggingface.co/laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer
- Demo interactiva (Space): https://huggingface.co/spaces/laion/acestep-25hz-midi-singing-pilot
- Muestras de audio: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-LoRA-Pilot/resolve/main/samples/
- Paper, blog o repositorio adicionales: no disponible en la información proporcionada.
