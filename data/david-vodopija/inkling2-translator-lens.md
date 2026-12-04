# david-vodopija/inkling2-translator-lens

## Resumen

`inkling2-translator-lens` es un conjunto de pesos auxiliares (un "lens") publicado por el usuario david-vodopija como entrada para el Looped Lens Challenge. No es un modelo de lenguaje completo, sino un artefacto de interpretabilidad que se acopla a las activaciones internas del modelo `thinkingmachines/Inkling-2-Mini` para leer y traducir representaciones en capas o "visitas" concretas del forward pass.

El paquete contiene, para las visitas 43 a 47 (más una compuerta de enrutado en la visita 42), una compuerta de 6 vías en float32 y ocho traductores de rango 64 en float16. Los traductores cubren seis regímenes (0-5), un modo de reserva `gen` y un modo `0q` pensado para preguntas de una sola palabra leídas en el último signo de interrogación. La compuerta de la visita 42 decide únicamente la posición de lectura.

Su relevancia es acotada pero específica: sirve a investigadores que trabajan en interpretabilidad mecanicista y en lectura de estados ocultos (logit lens y variantes), y permite inspeccionar cómo se representa la información en las capas profundas de Inkling-2-Mini sin reentrenar el modelo base. El repositorio ocupa 1,0 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lens de interpretabilidad sobre activaciones de `thinkingmachines/Inkling-2-Mini` (compuerta de 6 vías + 8 traductores de rango 64) |
| Parametros totales | No disponible (el repo pesa 1,0 GB; el desglose por tensor no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | Pesos en float32 (compuerta) y float16 (traductores); no se documentan cuantizaciones adicionales |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `lens.safetensors` (safetensors) |

## Arquitectura y entrenamiento

El artefacto no es un transformer entrenado de extremo a extremo, sino un conjunto de adaptadores lineales de bajo rango que se aplican sobre las activaciones de un modelo congelado. Para cada visita entre 43 y 47 se almacenan una compuerta `v{v}.gate.w/b` en float32 y ocho traductores `v{v}.{expert}.U/V/c` en float16, cada uno de rango 64. Los ocho expertos corresponden a los regímenes 0-5, al modo de reserva `gen` y al modo `0q`, que interpreta preguntas de una sola palabra en la posición del último signo de interrogación. La compuerta de la visita 42 no traduce: solo selecciona la posición de lectura.

El entrenamiento se realizó sobre prompts sintéticos, y todas las activaciones provienen de `thinkingmachines/Inkling-2-Mini`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset sintético, la función de pérdida ni si hubo etapas de ajuste adicionales. Tampoco se documenta ninguna innovación más allá del esquema de compuerta más traductores por visita.

## Capacidades

- Lectura de estados ocultos: traduce activaciones de las visitas 43-47 de Inkling-2-Mini a un espacio interpretable.
- Enrutado por régimen: la compuerta de 6 vías selecciona entre los regímenes 0-5 según el tipo de prompt.
- Modo de reserva: el experto `gen` cubre casos no asignados a ningún régimen específico.
- Preguntas de una palabra: el experto `0q` lee en la posición del último signo de interrogación.
- Selección de posición de lectura: la compuerta de la visita 42 determina desde dónde se lee.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales por sí mismo: depende enteramente del modelo base.

## Casos de uso

- Investigación en interpretabilidad mecanicista: permite inspeccionar qué información es linealmente decodificable en las capas profundas de Inkling-2-Mini sin reentrenar el modelo.
- Análisis de regímenes de prompt: la compuerta de 6 vías facilita clasificar cómo el modelo base trata distintos tipos de entrada y comparar sus representaciones internas.
- Depuración de respuestas: leer las activaciones en las visitas 43-47 ayuda a localizar en qué punto del forward pass se forma una respuesta incorrecta.
- Evaluación de preguntas factuales cortas: el experto `0q` está diseñado para extraer la respuesta en la posición del último signo de interrogación, útil en experimentos de QA de una palabra.
- Reproducción de experimentos del Looped Lens Challenge: sirve como entrada de referencia para comparar metodologías de lens entre participantes.
- Estudio de fallback: el experto `gen` permite analizar qué ocurre cuando ninguna compuerta de régimen se activa con confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 1,0 GB; la inferencia requiere además cargar `thinkingmachines/Inkling-2-Mini`, cuyo tamaño no se especifica en la informacion disponible.
- GPU recomendadas: no disponible; depende del modelo base.
- Cabe en GPU de consumo: probablemente sí para el lens, pero no se puede confirmar sin conocer el tamaño de Inkling-2-Mini.
- Opciones de despliegue: carga directa de `lens.safetensors` con safetensors y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-translator-lens | Lens de interpretabilidad | No disponible | No disponible | MIT | Hugging Face |
| Logit lens estándar | Técnica de lectura | No aplica | No aplica | N/A | Implementación propia |
| Tuned lens | Adaptador de interpretabilidad | Depende del modelo base | No aplica | Variable | Repos de investigación |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma para texto, código ni ninguna tarea de inferencia estándar.
- Dependencia estricta de `thinkingmachines/Inkling-2-Mini`: los pesos no son portables a otros modelos ni a otras versiones del base.
- Entrenado solo con prompts sintéticos, lo que puede limitar su generalización a entradas reales.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento multilingüe.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su fidelidad como lens.
- La licencia MIT permite uso comercial, pero el uso práctico queda condicionado por la licencia del modelo base, que no se detalla.
- El desglose de parámetros y el tamaño exacto de cada tensor no están documentados, lo que dificulta estimar requisitos de memoria con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/david-vodopija/inkling2-translator-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
