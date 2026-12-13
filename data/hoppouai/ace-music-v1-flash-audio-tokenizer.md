# HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer

## Resumen

ACE Music v1 Flash Audio Tokenizer es un tokenizador de audio especializado en música, desarrollado por HoppouAI como un finetune del WannabeTokenizer V3 de ManyOtherFunctions. Su función es convertir audio musical en la secuencia de tokens discretos que el modelo generativo ACE Music v1 Flash lee y escribe, permitiendo así introducir audio real en dicho modelo (por ejemplo, como referencia para generar covers) o producir tokens para entrenar LoRAs. El tokenizador oficial de Flash no es público, por lo que este modelo es una aproximación entrenada para acercarse lo máximo posible a los tokens reales de Flash.

El modelo produce 25 tokens por segundo con IDs en el rango de 0 a 32767, replicando el esquema de Flash. Se entrenó sobre 437 canciones (13,8 horas) generadas por Flash, tomando como objetivo los tokens que Flash escribió para cada una. El checkpoint ocupa 1,7 GB en formato safetensors y mantiene el mismo formato que WannabeTokenizer, de modo que su código de inferencia lo carga sin modificaciones.

Es relevante para investigadores y desarrolladores que trabajan con generación musical y quieren aprovechar el ecosistema de ACE Music v1 Flash sin acceso al tokenizador propietario, aunque con la advertencia de que se trata de una aproximación no oficial y de uso exclusivamente para investigación, aprendizaje y proyectos personales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador de audio neuronal (finetune de WannabeTokenizer V3, derivado de YuE2) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (produce 25 tokens por segundo de audio) |
| Tipos de cuantización | no disponible (checkpoint safetensors de 1,7 GB) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | ace-music-v1-flash-community-license (solo investigación, aprendizaje y proyectos personales; sin uso comercial) |
| Formato de pesos | safetensors (`flash-audiotok-v1.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un tokenizador de audio neuronal fine-tuneado a partir de WannabeTokenizer V3, un tokenizador no oficial creado para YuE2 por ManyOtherFunctions. Hereda el formato de checkpoint y la interfaz de inferencia de WannabeTokenizer, con la particularidad de que no aplica desplazamiento de frame (`head.offset` a 0), tal y como se indica en los metadatos del checkpoint. La salida es una secuencia de IDs de token (0 a 32767) a una tasa de 25 tokens por segundo de audio.

El entrenamiento se realizó sobre 437 canciones (13,8 horas) generadas por ACE Music v1 Flash: 148 canciones propias del autor y 289 generadas específicamente para el entrenamiento a partir de captions variados, de 90 segundos cada una. El objetivo de entrenamiento fueron los tokens que Flash produjo para cada canción. Se completaron 700 pasos, con un coste aproximado de 5 minutos en una sola H100. Se reservaron 20 canciones de Flash como conjunto de validación nunca visto durante el entrenamiento. El porcentaje de tokens coincidentes con los de Flash en ese conjunto pasó del 16,0 % en el paso 0 (WannabeTokenizer V3) al 22,8 % en el paso 700 (versión publicada).

## Capacidades

- Conversión de audio musical en tokens discretos compatibles con el esquema de ACE Music v1 Flash (25 tokens por segundo, IDs 0 a 32767).
- Generación de la secuencia de tokens para el slot Reference del prompt de Flash, lo que permite usar audio real como referencia en la generación de covers.
- Producción de tokens para el entrenamiento de LoRAs sobre ACE Music v1 Flash.
- Script auxiliar `flash_reference.py` que escribe los IDs en `reference.npy` y su representación textual en formato `<|01332|><|08665|>...` en `reference.txt`.
- Selección del fragmento de audio a tokenizar: los 40 segundos más fuertes por defecto, o inicio o canción completa.
- Normalización de sonoridad coherente con WannabeTokenizer: audio fuera del rango de -19 a -13 dBFS se desplaza al borde más cercano antes de tokenizar.
- No soporta tool calling, agentes, visión ni otras capacidades de modelos de lenguaje; su función es exclusivamente de extracción de características (feature extraction) sobre audio.

## Casos de uso

- Generación de covers con ACE Music v1 Flash: tokenizar 40 segundos del fragmento más fuerte de una canción (con voces incluidas) y colocar los tokens en el slot Reference del prompt de Flash, en lugar del valor `none` que usa el código oficial, para mejorar la fidelidad del cover.
- Entrenamiento de LoRAs sobre Flash: producir tokens de audio real para construir datasets de ajuste fino del modelo generativo, aprovechando que la tasa y el rango de IDs coinciden con los de Flash.
- Investigación sobre tokenización musical: comparar la distribución de tokens de este modelo con la de Flash para estudiar la variabilidad y repetición de tokens en distintos tipos de audio.
- Creación de referencias de estilo: extraer tokens de fragmentos instrumentales o vocales concretos para condicionar la generación hacia un timbre, género o producción determinados.
- Preprocesado de pipelines de generación musical: integrar el tokenizador como etapa previa en flujos que alimentan a Flash con audio de entrada real.
- Experimentación académica con YuE2 y WannabeTokenizer: reutilizar el código de inferencia de WannabeTokenizer para probar este checkpoint en tareas de análisis de audio, teniendo en cuenta que no fue probado con YuE2.

## Benchmarks y rendimiento

El autor publica una única métrica: el porcentaje de tokens idénticos a los que escribió Flash en 20 canciones de validación nunca vistas durante el entrenamiento.

| Paso de entrenamiento | Coincidencia con tokens de Flash |
|---|---|
| 0 (WannabeTokenizer V3) | 16,0 % |
| 100 | 21,2 % |
| 200 | 21,8 % |
| 400 | 22,6 % |
| 700 (versión publicada) | 22,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un tokenizador de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 1,7 GB en safetensors, por lo que en fp32 requeriría del orden de 2 GB de memoria, aunque la cifra exacta no se documenta.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia, cualquier GPU con suficiente memoria para cargar el checkpoint debería bastar, aunque no se especifican modelos concretos.
- GPU de consumo: probablemente cabe en GPUs consumer con 4 GB o más de VRAM, pero no se confirma en la documentación.
- Opciones de despliegue: el código de inferencia es el de WannabeTokenizer (`pip install ./Yue2-WannabeTokenizer`), con la clase `WannabeTokenizer` y la función `load_audio`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el entrenamiento de 700 pasos tardó unos 5 minutos en una H100, pero no se documenta el tiempo de inferencia por canción.

## Comparativa con modelos similares

| Modelo | Tipo | Tasa de tokens | Coincidencia con Flash | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash Audio Tokenizer (este) | Tokenizador de audio finetuneado | 25 tokens/s | 22,8 % en validación | ACE Music v1 Flash Community (solo investigación) | Hugging Face, 0 descargas |
| WannabeTokenizer V3 | Tokenizador de audio para YuE2 | no disponible | 16,0 % en validación | propia (YuE2: CC BY-NC 4.0) | Hugging Face |
| Tokenizador oficial de ACE Music v1 Flash | Tokenizador propietario | 25 tokens/s | 100 % (referencia) | no público | no disponible |

No se dispone de datos de otros tokenizadores musicales comparables en la información proporcionada.

## Limitaciones y advertencias

- No es el tokenizador oficial de Flash: es una aproximación aprendida a partir de canciones generadas por Flash, con una coincidencia del 22,8 % en el conjunto de validación.
- Todas las canciones de entrenamiento fueron generadas por Flash, por lo que el rendimiento con grabaciones reales será peor que con audio sintético.
- Menor variedad de tokens que Flash: en las canciones de validación el 53,7 % de los tokens son distintos entre sí, frente al 66 % de Flash, y la repetición consecutiva del mismo token es más frecuente.
- Diseñado específicamente para Flash; no se ha probado con YuE2.
- No aplica desplazamiento de frame (`head.offset` a 0); si el código propio desplaza los tokens un frame, la coincidencia cae a aproximadamente el 1 %.
- Licencia restrictiva: solo investigación, aprendizaje y proyectos personales; el uso comercial no está permitido. Además, WannabeTokenizer y los modelos subyacentes tienen sus propias licencias, y el lado YuE2 es CC BY-NC 4.0.
- Modelo independiente no afiliado ni respaldado por ACE Music, aunque compartido con su visto bueno.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe una divergencia sistemática respecto a los tokens reales de Flash.
- Sin información sobre sesgos, idiomas o rendimiento en dominios musicales distintos de los captions usados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
- Modelo base WannabeTokenizer V3: https://huggingface.co/ManyOtherFunctions/Yue2-WannabeTokenizer
- ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Licencia (en el repositorio): LICENSE
- Aviso legal (en el repositorio): NOTICE
