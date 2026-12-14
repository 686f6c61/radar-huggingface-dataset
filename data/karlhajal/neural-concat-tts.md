# karlhajal/neural-concat-tts

## Resumen

NC-TTS (Neural Concat TTS) es un sistema de síntesis de voz concatenativa neuronal desarrollado por karlhajal. El modelo combina inventarios de unidades acústicas extraídas de corpus de voz con un vocoder neuronal (Vocos o HiFi-GAN V1) para generar audio a partir de texto. La propuesta se apoya en técnicas de kNN-VC y representaciones WavLM para la selección y conversión de unidades, lo que permite clonar o cambiar de voz de forma controlada a partir de pools de hablantes predefinidos.

El repositorio publicado en Hugging Face no contiene los pesos de un transformer generativo al uso, sino los artefactos necesarios para el pipeline: inventarios de unidades (voice databases), pools de hablantes de LibriSpeech y pesos del vocoder Vocos. Existen dos configuraciones principales: una orientada a calidad máxima (base de 24 horas de LJSpeech con HiFi-GAN V1, 333 MB) y otra compacta (base de 56 minutos de SLT con Vocos-Base v2 en fp16, 45 MB).

Es relevante para quienes necesitan TTS ligero, desplegable en CPU y con control explícito sobre la identidad de la voz, sin depender de modelos de difusión o autoregresivos de gran tamaño. El alcance actual está limitado al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Síntesis concatenativa neuronal con inventarios de unidades, WavLM y kNN-VC; vocoder Vocos o HiFi-GAN V1 |
| Parametros totales | no disponible (se distribuyen artefactos de unidades y pesos de vocoder, no un modelo único con recuento de parámetros publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frase; no se documenta ventana de contexto) |
| Tipos de cuantizacion | Vocos-Base v2 en fp16; inventarios pq64 y pq128; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (código y pesos de Vocos); datos derivados de CMU_ARCTIC, LJSpeech 1.1 y LibriSpeech (CC-BY-4.0) |
| Formato de pesos | checkpoints PyTorch (.pt) para vocoder; inventarios de unidades y pools de hablantes en el formato del paquete neural_concat_tts |

## Arquitectura y entrenamiento

El sistema sigue un pipeline concatenativo: a partir del texto se seleccionan unidades acústicas de un inventario construido sobre un corpus de voz (LJSpeech 1.1 para la configuración de calidad, SLT para la compacta), y esas unidades se convierten y concatenan para formar la señal. La conversión de voz se apoya en kNN-VC con representaciones WavLM, lo que permite reasignar la identidad del hablante usando pools de LibriSpeech. La señal concatenada se sintetiza finalmente con un vocoder neuronal: HiFi-GAN V1 (descargado desde bshall/knn-vc) en el preset de máxima calidad o Vocos-Base v2 en fp16 en el preset compacto.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets más allá de las fuentes citadas, ni si hubo etapas de RLHF o DPO (no aplicables típicamente a este tipo de sistema). La innovación destacable es la combinación de inventarios de unidades con vocoder neuronal y control de hablante mediante pools, logrando huellas muy reducidas (45 MB en el preset compacto) y velocidad en CPU de 9 a 11 veces tiempo real.

## Capacidades

- Síntesis de voz a partir de texto en inglés.
- Control de identidad de voz mediante pools de hablantes (por ejemplo, librispeech_1089_male).
- Conversión de voz (voice conversion) apoyada en kNN-VC y WavLM.
- Dos modos de calidad: máxima calidad (UTMOS 4.14) y compacto (UTMOS 3.75).
- Ejecución en CPU con throughput de 9 a 11 veces tiempo real en el preset compacto.
- Soporte de vocoder intercambiable (HiFi-GAN V1 o Vocos-Base v2).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Generación de locuciones para audiolibros y podcasts: el preset de máxima calidad (UTMOS 4.14, WER 2.90–3.34 %) ofrece una calidad perceptual alta para contenido largo en inglés.
- Asistentes de voz en dispositivos sin GPU: el preset compacto (45 MB, 9–11x tiempo real en CPU) permite síntesis local en hardware modesto.
- Prototipado de voces para videojuegos o personajes: los pools de LibriSpeech permiten cambiar la identidad de la voz sin reentrenar el sistema.
- Voice conversion en postproducción: la integración de kNN-VC y WavLM permite reasignar la voz de una grabación a un hablante objetivo del pool.
- Sistemas de accesibilidad: lectura de texto en pantalla con latencia baja en CPU, adecuada para entornos de escritorio sin acelerador.
- Investigación en síntesis concatenativa: el repositorio expone inventarios pq64 y pq128 para experimentar con compromisos entre tamaño y calidad.
- Pruebas de concepto de TTS multihablante: combinando el sintetizador con distintos pools de hablantes se cubren varias identidades sin coste adicional de entrenamiento.

