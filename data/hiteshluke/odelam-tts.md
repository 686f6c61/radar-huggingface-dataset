# hiteshluke/odelam-tts

## Resumen

Odelam TTS es un modelo de síntesis de voz (text-to-speech) multilingüe publicado por Zyot Lab bajo la cuenta hiteshluke, diseñado para ejecutarse de forma completamente local y sin conexión. Se distribuye en formato ONNX, sin dependencias de PyTorch, y ocupa 0,4 GB en el repositorio de Hugging Face. El modelo deriva de Supertone/supertonic-3 y se presenta como una versión modificada y destilada orientada a la inferencia en dispositivo (on-device) con generación en tan solo 2 o 4 pasos.

El modelo cubre 31 idiomas (entre ellos castellano, inglés, alemán, francés, japonés, coreano, hindi y ucraniano) y ofrece 23 voces (11 femeninas y 12 masculinas), todas utilizables en cualquier idioma soportado. Su propuesta principal es la velocidad y la ligereza: el autor reporta una velocidad aproximadamente 4x superior al tiempo real en un CPU de sobremesa (Intel i5-12600K) y una tasa de error de palabra (WER) del 0,9% en inglés con 2 pasos.

La relevancia de este modelo radica en su enfoque offline y su licencia permisiva para casos de uso moderados: es gratuito para uso personal, investigación y comercial hasta 100.000 usuarios, con una licencia Enterprise para volúmenes superiores. Esto lo hace atractivo para aplicaciones de accesibilidad, lectores de pantalla, asistentes locales y despliegues en entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de voz basado en Supertone/supertonic-3 (destilado y modificado), exportado a ONNX; generación en 2 o 4 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; no dispone de contexto textual) |
| Tipos de cuantizacion | no disponible (formatos ONNX sin detallar) |
| Idiomas soportados | 31: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | odelam-openrail-m (gratuita para uso personal, investigación y comercial hasta 100.000 usuarios; Enterprise por encima) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,4 GB |
| Voces | 23 (11 femeninas, 12 masculinas), con estilos como cute, bubbly, sweet y natural |
| Dependencias | ONNX Runtime, NumPy, SoundFile (sin PyTorch) |

## Arquitectura y entrenamiento

El modelo se describe como una versión modificada y destilada de Supertone/supertonic-3, entrenada para generar audio en solo 2 o 4 pasos de inferencia. La carpetilla destaca que la calidad es equivalente entre 2 y 4 pasos en inglés (WER 0,009 en ambos casos), lo que sugiere un proceso de destilación que reduce la profundidad del proceso de generación. Los pesos se distribuyen únicamente en formato ONNX, lo que permite inferencia con ONNX Runtime sin necesidad de frameworks de aprendizaje profundo completos.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio cuenta con 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de un lanzamiento reciente (creado el 16 de diciembre de 2026 y actualizado el 28 de diciembre de 2026). La identidad del autor se asocia a codekinstech pvt ltd, según los resultados de búsqueda.

## Capacidades

- Síntesis de voz en 31 idiomas, incluyendo castellano, inglés, alemán, francés, italiano, portugués, japonés, coreano, hindi, árabe y ucraniano.
- 23 voces seleccionables (11 femeninas y 12 masculinas), cada una disponible en todos los idiomas soportados.
- Estilos de voz diferenciados: `odelam_F3` (cute), `odelam_F4` (bubbly), `odelam_F5` (sweet) y `odelam_F6` (natural).
- Modo de generación configurable: 2 pasos (mayor velocidad) o 4 pasos (máxima calidad).
- Ejecución completamente local y offline, sin API key ni conexión a internet tras la descarga.
- Salida de audio en formato WAV mediante la librería SoundFile.
- Integración sencilla desde línea de comandos (`python odelam.py`) o desde Python (`from odelam import Odelam`).
- Compatible con ONNX Runtime, lo que facilita el despliegue en CPU, GPU y dispositivos periféricos.
- Demo interactiva en navegador mediante Hugging Face Spaces, con el texto procesado en el dispositivo del usuario.

No se mencionan capacidades de clonación de voz, control de emociones fino, tool calling ni razonamiento multi-paso, al tratarse de un modelo exclusivamente de síntesis de voz.

## Casos de uso

- **Lectores de pantalla y accesibilidad local:** el modelo puede convertir texto en voz en tiempo real directamente en el dispositivo del usuario, sin depender de servicios en la nube, gracias a su ejecución offline y su velocidad (~4x tiempo real en CPU). Adecuado para aplicaciones de accesibilidad en equipos sin conectividad.
- **Atención al cliente en modo degradado o sin red:** para sistemas que necesitan respuestas de voz cuando la conexión a internet falla o en entornos aislados (industria, sanidad, aviación), el modelo genera audio localmente con 31 idiomas y 23 voces.
- **Asistentes de voz integrados en aplicaciones de escritorio o móviles:** integrando los archivos ONNX con ONNX Runtime, una aplicación puede sintetizar respuestas de voz sin incluir el peso de un framework completo de aprendizaje profundo (0,4 GB de repositorio).
- **Generación de audiolibros o contenido educativo multilingüe:** la disponibilidad de 23 voces y estilos (cute, bubbly, sweet, natural) permite producir narraciones con distintas voces y tonos en 31 idiomas, útil para materiales educativos y audioguías.
- **Locuciones para vídeos y demos de producto:** el modo de 2 pasos permite generar narraciones rápidamente en un CPU de sobremesa para prototipos, demos y vídeos internos sin contratar servicios de TTS en la nube.
- **Sistemas embebidos y dispositivos IoT con limitaciones de recursos:** la distribución en ONNX y la ausencia de dependencia de PyTorch hacen viable la integración en dispositivos con recursos moderados que requieren síntesis de voz local.
- **Procesamiento de textos en castellano para inicialización de procesos internos:** la inclusión del idioma `es` en la lista de 31 idiomas permite usos en aplicaciones de lectura de notificaciones, avisos internos y contenido corporativo en castellano, con la advertencia de que el rendimiento en castellano se reporta junto a japonés y coreano con WER de 0,135 en 2 pasos y 0,102 en 4 pasos.

