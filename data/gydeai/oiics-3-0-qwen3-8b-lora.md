# Gydeai/oiics-3.0-qwen3-8b-lora

## Resumen

`Gydeai/oiics-3.0-qwen3-8b-lora` es un adaptador LoRA sobre el modelo base Qwen3-8B, desarrollado por Gydeai, especializado en la codificación automática de partes de accidente laboral según el sistema OIICS 3.0 (Occupational Injury and Illness Classification System), el estándar que utilizan BLS y OSHA en Estados Unidos. El adaptador recibe una narrativa breve de lesión y devuelve los cuatro códigos principales del sistema: naturaleza de la lesión, parte del cuerpo afectada, evento que la provocó y fuente u objeto causante, junto con una puntuación de confianza por campo.

El problema que resuelve es la codificación manual de informes de accidentes, una tarea costosa y propensa a inconsistencia entre codificadores humanos. El adaptador se entrenó sobre 8.131 informes OSHA de 2024 y se evaluó sobre 9.543 informes de 2025, superando en precisión de código completo a ModernBERT-base, a un LoRA sobre Qwen3-1.7B y a Claude Opus 5.5 y Haiku 5.5 en los cuatro campos, con un coste por informe de aproximadamente el 1% del de Opus.

Al ser un adaptador PEFT de 0,4 GB sobre un modelo de 8.000 millones de parámetros, su despliegue requiere cargar el modelo base Qwen3-8B y aplicar el LoRA encima. El pipeline declarado es `text-classification` y el único idioma soportado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-8B |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); tamano del repo del adaptador: 0,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible para el adaptador; existe una version GGUF publicada por el mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); version GGUF disponible por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8.000 millones de parámetros. El entrenamiento se realizó con 8.131 informes de lesiones graves de OSHA de 2024, con los hiperparámetros seleccionados sobre un conjunto de validación también de 2024. La evaluación final se hizo sobre 9.543 informes de 2025, que posteriormente se usaron también para análisis de errores y para la comprobación de la versión GGUF.

El adaptador predice el código OIICS 3.0 completo de los cuatro campos (naturaleza, parte del cuerpo, evento y fuente) y devuelve una puntuación de confianza por campo derivada de las probabilidades de los tokens. El autor advierte de que esa confianza es una puntuación de ranking, no una probabilidad calibrada de acierto. Se recomienda inferencia con el modo de razonamiento desactivado, temperatura 0 y un prompt de sistema específico que el autor incluye en la model card. El adaptador se acompaña de una tabla de consulta (lookup table) con los códigos válidos vistos en entrenamiento y validación; una predicción solo se acepta automáticamente si su confianza supera el umbral y el código existe en esa tabla.

## Capacidades

- Clasificación de narrativas de accidentes laborales en los cuatro campos OIICS 3.0: naturaleza, parte del cuerpo, evento y fuente.
- Predicción del código completo (no solo del nivel de dos dígitos) con puntuación de confianza por campo.
- Salida en formato JSON estructurado.
- Filtrado por confianza para derivar solo los casos dudosos a revisión humana.
- Funciona con el modo de razonamiento desactivado y temperatura 0 para resultados deterministas.
- Soporte multilingüe: no disponible; solo inglés.
- Tool calling, agentes, visión o audio: no disponible; el adaptador está orientado exclusivamente a clasificación de texto.

## Casos de uso

