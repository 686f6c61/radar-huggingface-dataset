# jgk948/inkling-2-mini-simple-lens-v15

## Resumen

Inkling-2-Mini Simple Lens v15 es un artefacto de interpretabilidad mecanística, no un modelo de lenguaje generativo. Lo publica el usuario jgk948 (equipo loop-cartography) en el contexto del NDIF Looped Lens Challenge, una competición orientada a mapear el procesamiento interno de modelos con capas recurrentes. El artefacto consiste en un conjunto de mapas residuales de bajo rango (rank 32) que traducen las activaciones internas del modelo Inkling-2-Mini en cada una de las visitas seleccionadas, es decir, en cada paso por el que un token atraviesa un bloque repetido.

El objetivo es permitir la lectura interpretable del estado oculto en puntos intermedios del cómputo recurrente. Cada visita aporta una transformación lineal de 0,29 MB en fp16, y el paquete completo ocupa 2,6 MB con siete visitas incluidas. Se entrenó sobre aproximadamente 16.000 ejemplos de dominio abierto sin fuga de datos, procedentes de TriviaQA, MuSiQue, GSM8K, SQuAD y conjuntos equilibrados de razonamiento multi-paso.

Su relevancia es acotada pero específica: sirve como herramienta de análisis para investigadores que trabajen con Inkling-2-Mini o con arquitecturas de tipo looped transformer, no como componente de despliegue en producción. No genera texto ni responde a prompts de usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas residuales lineales de bajo rango (rank 32) por visita, sobre activaciones de Inkling-2-Mini |
| Parametros totales | no disponible (artefacto de 2,6 MB; 0,29 MB por visita en fp16) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,0 GB; presumiblemente tensores en fp16, formato exacto no indicado) |

## Arquitectura y entrenamiento

Cada visita aplica la transformación `h' = h + ((rms_norm(h) @ A) @ B + b) * rms`, donde `h` es el estado oculto, `A` y `B` son las matrices de bajo rango (rank 32) y `rms` es la norma RMS del estado. El resultado es una corrección residual de rango bajo que aproxima la lectura interpretable en esa visita concreta. Las visitas cubiertas son `[16, 17, 24, 28, 29, 34, 36]`, lo que sugiere que el modelo base reutiliza bloques en un esquema de cómputo recurrente y que estas posiciones son puntos de interés para el análisis.

El entrenamiento usó aproximadamente 16.000 ejemplos de dominio abierto con protocolo de cero fuga (zero-leakage), combinando TriviaQA, MuSiQue, GSM8K, SQuAD y ejemplos equilibrados de razonamiento multi-paso. No se documentan detalles sobre el optimizador, la función de pérdida exacta, el número de épocas ni la composición porcentual de cada dataset. Tampoco se indica si hubo ajuste fino del modelo base o si los mapas se entrenaron de forma congelada respecto a él.

## Capacidades

- Traducción interpretable del estado residual en siete visitas concretas del modelo Inkling-2-Mini.
- Lectura de activaciones internas con una corrección de rank 32, pensada para análisis de circuitos y representaciones.
- Cobertura de ejemplos de razonamiento de uno y dos pasos, con datos de TriviaQA, MuSiQue, GSM8K y SQuAD.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso autónomo.
- No tiene capacidades multilingües declaradas.
- No dispone de modo thinking, visión ni audio.
- No es un modelo generativo: no produce texto ni responde a prompts.

## Casos de uso

- Análisis de circuitos internos: el lens permite inspeccionar cómo evoluciona la representación de un token en las visitas 16, 17, 24, 28, 29, 34 y 36, útil para localizar dónde se resuelve una consulta de un salto.
- Investigación en interpretabilidad mecanística: sirve como baseline reproducible para comparar técnicas de lensing en el marco del NDIF Looped Lens Challenge.
- Diagnóstico de razonamiento multi-paso: al haberse entrenado con MuSiQue y GSM8K, permite estudiar en qué visita se codifica la información intermedia de problemas de dos saltos.
- Evaluación de arquitecturas recurrentes: facilita medir si el cómputo repetido en Inkling-2-Mini reutiliza o transforma representaciones entre visitas.
- Reproducción de experimentos: al ser un artefacto pequeño (2,6 MB) y con licencia MIT, se puede versionar y distribuir junto a los scripts de análisis sin coste de almacenamiento.
- Docencia y formación: su tamaño reducido y su formulación cerrada lo hacen adecuado para explicar técnicas de lensing en cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el artefacto en sí; requiere además cargar el modelo base Inkling-2-Mini, cuyas necesidades no se detallan.
- GPU recomendadas: cualquier GPU consumer con suficiente memoria para el modelo base; el lens no impone requisitos propios.
- Cabe en cualquier GPU consumer moderna (RTX 3060 o superior) siempre que el modelo base quepa en memoria.
- Opciones de despliegue: no aplica para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo; se usa mediante scripts de análisis en Python.
- Latencia y throughput: no disponibles; el coste por visita es una multiplicación de bajo rango, computacionalmente despreciable frente al forward del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Simple Lens v15 | Lens de interpretabilidad | 2,6 MB (0,29 MB/visita) | no disponible | MIT | Hugging Face |
| Alternativas de lensing | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros artefactos comparables dentro del NDIF Looped Lens Challenge ni sobre sus métricas, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a instrucciones y no debe evaluarse con benchmarks generativos.
- Solo cubre las visitas `[16, 17, 24, 28, 29, 34, 36]`; cualquier análisis fuera de esas posiciones queda sin soporte.
- El entrenamiento se limita a aproximadamente 16.000 ejemplos de dominio abierto; el rendimiento fuera de esa distribución (por ejemplo, código, matemáticas avanzadas o dominios especializados) no está validado.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe, por lo que no pueden evaluarse.
- La licencia MIT permite uso comercial del artefacto, pero el modelo base Inkling-2-Mini puede tener condiciones distintas que deben verificarse por separado.
- El repo figura con 0,0 GB y sin descargas ni likes, lo que sugiere un artefacto recién publicado y sin validación externa.
- No se indica el formato exacto de los pesos ni los scripts de carga, lo que puede dificultar la reproducibilidad inmediata.

## Enlaces

- Hugging Face: https://huggingface.co/jgk948/inkling-2-mini-simple-lens-v15
- NDIF Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
