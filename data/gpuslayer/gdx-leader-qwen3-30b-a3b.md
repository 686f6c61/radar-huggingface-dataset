# gpuslayer/GDX-Leader-Qwen3-30B-A3B

## Resumen

GDX-Leader-Qwen3-30B-A3B es una cabeza borrador (*draft head*) basada en EAGLE-3, desarrollada por el usuario gpuslayer, para acelerar la inferencia de Qwen3-30B-A3B en llama.cpp mediante decodificación especulativa. No es un modelo generativo completo: su función es predecir el siguiente token para que el modelo objetivo (Qwen3-30B-A3B) verifique la propuesta en la misma pasada, duplicando la producción de tokens cuando el acierto es correcto.

El modelo deriva de AngelSlim/Qwen3-a3B_eagle3 (una capa decodificadora, tamaño oculto 2048, vocabulario borrador de 32k y unos 145M de parámetros) y se ha reentrenado específicamente contra las salidas cuantizadas Q4_K_M y UD-Q3_K_XL de Qwen3-30B-A3B en formato GGUF. Su relevancia práctica radica en que permite ejecutar un MoE de 30B en GPUs de gama de entrada: según el autor, alcanza unos 94 tok/s en una RTX 3050 de 8 GB, frente a los 79,5 tok/s sin cabeza borrador.

Se distribuye en formato GGUF (cuantizado Q5_K_M de ~100 MB y BF16 de ~297 MB) y en formato safetensors compatible con AngelSlim/EAGLE-3, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza borrador EAGLE-3 (1 capa decodificadora, oculta 2048, vocabulario borrador 32k) para decodificacion especulativa sobre Qwen3-30B-A3B (MoE) |
| Parametros totales | 145.267.968 (cabeza borrador); el modelo objetivo Qwen3-30B-A3B no se incluye en el repo |
| Parametros activos | No disponible para la cabeza borrador (el objetivo Qwen3-30B-A3B activa 3B por token) |
| Longitud de contexto | No disponible (depende del modelo objetivo) |
| Tipos de cuantizacion | Q5_K_M (layers Q5_K_M, cabeza de salida Q4_K), BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q5_K_M, BF16) y safetensors (formato Hugging Face EAGLE-3/AngelSlim) |

## Arquitectura y entrenamiento

La cabeza borrador sigue el diseño EAGLE-3: una única capa decodificadora con hidden size 2048 y un vocabulario borrador de 32k, de aproximadamente 145M de parámetros. Toma como entrada las características ocultas del modelo objetivo en las capas 2, 24 y 45, registradas por llama.cpp, y predice el siguiente token. El modelo objetivo verifica la propuesta en la misma pasada, de modo que, cuando el acierto es correcto, se obtienen dos tokens por el coste de una pasada.

El entrenamiento partió de AngelSlim/Qwen3-a3B_eagle3 y se ajustó contra los tokens greedy del *modelo objetivo cuantizado* (Q4_K_M y UD-Q3_K_XL), no contra el texto de referencia, para que la cabeza aprendiera el modelo que realmente se ejecuta. El conjunto de datos consta de 3.566 secuencias: respuestas del propio modelo objetivo a prompts de chat de UltraChat y de código de Magicoder-Evol-Instruct (pool de 2.000 prompts de chat y 1.000 de código, con aproximadamente la mitad de respuestas en modo thinking), además de respuestas de referencia de esos datasets reetiquetadas con los tokens greedy del objetivo. El entrenamiento se realizó en dos etapas: la etapa 1 con 2 épocas sobre características de Q4 y la etapa 2 con 2 épocas sobre características de Q3 y Q4 encadenando 3 pasos de borrador, con learning rate 2e-4 y decaimiento coseno. La etapa 2 tardó 68 minutos en una RTX 3050. El código de entrenamiento está en `leader/train_eagle3.py` y `data/` del repositorio GDX.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa EAGLE-3 para Qwen3-30B-A3B en llama.cpp (integración con `--spec-type draft-eagle3`).
- Predicción del siguiente token compatible con el vocabulario del modelo objetivo; no genera texto de forma autónoma.
- Comportamiento entrenado tanto con respuestas en modo no-thinking como con respuestas en modo thinking (aproximadamente la mitad de las respuestas del dataset).
- Compatible con el servidor llama.cpp (`llama-server`) y con el entorno GDX (Goldilox), que dimensiona automáticamente la caché de expertos según la GPU.
- No soporta tool calling, agentes ni capacidades multimodales por sí misma; estas dependen íntegramente del modelo objetivo Qwen3-30B-A3B.

## Casos de uso

- Ejecución local de Qwen3-30B-A3B en GPUs de gama de entrada: con este borrador, el autor reporta unos 94 tok/s en una RTX 3050 de 8 GB con el objetivo en UD-Q3_K_XL (5,3 GB de caché de expertos en VRAM, 6 expertos por token), frente a 79,5 tok/s sin borrador.
- Servidores de chat de baja latencia con llama.cpp: usar `llama-server` con `--spec-type draft-eagle3 --spec-draft-n-max 1` para reducir la latencia percibida en respuestas interactivas sin cambiar la calidad del modelo objetivo.
- Despliegue con restricciones de memoria mediante GDX: el flujo `gdx install` / `gdx chat` / `gdx serve` configura automáticamente el tamaño de la caché de expertos para la GPU disponible y expone una API compatible con endpoints.
- Evaluación y benchmarking reproducible: la decodificación codiciosa con un ajuste de borrador dado es reproducible, lo que permite comparar configuraciones (1 o 2 borradores por paso) en tareas como GSM8K, MATH-500, HumanEval o ARC-C.
- Integración en pipelines de generación de código con el objetivo en Q3/Q4: el borrador fue entrenado con prompts de código de Magicoder-Evol-Instruct, por lo que el patrón de aceptación es adecuado para este tipo de cargas de trabajo.
- Reempaquetado y cuantización propia: la versión BF16 (297 MB) permite generar cuantizaciones personalizadas de la cabeza borrador para ajustar el equilibrio entre tamaño y tasa de aceptación.