- Codificación automática de informes de lesiones graves de OSHA: el adaptador procesa narrativas breves y devuelve los cuatro códigos OIICS 3.0 con confianza, lo que permite aceptar automáticamente los casos con confianza alta y enviar el resto a un codificador humano. En el conjunto de 2025, el 91,6% de los campos de naturaleza se autocodificaron con una precisión del 93,6%.
- Triaje en sistemas de gestión de seguridad laboral: las empresas pueden integrar el adaptador en su flujo de registro de incidentes para asignar códigos OIICS de forma inmediata y consistente, reduciendo la variabilidad entre codificadores.
- Análisis agregado de siniestralidad: al codificar automáticamente miles de informes, se pueden construir estadísticas por tipo de evento o parte del cuerpo para identificar patrones de riesgo por planta, turno o sector.
- Procesamiento de datos de la Injury Tracking Application (ITA) de OSHA: el adaptador mostró un acuerdo del 90,2% en naturaleza y 92,3% en parte del cuerpo a nivel de dos dígitos frente al autocodificador de BLS sobre 2.000 informes de lesiones leves, lo que lo hace adecuado para normalizar datos de empleadores.
- Auditoría y control de calidad de codificaciones existentes: comparar los códigos asignados manualmente con las predicciones del adaptador y revisar las discrepancias con confianza alta para detectar errores sistemáticos.
- Despliegue en local sin coste por informe: al ejecutarse sobre hardware propio con el modelo base Qwen3-8B, elimina el coste por llamada de API, relevante para volúmenes de decenas de miles de informes anuales.
- Investigación en seguridad laboral: permite a investigadores codificar corpus históricos de narrativas que nunca fueron codificados manualmente, con umbrales de confianza ajustables según la precisión exigida.

## Benchmarks y rendimiento

Resultados en informes de lesiones graves de OSHA de 2025 (entrenamiento con 2024, n = 9.543). Precisión de código completo:

| Campo | Código más común | TF-IDF + regresión logística | ModernBERT-base | Qwen3-1.7B LoRA | Este adaptador |
|---|---:|---:|---:|---:|---:|
| Naturaleza | 35,9% | 77,1% | 87,3% | 88,9% | 89,5% |
| Parte del cuerpo | 11,6% | 70,8% | 86,6% | 88,0% | 89,6% |
| Evento | 11,7% | 55,0% | 64,2% | 66,2% | 68,5% |
| Fuente | 11,6% | 49,0% | 59,5% | 61,7% | 65,7% |

A nivel de dos dígitos: naturaleza 95,0%, parte del cuerpo 93,6%, evento 87,3%, fuente 80,0%.

Comparación con Claude sobre los mismos 1.000 informes:

| Campo | Claude Haiku 5.5 | Claude Opus 5.5 | Este adaptador |
|---|---:|---:|---:|
| Naturaleza | 70,4% | 79,9% | 90,0% |
| Parte del cuerpo | 52,7% | 78,1% | 89,5% |
| Evento | 33,9% | 66,5% | 70,8% |
| Fuente | 31,4% | 60,6% | 65,9% |

Coste por 1.000 informes: Opus entre 2,65 y 5,30 dólares; Haiku entre 0,15 y 0,25 dólares; este adaptador unos 0,03 dólares en Portweights (0,10 por millón de tokens de entrada y 0,40 por millón de salida, con unos 116 tokens de entrada y 37 de salida por informe).

Rendimiento de la confianza con umbrales fijados en validación de 2024 para alcanzar el 95% de precisión por campo:

| Campo | Umbral | Porcentaje autocodificado | Precisión en esos casos |
|---|---:|---:|---:|
| Naturaleza | 0,6743 | 91,6% | 93,6% |
| Parte del cuerpo | 0,9682 | 75,4% | 96,1% |
| Evento | 0,9720 | 29,1% | 97,0% |
| Fuente | 0,9796 | 35,9% | 94,7% |

Por informe, los cuatro códigos coinciden con la etiqueta de OSHA en el 42,1% de los casos; los cuatro se autocodifican en el 11,1%, y en el 91,4% de esos casos todos coinciden.

Comprobación independiente con datos de la ITA de OSHA 2024 (n = 2.000, lesiones leves, acuerdo a dos dígitos con el autocodificador de BLS):

