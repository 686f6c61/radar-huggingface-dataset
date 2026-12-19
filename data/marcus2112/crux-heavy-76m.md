# Marcus2112/crux-heavy-76m

## Resumen

CRUX (heavy) es un modelo de lenguaje de difusión discreta desarrollado por Marcus2112 (usuario de Hugging Face, repositorio GitHub MK2112/crux). Se trata de un modelo de generación de texto con arquitectura de difusión discreta anidada y recursiva, entrenado con el tokenizador de Qwen3-8B y sobre el dataset codelion/sutra-1B. El checkpoint publicado corresponde a la variante "heavy" con 74,6 millones de parámetros y una longitud de contexto de 512 tokens.

El modelo emplea un proceso de difusión con 32 pasos y un token de máscara, lo que lo sitúa en la familia de modelos de lenguaje no autorregresivos basados en difusión, una alternativa a la generación token a token tradicional. Su relevancia radica en explorar esta arquitectura en un tamaño reducido (74,6 M de parámetros) y con un tokenizador moderno, lo que permite experimentar con generación por difusión en hardware muy modesto.

El proyecto es de código abierto en cuanto a pesos y repositorio, aunque la licencia no está especificada en la información disponible. El modelo solo soporta inglés y tiene un uso muy limitado (2 descargas, 0 likes en el momento de la consulta), lo que indica que es un proyecto de investigación incipiente más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión discreta anidada y recursiva (nested recursive discrete-diffusion) |
| Parametros totales | 74,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, fichero `crux_heavy.pt`) |

## Arquitectura y entrenamiento

CRUX (heavy) es un modelo de lenguaje de difusión discreta con una arquitectura descrita por el autor como "nested recursive discrete-diffusion". En lugar de generar tokens de forma autorregresiva, el modelo parte de una secuencia enmascarada y aplica un proceso de difusión de 32 pasos para reconstruir el texto, utilizando un token de máscara dedicado. El tokenizador empleado es el de Qwen3-8B, lo que implica un vocabulario relativamente grande para un modelo de este tamaño.

El entrenamiento se realizó sobre el dataset codelion/sutra-1B y el checkpoint publicado corresponde al paso de entrenamiento 96032. No se dispone de información sobre el número total de tokens vistos, la composición detallada del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la propia naturaleza de difusión del modelo.

## Capacidades

- Generación de texto en inglés mediante difusión discreta con 32 pasos.
- Generación condicionada por prefijo (el script de ejemplo acepta un prompt inicial como "My name is" y un número de tokens a generar).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Investigación en modelos de difusión para lenguaje: el modelo sirve como banco de pruebas a pequeña escala para estudiar generación no autorregresiva con tokenizador moderno (Qwen3-8B) y 32 pasos de difusión, en un tamaño que cabe en una sola GPU de consumo.
- Experimentación académica con arquitecturas recursivas: al ser un modelo de 74,6 M de parámetros, permite iterar rápidamente sobre variantes de la arquitectura "nested recursive" sin requerir clústeres de entrenamiento.
- Generación de texto corto en entornos de recursos limitados: con contexto de 512 tokens y pesos de menos de 1 GB, puede ejecutarse en portátiles o GPUs integradas para tareas de completado de frases o generación breve.
- Estudio comparativo de tokenizadores: al usar el tokenizador de Qwen3-8B en un modelo pequeño de difusión, es útil para analizar el impacto del vocabulario en la calidad de la difusión discreta.
- Prototipado de decodificación por difusión: el script `generate.py` del repositorio permite probar distintos números de tokens y prompts para evaluar el comportamiento de la difusión en tareas de completado.
- Docencia y formación: como ejemplo didáctico de implementación de un modelo de difusión discreta en PyTorch, con un checkpoint pequeño y un flujo de carga sencillo vía `hf_hub_download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 74,6 M de parámetros en precisión completa (FP32), los pesos ocupan aproximadamente 300 MB; en FP16/BF16, unos 150 MB. El repositorio completo ocupa 0,8 GB, por lo que la inferencia cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requieren A100, H100 ni RTX 4090. Funciona en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o incluso en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años.
- Opciones de despliegue: el modelo se distribuye como fichero `.pt` de PyTorch y se carga con el script `generate.py` del repositorio GitHub del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRUX (heavy) | 74,6 M | 512 | Difusión discreta recursiva | no disponible | Hugging Face + GitHub |
| GPT-2 small | 124 M | 1024 | Transformer autorregresivo | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Transformer autorregresivo | MIT | Hugging Face |
| Qwen3-0.6B | ~600 M | 32 768 | Transformer autorregresivo | Apache 2.0 | Hugging Face |

La comparación con modelos autorregresivos de tamaño similar (GPT-2 small, DistilGPT-2) es pertinente por escala de parámetros, aunque la arquitectura de difusión de CRUX es cualitativamente distinta. No se dispone de benchmarks que permitan comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta análisis de sesgos.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 74,6 M de parámetros entrenado sobre un dataset concreto, la coherencia y factualidad serán limitadas.
- Limitaciones de contexto: ventana de solo 512 tokens, insuficiente para tareas que requieran contexto largo.
- Limitaciones de idioma: solo inglés; no soporta castellano ni otros idiomas.
- Restricciones de licencia: la licencia no está especificada, por lo que no se puede garantizar el uso comercial sin consultar al autor.
- Caveats para producción: el modelo tiene 2 descargas y 0 likes, es un proyecto de investigación incipiente, no se documentan benchmarks ni pruebas de robustez, y el despliegue requiere scripts propios del repositorio GitHub en lugar de servidores de inferencia estándar.
- El proceso de difusión con 32 pasos implica mayor coste computacional por token generado que la generación autorregresiva equivalente, lo que puede afectar la latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Marcus2112/crux-heavy-76m
- Repositorio GitHub: https://github.com/MK2112/crux
- Dataset de entrenamiento: https://huggingface.co/datasets/codelion/sutra-1B
