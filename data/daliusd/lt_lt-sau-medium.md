# daliusd/lt_LT-sau-medium

## Resumen

lt_LT-sau-medium es una voz en lituano para el sintetizador de voz Piper, fine-tuneada por Dalius Dobravolskas a partir de los audios del hablante SAU del corpus SING (CLARIN-LT). El modelo se distribuye como archivos ONNX y se integra en el pipeline `text-to-speech` de Hugging Face con la librería `piper`, permitiendo síntesis local sin conexión en un ordenador convencional.

La ficha es relevante porque documenta un caso real de fine-tuning acotado sobre `rhasspy/piper-voices`, con licencia no estándar (NewGenLTU Open RAIL-D 1.0), requisitos de etiquetado de audio generado por IA y restricciones del corpus de origen. Resulta útil para equipos que necesiten una voz lituana en ASR/TTS de coste bajo (por ejemplo, para prototipos, accesibilidad o generación de datasets de entrenamiento en lenguas poco representadas), además de una referencia sobre obligaciones regulatorias (EU AI Act y atribución) al publicar audio sintético.

Tamaño del repositorio: 0,9 GB. Frecuencia de muestreo: 22.050 Hz, un solo hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis TTS estilo Piper (VITS), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz; no procesa longitud de contexto en tokens) |
| Tipos de cuantizacion | no disponible (se distribuye un único archivo ONNX `.onnx` y `.onnx.json`) |
| Idiomas soportados | lt (lituano) |
| Licencia | NewGenLTU Open RAIL-D 1.0 (licencia `other`, enlace LICENSE) |
| Formato de pesos | ONNX (`lt_LT-sau-medium.onnx`, `.onnx.json`); checkpoint de entrenamiento `.ckpt` con estado del optimizador |

Datos adicionales: la síntesis requiere Piper 1.9 o superior, que incorpora el fonemizador lituano. Ajustes por defecto recomendados por el autor: `length_scale` 1.1 y `noise_w` 0.5.

## Arquitectura y entrenamiento

El modelo es una voz Piper basada en VITS, exportada a ONNX para inferencia local con `piper`. El fine-tuning parte de `rhasspy/piper-voices`, concretamente de la voz `pl_PL-darkman-medium` (polaco, dataset CC0), que a su vez fue reentrenada en noviembre de 2026 desde `nl_BE-rdh-medium` (flamenco, dataset CC0). El propio autor indica que esta cadena no desciende de la voz `lessac`, cuyas grabaciones excluyen el uso comercial, lo que permite uso comercial bajo la licencia específica del modelo.

Datos empleados: 9.811 clips (12,6 h tras recortar silencios) del hablante SAU del Lithuanian Text-to-Speech Synthesis Corpus (SING) de CLARIN-LT, procedentes de la State Digital Solutions Agency. Las transcripciones se enriquecieron con marcas de acento (stress marks) revisadas frente a diccionarios. Entrenamiento: 850 épocas, batch size 32; la voz publicada corresponde a la última época (849). El repo incluye el checkpoint `lt_LT-sau-medium-e849.ckpt` con estado del optimizador, necesario solo para continuar el entrenamiento.

## Capacidades

- Sintetiza voz en lituano a partir de texto, con salida a 22.050 Hz y un único hablante.
- Funciona completamente en local y sin conexión a internet (inferencia ONNX con Piper).
- Responde a marcas de acento en el texto si se usa la script auxiliar `piper_accented.py` del repositorio `lithuanian-tts-research`, evitando la ambigüedad de homógrafos (por ejemplo, *namõ* frente a *nãmo*).
- Opción `--tune-circumflex` en la script de síntesis para ajustar duraciones y distinguir pares como *klaũsė* y *kláusė*.
- Sin capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es un modelo exclusivamente de texto a voz.
- No soporta idiomas distintos del lituano.

## Casos de uso

