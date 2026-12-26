# laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V3-MixGRPO

## Resumen

ACE-Step 1.5 XL 25Hz MIDI Singing V3 MixGRPO es un modelo de síntesis de voz cantada (singing voice synthesis) condicionado por MIDI, desarrollado por LAION. Toma como entrada una melodía MIDI simbólica, una letra y una descripción de estilo vocal, y genera audio cantado. Es la versión V3.2 de la familia ACE-Step 1.5 XL, obtenida tras un ajuste fino con aprendizaje por refuerzo online (MixGRPO) sobre el modelo base V2-DPO.

La relevancia técnica del modelo reside en su método de alineación: en lugar de depender solo de SFT o DPO, aplica GRPO online con rollouts de política (G=8 por prompt, 256 por paso) y una estrategia adaptativa de KL ("Goldilocks", paso 35 con kl=0.254 y kl_ema=0.182) que evita tanto el colapso de la SFT como el reward hacking. El modelo incorpora además un adaptador residual sobre MusicBERT-large para condicionamiento simbólico de MIDI.

El repositorio ocupa 10,8 GB y distribuye pesos en formato safetensors bajo licencia Apache-2.0. Soporta cinco idiomas (inglés, alemán, francés, español y neerlandés) y clonación de voz zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching con codec semántico de 25 Hz y condicionamiento MusicBERT-large |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, alemán, francés, español, neerlandés (multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en un backbone de flow matching que opera sobre un códec semántico de 25 Hz. La condición musical se aporta mediante MusicBERT-large (`manoskary/musicbert-large`) junto con seis características MIDI continuas exactas, integradas a través de un adaptador residual inicializado a cero de 0,480 M de parámetros. La generación se realiza con un solver ODE de N=28 pasos y una escala de guía (guidance scale) de 2,5 en los ejemplos publicados.

El entrenamiento parte del modelo V2-DPO y aplica MixGRPO online: 32 GPU H100, con G=8 rollouts cantados por paso, 256 por paso en total y 8.960 rollouts acumulados, con una paridad de mezcla (merge_parity_cos) de 0,999853. Los datos de entrenamiento proceden de una curaduría de estudio: 37.054 voces solistas de estudio limpias, con reducción de denoising espectral de 0,83 a 0,002. El dataset asociado es `laion/synthetic-singing-voice-25hz-midi-latents-51k`. El paso seleccionado (Goldilocks Step 35) equilibra el ajuste al reward con la estabilidad de KL.

## Capacidades

- Síntesis de voz cantada a partir de melodía MIDI y letra.
- Condicionamiento simbólico de MIDI mediante MusicBERT y adaptador residual.
- Clonación de voz zero-shot.
- Control de estilo vocal mediante caption o descripción.
- Generación de audio multilingüe en inglés, alemán, francés, español y neerlandés.
- Soporte de razonamiento musical vía aprendizaje por refuerzo (MixGRPO) para mejorar la exprabilidad y la coherencia tonal.
- Generación de audio en dominio de voz solista de estudio.
- No dispone de tool calling, vision ni capacidades de agente documentadas.

## Casos de uso

- Producción musical y demos: generar voces guía a partir de una melodía MIDI y una letra para validar arreglos antes de contratar a un cantante.
- Clonación de voz zero-shot: crear una voz cantada personalizada a partir de una referencia de timbre, sin reentrenar el modelo.
- Localización de canciones: adaptar una canción a inglés, alemán, francés, español o neerlandés manteniendo la melodía MIDI.
- Prototipado de letras: probar distintas letras y estilos vocales sobre la misma melodía para comparar resultados en un estudio.
- Generación de voces para audiolibros cantados o contenidos de audio infantil: usar la ventana de idiomas y la clonación para producir narraciones cantadas.
- Datos sintéticos para entrenamiento: usar el modelo como generador de voces cantadas etiquetadas para aumentar datasets de investigación.
- Composición asistida por IA: integrar la generación MIDI→voz en flujos de DAW mediante la API del modelo para iterar rápidamente sobre frases melódicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados corresponden a auditorías de escucha ciega sobre clips no vistos:

| Clip (auditoría ciega) | V3-SFT | V3.2 Step 35 | Step 45 | Step 75 |
|---|---|---|---|---|
| Clip 0 — voz femenina alto, spoken-sung | 8,9 | 8,7 | 7,7 | No disponible |
| Clip 1 — barítono masculino, belt | 7,9 | 8,2 | 6,5 | No disponible |
| Clip 2 — barítono, frase rápida | 4,8 | 7,8 | 6,6 | No disponible |
| Clip 3 — mezzo-soprano, balada | 6,7 | 8,1 | 8,4 | No disponible |
| Media declarada | No disponible | 7,900 | No disponible | No disponible |

La puntuación media de Step 35 es 7,900/10, con una mejora de +0,683/10 respecto a V3-SFT y un 0% de reward hacking declarado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU de entrenamiento: 32× H100 (documentado para el entrenamiento MixGRPO; la inferencia no está especificada).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo; es un modelo de audio, no de texto).
- Latencia y throughput: no disponibles. La generación usa solver ODE de 28 pasos, lo que implica un coste computacional proporcional al número de pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Step 1.5 XL 25Hz MIDI Singing V3 MixGRPO | Flow matching + MusicBERT, RL | en, de, fr, es, nl | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| V2-DPO | Flow matching + MusicBERT, DPO | No disponible | No disponible | Hugging Face |
| V2-SFT | Flow matching + MusicBERT, SFT | No disponible | No disponible | Hugging Face |
| Otros modelos de SVS (Sunno, DiffSinger) | No disponible | No disponible | No disponible | No disponible |

La comparación directa con modelos de tercera parte no está disponible en la información proporcionada; dentro de la propia familia ACE-Step, la V3 MixGRPO mejora a la V2-DPO y V2-SFT en las auditorías declaradas.

## Limitaciones y advertencias

- Riesgo de reward hacking: el propio author documenta que la versión V3 Old Step 75 colapsó (kl=2,76) con artefactos metálicos, ringing tipo comb-filter y autotune robótico; se recomienda usar Step 35 y no pasos más avanzados.
- La calidad depende fuertemente del paso de RL seleccionado; pasos 45 y 75 degradan la voz en varios clips.
- Sesgos de idioma y acento: se declaran cinco idiomas, pero no hay evaluación de cobertura ni de acentos por idioma.
- El modelo está limitado a voz solista de estudio; no se documenta polifonía ni coros.
- Sin licencia: Apache-2.0 permite uso comercial con atribución y replica de términos, pero requiere revisar las condiciones de redistribución de pesos.
- No hay datos de VRAM, latencia ni despliegue en producción; la integración requiere trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; el ecosistema de terceros (quantizaciones, Kernels, herramientas) puede no estar maduro.
- No se documenta el tamaño de la ventana de contexto ni la duración máxima de audio generable.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V3-MixGRPO
- Modelo base V2-DPO: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-DPO
- Predecesor V2-SFT: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT
- Dataset 51k: https://huggingface.co/datasets/laion/synthetic-singing-voice-25hz-midi-latents-51k
- Space de escucha pi
- Repositorio de captions: https://github.com/LAION-AI/procedural-singing-voice-captions
- Paper o blog: no disponible en la información proporcionada.