## Benchmarks y rendimiento

| Preset | Voice DB + vocoder | Tamano | Velocidad CPU | UTMOS | WER (%) |
|---|---|---:|---:|---:|---:|
| Best quality | lj_24h_pq64 + HiFi-GAN V1 | 333 MB | no disponible | 4.14 | 2.90–3.34 |
| Compact | slt_pq64 + vocoders/vocos_base_v2_fp16.pt | 45 MB | 9–11x RT | 3.75 | 3.82 |

Notas: el WER de 2.90 % corresponde a lj_24h con predictor de prosodia; 3.34 % a lj_24h_pq128 sin predictor. Las métricas del preset compacto se midieron sobre slt_pq128 + Vocos-Base v2. También se incluyen lj_24h_pq128 (563 MB) y tres pools de hablantes de LibriSpeech bajo speakers/ (16 MB cada uno). No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el preset compacto está pensado para CPU y no requiere GPU.
- GPU recomendadas: no se documentan; el sistema está optimizado para CPU (9–11x tiempo real en el preset compacto).
- Cabe en GPU de consumo: sí, presumiblemente en cualquier GPU con unos pocos GB de memoria para inferencia del vocoder, aunque no se publican cifras exactas.
- Opciones de despliegue: paquete Python neural_concat_tts; descarga de pesos desde Hugging Face mediante download_speaker_from_hub; vocoder HiFi-GAN V1 obtenido de bshall/knn-vc.
- Latencia y throughput: 9–11 veces tiempo real en CPU con slt_pq128 + Vocos-Base v2; no se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NC-TTS (este) | no disponible (artefactos de 45–563 MB) | no aplica | UTMOS 4.14 / WER 2.90–3.34 % (best); UTMOS 3.75 / WER 3.82 % (compact) | MIT | Hugging Face + GitHub |
| VITS / Piper | no disponible | no aplica | no disponible | MIT / GPL según variante | Hugging Face, repositorios comunitarios |
| Coqui TTS (XTTS) | no disponible | no aplica | no disponible | MPL-2.0 / Coqui Public Model License | Hugging Face, repositorio Coqui |
| kNN-VC (referencia) | no disponible | no aplica | no disponible | MIT | GitHub bshall/knn-vc |

No se dispone de cifras comparativas homogéneas (mismo dataset y métricas) para estos modelos en la información proporcionada; los valores de la tabla reflejan únicamente lo publicado para NC-TTS.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Calidad dependiente del inventario de unidades y del vocoder elegido; el preset compacto baja a UTMOS 3.75 y WER 3.82 %.
- El WER de 2.90 % requiere el predictor de prosodia; sin él sube a 3.34 %.
- Riesgo de artefactos de concatenación en textos largos o fuera de dominio, propio de la síntesis concatenativa.
- Sesgos potenciales derivados de los corpus de origen (LJSpeech, SLT, LibriSpeech), que no representan toda la diversidad de habla.
- La licencia MIT cubre código y pesos de Vocos, pero los datos derivados de LibriSpeech están bajo CC-BY-4.0 y deben revisarse en THIRD_PARTY_LICENSES.md antes de uso comercial.
- No se documentan salvaguardas frente a usos malintencionados de clonación de voz; conviene aplicar controles propios en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/karlhajal/neural-concat-tts
- Repositorio GitHub: https://github.com/KarlHajal/neural-concat-tts
- Licencias de terceros: https://huggingface.co/karlhajal/neural-concat-tts/blob/main/THIRD_PARTY_LICENSES.md
- Vocoder HiFi-GAN V1 (referencia): https://huggingface.co/bshall/knn-vc