## Benchmarks y rendimiento

El autor publica tasas de error de palabra (WER) medidas con reconocimiento de voz Whisper-small (cuanto menor, mejor):

| Idioma | 2 pasos | 4 pasos |
|---|---|---|
| Inglés | 0,009 | 0,009 |
| Japonés, coreano, castellano | 0,135 | 0,102 |
| Francés | 0,558* | 0,146 |
| Ucraniano | 0,145 | 0,163 |
| Alemán | 0,209 | 0,196 |
| Vietnamita | 0,353 | 0,226 |
| Esloveno | 0,323 | 0,235 |
| Eslovaco | 0,372 | 0,268 |
| Letón | 0,568 | 0,524 |

Notas del autor: en inglés se usaron 40 frases cortas; en el resto, 12 frases más difíciles por idioma (japonés y coreano por carácter). Parte del error se atribuye al propio reconocedor de voz. El asterisco indica que una frase fue mal interpretada por el reconocedor. El resto de idiomas no se han evaluado.

Rendimiento declarado: aproximadamente 4x más rápido que el tiempo real en un CPU Intel i5-12600K. No se proporcionan datos de latencia por frase ni throughput en GPU.

## Requisitos de hardware

- **VRAM estimada:** no se detalla. El repositorio ocupa 0,4 GB, por lo que la huella de memoria es reducida; el modelo está diseñado principalmente para ejecución en CPU.
- **GPU recomendadas:** no se especifican. El modelo se describe como apto para CPU de sobremesa (Intel i5-12600K como referencia), y por su formato ONNX probablemente funcione en GPU mediante el proveedor de ejecución de ONNX Runtime.
- **Consumer GPU:** no hay datos específicos sobre compatibilidad con tarjetas como RTX 4090; el autor enfatiza la ejecución en CPU.
- **Despliegue:** ONNX Runtime (Python), línea de comandos con `odelam.py` o integración desde Python con `from odelam import Odelam`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- **Latencia y throughput:** alrededor de 4x velocidad real en CPU Intel i5-12600K; sin cifras concretas en GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros modelos TTS. Se indica a continuación la información disponible del único referente mencionado (modelo base):

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Odelam TTS (hiteshluke/odelam-tts) | TTS ONNX destilado | 31 | ONNX | odelam-openrail-m (gratuita hasta 100.000 usuarios) | Hugging Face (0 descargas) |
| Supertone/supertonic-3 | TTS (modelo base) | no disponible | no disponible | no disponible | no disponible |

Para el resto de modelos TTS de la misma categoría (por ejemplo, voces open source del ecosistema TTS) no hay datos proporcionados en esta consulta, por lo que la comparativa se limita a lo anterior.

## Limitaciones y advertencias

- **Sesgos conocidos:** no se documentan sesgos específicos en la información proporcionada.
- **Riesgo de alucinación:** al ser un modelo TTS, el riesgo no es de alucinación textual, sino de pronunciación incorrecta o inteligibilidad reducida en idiomas distintos del inglés; el WER llega a 0,568 en 2 pasos en letón y 0,558 en 4 pasos en francés.
- **Limitaciones de idioma:** el rendimiento solo se ha evaluado para inglés, japonés, coreano, castellano, francés, ucraniano, alemán, vietnamita, esloveno, eslovaco y letón. El resto de los 31 idiomas no tiene puntuaciones publicadas.
- **Restricciones de licencia:** la licencia `odelam-openrail-m` permite uso personal, investigación y comercial hasta 100.000 usuarios; por encima de ese umbral se requiere una licencia Enterprise de Zyot Lab. Es obligatorio notificar a los usuarios que la voz es generada por IA. Deben revisarse los términos completos de la licencia (`ODELAM_LICENSE.md`) y de Open RAIL-M.
- **Caveat de producción:** el modelo tiene 0 descargas y 0 likes en el momento de la consulta; el repo se creó el 16 de diciembre de 2026, por lo que la madurez y estabilidad en producción no están validadas por la comunidad. El idioma castellano comparte métricas agrupadas con japonés y coreano, con WER por encima del 10% en los dos modos de pasos.
- **Sin datos de parámetros totales ni de cuantizaciones disponibles:** estos datos podrían ser relevantes para una integración muy ajustada en dispositivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiteshluke/odelam-tts
- Licencia Odelam: https://huggingface.co/hiteshluke/odelam-tts/blob/main/ODELAM_LICENSE.md
- Demo interactiva: https://huggingface.co/spaces/hiteshluke/odelam-tts-demo
- Licencia Enterprise: https://codekins.tech
- Repositorio de datasets del autor: https://huggingface.co/hiteshluke/datasets
- Modelo base: Supertone/supertonic-3
