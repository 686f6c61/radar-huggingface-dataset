# Jibby1729/Vaakh-TTS

## Resumen

Vaakh-TTS es un modelo de síntesis de voz (text-to-speech) para el idioma kashmiri escrito en alfabeto perso-arábigo, desarrollado por Jibby1729. Se trata de un ajuste fino del modelo base Bolbosh-checkpoint, de GAASH-Lab, entrenado sobre 216 horas de habla kashmiri procedente del conjunto de datos IndicVoices, de AI4Bharat. El modelo está pensado para funcionar localmente, incluso en CPU, y ofrece seis voces en dos acentos (estándar y del sur de Cachemira), cada uno con su propio modelo acústico y un lector acústico dedicado para la pronunciación.

La arquitectura es Matcha-TTS, basada en conditional flow matching, con un vocoder Vocos compartido entre acentos. Para el código numérico, Vaakh incluye un normalizador que convierte cifras en dígitos árabes, persas y latinos a palabras kashmiri (por ejemplo, `5,000` se lee como `پانٛژھ ساس`), así como escritura de fechas, horas, porcentajes y números de teléfono. La salida es audio mono a 22.050 Hz y el repositorio ocupa 0,7 GB.

Su relevancia actual radica en ser una de las pocas propuestas abiertas de TTS para kashmiri, un idioma de bajos recursos con escasa cobertura en herramientas de voz. Al publicarse con licencia MIT, pesos en safetensors y un tutorial de entrenamiento reproducible, permite a desarrolladores y lingüistas desplegar voz kashmiri en aplicaciones locales sin dependencias de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (acoustic model) + Vocos (vocoder); conditional flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kashmiri (ks), alfabeto perso-arabigo |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Vaakh emplea Matcha-TTS, un modelo acústico no autorregresivo basado en conditional flow matching que aprende a transformar una distribución de ruido en audio mel-espectrograma condicionado por texto. La salida mel se convierte en audio mediante Vocos, un vocoder de síntesis en frecuencia que es compartido por los dos acentos. Cada acento (estándar y del sur de Cachemira) dispone de su propio modelo acústico, y se utilizan embeddings de hablante para construir las seis voces disponibles, combinando embeddings individuales o promediando varios, como la voz Male Blend (media de 434 embeddings de hablantes) o Female 1131 + 472 (mezcla ponderada al 85 % y 15 %).

El ajuste fino parte del checkpoint Bolbosh-checkpoint, de GAASH-Lab, y utiliza 216 horas de habla kashmiri del conjunto IndicVoices de AI4Bharat. Posteriormente, cada acento se refina con una selección más estricta de grabaciones humanas, palabra por palabra. No se documenta el uso de RLHF ni DPO en el material disponible. La cadena de inferencia incluye un normalizador lingüístico para la escritura perso-arábiga (correcciones como `کران` a `کَران`) y un lector acústico por acento para la pronunciación.

## Capacidades

- Síntesis de voz en kashmiri escrito en alfabeto perso-arábigo.
- Seis voces predefinidas: `standard_male`, `standard_male_992`, `standard_male_blend`, `standard_female` (por defecto), `south_female` y `standard_female_1131_472`.
- Dos acentos regionales: estándar (norte y centro de Cachemira) y del sur.
- Normalización de texto para voz: números (`14`, `۱۴`, `١٤`), agrupación india de dígitos, `5k`, `5,000`, `25 thousand`, fechas, horas, porcentajes y números de teléfono.
- Ejecución en CPU sin Cuenta de Hugging Face, con ruta guiada rápida mediante OpenVINO y PyTorch.
- Soporte de CUDA con PyTorch estándar (guía desactivada por defecto en CUDA).
- Inferencia reproducible mediante `seed` en la generación.
- Salida de audio mono a 22.050 Hz.

## Casos de uso