| Campo | Regresión logística | ModernBERT-base | Este adaptador | Solo predicciones confiadas |
|---|---:|---:|---:|---:|
| Naturaleza | 36,4% | 52,9% | 90,2% | 94,9% (86% de casos) |
| Parte del cuerpo | 75,4% | 66,7% | 92,3% | 97,9% (60% de casos) |
| Evento | 45,7% | 41,6% | 70,7% | 98,2% (20% de casos) |
| Fuente | 40,4% | 37,9% | 66,1% | 91,3% (25% de casos) |

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,4 GB; el modelo base Qwen3-8B en precisión completa (BF16) requiere aproximadamente 16 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB. No se han publicado cifras oficiales de VRAM en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base, cabría en GPUs de consumo con al menos 8-12 GB en cuantización (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100 en precisión completa.
- Opciones de despliegue: el adaptador se carga con la librería PEFT sobre Qwen3-8B; el autor publica una versión GGUF para inferencia local con llama.cpp u Ollama. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El coste de API de Portweights (0,03 dólares por 1.000 informes con unos 116 tokens de entrada y 37 de salida) sugiere un coste computacional muy bajo por informe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media en los 4 campos (OSHA 2025) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-8B LoRA) | 8.000 M (base) | No disponible | 78,3% (media de 89,5/89,6/68,5/65,7) | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen3-1.7B LoRA | 1.700 M (base) | No disponible | 76,2% (media de 88,9/88,0/66,2/61,7) | Apache 2.0 (base) | Entrenado por el mismo autor en la comparativa |
| ModernBERT-base | No disponible | No disponible | 74,4% (media de 87,3/86,6/64,2/59,5) | No disponible | No disponible |
| Claude Opus 5.5 | No disponible | No disponible | 71,3% (media de 79,9/78,1/66,5/60,6) | Propietaria | API de Anthropic |
| Claude Haiku 5.5 | No disponible | No disponible | 47,1% (media de 70,4/52,7/33,9/31,4) | Propietaria | API de Anthropic |

La comparativa con Claude se realizó con un prompt que incluía los 1.117 códigos específicos por campo vistos en entrenamiento y validación, junto con 20 ejemplos aleatorios de entrenamiento. Opus se ejecutó en esfuerzo bajo y Haiku en esfuerzo bajo con razonamiento desactivado; las respuestas inválidas contaron como incorrectas (27 de 1.000 en Haiku, 1 en Opus). El autor señala que otros prompts o mayor esfuerzo podrían mejorar los resultados de Claude.

## Limitaciones y advertencias

- Sesgo de dominio: el adaptador se entrenó con informes de lesiones graves de OSHA de 2024; las lesiones de tejidos blandos (código OIICS 14) representan el 39% de los datos de la ITA frente al 2% del entrenamiento, lo que puede degradar el rendimiento en ese tipo de casos.
- Precisión por debajo del objetivo en dos campos: los umbrales de confianza se fijaron para alcanzar el 95% de precisión por campo, pero naturaleza (93,6%) y fuente (94,7%) quedaron ligeramente por debajo al aplicarse a 2025. El autor recomienda recalibrar los umbrales con datos propios y revisarlos cuando cambien los informes.
- La confianza no es una probabilidad calibrada: es una puntuación de ranking derivada de probabilidades de tokens; no debe interpretarse como probabilidad real de acierto.
- Cobertura de códigos limitada: solo se aceptan automáticamente códigos presentes en la tabla de consulta que acompaña al modelo; códigos no vistos en entrenamiento o validación no se predicen.
- Solo inglés: el adaptador no soporta otros idiomas, lo que limita su uso en informes en castellano u otras lenguas.
- Precisión a nivel de informe: los cuatro códigos coinciden con la etiqueta de OSHA solo en el 42,1% de los informes; la precisión del 95% es por campo, no por informe completo.
- Comparativa con Claude no del todo equivalente: Claude solo recibió la instrucción de devolver códigos, sin puntuación de confianza, y se ejecutó en esfuerzo bajo; los resultados podrían variar con otras configuraciones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe verificarse por separado.
- El adaptador se publicó en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-lora
- Versión GGUF: https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-GGUF
- Demo en Space: https://huggingface.co/spaces/Gydeai/workplace-injury-coder
- API alojada (Portweights): https://portweights.com/try?ref=hf-oiics
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
