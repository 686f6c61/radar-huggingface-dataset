# JohnWang10086/BM-OPL-GS1-9B

## Resumen

BM-OPL-GS1-9B es un adaptador PEFT (LoRA) publicado por JohnWang10086 sobre el modelo base bigai/GS1-9B (8.800 millones de parámetros, licencia Apache-2.0). El modelo no genera texto: es un clasificador de texto que recibe una conversación de orientación psicológica o de línea de ayuda y devuelve directamente probabilidades calibradas para etiquetas clínicas definidas por el usuario.

Su relevancia radica en el enfoque: en lugar de producir etiquetas duras, emite distribuciones de probabilidad calibradas en una sola pasada, con tres tipos de salida (elección ternaria Yes/No/Not enough info, probabilidad 0-100 % y escalas ordinales de severidad). Cubre 48 etiquetas clínicas supervisadas en cinco idiomas (inglés, chino, coreano, japonés y español) y permite consultar etiquetas personalizadas descritas en lenguaje natural en tiempo de inferencia.

El repositorio ocupa 1,8 GB y, según la model card, el modelo completo requiere aproximadamente 34,5 GB en BF16 o unos 18 GB en cuantización de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre bigai/GS1-9B; arquitectura del base no disponible |
| Parametros totales | 8.800 millones (modelo base GS1-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~34,5 GB) y 8 bits (~18 GB) segun la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles, chino, coreano, japones y espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado sobre bigai/GS1-9B, un modelo base de 8.800 millones de parámetros con licencia Apache-2.0. La model card no detalla la arquitectura interna del base (transformer, MoE u otra), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

El adaptador se entrenó de forma supervisada sobre 48 etiquetas clínicas anotadas en corpus de orientación psicológica y líneas de ayuda (se citan CBT-BENCH, Psy-Insight, DAIC-WOZ, CrisisTextLine, UMD Suicidality, care_bench, convcounsel, CPsDD y PE-Therapy Simulation). La innovación técnica destacable es el esquema de salida calibrada en tres formatos (choice, noul y score) y la capacidad de consultar etiquetas personalizadas mediante descripción en lenguaje natural en inferencia. La model card menciona el código del proyecto BM-OPL en GitHub como base del enfoque.

## Capacidades

- Clasificación de texto clínico con salida de probabilidades calibradas en una sola pasada, sin generación de texto.
- Tres tipos de salida: elección ternaria (Yes / No / Not enough info), probabilidad continua 0-100 % y escalas ordinales de severidad (por ejemplo 0-3 o 0-4).
- 48 etiquetas clínicas supervisadas agrupadas en áreas como estado del cliente y emociones, entorno familiar y social, y comportamientos del orientador.
- Consulta de etiquetas personalizadas mediante descripción en inglés o chino en tiempo de inferencia.
- Detección de distorsiones cognitivas (10 tipos del marco Beck), emociones finas (11 clases), riesgo suicida (cuatro familias de indicadores UMD), temas de sesión y dominios vitales.
- Evaluación de comportamientos del orientador, como preguntas abiertas frente a cerradas o señales de seguridad no detectadas.
- Capacidades multilingües en inglés, chino, coreano, japonés y español.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de líneas de ayuda: el modelo clasifica en una pasada el riesgo suicida (escala 0-3) y la presencia de ideación en conversaciones multi-turno, permitiendo priorizar casos graves sin generar texto intermedio.
- Supervisión de calidad de orientadores: evalúa si las preguntas fueron abiertas o cerradas y si se detectaron señales de seguridad, lo que permite auditar sesiones de forma automática.
- Investigación clínica y epidemiología: anotación masiva de corpus de conversaciones con etiquetas calibradas (emociones finas, dominios vitales, condiciones psicológicas mencionadas) para estudios retrospectivos.
- Sistemas de alerta en plataformas de mensajería: integración como clasificador de segunda etapa que marca conversaciones con probabilidad alta de riesgo y las deriva a revisión humana.
- Anotación asistida de datasets: el modelo propone probabilidades para las 48 etiquetas y los anotadores humanos validan solo los casos con incertidumbre, reduciendo el coste de etiquetado.
- Análisis de distorsiones cognitivas en terapia CBT: identificación de los 10 tipos de distorsión en intervenciones del cliente para generar informes estructurados de sesión.
- Clasificación con etiquetas a medida: un equipo clínico puede definir una etiqueta nueva mediante descripción en lenguaje natural y obtener probabilidades sin reentrenar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 34,5 GB en BF16 y unos 18 GB en cuantización de 8 bits, según la model card.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño de memoria, una GPU de 40 GB o superior (A100 40GB, A100 80GB, H100) para BF16, y una GPU de 24 GB (RTX 4090) o superior para 8 bits.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con cuantización de 8 bits; en BF16 no cabe en tarjetas de 24 GB.
- Opciones de despliegue: la model card cita la librería PEFT y el repositorio BM-OPL; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-9B | 8.800 M (base) + adaptador PEFT | No disponible | Clasificacion clinica calibrada | Apache-2.0 | Hugging Face |
| bigai/GS1-9B | 8.800 M | No disponible | Modelo base generativo | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable identificable en la información proporcionada es el modelo base bigai/GS1-9B, del que BM-OPL-GS1-9B hereda tamaño y licencia. No se dispone de datos sobre otros clasificadores clínicos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo es un clasificador, no un generador: no produce texto ni explicaciones, solo probabilidades.
- Riesgo de alucinación en el sentido de falsos positivos o negativos: las etiquetas son predicciones estadísticas y no diagnósticos clínicos; cualquier uso en salud mental debe estar supervisado por profesionales.
- Las probabilidades "calibradas" no están verificadas con métricas publicadas en la información disponible; no hay benchmarks que respalden la calibración.
- El contexto máximo no está documentado, lo que impide planificar conversaciones largas con garantías.
- El soporte multilingüe se declara en cinco idiomas, pero no hay datos de rendimiento por idioma; el español podría estar menos representado en el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos clínicos de entrenamiento pueden tener restricciones adicionales no detalladas.
- El repositorio tiene 0 descargas y 0 likes, y el adaptador se publicó en diciembre de 2026: no hay evidencia de uso en producción ni de validación externa.
- La model card está solo en inglés y chino; no hay documentación en español.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-9B
- Modelo base: https://huggingface.co/bigai/GS1-9B
- Repositorio BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