- Prototipado de asistentes de voz en lituano: permite generar audio desde texto para validar diálogos y calidad prosódica antes de invertir en voces comerciales, ejecutándose en CPU.
- Accesibilidad y lectura de contenidos: conversión de artículos, avisos institucionales o edictos en lituano a audio para usuarios con discapacidad visual; requiere escribir números y abreviaturas en palabras.
- Generación de datasets de entrenamiento: la licencia permite usar el modelo y sus derivados para entrenar otros sistemas de tecnología del lenguaje, por lo que puede alimentar pipelines de ASR o de evaluación en lituano.
- Locución sintética para vídeos internos o material de divulgación: al ser audio DI, debe etiquetarse como generado por máquina; útil cuando no se necesita una voz humana real.
- Integración en aplicaciones de escritorio Linux/macOS/Windows con Piper embebido (por ejemplo, notificaciones de sistemas de monitorización o lectura de logs resumidos en audio local).
- Evaluación y benchmarking de fonemizadores lituanos: los ejemplos de homógrafos del repositorio permiten medir la calidad de la acentuación automática de otros sistemas frente a esta voz.
- Investigación sobre licencias RAIL y cumplimiento del EU AI Act: el caso ilustra cómo aplicar etiquetado de disponibilidad y restricciones de uso a un modelo derivado de un corpus público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye muestras de audio de ejemplo (frases cotidianas, un cuento y homógrafos) generadas con texto marcado con acentos y `--tune-circumflex`, pero no métricas objetivas (MOS, WER, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por su tamaño de repositorio (0,9 GB, incluyendo el checkpoint de entrenamiento) y la naturaleza de Piper ONNX, el modelo puede ejecutarse en CPU.
- GPU: no se especifican GPU recomendadas; la inferencia con Piper se plantea en ordenador convencional sin tarjeta gráfica dedicada.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.), aunque es probable que la CPU sea suficiente; el autor no confirma cifras concretas.
- Opciones de despliegue: `piper-tts>=1.9` (línea de comandos y librería), con el script auxiliar `piper_accented.py` para acentos y ajuste de circunflejo; integración mediante Piper embebido. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son específicos de LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lt_LT-sau-medium | VITS / Piper (ONNX) | lituano | no disponible | no aplica | NewGenLTU Open RAIL-D 1.0 | Hugging Face y repo del estudio |
| pl_PL-darkman-medium | VITS / Piper (base del fine-tune) | polaco | no disponible | no aplica | CC0 (dataset) | `rhasspy/piper-voices` |
| nl_BE-rdh-medium | VITS / Piper (base intermedia) | flamenco | no disponible | no aplica | CC0 (dataset) | `rhasspy/piper-voices` |

Los tres comparten la misma familia Piper, por lo que la comparación se centra en idioma y licencia; no hay datos de parámetros ni de rendimiento publicados para ninguno de ellos en la información disponible. Alternativas específicas de TTS en lituano (por ejemplo, otras voces Piper lituanas o modelos neuronales como Coqui/Tortoise) no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- Sin marcas de acento, el modelo puede acentuar incorrectamente homógrafos y palabras ausentes de la lista de Piper; se recomienda usar `kirtis` y `piper_accented.py`.
- Los números y abreviaturas deben escribirse en palabras antes de la síntesis.
- Sin `--tune-circumflex`, los diptongos *aũ, aĩ, eĩ* pueden sonar como *áu, ái, éi*, y una *ą̃* final acentuada puede recortarse.
- Todo el audio generado es sintético (DI); la licencia exige etiquetarlo como generado por máquina si se publica y avisar a las personas de que hablan con una máquina.
- Restricciones de uso impuestas por la licencia (párrafo 3 y Anexo A): prohíben desinformación, suplantación de identidad y usos ilegales; el párrafo 5(v) limita el uso del corpus y sus derivados a entrenamiento de modelos, desarrollo de tecnología del lenguaje y creación de datasets.
- Si se distribuye la voz o derivados, hay que incluir la licencia, mantener los avisos y declarar los cambios efectuados.
- El hablante del corpus es anónimo; no debe intentarse su identificación.
- El modelo está entrenado solo en lituano; puede degradarse ante texto con mezcla de idiomas o extranjerismos.
- La autoría indicada no implica respaldo de la State Digital Solutions Agency, la Universidad de Vilnius, UAB „Intelektika" ni de la financiación europea.
- Al ser una única voz de un único hablante, no hay variedad de registro ni de género; para producción multi-voz habrá que combinar otras voces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daliusd/lt_LT-sau-medium
- Corpus SING (CLARIN-LT): https://hdl.handle.net/20.500.11821/98
- Script de síntesis con acentos: https://github.com/daliusd/lithuanian-tts-research/blob/main/synthesis/piper_accented.py
- Instrucciones de síntesis: https://github.com/daliusd/lithuanian-tts-research/blob/main/synthesis/README.md
- Código de entrenamiento: https://github.com/daliusd/lithuanian-tts-research/tree/main/training
- Marcador de acentos lituano `kirtis`: https://github.com/Algiras/kirtis
- Página oficial de la licencia: https://sitti.vdu.lt/newgenltu-openrail-d-license/
- Notas de licencias de Piper: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md
- Muestras de audio (frases cotidianas): samples/kasdiena.mp3
- Muestras de audio (cuento): samples/pasakojimas.mp3
- Muestras de audio (homógrafos): samples/homografai.mp3
