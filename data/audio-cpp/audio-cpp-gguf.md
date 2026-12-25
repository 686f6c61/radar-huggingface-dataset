# audio-cpp/audio.cpp-gguf

## Resumen

`audio-cpp/audio.cpp-gguf` es un repositorio agregador publicado por audio-cpp que contiene conversiones nativas al formato GGUF de decenas de modelos de audio (síntesis de voz, reconocimiento de voz, conversión de voz, separación de fuentes, diarización de hablantes, mejora y superresolución de audio, generación musical y efectos de sonido). No es un modelo único: es un paquete de pesos cuantizados pensados para ejecutarse con la librería audio.cpp (https://github.com/0xShug0/audio.cpp).

El problema que resuelve es la fragmentación del ecosistema de audio: cada modelo original tiene su propio formato, runtime y licencia, y este repositorio los unifica bajo un formato GGUF propio y un runtime común. El pipeline declarado en Hugging Face es text-to-speech y el modelo base principal en los tags es ACE-Music/Ace-Step1.5 (cuantizado), aunque la model card lista más de 80 modelos base de terceros.

Es relevante por su adopción: 12.182.478 descargas y 395 likes a diciembre de 2026, con un tamaño de repositorio de 1768,7 GB y actualización el 24 de diciembre de 2026. La arquitectura concreta depende de cada paquete incluido; el repositorio no documenta parámetros, contexto ni idiomas de forma agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depende del paquete: transformers, TTS/ASR, vocoders y modelos de separación de fuentes (no disponible como valor único) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, BF16, Q8, Q4_0, Q4_K y "original" según el paquete |
| Idiomas soportados | No disponible |
| Licencia | other (licencias heterogéneas por paquete; ver docs/model_licenses.md de audio.cpp) |
| Formato de pesos | GGUF nativo de audio.cpp |

## Arquitectura y entrenamiento

Este repositorio no entrena modelos propios: convierte y cuantiza pesos ya entrenados por terceros a un formato GGUF nativo de audio.cpp, con soporte de carga directa de ficheros, *sidecar embedding* y distintos layouts. Los paquetes abarcan familias heterogéneas: modelos ASR (Canary, Citrinet, Cohere Transcribe, Parakeet, etc.), TTS (Chatterbox, CosyVoice3, Kitten-TTS, Qwen3-TTS, MOSS-TTS, IndexTTS), separación de fuentes (BS-RoFormer), diarización (Sortformer), restauración (MossFormer2, AudioSR), generación musical (ACE-Step 1.5, Stable Audio 3) y efectos de sonido (MOSS-SoundEffect). La arquitectura concreta, el número de parámetros y los datos de entrenamiento de cada modelo subyacente no están documentados en esta ficha; deben consultarse en la ficha del modelo base correspondiente.

El valor técnico añadido está en la cuantización (F32/F16/BF16/Q8/Q4_0/Q4_K por paquete), que reduce la huella de memoria y permite cargar todos los modelos desde un único runtime. La model card advierte de que los paquetes cuantizados se validan con métricas automáticas, pero la calidad percibida por oyentes humanos puede variar; se recomienda validar paquete, backend y ruta de ejecución concretos antes de usar en producción. No se documentan RLHF, DPO ni innovaciones de entrenamiento propias.

## Capacidades

- Paquetes de texto-a-voz (TTS): Chatterbox, Chatterbox Turbo, CosyVoice3, Kitten-TTS, Qwen3-TTS, MOSS-TTS, IndexTTS, Breeze-TTS-2, DotTTS, entre otros.
- Paquetes de reconocimiento de voz (ASR): Canary-180M-Flash, Citrinet-ASR, Cohere-Transcribe y Cohere-Transcribe-2, CrisperWhisper 2.0, Parakeet, VibeVoice-ASR.
- Conversión de voz (voice conversion) y audio-a-audio, según los tags del repositorio.
- Separación de fuentes estéreo y multi-stem (BS-RoFormer, BS-RoFormer-SW con seis stems).
- Diarización de hablantes (Sortformer 4spk).
- Mejora de voz, superresolución y restauración de audio (MossFormer2 SE/SR, AudioSR, DBS/BSRNN/TIGER).
- Generación musical y de efectos de sonido (ACE-Step 1.5, Stable Audio 3, MOSS-SoundEffect v2.0).
- Clasificación y etiquetado de eventos sonoros (AST-AudioSet, CED).
- Ejecución desde un runtime único (audio.cpp) con carga directa de GGUF.
- Soporte multilingüe parcial según el paquete (p. ej. phonon-40m-fr, GigaAM-Multilingual, Qwen3-TTS); no hay cobertura agregada documentada.

## Casos de uso

- Atención al cliente con voz sintética: usar los paquetes TTS (Chatterbox, CosyVoice3 o Qwen3-TTS) para generar respuestas habladas en un flujo IVR, eligiendo la cuantización Q8 para equilibrar calidad y memoria en el servidor de producción.
- Transcripción de reuniones y llamadas: desplegar un paquete ASR (Canary-180M-Flash o Parakeet) junto con Sortformer 4spk para obtener texto con etiquetado de hablante en una sola tubería dentro de audio.cpp.
- Edición y posproducción de audio musical: emplear BS-RoFormer-SW para separar un tema en seis stems y ACE-Step 1.5 o Stable Audio 3 para generar acompañamientos o efectos a partir de una descripción textual.
- Restauración de archivos históricos: combinar MossFormer2 SE (eliminación de ruido), MossFormer2 SR (48 kHz) y AudioSR para limpiar y reescalar grabaciones de baja calidad antes de su publicación.
- Clonación y diseño de voz para accesibilidad: usar paquetes de voice conversion o TTS con capacidad de diseño de voz (Qwen3-TTS-12Hz-1.7B-VoiceDesign, M5-TTS-50M-VoiceClone) para generar locuciones personalizadas en aplicaciones de lectura.
- Etiquetado automático de librerías de audio: desplegar AST-AudioSet o CED en un proceso por lotes que clasifica efectos sonoros y detecta eventos acústicos en catálogos grandes.
- Integración en pipelines CI/CD de audio: cargar directamente los GGUF desde audio.cpp dentro de contenedores Docker para ejecutar pruebas de regresión de calidad de TTS/ASR con métricas automáticas antes de publicar cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas (MMLU, WER, MOS u otras); únicamente advierte de que la calidad percibida de los paquetes cuantizados puede diferir de los modelos originales y recomienda validar con métricas propias.

## Requisitos de hardware

- VRAM: no disponible como cifra agregada; depende del paquete. Como referencia estructural, los paquetes F32 ocupan cuatro veces más que Q8 y los BF16/F16 la mitad que F32. El recuento de parámetros de este repositorio no está verificado y no debe usarse para estimar VRAM.
- El repositorio completo ocupa 1768,7 GB, por lo que no se descarga entero: se selecciona y descarga el directorio del paquete concreto.
- GPU recomendadas: no disponibles en la documentación. Los paquetes Q8 y Q4 permiten ejecución en GPU de consumo y, en muchos casos, en CPU; los paquetes F32 y BF16 requieren GPU de memoria amplia (A100/H100 para los modelos más grandes).
- Opciones de despliegue: runtime audio.cpp como opción principal (carga directa de GGUF, soporte de backends y *sidecar embedding*). No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI, ya que GGUF aquí es el formato propio de audio.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `audio-cpp/audio.cpp-gguf` | Repositorio agregador de audio (TTS, ASR, separación, diarización) | GGUF de audio.cpp | other (heterogénea) | Pública, 12.182.478 descargas |
| Paquetes `mlx-community` (SeedVC-MLX, mel-roformer-mlx, supertonic-3-mlx, wavlm-base-plus-mlx) | Modelos individuales de audio | MLX | Variable por modelo | Pública, orientada a Apple Silicon |
| Modelos base originales (Qwen3-TTS, Qwen3-ASR, VibeVoice, Chatterbox, IndexTTS, etc.) | Modelos individuales sin cuantizar | safetensors/PyTorch | Variable por modelo | Pública, en la ficha de cada modelo |

La diferencia clave es la cobertura: audio.cpp agrupa más de 80 modelos bajo un único formato y runtime, mientras que los modelos base y las conversiones MLX son individuales y tienen licencias y runtimes separados. No hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- Licencias heterogéneas: la licencia "other" del repositorio agrupa paquetes con licencias distintas. Varios son no comerciales o de investigación (Breeze-TTS-2, CrisperWhisper 2.0, ControlFoley CC-BY-NC-4.0, DeFormer CC-BY-NC-4.0, DialogueSidon2 CC-BY-NC-4.0). Hay que revisar la tabla de licencias de la model card y `docs/model_licenses.md` de audio.cpp antes de cualquier uso comercial.
- Licencias dudosas: BS-RoFormer-ep368 indica "checkpoint source undocumented" y BS-RoFormer-SW no declara licencia para su checkpoint.
- Calidad tras cuantización: los paquetes Q4_0/Q4_K y Q8 pueden degradar la percepción humana respecto al original; el único indicio es la validación automática del autor.
- No hay datos sobre sesgos, tasas de error ASR, MOS de TTS ni idiomas cubiertos globalmente; cualquier afirmación de calidad requiere evaluación propia.
- El tamaño de repositorio (1768,7 GB) obliga a descargar solo el directorio necesario; los scripts deben apuntar a rutas específicas.
- Riesgo de huérfanos de compatibilidad: el formato GGUF aquí es propio de audio.cpp y puede no ser interoperable con llama.cpp/Ollama.
- La información de modelos base lista 80+ entradas, pero la model card visible está truncada (la tabla termina en `DotTTS-MF-GGUF`), de modo que el inventario completo no está documentado en esta fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audio-cpp/audio.cpp-gguf
- Proyecto audio.cpp en GitHub: https://github.com/0xShug0/audio.cpp
- Guía de GGUF de audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/gguf.md
- Referencia de licencias de modelos de audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/model_licenses.md
- Licencia de Breeze-TTS-2 (ejemplo de paquete no comercial): https://huggingface.co/BreezeBlue/Breeze-TTS-2/blob/main/LICENSE
- Modelo base principal en tags: https://huggingface.co/ACE-Music/Ace-Step1.5
