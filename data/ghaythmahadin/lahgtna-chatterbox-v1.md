# GhaythMahadin/lahgtna-chatterbox-v1

## Resumen

لهجتنا (Lahgtna, "nuestro dialecto" en árabe) es un modelo de síntesis de voz (text-to-speech) especializado en dialectos árabes, desarrollado por GhaythMahadin como un ajuste fino del modelo Chatterbox Multilingual de ResembleAI. A diferencia de la mayoría de sistemas TTS para árabe, que se centran en el árabe estándar moderno (MSA), este modelo está diseñado para sintetizar habla conversacional real en dialectos regionales del mundo árabe, capturando su diversidad fonética, ritmo y prosodia.

El modelo cubre actualmente diez dialectos: egipcio (masri), saudí, marroquí (darija), iraquí, sudanés, palestino, libanés, sirio, libio y tunecino, con una hoja de ruta que prevé incorporar los dialectos del Golfo (EAU, Kuwait, Catar, Baréin, Omán), Yemen, Jordania, Argelia y Mauritania. Soporta texto árabe con diacríticos (تشكيل) para mejorar la precisión de pronunciación y la naturalidad del habla.

El modelo se distribuye con licencia MIT, lo que permite uso comercial sin restricciones significativas, y hereda del modelo base Chatterbox la capacidad de clonación de voz y el soporte multilingüe (23 idiomas en total). Su relevancia actual radica en que llena un vacío importante: la síntesis de voz dialectal árabe de calidad sigue siendo escasa en el ecosistema open source, y este modelo ofrece una alternativa abierta y ajustable para aplicaciones conversacionales en la región.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Chatterbox Multilingual TTS (ResembleAI); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 23 idiomas: ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh; con foco en 10 dialectos árabes |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 7,5 GB; librería `chatterbox`) |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste fino (finetune) del modelo base ResembleAI/chatterbox, un sistema TTS multilingüe con capacidades de clonación de voz. La arquitectura subyacente corresponde a la de Chatterbox Multilingual, si bien la model card no detalla la composición interna de la red (componentes de encoder de texto, decoder acústico, vocoder, etc.). El ajuste se orienta específicamente a la síntesis de dialectos árabes, lo que implica un entrenamiento sobre datos de habla dialectal que la model card no cuantifica (número de horas, composición del corpus ni metodología de anotación no disponibles).

No se documenta en la información proporcionada si hubo etapas de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas específicas más allá de la herencia de las capacidades del modelo base. El soporte de diacríticos árabes sugiere un preprocesamiento específico del texto de entrada para guiar la pronunciación, pero los detalles técnicos de ese pipeline no están disponibles.

## Capacidades

- Síntesis de voz (TTS) en diez dialectos árabes: egipcio, saudí, marroquí, iraquí, sudanés, palestino, libanés, sirio, libio y tunecino.
- Generación de habla conversacional dialectal, no limitada al árabe estándar moderno.
- Soporte de texto árabe con diacríticos (تشكيل) para mejorar la precisión de pronunciación.
- Clonación de voz, heredada de la arquitectura Chatterbox.
- Multilingüismo: 23 idiomas declarados en los metadatos (árabe, danés, alemán, griego, inglés, español, finés, francés, hebreo, hindi, italiano, japonés, coreano, malayo, neerlandés, noruego, polaco, portugués, ruso, sueco, suajili, turco y chino).
- Ajuste del parámetro `repetition_penalty` en inferencia para controlar la estabilidad de la generación.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Atención al cliente en dialecto local: el modelo puede generar respuestas de voz en el dialecto del usuario (por ejemplo, egipcio o saudí) para asistentes telefónicos o chatbots de voz, mejorando la cercanía frente al árabe estándar.
- Audiolibros y contenido narrado en árabe dialectal: permite producir narraciones en dialectos regionales para plataformas de audio, algo poco cubierto por los TTS centrados en MSA.
- Doblaje y localización de vídeo: generación de pistas de voz en dialectos específicos para contenido dirigido a audiencias de Egipto, el Magreb o el Levante, con clonación de voz para mantener la identidad del hablante.
- Accesibilidad y lectores de pantalla: síntesis de voz natural en dialecto para usuarios que prefieren oír contenido en su variedad lingüística habitual.
- Asistentes de voz embebidos: integración en dispositivos y aplicaciones para el mundo árabe que requieran respuestas habladas con prosodia dialectal.
- Investigación lingüística y corpus de habla: generación de muestras de habla dialectal para estudios fonéticos, creación de datasets sintéticos o evaluación de sistemas de reconocimiento de voz.
- Prototipado de productos de voz: gracias a la licencia MIT, permite experimentar y desplegar comercialmente sin las restricciones de licencias más restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (7,5 GB) sugiere que los pesos completos requieren al menos esa magnitud de memoria, aunque no se detalla el desglose por componente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería declarada es `chatterbox`; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estos motores están orientados a modelos de lenguaje y no a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas/dialectos | Licencia | Contexto/notas |
|---|---|---|---|---|
| Lahgtna Chatterbox v1 | TTS dialectal árabe (finetune) | 10 dialectos árabes + 23 idiomas | MIT | Clonación de voz; basado en Chatterbox |
| ResembleAI Chatterbox Multilingual | TTS multilingüe (base) | 23 idiomas | MIT (según modelo base) | Modelo base del que deriva Lahgtna |
| TTS centrados en MSA | TTS árabe estándar | Árabe estándar moderno | Variable | No cubren dialectos conversacionales |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Problema de repetición: el modelo puede generar palabras o frases repetidas durante la síntesis; se recomienda ajustar `repetition_penalty` en inferencia para mitigarlo.
- Cobertura dialectal incompleta: faltan dialectos del Golfo (EAU, Kuwait, Catar, Baréin, Omán), Yemen, Jordania, Argelia y Mauritania, según la propia hoja de ruta del autor.
- Riesgo de alucinación acústica: como todo modelo generativo de voz, puede producir prosodia o pronunciaciones incorrectas, especialmente en texto sin diacríticos.
- Idiomas no árabes: aunque se declaran 23 idiomas, el ajuste fino se orienta al árabe dialectal; el rendimiento en el resto de idiomas probablemente herede el del modelo base sin mejoras específicas.
- Datos de entrenamiento no documentados: no se especifican el corpus, el número de horas ni la metodología, lo que dificulta evaluar sesgos y cobertura.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base ResembleAI/chatterbox y de cualquier dato de voz utilizado en el ajuste.
- Sin benchmarks publicados: no hay métricas objetivas (MOS, WER, similitud de hablante) que permitan validar la calidad frente a alternativas.
- Advertencia ética: la clonación de voz puede emplearse para suplantación; es necesario obtener consentimiento y aplicar salvaguardas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/lahgtna-chatterbox-v1
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Notebook de demostración (Colab): https://colab.research.google.com/github/Oddadmix/notebooks/blob/main/Lahgtna_Chatterbox_Demo-v1.ipynb