- Accesibilidad y lectura en voz alta: el modelo convierte texto kashmiri en audio natural en CPU sin servidores externos, adecuado para aplicaciones de lectores de pantalla o documentos en perso-arábigo.
- Alimentación de interfaces de voz locales: al ejecutarse en local y sin cuenta, permite integrar voz kashmiri en software de escritorio o aplicaciones off-line, alejándose de dependencias de API.
- Normalización y locución de cifras: los casos de precios, fechas, horas y teléfonos se resuelven automáticamente; útil en avisos de movilidad, banca o comercio donde los números son frecuentes.
- Locución de contenidos educativos: con seis voces y dos acentos, puede narra historias, lecciones o guías con diferentes perfiles y variaciones regionales.
- Creación de audiolibros y podcasts cortos en kashmiri: la selección de vozes y la posibilidad de fijar semilla permiten reproducir narraciones coherentes entre sesiones.
- Investigación en lingüística y evaluación de TTS: el paquete incluye recetas de entrenamiento, particiones de datos y comparación de tasas de error de caracteres, lo que facilita experimentos reproducibles.
- Generación de datos sintéticos para entrenamiento: el modelo puede usarse para ampliar corpus de audio kashmiri en investigación de reconocimiento de voz, con las precauciones de licencia y calidad pertinentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparación de tasas de error de caracteres entre voces, pero los valores numéricos no se recogen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,7 GB y el modelo se ejecuta en CPU en la documentación oficial.
- GPU recomendadas: no disponibles; la ruta guiada en CPU usa OpenVINO y PyTorch, y la ruta CUDA usa PyTorch estándar.
- Ejecución en GPU de consumo: no se documenta; la propuesta principal es ejecución local en CPU.
- Opciones de despliegue: descarga con `huggingface_hub` y ejecución mediante `inference.py` o la clase `Vaakh`; en CPU con guía rápida (OpenVINO + PyTorch) y en CUDA con PyTorch estándar.
- Latencia y throughput: no disponibles; se recomienda una solicitud por instancia de modelo y el ejemplo fija `torch.set_num_threads(2)` para CPU.
- Ruta guiada: audio potencialmente distinto al de la ruta no guiada por diferencias en temporización y muestreo.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vaakh-TTS | Matcha-TTS + Vocos, kashmiri | no disponible | no aplica | MIT | Hugging Face, ejecución local |
| Bolbosh-checkpoint (GAASH-Lab) | Modelo base de ajuste de Vaakh | no disponible | no aplica | no disponible | Repositorio GAASH-Lab |
| Matcha-TTS (referencia general) | Matcha-TTS multi-idioma | no disponible | no aplica | no disponible | Proyecto abierto |

No se dispone de datos suficientes para comparar métricas de calidad (MCD, CER/WER de audio o MOS) con alternativas; la model card menciona una futura comparación de tasas de error de caracteres, pero no se incluyen cifras en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: las voces son sintéticas y generadas a partir de embeddings aprendidos de grabaciones humanas, por lo que pueden parecerse a personas reales. El autor advierte expresamente contra el uso para suplantación de identidad o para implicar respaldo de una persona.
- Riesgo de alucinación y errores de pronunciación: al ser un modelo TTS, no hay alucinación semántica, pero sí posibles errores de pronunciación en palabras con diacríticos o estructuras poco frecuentes; se recomienda conservar las marcas vocálicas y letras como `ٲ` y `ۭ`.
- Limitaciones de idioma: cubre únicamente kashmiri en perso-arábigo; no soporta otros idiomas ni escrituras como el sharda o latín.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificaciones, pero el autor solicita no usar las voces para suplantar personas; los datos de entrenamiento se publican por separado a través de AI4Bharat, con su propia licencia.
- Producción: una solicitud por instancia de modelo; la ruta guiada en CPU y la de CUDA pueden producir audio distinto; el modelo necesita cargar pesos, código y configuración en la misma carpeta.
- Normalización: el lector numérico tiene reglas y límites documentados en `docs/NORMALIZATION.md`; conviene revisar textos con formatos no habituales antes de sintetizar.
- Compatibilidad: la documentación indica versiones probadas para Python 3.13 en Windows con CPU PyTorch; otras plataformas no están verificadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jibby1729/Vaakh-TTS
- Demo web: https://kashmiri.ai
- Receta de entrenamiento: https://huggingface.co/Jibby1729/Vaakh-TTS/blob/main/docs/TRAINING.md
- Normalización de texto: https://huggingface.co/Jibby1729/Vaakh-TTS/blob/main/docs/NORMALIZATION.md
- Datos y particiones: https://huggingface.co/Jibby1729/Vaakh-TTS/blob/main/data/README.md
- Modelo base Bolbosh: https://github.com/gaash-lab/Bolbosh
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Ejemplos de audio: https://huggingface.co/Jibby1729/Vaakh-TTS/tree/main/examples
