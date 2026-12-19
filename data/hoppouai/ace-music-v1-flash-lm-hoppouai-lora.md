# HoppouAI/ACE-Music-v1-Flash-LM-HoppouAI-LoRA

## Resumen

ACE-Music-v1-Flash-LM-HoppouAI-LoRA es un adaptador LoRA de rango 64 publicado por HoppouAI sobre el modelo de lenguaje del sistema de generacion de musica ACE Music v1 Flash. El modelo base es un transformer de 2.000 millones de parametros basado en Qwen3.5 con un nucleo en bucle (depth 2), y este LoRA modifica exclusivamente la parte que escribe la cancion: arreglos, melodias, entrega vocal y estructura. El DiT y el decodificador de audio del sistema base quedan intactos, por lo que la calidad de audio resultante es la misma que la del modelo original.

El adaptador se entrena sobre 497 canciones de genero variado (pop, rock, electronica, hip-hop, trap, R&B, chiptune) y ocupa aproximadamente 250 MB en safetensors. Su relevancia practica radica en que demuestra un flujo de personalizacion de bajo coste (28 minutos en una H100) para modelos de generacion musical, aunque arrastra una limitacion importante: el tokenizador nativo de Flash no es publico, por lo que el tokenizador alternativo empleado no coincide exactamente con el del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 2B con nucleo en bucle, depth 2) + adaptador LoRA |
| Parametros totales | 2.000 millones (modelo base); 62,5 millones entrenables en el LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ejemplos de entrenamiento de hasta 14.000 tokens) |
| Tipos de cuantizacion | FP8, INT8, INT4 y MLX disponibles en el modelo base; el LoRA debe fusionarse en precision completa antes de cuantizar |
| Idiomas soportados | Ingles |
| Licencia | ace-music-v1-flash-community-license |
| Formato de pesos | safetensors (LoRA de 250 MB); GGUF mediante conversion tras fusionar |

## Arquitectura y entrenamiento

El modelo base es el lenguaje de ACE Music v1 Flash, construido sobre Qwen3.5 2B con un nucleo en bucle de profundidad 2: las capas del core se ejecutan dos veces por pasada. El LoRA se aplica con rango 64 y alpha 64, dropout 0,05, sobre las proyecciones de atencion y MLP de las 24 capas almacenadas, lo que suma 62,5 millones de parametros entrenables. El adaptador se comparte entre las dos pasadas del nucleo en bucle, de modo que se fusiona en las 24 capas almacenadas.

