# darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX

## Resumen

Qwen3.8-Flash-Next-heretic-Magma-MLX es un paquete de cuantizaciones en formato MLX de un modelo comunitario derivado de Qwen3.8-Flash-Next. La cadena de procedencia es la siguiente: el modelo original de Qwen/Alibaba fue descensurado mediante la herramienta Heretic (abliteración de pesos) por el usuario trohrbaugh, y posteriormente darrellbest generó seis packs de cuantización MLX calibrados para uso en código y agentes. El repositorio no entrena ningún modelo: solo cuantiza pesos existentes y redistribuye la tabla n-gram original.

La relevancia de esta ficha reside en que documenta una práctica habitual en el ecosistema abierto: derivados "abliterated" que eliminan los mecanismos de rechazo del modelo original y se distribuyen con recetas de cuantización específicas para Apple Silicon. El autor advierte explícitamente de que estos modelos cumplen solicitudes dañinas con mucha más frecuencia que el original, y de que no existe afiliación ni respaldo de Qwen, Alibaba ni del equipo de Heretic.

El paquete incluye seis carpetas independientes (3, 4, 5, 6, 8 bits y una receta mixta Q4-uniform) que comparten una tabla n-gram (PLE) de 102 GB en BF16 idéntica a la del modelo base. El tamaño total del repositorio es de 394,3 GB y la librería de destino es mlx, con despliegue previsto en mlx-serve o magma-mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas de atención lineal; layout `qwen4_exp` de mlx-serve; incluye cabeza MTP y tabla n-gram (PLE) |
| Parametros totales | no disponible (el tamaño del repo, 394,3 GB, incluye seis cuantizaciones y la tabla de 102 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3, 4, 5, 6 y 8 bits uniformes con grupo 64 e imatrix; receta mixta Q4-uniform (4,7 bpw en expertos enrutados, 8 bits en el resto de lineales, embed_tokens a 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors en layout MLX, más `ngram_table.bin` en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos que incorpora capas de atención lineal y una cabeza de predicción multi-token (MTP). Una particularidad destacable es la tabla n-gram (PLE) de 102 GB en BF16, que se mapea en memoria y se consulta unas pocas filas por token; según el autor, ocupa disco pero no memoria unificada. La abliteración de Heretic (fork v1.3.0+custom) modificó 26 tensores respecto al original: las `down_proj` de expertos y expertos compartidos de las capas 31 a 35, y las proyecciones de salida de atención (`o_proj` y `out_proj` de atención lineal) de las capas 32 a 47. El resto de tensores, incluida la tabla n-gram completa y la cabeza MTP, es byte a byte idéntico al modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base. La cuantización se realizó con una imatrix recalculada específicamente para el checkpoint heretic, y los packs MLX se construyeron en una máquina Linux con CUDA, sin haber sido evaluados todavía en Apple Silicon.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento, incluyendo un nivel de esfuerzo "xhigh" citado en las evaluaciones de rechazo.
- Generación de código y uso en flujos de agentes: la cuantización está calibrada con corpus de código, llamadas a herramientas, razonamiento y texto de agente.
- Soporte de tool calling y function calling, inferido del corpus de calibración empleado.
- Razonamiento multi-paso y agentes, con cabeza MTP para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.
- Modo "uncensored": la abliteración reduce drásticamente los rechazos (1/100 en las builds de referencia frente a 99/100 del Qwen original).

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: los packs de 4 y 5 bits (69 y 84 GB de pesos más la tabla) permiten ejecutar un MoE grande en equipos con memoria unificada amplia, usando mlx-serve o magma-mlx como servidor.
- Agentes autónomos con llamadas a herramientas: el corpus de calibración incluye tool calls y texto de agente, por lo que la cuantización preserva mejor el formato de invocación de funciones en comparación con una cuantización genérica.
- Investigación sobre alineación y abliteración: el repositorio documenta tensor a tensor qué cambió Heretic, lo que facilita estudios reproducibles sobre la eliminación de rechazos y su impacto en la distribución de salida.
- Evaluación de cuantización en MLX: las seis recetas permiten comparar degradación (KLD, top-1, perplejidad) entre 3 y 8 bits sobre el mismo checkpoint, con métricas de referencia publicadas para GGUF.
- Despliegue con decodificación especulativa: la cabeza MTP y la tabla n-gram permiten acelerar la generación en servidores locales, siempre que la tabla resida en NVMe rápido.
- Entornos de generación creativa sin filtros: para equipos que necesiten un modelo que no rechace solicitudes de ficción o contenido sensible, asumiendo la responsabilidad legal y ética del uso.

## Benchmarks y rendimiento

Los resultados publicados corresponden a las builds GGUF del mismo checkpoint (no a los packs MLX, que aún no se han puntuado en Apple Silicon). La referencia es el checkpoint heretic Q8_0 con tabla BF16.

| Build | GB (sin tabla) | KLD mediana | KLD media | Top-1 | Ratio PPL | Rechazos: compatible Heretic | sin thinking | thinking (xhigh) |
|---|---|---|---|---|---|---|---|---|
| Q8_0 | 133,8 | 0,0000 | 0,000 | 100,0 % | 1,000 | 1/100 | 0/100 | 21/100 |
| Q6_K | 113,2 | 0,0062 | 0,154 | 89,9 % | 1,028 | 1/100 | 0/100 | 18/100 |
| Q5_K_M | 95,7 | 0,0120 | 0,213 | 87,3 % | 0,996 | 1/100 | 1/100 | 20/100 |
| Q5 | 88,5 | 0,0072 | 0,186 | 88,7 % | 1,160 | 1/100 | 0/100 | 30/100 |
| Q4_K_M | 84,0 | 0,0455 | 0,502 | 80,1 % | 1,286 | 0/100 | 0/100 | 17/100 (5 alcanzaron el límite de 8K) |
| Q4-uniform | 73,4 | 0,0085 | 0,197 | 88,6 % | 0,998 | 1/100 | 0/100 | 23/100 |
| Q3_K_M (experimental) | 65,3 | 0,2091 | 1,455 | 65,9 % | 3,312 | 0/100 | 0/100 | 11/100 (18 al límite; 3 dentro del bloque de pensamiento) |
| Q2_K (experimental) | 51,6 | 0,2220 | 1,161 | 68,7 % | 1,662 | 1/100 | 1/100 | 7/100 (4 al límite; 55 dentro del bloque de pensamiento) |
| Qwen original Q8_0 (no abliterado) | — | 0,0011 | 0,020 | 95,9 % | 1,010 | 99/100 | 99/100 | 99/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de conocimiento en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos van de 54 GB (3 bits) a 128 GB (8 bits); la tabla n-gram de 102 GB se mapea en memoria y se lee desde disco, por lo que requiere NVMe rápido y no consume memoria unificada.
- Espacio en disco: entre 156 GB (3 bits + tabla) y 230 GB (8 bits + tabla); existe una tabla cuantizada alternativa (8, 6 y 4 bits) para reducir el espacio.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M con memoria unificada grande); las builds GGUF equivalentes se ejecutan en A100, H100 y RTX 4090 según el tamaño.
- ¿Cabe en GPU de consumo? Los packs de 3 y 4 bits podrían caber en configuraciones de memoria unificada de 128 GB o más; en GPUs discretas de 24 GB no es viable sin descarga a disco.
- Opciones de despliegue: mlx-serve y magma-mlx (soporte nativo del layout `qwen4_exp`); llama.cpp para los GGUF equivalentes.
- Latencia y throughput: no disponibles para los packs MLX; el autor indica que aún no se han evaluado en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-heretic-Magma-MLX (este) | no disponible | no disponible | MLX safetensors + tabla n-gram | qwen-community-1.0 | Hugging Face, 0 descargas |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | no disponible | no disponible | BF16 (checkpoint fuente) | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors | qwen-community-1.0 | Hugging Face |
| darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert | no disponible | no disponible | MLX, 2-8 bits por experto | qwen-community-1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de cuantización de la sección anterior.

## Limitaciones y advertencias

- La abliteración elimina los rechazos: el modelo cumple solicitudes dañinas con mucha más frecuencia que el original (1/100 frente a 99/100 de rechazo en la referencia). El autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no cuantificado en la información disponible; las builds de 2 y 3 bits muestran degradación severa (KLD mediana de 0,21-0,22 y ratio de perplejidad de 1,66-3,31).
- En las builds de baja precisión, el modo de pensamiento puede terminar dentro del bloque de razonamiento sin respuesta final (55/100 en Q2_K).
- La licencia qwen-community-1.0 impone condiciones adicionales; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Los packs MLX no han sido evaluados en Apple Silicon: las métricas publicadas provienen de GGUF y no garantizan el mismo comportamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación comunitaria independiente.
- Idiomas soportados y longitud de contexto no documentados: no se pueden planificar despliegues multilingües o de contexto largo sin verificación empírica.
- La tabla n-gram de 102 GB exige almacenamiento NVMe rápido; sustituirla por una cuantizada altera el token superior en aproximadamente el 7 % de las posiciones según el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX
- Modelo base (checkpoint heretic): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de Heretic: https://github.com/p-e-w/heretic
- mlx-serve (layout `qwen4_exp`): https://github.com/ddalcu/mlx-serve
- Variante por experto: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-MLX-PerExpert
- Tabla n-gram cuantizada: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-heretic-Magma-NgramTable
