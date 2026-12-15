# exalandru/Stylus-4B-oQ6e

## Resumen

Stylus 4B oQ6e es una cuantización de 6 bits del modelo Stylus 4B, desarrollado por exalandru, especializado en la reescritura de prompts para modelos generativos. Su función es transformar una idea escrita en cualquier idioma en el prompt final que espera un modelo objetivo (imagen, vídeo, música o canción), aplicando las reglas de formato específicas de cada uno de los 34 targets soportados.

El modelo está construido sobre una base de arquitectura Gemma 4 con 4.000 millones de parámetros y se distribuye en formato MLX cuantizado con el esquema oQ6e (6 bits por peso), pensado para ejecutarse en Apple Silicon. El repositorio ocupa 6,3 GB y se publica bajo licencia Apache 2.0.

Su relevancia actual radica en que resuelve un problema práctico de los pipelines de generación: la brecha entre una idea informal del usuario y el prompt estructurado que requieren modelos como Krea, LTX o Anima. Al ser un modelo pequeño y local, permite integrar la reescritura de prompts sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer), según la etiqueta `gemma4` |
| Parámetros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | oQ6e (6 bits por peso) |
| Idiomas soportados | No disponibles (la model card indica "any input language") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo base como `gemma4`, lo que indica que Stylus 4B parte de una arquitectura transformer de la familia Gemma 4 con 4.000 millones de parámetros. La versión publicada en este repositorio es una cuantización de 6 bits (oQ6e) realizada con la librería MLX de Apple, orientada a inferencia en Apple Silicon.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco documenta innovaciones técnicas específicas de la arquitectura más allá de la cuantización oQ6e y la desactivación del modo de razonamiento en la plantilla de chat (etiquetas think deshabilitadas).

## Capacidades

- Reescritura de prompts para 34 targets de modelos de imagen, vídeo, canción y música, cada uno con su propio formato (párrafo descriptivo, lista de etiquetas, caption estructurado o JSON).
- Acepta la idea de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo objetivo.
- Salida limpia: devuelve únicamente el prompt, sin preámbulo, explicación ni advertencias.
- Modo conversacional: si se omite la línea `Target:`, responde preguntas sobre sí mismo y sobre la Quantum Suite.
- Modo de razonamiento desactivado en la plantilla de chat; activarlo en el cliente no tiene efecto.
- No escribe parámetros de generación (aspect ratio, duración, seed) dentro del prompt; esos deben pasarse directamente al modelo objetivo.
- Integración con las aplicaciones Quantum Image Studio y Quantum Music Composer como reescritor de prompts.

## Casos de uso

- Generación de prompts para modelos de imagen: el usuario escribe una idea en su idioma y Stylus la convierte en un párrafo descriptivo o lista de etiquetas adaptada a targets como Krea, listo para pegar en el modelo de imagen.
- Producción de vídeo generativo: con el target LTX y una duración indicada, Stylus genera prompts de hasta 1.100 tokens con el formato que espera el modelo de vídeo.
- Composición musical y de canciones: para targets de música y canción, genera prompts de hasta 1.400 tokens con la estructura requerida por el modelo objetivo.
- Prompts en formato JSON: para los targets que lo exigen, Stylus produce JSON válido con un presupuesto de hasta 1.800 tokens.
- Integración en aplicaciones de escritorio: Quantum Image Studio y Quantum Music Composer lo usan como reescritor integrado, descargándolo desde la hoja de Models de la app.
- Automatización de pipelines creativos: al exponerse mediante una API compatible con OpenAI (por ejemplo, oMLX), puede insertarse en flujos que reciban ideas de usuario y necesiten prompts normalizados antes de llamar al modelo generativo.
- Asistencia multilingüe: usuarios que escriben en francés, español u otros idiomas obtienen el prompt en el formato del target sin necesidad de traducir manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 6,3 GB en formato MLX cuantizado a 6 bits, por lo que la VRAM/unified memory necesaria para cargar los pesos ronda esa cifra más el overhead de inferencia.
- Diseñado para Apple Silicon: la librería MLX y la etiqueta `apple-silicon` indican ejecución en Macs con memoria unificada.
- No se especifican GPU NVIDIA recomendadas ni compatibilidad con CUDA en la información disponible.
- Opciones de despliegue: mlx-lm directamente desde Python, oMLX u otro servidor con API compatible con OpenAI.
- Parámetros de muestreo recomendados: temperatura 0,2, top_p 0,95, top_k 64 (valores por defecto en `generation_config.json`); temperatura 0 para resultados deterministas.
- Presupuesto de tokens recomendado: 700 para prosa y etiquetas de imagen, 1.800 para targets JSON, 1.100 para vídeo, 1.400 para música y canciones. Para el target `anima`, añadir penalización de repetición de 1,1 sobre los últimos 64 tokens.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stylus 4B oQ6e | 4B | No disponible | MLX safetensors (6 bits) | Apache 2.0 | Hugging Face |
| Stylus 4B (base) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face (exalandru/Stylus-4B) |
| Stylus 4B oQ4e | 4B | No disponible | MLX safetensors (4,801 bits/peso, 4,48 GB) | Apache 2.0 | Hugging Face (exa-quants/Stylus-4B-oQ4e) |

No se dispone de información sobre modelos comparables de otras familias con la misma tarea de reescritura de prompts.

## Limitaciones y advertencias

- El recuento de parámetros de 4B no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La longitud de contexto no está documentada en la información disponible.
- Los idiomas soportados no están listados formalmente, aunque la model card afirma aceptar cualquier idioma de entrada.
- El modo de razonamiento está desactivado en la plantilla de chat; activarlo en el cliente no surte efecto.
- Con temperatura alta (como el valor por defecto de 1 en muchos clientes de chat), el modelo empieza a inventar detalles; se recomienda 0,2 o 0.
- Stylus no escribe parámetros de generación (aspect ratio, duración, seed) en el prompt; deben pasarse al modelo objetivo por separado.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base Gemma 4 en la información disponible.
- El modelo está orientado a Apple Silicon (MLX); su uso en otras plataformas requiere un servidor compatible con OpenAI o conversión de formato.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Stylus-4B-oQ6e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Cuantización oQ4e: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Página del autor: https://exalandru.com/stylus-4b