El entrenamiento utilizo 481 canciones (con 16 reservadas para evaluacion), 481 pasos de optimizador, 4 pasadas con 4 canciones por paso, tasa de aprendizaje 1e-4 con 20 pasos de calentamiento y decaimiento coseno hasta el 10%. Cada ejemplo contiene una cancion completa con caption y letras, plan, partitura y todos los tokens musicales, hasta 14.000 tokens. Se ejecuto en una unica H100 de 80 GB en 27,7 minutos. Los tokens musicales se generaron con el tokenizador LM propio de HoppouAI y las partituras se transcribieron con SheetSage2-Refined. El conjunto de datos se equilibro limitando a 6 canciones por artista. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) mediante el sistema ACE Music v1 Flash.
- Control de arreglos, melodias, entrega vocal y estructura de la cancion a traves del LoRA.
- Acepta captions descriptivos en ingles (genero, estado de animo, vocalista, instrumentacion, produccion, desarrollo) y prompts estilo etiquetas.
- Soporte de letras con etiquetas de seccion en lineas propias: `[Verse 1]`, `[Chorus]`, `[Bridge]`, `[Outro]` y `[Instrumental]` para piezas sin voz.
- Palabra de activacion opcional `hoppouai, ` al inicio del caption para dirigir el estilo hacia el ajuste.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de generacion musical, no un asistente generalista.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Produccion musical asistida: generar borradores de canciones completas con estructura y letras definidas por el usuario, usando las etiquetas de seccion para controlar versos, estribillos y puentes.
- Creacion de bandas sonoras para videojuegos o cortometrajes: prompts descriptivos de genero y atmosfera permiten obtener piezas instrumentales con `[Instrumental]` sin necesidad de vocalista.
- Prototipado rapido de ideas musicales: el modelo escribe plan, partitura y tokens musicales, lo que facilita iterar sobre arreglos antes de pasar a un DAW.
- Personalizacion de estilo mediante fine-tuning: el propio repositorio incluye scripts de entrenamiento, de modo que un estudio puede replicar el flujo con su propio catalogo (497 canciones, ~28 minutos en una H100).
- Generacion de variaciones por semilla: ante artefactos o resultados pobres, cambiar la semilla o reducir la fuerza de fusion permite explorar alternativas sin reentrenar.
- Investigacion sobre tokenizacion musical: el tokenizador LM asociado y los scripts de fusion sirven para estudiar la alineacion entre tokens de audio y texto en modelos de generacion musical.
- Integracion en pipelines de creacion de contenido: al ser un adaptador safetensors fusionable en el modelo base, puede desplegarse con el backend C++ de Flash o convertirse a GGUF para entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta una metrica interna: el modelo fusionado obtiene 3,594 sobre los tokens musicales de las canciones reservadas, coincidiendo con la puntuacion del LoRA durante el entrenamiento. El repositorio incluye 40 canciones de evaluacion con 20 prompts sobre el modelo original y sobre la version v3, con la misma semilla, aunque el autor advierte que no deben tomarse como escaparate.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 2.000 millones de parametros requiere aproximadamente 4-5 GB en FP16 y 2-3 GB en cuantizacion INT4, mas el coste del DiT y el decodificador de audio del sistema Flash.
- GPU recomendadas: el entrenamiento se realizo en una H100 de 80 GB; para inferencia se espera que baste una GPU consumer de gama alta (RTX 4090 de 24 GB) o incluso inferior con cuantizacion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090 y tarjetas con 8-16 GB tras cuantizar el modelo base.
- Opciones de despliegue: backend C++ propio de Flash (no publico), conversion a GGUF con los conversores del repositorio de Flash; el LoRA no carga en PEFT y requiere fusion previa con `merge.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Music-v1-Flash-LM-HoppouAI-LoRA | 2B base + 62,5M LoRA | No disponible | ace-music-v1-flash-community-license | Hugging Face, LoRA safetensors |
| ACE-Music-V1-Flash (base) | 2B | No disponible | ace-music-v1-flash-community-license | Hugging Face |
| Alternativas de text-to-music open source | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de generacion musical de forma cuantitativa.

## Limitaciones y advertencias

- El tokenizador nativo de Flash no es publico; el tokenizador alternativo empleado puede degradar la calidad en algunas canciones y producir artefactos.
- Si una cancion sale peor que con el modelo original, se recomienda cambiar la semilla, fusionar con menor fuerza o usar el modelo base para esa pieza.
- Solo funciona con la carpeta `lm` en precision completa; para variantes FP8, INT8, INT4 o MLX hay que fusionar primero y cuantizar despues.
- No carga en PEFT: el archivo usa su propia disposicion de claves y requiere `merge.py`.
- El backend C++ empleado para las evaluaciones no se publicara.
- Solo soporta ingles en captions y letras.
- Licencia comunitaria `ace-music-v1-flash-community-license` con restricciones de uso comercial no detalladas en la informacion disponible; es un ajuste comunitario independiente no afiliado ni respaldado por ACE Music.
- Riesgo de sesgo hacia el estilo de las 497 canciones de entrenamiento, mitigado parcialmente por el limite de 6 canciones por artista.
- No es un modelo de proposito general: no ofrece razonamiento, codigo ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-HoppouAI-LoRA
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Tokenizador LM: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer
- SheetSage2-Refined: https://huggingface.co/anime-song/SheetSage2-Refined
- Sitio de ACE Music: https://acemusic.ai
