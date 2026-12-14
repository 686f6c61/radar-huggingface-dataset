# lylybig8/Marco-Nano-amh-500k-top8-lora-r64

## Resumen

Marco-Nano-amh-500k-top8-lora-r64 es un checkpoint de entrenamiento publicado por el usuario lylybig8 en Hugging Face. Se trata de un adaptador LoRA (rango 64) sobre el modelo base lylybig8/Marco-Nano-Base, entrenado aparentemente sobre un subconjunto de datos identificado como "amh-500k" (probablemente 500 000 muestras en amhárico, aunque esto no se confirma en la documentación) y con una configuración de mezcla de expertos con top-8 enrutamiento. El repositorio contiene los pesos finales del adaptador, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando están presentes.

La model card es extremadamente escueta: no proporciona información sobre arquitectura, número de parámetros, longitud de contexto, licencia ni idiomas soportados. El repositorio tiene un tamaño de 1,5 GB, lo que sugiere que los pesos del adaptador LoRA (r64) junto con estados de entrenamiento ocupan ese espacio, pero no permite inferir el tamaño del modelo base. La etiqueta "multilingual" y "mixture-of-experts" son los únicos indicios sobre la naturaleza del modelo.

Este checkpoint es relevante únicamente para investigadores que quieran reproducir o continuar el entrenamiento del modelo base Marco-Nano, o para quienes necesiten inspeccionar los estados intermedios del proceso de ajuste. No es un modelo listo para producción: no hay pipeline definido, no hay licencia declarada y la documentación es prácticamente inexistente. Cualquier uso comercial o en producción requiere contactar con el autor para aclarar términos y validar el comportamiento del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "mixture-of-experts"; se infiere transformer MoE con top-8, pero no confirmado) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (si es MoE, no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (etiqueta "multilingual"; "amh" sugiere amhárico, no confirmado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA r64; el repositorio incluye también estados de entrenador) |

## Arquitectura y entrenamiento

La información disponible no permite describir la arquitectura del modelo base con rigor. La etiqueta "mixture-of-experts" y el sufijo "top8" del nombre sugieren un transformer con mezcla de expertos y enrutamiento top-8, pero no se confirma en la model card. El sufijo "lora-r64" indica que este repositorio contiene un adaptador LoRA de rango 64, no los pesos completos del modelo base. El sufijo "amh-500k" sugiere un conjunto de datos de 500 000 muestras en amhárico ("amh" es el código ISO 639-3 para amhárico), pero esto es una inferencia a partir del nombre, no un dato documentado.

El repositorio incluye checkpoints intermedios y estados de optimizador/entrenador, lo que lo convierte en un artefacto de entrenamiento más que en un modelo distribuible. La model card advierte explícitamente que los directorios de checkpoint sin archivos de pesos "se conservan tal como se encontraron y no debe asumirse que sean reanudables". No se documentan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- No se documentan capacidades específicas en la model card.
- Por la etiqueta "multilingual", se espera soporte multilingüe, pero no se detallan los idiomas.
- Por la etiqueta "mixture-of-experts", se espera un modelo de lenguaje generativo, pero no se confirma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el repositorio incluye estados de optimizador y checkpoints intermedios, lo que permite a investigadores reproducir o continuar el entrenamiento del adaptador LoRA sobre el modelo base Marco-Nano-Base.
- Auditoría de entrenamiento: los archivos de estado del entrenador permiten inspeccionar hiperparámetros, curvas de pérdida y configuración del optimizador, útil para validar la metodología del autor.
- Investigación sobre adaptadores LoRA de rango 64 en modelos MoE: el checkpoint permite estudiar cómo se comporta un adaptador de rango 64 sobre un modelo con enrutamiento top-8, aunque requiere cargar explícitamente el repositorio base.
- Punto de partida para ajuste en amhárico: si la hipótesis del dataset "amh-500k" es correcta, el adaptador podría servir como inicialización para tareas en amhárico, previa validación empírica.
- Estudio de eficiencia de adaptadores: comparar el rendimiento de este LoRA r64 con adaptadores de menor rango sobre el mismo base para analizar el compromiso entre capacidad y coste.
- Docencia y experimentación académica: como ejemplo de artefacto de entrenamiento publicado con checkpoints y estados, útil en cursos sobre ajuste fino y despliegue de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que se desconoce el tamaño del modelo base. El adaptador LoRA en sí ocupa 1,5 GB en disco (incluyendo estados de entrenador), pero la inferencia requiere cargar el modelo base completo.
- GPU recomendadas: no disponible sin conocer el tamaño del base.
- Viabilidad en GPU de consumo: no disponible; depende del tamaño del modelo base y de la cuantización aplicada.
- Opciones de despliegue: al ser un adaptador LoRA, se puede cargar con bibliotecas compatibles con PEFT (por ejemplo, transformers + peft) sobre el modelo base. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (adaptadores LoRA sobre modelos MoE multilingües con enrutamiento top-8) con información pública suficiente para establecer una comparación rigurosa. El modelo base Marco-Nano-Base tampoco dispone de documentación pública detallada en la información proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide determinar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de cualquier uso en producción.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre datos posiblemente en amhárico, pueden existir sesgos lingüísticos y culturales no evaluados.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: se desconoce la longitud de contexto y los idiomas exactos soportados.
- Los checkpoints intermedios sin archivos de pesos no son necesariamente reanudables, según advierte la propia model card.
- Los adaptadores pueden conservar rutas de servidor originales en sus configuraciones; es necesario cargar explícitamente el repositorio base público correspondiente.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No hay pipeline definido, lo que dificulta el uso directo con las herramientas estándar de Hugging Face.

## Enlaces

- Repositorio del modelo: https://huggingface.co/lylybig8/Marco-Nano-amh-500k-top8-lora-r64
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
