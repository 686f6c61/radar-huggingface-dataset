# JilapiAi/Stem-Fission-Karaoke-Desk

## Resumen
Stem Fission Karaoke Desk no es un modelo nuevo, sino un repositorio de guía de configuración y scripts auxiliares publicado por JilapiAi bajo licencia MIT para ejecutar localmente **Stem Fission**, un sistema de separación de fuentes musicales desarrollado por Meta (facebookresearch). El repositorio no contiene pesos: instruye cómo descargar el modelo y el código oficiales desde las páginas de Meta y añade un script (`scripts/separate.py`) que, además de separar una canción en cuatro pistas, construye pistas de karaoke (instrumental) y acapella.

Stem Fission transforma un archivo de audio musical terminado en cuatro WAV de la misma duración: voz (`vocals.wav`), batería (`drums.wav`), bajo (`bass.wav`) y resto de instrumentos (`other.wav`). Meta publica además un tercer modelo, `dereverb-v1-Large`, orientado a separar una voz ya aislada en señal seca y reverberación.

Es relevante ahora porque facilita la puesta en marcha reproducible (Python 3.12, `uv`, scripts para macOS/Linux/Windows) de un pipeline de separación de fuentes con requisitos moderados (1,8 GB de pesos para `v1-Small` y 4,1 GB para `v1-Large`), lo que permite ejecutarlo en portátiles o equipos con GPU de consumo. La información disponible no detalla arquitectura interna, número de parámetros ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (repositorio de guía y scripts); los pesos pertenecen a Meta y se descargan desde sus páginas |
| Formato de pesos | no disponible (el repositorio no incluye pesos) |

Otros datos técnicos disponibles:

| Parametro | Valor |
|---|---|
| Versiones del modelo | `v1-Small`, `v1-Large` y `dereverb-v1-Large` |
| Salidas por canción | 4 WAV (`vocals.wav`, `drums.wav`, `bass.wav`, `other.wav`) |
| Requisito de Python | 3.11 o superior (entorno de ejemplo con 3.12) |
| Librería | `stem-fission` (instalada desde GitHub de Meta) |
| Dependencias adicionales | `uv`, Git, ffmpeg (solo para MP3/FLAC y exportación no WAV) |
| Documentación para agentes | `SKILL.md` y `prompts.md` |

## Arquitectura y entrenamiento
La información proporcionada no describe la arquitectura de red, el número de parámetros ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO o técnicas como decodificación especulativa). Se indica únicamente que el modelo es propiedad de Meta y que el código se instala con `pip install git+https://github.com/facebookresearch/stem-fission`, descargándose los pesos desde las páginas oficiales de Meta.

Sí se especifican dos variantes de calidad y tamaño: `v1-Small` (1,8 GB en disco, 4 GB de VRAM en bf16, calidad por defecto `medium` y unas 40 veces más rápido que `v1-Large`) y `v1-Large` (4,1 GB en disco, 7 GB de VRAM en bf16, calidad por defecto `highest`, que es la más lenta). El tercer modelo, `dereverb-v1-Large`, actúa sobre voces ya aisladas para separar señal seca y reverberación.

## Capacidades
- Separación de fuentes musicales en cuatro pistas: voz, batería, bajo y "other".
- Generación de pista de karaoke e instrumental a partir de los stems.
- Generación de acapella a partir de la pista vocal.
- Procesamiento por lotes de carpetas y canciones completas en local.
- Ejecución en CPU (más lenta) o GPU (recomendada por Meta).
- Soporte de lectura de WAV, MP3, FLAC y otros formatos mediante ffmpeg/TorchCodec, y exportación de copias en MP3 o FLAC.
- Flujo guiado para agentes de IA mediante `SKILL.md` y `prompts.md`.
- No se documentan capacidades de texto, visión, tool calling ni razonamiento multi-paso.

## Casos de uso
- Pistas de karaoke caseras: a partir de una canción en MP3, el script `separate.py` genera `vocals.wav` y una mezcla instrumental para cantar encima.
- Acapellas para remezclas: el flujo extrae la pista vocal aislada (`vocals.wav`) sin el resto de la instrumentación.
- Referencias de práctica para músicos: se obtienen pistas de batería y bajo separadas para estudiar o tocar sobre ellas.
- Limpieza de voces con `dereverb-v1-Large`: cuando ya se dispone de una voz aislada, se separa la señal seca de la reverberación antes de integrarla en una mezcla.
- Edición de vídeo y montajes: las pistas `other.wav` o `drums.wav` sirven como fondos musicales limpios ajustables en volumen o duración.
- Procesado por lotes de archivo musical propio: con el modo local se pueden procesar carpetas completas sin subir material a servicios externos.
- Automatización asistida por agentes: `SKILL.md` y `prompts.md` guían a un asistente de IA en la instalación y la ejecución de la separación en un equipo local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Tampoco se proporcionan medidas de latencia ni de throughput más allá de la referencia cualitativa de que `v1-Small` es aproximadamente 40 veces más rápido que `v1-Large`.

