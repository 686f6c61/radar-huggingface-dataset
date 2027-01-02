# hkhdair/Krea-2-Bilibin-Style-LoRA

## Resumen

Krea-2-Bilibin-Style-LoRA es un adaptador LoRA de estilo para Krea 2, desarrollado por el usuario hkhdair, que reproduce el lenguaje visual de las ilustraciones de cuento de hadas de Iván Bilibin (1899-1912): contornos de tinta regulares, rellenos planos de acuarela, motivos folclóricos y bordes decorativos. El LoRA se aplica sobre el modelo base krea/Krea-2-Raw y se ha entrenado con 62 ilustraciones de dominio público procedentes de Wikimedia Commons.

El adaptador ocupa 0,2 GB en el repositorio, utiliza rango 32 y se invoca con la frase disparadora "Bilibin style illustration" al inicio del prompt. Su relevancia actual radica en que resuelve de forma ligera la transferencia de un estilo artístico histórico concreto a un modelo de generación de imagen moderno, sin reentrenar el modelo base y con un coste de cómputo muy reducido (una sola NVIDIA L40S).

Como su nombre indica, es un adaptador y no un modelo autónomo: no genera imágenes por sí solo y requiere cargarlo junto a Krea 2 Raw o Krea 2 Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión text-to-image; rango 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos; el idioma no limita la generación de imagen) |
| Licencia | krea-2-community-license (licencia comunitaria de Krea 2) |
| Formato de pesos | safetensors (`krea2_bilibin_style_v2_step3000.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un LoRA de estilo que se inserta en las capas del modelo base Krea 2 (un modelo de difusión de imagen, sin que la model card detalle su arquitectura interna concreta). El entrenamiento se realizó con ai-toolkit, rango 32, tasa de aprendizaje 3e-4 y 3000 pasos sobre una única NVIDIA L40S, partiendo de Krea 2 Raw como base.

Los datos de entrenamiento son 62 ilustraciones de dominio público de Iván Bilibin alojadas en Wikimedia Commons, con pie de foto que describe únicamente el contenido y comienza con la frase disparadora "Bilibin style illustration". El autor publicó un artículo asociado sobre disentanglement de estilo en arquitecturas DiT modernas (Khdair y Rajabitanha, 2026). No consta en la información disponible el uso de técnicas de RLHF, DPO ni entrenamiento por preferencias, lo cual es esperable en un adaptador de estilo.

## Capacidades

- Generación de imágenes text-to-image en el estilo de ilustración de cuento folclórico de Iván Bilibin.
- Aplicación del estilo a cualquier sujeto descrito en el prompt (paisajes, objetos, escenas), manteniendo en gran medida los sujetos de las instrucciones originales.
- Control del borde decorativo mediante indicaciones textuales: "The scene is framed by a decorative border." o "The scene has no border and fills the whole picture.".
- Ajuste de intensidad del estilo mediante la fuerza del LoRA (1.0 por defecto; 0.6-0.8 para una aplicación más ligera).
- Compatible con Krea 2 Raw (modelo de entrenamiento) y Krea 2 Turbo (8 pasos, CFG 1).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.

## Casos de uso

- Ilustración editorial para cuentos y literatura infantil: aplicar el estilo a escenas descritas en texto (por ejemplo, "a lighthouse on a rocky cliff") produce imágenes con paleta plana y motivos folclóricos coherentes con el referente histórico.
- Diseño de portadas y música folclórica: los bordes decorativos permiten enmarcar la imagen para portadas de discos, carteles o libros, controlando si se incluye marco o no con la indicación de borde.
- Prototipado rápido de conceptos de estilo para dirección de arte: con Krea 2 Turbo en 8 pasos y fuerza 0.6-0.8 se obtienen variantes de intensidad para evaluar antes de producir a mayor resolución.
- Generación de ilustraciones temáticas para productos culturales: cuentos de hadas, cartelería de eventos históricos o medievales, y ambientación de juegos de rol con un estilo consistente.
- Investigación académica sobre control de estilo en modelos de difusión: el artículo asociado y las métricas publicadas (similitud de estilo, proporción de contornos, puntuación de copia) sirven como referencia reproducible para experimentos de disentanglement.
- Composición de escenas narrativas con prompt detallado: al mantener los sujetos, el adaptador permite describir acciones y personajes concretos sin perder el estilo.
- Aplicación en pipelines de generación por lotes con Krea 2 Turbo: el coste de inferencia es bajo (8 pasos, CFG 1) y el LoRA añade solo 0,2 GB al repositorio.

## Benchmarks y rendimiento

El autor publica una evaluación propia con 40 prompts de prueba y dos semillas por prompt, dibujando con el LoRA desactivado y activado. La similitud de estilo va de 0 a 1 y las propias ilustraciones reservadas de Bilibin puntúan 0,79.

| Métrica | Sin LoRA | Con LoRA |
|---|---|---|
| Similitud de estilo, Krea 2 Turbo | 0,33 | 0,67 |
| Similitud de estilo, Krea 2 Raw | 0,34 | 0,64 |
| Proporción de contornos, Krea 2 Turbo (ilustraciones originales de Bilibin: 11%) | 6% | 7% |
| Puntuación de copia más alta (copiar = por encima de 0,5) | 0,28 | 0,44 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) por tratarse de un modelo de generación de imagen; los datos disponibles son los de la evaluación de estilo anterior.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada para el modelo base Krea 2; el LoRA en sí añade 0,2 GB de pesos al modelo base que sí ocupa la mayor parte de la memoria.
- GPU recomendadas: no disponible; el autor reporta haber entrenado el LoRA en una NVIDIA L40S, pero no especifica el hardware de inferencia recomendado.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con ningún runtime de difusión concreto).
- Latencia y throughput estimados: no disponible; solo se indica que se usa con Krea 2 Turbo a 8 pasos y CFG 1, lo que sugiere una inferencia de baja latencia, pero sin cifras.

## Comparativa con modelos similares

No se dispone de información sobre otros LoRA de estilo para Krea 2 ni sobre adaptadores equivalentes para el estilo de Bilibin en modelos de difusión comparables, por lo que no es posible construir una comparativa fiable con datos verificados.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Bilibin-Style-LoRA (este) | LoRA rango 32, 0,2 GB | no aplica | Similitud de estilo 0,67 (Turbo) | krea-2-community-license | Hugging Face |
| Otros LoRA de estilo para Krea 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Añade con frecuencia una marca con aspecto de firma en una esquina inferior, aprendida de las láminas firmadas de Bilibin; conviene revisar las esquinas antes de usar una imagen.
- En Krea 2 Turbo el LoRA captura los colores, bordes y composición de Bilibin, pero mantiene buena parte del dibujo plano propio de Krea en lugar de sus contornos de tinta (proporción de contornos 7% frente al 11% de las originales).
- La puntuación de copia más alta sube a 0,44 con el LoRA activo, por debajo del umbral de 0,5 que el autor considera copia, pero es un valor a vigilar en producción.
- Licencia krea-2-community-license y política de uso aceptable de Krea: deben revisarse las restricciones concretas antes de un uso comercial; no se recogen en la información disponible los términos exactos.
- Los idiomas de los prompts no están documentados; los ejemplos y captions del entrenamiento están en inglés, por lo que no se garantiza el mismo comportamiento con prompts en otros idiomas.
- No se publican datos de requisitos de hardware ni de despliegue; la integración en producción debe validarse con el runtime real de Krea 2.
- Es un adaptador y no un modelo completo: requiere cargar el modelo base Krea 2 Raw o Krea 2 Turbo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hkhdair/Krea-2-Bilibin-Style-LoRA
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2 Community License: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Artículo asociado: Khdair, H., & Rajabitanha, M. (2026). *Evaluating Style Disentanglement in Modern DiT Architectures via Vintage Illustration Style LoRAs* (Version 1). Zenodo. https://doi.org/10.5281/zenodo.24890287
- Ilustraciones de dominio público de Iván Bilibin: Wikimedia Commons (no se proporciona URL directa)