## Benchmarks y rendimiento

| Setup | tok/s | Tasa de aceptación del draft |
|---|---|---|
| Sin cabeza borrador | 79,5 | - |
| Esta cabeza, 1 draft por paso | 93-95 | 0,71 (bench de velocidad), 0,83 (tareas de evaluación) |
| Esta cabeza, 2 drafts por paso | 90,5 | 0,55 |

Comparación con la cabeza original AngelSlim en el mismo objetivo (configuración anterior, 3 drafts por paso): la aceptación pasa del 32% al 42% y la velocidad de 48,4 a 55,7 tok/s. En modo offline, la media de tokens aceptados por pasada con 2 drafts pasa de 2,10 a 2,23.

Puntuaciones de tareas con esta cabeza (objetivo Q3_K_XL): GSM8K 94,5; MATH-500 83,3; HumanEval 90,2; ARC-C 90,8. El autor indica que coinciden con el objetivo Q4_K_M con 8 expertos dentro del margen de ruido.

Sistema de prueba: RTX 3050 8 GB, i7-11700KF, 32 GB DDR4, PCIe 4.0 x8; objetivo Qwen3-30B-A3B UD-Q3_K_XL, 6 expertos por token, 5,3 GB de caché de expertos en VRAM, decodificación greedy.

## Requisitos de hardware

- VRAM adicional para la cabeza borrador: 100 MB en Q5_K_M o 297 MB en BF16. El consumo dominante es el del modelo objetivo Qwen3-30B-A3B.
- GPU de referencia del autor: RTX 3050 de 8 GB, donde reporta 93-95 tok/s con 5,3 GB de caché de expertos en VRAM.
- Configuración del autor en llama.cpp: `-md GDX-Leader-Qwen3-30B-A3B-Q5_K_M.gguf -ngld 99` y `--spec-draft-n-max 1` (el autor indica que 2 o 3 pueden ser mejores en GPUs donde verificar más tokens por pasada es barato).
- Cabe en GPUs de consumo con 8 GB o más de VRAM cuando el objetivo se cuantiza a Q3/Q4; el modelo objetivo completo requiere mucha más memoria.
- Opciones de despliegue: GDX (Goldilox) como entorno recomendado, o llama.cpp con soporte EAGLE-3 mediante `llama-server`.
- Compatibilidad con vLLM o SGLang mediante los pesos `hf-format` sobre un objetivo BF16 no está probada según el autor.
- Latencia y throughput: 93-95 tok/s con 1 draft por paso y 90,5 tok/s con 2 en la configuración descrita; no se proporcionan cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| GDX-Leader-Qwen3-30B-A3B | Cabeza borrador EAGLE-3 para Qwen3-30B-A3B | 145M | Apache-2.0 | GGUF, safetensors | Ajustada contra GGUF Q3/Q4; 93-95 tok/s en RTX 3050 |
| AngelSlim/Qwen3-a3B_eagle3 | Cabeza borrador EAGLE-3 base | ~145M | Apache-2.0 | formato Hugging Face EAGLE-3 | Punto de partida; en la prueba del autor, aceptación 32% y 48,4 tok/s |
| Qwen3-30B-A3B (objetivo) | Modelo MoE completo | 30B totales, 3B activos | Apache-2.0 | GGUF y safetensors | Modelo que se acelera; 79,5 tok/s sin borrador en la misma configuración |

No se dispone de datos de otras cabezas borrador comparables en la información proporcionada.

## Limitaciones y advertencias

- Diseñada específicamente para Qwen3-30B-A3B (la versión híbrida con thinking). No ha sido probada con Qwen3-30B-A3B-Instruct-2507 ni con Thinking-2507.
- Todas las cifras de velocidad corresponden a respuestas en modo no-thinking. El dataset incluye respuestas con thinking, pero las tasas de aceptación en modo thinking no se midieron para esta versión.
- Ajustada contra objetivos GGUF Q3/Q4. Con un objetivo BF16 (vLLM, SGLang) los pesos `hf-format` deberían funcionar según el autor, pero no se ha probado.
- En casos raros de empate casi exacto, la salida greedy puede diferir de la decodificación sin borradores debido al tamaño del lote de verificación (redondeo en coma flotante), no a la cabeza; para un ajuste de borrador dado la salida es reproducible.
- La cabeza no añade capacidades propias: hereda las limitaciones, sesgos y riesgos de alucinación del modelo objetivo Qwen3-30B-A3B.
- Idiomas soportados no disponibles en la metainformación del repositorio; dependen del modelo objetivo.
- Licencia Apache-2.0 para la cabeza; los prompts de entrenamiento provienen de UltraChat (MIT, generado con modelos de OpenAI; el autor recomienda comprobar que el uso encaja con sus términos) y de Magicoder-Evol-Instruct-110K (Apache-2.0).
- El modelo no está hecho ni respaldado por Tencent ni por Alibaba Cloud.

## Enlaces

- Hugging Face: https://huggingface.co/gpuslayer/GDX-Leader-Qwen3-30B-A3B
- Repositorio GDX (Goldilox): https://github.com/nathanpi8/gdx
- Modelo base de la cabeza: https://huggingface.co/AngelSlim/Qwen3-a3B_eagle3
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-30B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper EAGLE-3: Li et al., "EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test", 2025
