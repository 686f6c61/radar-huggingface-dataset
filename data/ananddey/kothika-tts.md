# ananddey/kothika-tts

## Resumen

Kothika-TTS es un modelo de síntesis de voz (text-to-speech) centrado en el asamés, desarrollado por Anand Dey y publicado en Hugging Face bajo licencia Apache 2.0. Convierte directamente texto Unicode en asamés a voz natural sin necesidad de transliteración ni normalización textual externa, lo que simplifica notablemente su integración en aplicaciones reales para esta lengua de bajos recursos.

El modelo se construye sobre la arquitectura de síntesis de voz de Zyphra y ofrece inferencia totalmente local, clonación de voz zero-shot a partir de audio de referencia y 16 voces predefinidas (9 femeninas y 7 masculinas). Aunque el foco principal es el asamés, la model card declara soporte adicional para inglés, hindi, bengalí, tamil, telugu, maratí, gujarati, kannada, malayo, panyabí, oriya y urdu.

Su relevancia actual radica en cubrir una lengua india con escasa representación en el ecosistema TTS, con un paquete autocontenido, control fino de expresividad (loudness, fmax, speaking_rate, temperature) y un demo interactivo en Hugging Face Spaces. El repositorio ocupa 1,8 GB y acumula 87 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en la arquitectura de síntesis de voz de Zyphra (no se detalla la topología interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | asamés (principal); inglés, hindi, bengalí, tamil, telugu, maratí, gujarati, kannada, malayo, panyabí, oriya y urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio incluye el paquete de inferencia; se descargan aparte unos 8 GB de pesos del codec) |

## Arquitectura y entrenamiento

La model card indica que Kothika-TTS se apoya en la arquitectura de síntesis de voz de Zyphra, pero no detalla la topología concreta (transformer, difusión, codec neuronal, etc.), el número de parámetros ni la composición del dataset de entrenamiento. Tampoco se especifican el volumen de horas de audio, la procedencia de las grabaciones ni si se aplicaron técnicas de RLHF o DPO.

Sí se documenta que el pipeline de inferencia depende de descript-audio-codec (versión 1.0.0) y zyphra-textnorm (versión 0.1.0), y que la primera síntesis descarga aproximadamente 8 GB de pesos del codec que quedan cacheados localmente. La clonación de voz funciona tanto en CPU como en GPU. No se han publicado innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Síntesis de voz a partir de texto Unicode en asamés sin transliteración ni normalización externa.
- Clonación de voz zero-shot a partir de un audio de referencia (`voice="my_voice.wav"`).
- 16 voces integradas: Anamika, Bidisha, Sonali, Rajshri, Indrani, Anita, Jonali, Trishna, Isha (femeninas) y Arup, Gautam, Joydip, Sameer, Diganta, Pranjal, Bishnu (masculinas).
- Control de expresividad mediante cuatro parámetros: `loudness` (de −36 a −18), `fmax` (de 2500 a 16000), `speaking_rate` (de 15 a 35) y `temperature` (de 0.6 a 1.0).
- Inferencia totalmente local, con selección automática de CUDA o CPU (`device="auto"`).
- Soporte multilingüe declarado para 12 idiomas adicionales al asamés.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros y narración en asamés: el control de `speaking_rate` y `loudness` permite ajustar el ritmo y el tono para narraciones largas, y las 16 voces integradas facilitan la asignación de narradores distintos por capítulo.
- Locución para medios y radios locales: la posibilidad de condicionar la entrega (por ejemplo, `loudness=-18`, `fmax=16000`, `speaking_rate=35` para un tono enérgico) encaja con boletines informativos y cuñas publicitarias en asamés.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en local y en CPU, puede integrarse en lectores de pantalla sin depender de servicios en la nube ni enviar texto a terceros.
- Clonación de voz para doblaje y preservación de identidad: la clonación zero-shot permite recrear la voz de un locutor concreto a partir de una muestra de referencia, útil en doblaje de contenido educativo o documental.
- Asistentes de voz para atención al ciudadano: el soporte de asamés nativo sin transliteración reduce errores de pronunciación en sistemas de información pública, trámites o avisos.
- Contenido educativo multilingüe: con el soporte declarado de hindi, bengalí, tamil y otros idiomas indios, puede emplearse para generar materiales de aprendizaje en varias lenguas desde una misma infraestructura.
- Prototipado rápido en investigación TTS: el paquete autocontenido y el demo en Spaces permiten evaluar la calidad del asamés sintético sin montar un pipeline propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 1,8 GB y la primera ejecución descarga unos 8 GB de pesos del codec, por lo que se recomienda disponer de al menos 10-12 GB de espacio libre en disco y una GPU con memoria suficiente para cargar el codec (no confirmado).
- GPU recomendadas: no se especifican modelos concretos. La model card solo indica que `device="auto"` selecciona CUDA si está disponible.
- Compatibilidad con GPU de consumo: no confirmada; la clonación de voz funciona en CPU y GPU, pero no se detalla el rendimiento en tarjetas consumer.
- Opciones de despliegue: paquete Python propio (`kothika_tts`), con dependencias de PyTorch, torchaudio, descript-audio-codec y zyphra-textnorm. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia estimada: en CPU, entre 10 y 30 segundos por síntesis según la model card; en GPU, "mucho más rápida" sin cifra concreta. Throughput no disponible.
- Nota para Windows: el wheel por defecto de PyTorch es solo CPU; para GPU NVIDIA hay que instalar la build CUDA (`--index-url https://download.pytorch.org/whl/cu128`).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, existen otros sistemas TTS multilingües de código abierto (por ejemplo, Coqui XTTS, Bark o MMS de Meta), pero no se han facilitado cifras que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia. Por tanto, la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al tratarse de un modelo entrenado para asamés y lenguas indias, la calidad fuera de ese ámbito puede degradarse.
- Riesgo de alucinación y artefactos de pronunciación: no se han publicado evaluaciones objetivas (MOS, WER) que cuantifiquen la fidelidad de la síntesis.
- El soporte de los 12 idiomas adicionales está declarado en la model card, pero no se aportan métricas que confirmen su calidad; el foco real es el asamés.
- La clonación de voz zero-shot plantea riesgos de suplantación de identidad y uso indebido; aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene aplicar salvaguardas éticas y legales en producción.
- Dependencia de una descarga inicial de unos 8 GB de pesos del codec, lo que puede ser problemático en entornos con ancho de banda limitado o sin caché persistente.
- En Windows es necesario instalar manualmente la build CUDA de PyTorch para aprovechar GPU.
- No se detallan los parámetros totales, la arquitectura interna ni el dataset de entrenamiento, lo que dificulta la reproducibilidad y la auditoría técnica.
- Latencia en CPU de 10 a 30 segundos por síntesis, poco adecuada para aplicaciones de tiempo real sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ananddey/kothika-tts
- Demo interactivo en Hugging Face Spaces: https://huggingface.co/spaces/ananddey/kothika-tts-demo
- Repositorio clonable: https://huggingface.co/ananddey/kothika-tts.git