## Requisitos de hardware
- VRAM estimada en bf16: 4 GB para `v1-Small` y 7 GB para `v1-Large`, según la model card de Meta.
- Espacio en disco para pesos: 1,8 GB (`v1-Small`) y 4,1 GB (`v1-Large`).
- GPU: Meta recomienda encarecidamente usar GPU, aunque no es obligatoria; la CPU funciona más despacio. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: por las cifras de VRAM en bf16 (4 GB y 7 GB), cualquier GPU de consumo con al menos 4-7 GB libres entraría en el rango teórico, aunque el documento no lo confirma con pruebas.
- Despliegue: instalación local con `uv` y Python 3.12 sobre Windows, macOS o Linux mediante `scripts/quickstart.sh` o `scripts/quickstart.bat`; también se menciona la posibilidad de ejecutarlo en Google Colab (no probado) y una demo comunitaria en Hugging Face Spaces limitada a los primeros 10-60 segundos de una canción.
- Software auxiliar: ffmpeg para MP3/FLAC y exportación no WAV, Git para instalar el paquete oficial desde GitHub.
- Rendimiento: no se ofrecen cifras de latencia o throughput más allá de la comparación relativa entre `v1-Small` y `v1-Large`.
- Estado de las pruebas: el quick start de Linux fue probado para la guía; el `.bat` de Windows y el flujo en Colab no se probaron.

## Comparativa con modelos similares
No se detallan en la información disponible otros modelos de separación de fuentes con los que establecer una comparativa cuantitativa (parámetros, contexto, benchmarks). La única comparación interna es entre las propias variantes de Stem Fission:

| Modelo | Tamaño en disco | VRAM (bf16) | Calidad por defecto | Velocidad relativa | Uso recomendado |
|---|---|---|---|---|---|
| `v1-Small` | 1,8 GB | 4 GB | medium | ~40x más rápido que `v1-Large` | Portátiles, CPU, borradores rápidos |
| `v1-Large` | 4,1 GB | 7 GB | highest (más lenta) | Referencia | Mayor calidad en GPU |
| `dereverb-v1-Large` | no disponible | no disponible | no disponible | no disponible | Separar voz seca y reverberación sobre voces ya aisladas |

## Limitaciones y advertencias
- El repositorio no contiene pesos ni modelo: es una guía y un conjunto de scripts; cualquier uso real depende de descargar el modelo y el código de Meta.
- La licencia MIT aplica al contenido de este repositorio; los pesos y el código subyacente pertenecen a Meta y sus condiciones deben verificarse en las páginas oficiales de Meta antes de uso comercial.
- La demo en Hugging Face Spaces solo procesa los primeros 10-60 segundos de una canción según su propia página, y no fue probada en la guía.
- El flujo para Windows (`quickstart.bat`) y el de Google Colab no fueron probados.
- No se dispone de datos sobre sesgos, tasas de alucinación (en un modelo de audio, artefactos o residuos en los stems), limitaciones de idioma ni calidad por tipo de música.
- La ejecución en CPU es considerablemente más lenta; Meta recomienda GPU.
- No se especifican formatos de pesos, esquemas de cuantización ni versiones adicionales del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/JilapiAi/Stem-Fission-Karaoke-Desk
- README completo: https://huggingface.co/JilapiAi/Stem-Fission-Karaoke-Desk/blob/main/README.md
- Guía para agentes: https://huggingface.co/JilapiAi/Stem-Fission-Karaoke-Desk/blob/main/SKILL.md
- Prompts para agentes: https://huggingface.co/JilapiAi/Stem-Fission-Karaoke-Desk/blob/main/prompts.md
- Script auxiliar: https://huggingface.co/JilapiAi/Stem-Fission-Karaoke-Desk/blob/main/scripts/separate.py
- Repositorio oficial de Meta: https://github.com/facebookresearch/stem-fission
- Demo comunitaria en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/stem-fission
- Instalador de uv: https://astral.sh/uv/
- Referencia arXiv: arxiv:2612.27694 (según etiquetas del repositorio)
