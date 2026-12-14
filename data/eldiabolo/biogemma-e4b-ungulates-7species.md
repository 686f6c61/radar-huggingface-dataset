# ElDiabolo/BioGemma-E4B-Ungulates-7Species

## Resumen

BioGemma-E4B-Ungulates-7Species es un adaptador LoRA de tipo audio-text-to-text desarrollado por ElDiabolo sobre el modelo base google/gemma-4-E4B-it. Su propósito es el reconocimiento y la clasificación bioacústica de vocalizaciones de siete especies de ungulados (vaca, cabra, caballo, cerdo, caballo de Przewalski, oveja y jabalí), así como la estimación de valencia emocional (estado de bienestar) a partir del audio. Se enmarca en la competición White Circle Halo (pista ft-gemma) y está orientado a la investigación en bioacústica y bienestar animal.

El adaptador congela la torre de audio del modelo base y entrena únicamente un LoRA sobre el modelo de lenguaje, con rango 32 y alpha 64, en precisión BF16 sobre una GPU H100. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors, por lo que requiere cargar el modelo base para su uso.

Su relevancia radica en que demuestra que un ajuste fino ligero sobre un modelo multimodal de audio puede multiplicar con creces la precisión de identificación de especie frente al modelo base, con una mejora de 78,1 puntos porcentuales en la tarea de clasificación de siete especies sobre animales no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal audio-texto (modelo base google/gemma-4-E4B-it) |
| Parametros totales | No disponible (adaptador LoRA con r=32, alpha=64; el recuento total depende del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-E4B-it, un modelo multimodal que acepta audio y texto. El entrenamiento congela la torre de audio (audio_tower) y aplica un LoRA únicamente sobre el modelo de lenguaje, con rango 32 y alpha 64, en BF16 sobre una única GPU H100 mediante la infraestructura Modal. Se utilizó el framework White Circle Halo 1.3.0 en su modo nativo de audio SFT (audio_sft).

Los datos de entrenamiento provienen de dos conjuntos: ElDiabolo/Ungulates-7Species-QA, con vocalizaciones de siete especies de ungulados, y ElDiabolo/SoundWel-QA, derivado de la base de datos SoundWel (Briefer et al., 2022). La evaluación se realizó con una separación estricta por animal (animal-ID-disjoint), de modo que los animales del conjunto de test no aparecen en entrenamiento. El modelo card reporta también una variante con r=16 detenida tempranamente para la tarea de valencia.

## Capacidades

- Clasificación de especie de ungulados a partir de audio, entre siete clases: vaca, cabra, caballo, cerdo, caballo de Przewalski, oveja y jabalí.
- Estimación de valencia emocional (estado de bienestar) en vocalizaciones de ungulados.
- Respuesta a tareas múltiples sobre audio de cerdo (contexto, bienestar y frecuencia) según el conjunto SoundWel.
- Procesamiento audio-texto: recibe audio y devuelve texto estructurado como respuesta.
- Especialización en bioacústica; no se documentan capacidades generales de texto, código o matemáticas más allá de las heredadas del modelo base.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Monitorización de bienestar animal en explotaciones ganaderas: el adaptador clasifica vocalizaciones de vaca, cerdo, cabra y oveja, y estima valencia, lo que permite detectar estrés o malestar a partir de audio ambiental continuo.
- Investigación en bioacústica de campo: identificación automática de especie en grabaciones de ungulados salvajes y domésticos, incluido el caballo de Przewalski y el jabalí, reduciendo el etiquetado manual.
- Conservación de especies: seguimiento acústico pasivo de poblaciones de jabalí y caballo de Przewalski en hábitats naturales mediante sensores de audio desplegados.
- Evaluación de bienestar en transporte y mataderos: análisis de vocalizaciones para auditar condiciones de manejo, apoyándose en la tarea de valencia del conjunto SoundWel.
- Sistemas de alerta temprana en granjas: detección de vocalizaciones asociadas a dolor o estrés para activar avisos al personal veterinario.
- Herramienta de anotación asistida para investigadores: preetiquetado de grandes archivos de audio que luego se revisan manualmente, aprovechando la mejora de 78,1 puntos sobre el modelo base en la tarea de siete especies.

## Benchmarks y rendimiento

Resultados reportados en el model card sobre animales no vistos (evaluación animal-ID-disjoint):

| Benchmark / tarea (n) | Base E4B-it | Solo duración | BioGemma 7 especies (r=32) | Silencio | Intercambio |
|---|---:|---:|---:|---:|---:|
| Especie de ungulado, 7 clases (105) | 6,7 % | 50,5 % | 84,8 % (F1 0,845; +78,1 pts) | 14,3 % | 3,8 % |
| SoundWel, 5 tareas en cerdo (450) | 46,7 % | — | 78,4 % / 79,1 % (contexto 80,0 %, bienestar 76,0 %, frecuencia 97,0 %) | 46,7 % | 17,8 % |
| Valencia en 6 especies de ungulados (142) | 49,3 % | 54,9 % | 52,8 % (r=16 con parada temprana: 60,6 % forzado) | 50,0 % | 47,2 % |

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base google/gemma-4-E4B-it, cuyo tamaño no se detalla en la información disponible.
- Entrenamiento realizado en una única GPU H100 en BF16.
- VRAM estimada para inferencia: no disponible; depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponible; el entrenamiento usó H100. No se confirma que quepa en GPU de consumo.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la librería peft sobre el modelo base; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioGemma-E4B-Ungulates-7Species | Adaptador LoRA (base E4B) | No disponible | Bioacústica de ungulados | Gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | Audio-texto general | Gemma | Hugging Face |
| Alternativas especializadas en bioacústica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La tarea de valencia emocional muestra un rendimiento modesto (52,8 % con r=32), apenas por encima del modelo base y por debajo del clasificador basado solo en duración (54,9 %); la variante r=16 alcanza 60,6 % solo con forzado.
- El modelo está especializado en siete especies de ungulados; no se documenta su comportamiento en otras especies o dominios de audio.
- Riesgo de alucinación y de respuestas incorrectas en audio fuera de distribución o con ruido de fondo; el model card reporta un 3,8 % de acierto en la condición de intercambio (swap), lo que indica sensibilidad a perturbaciones.
- La licencia Gemma impone restricciones de uso comercial; es necesario revisar los Gemma Terms of Use antes de desplegar en producción.
- Es un ajuste fino comunitario independiente, no afiliado ni respaldado por Google.
- Idiomas soportados y longitud de contexto no documentados.
- Requiere cargar el modelo base completo, por lo que el coste de despliegue no es el del adaptador aislado.

## Enlaces

- Hugging Face: https://huggingface.co/ElDiabolo/BioGemma-E4B-Ungulates-7Species
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset Ungulates-7Species-QA: https://huggingface.co/datasets/ElDiabolo/Ungulates-7Species-QA
- Dataset SoundWel-QA: https://huggingface.co/datasets/ElDiabolo/SoundWel-QA
- SoundWel Database (Briefer et al., 2022): https://doi.org/10.5281/zenodo.8252482
- Ungulate Vocalization Valence Database: https://zenodo.org/records/14636641
- Framework White Circle Halo: no disponible
