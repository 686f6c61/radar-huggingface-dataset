# JohnWang10086/BM-OPL-GS1-2B

## Resumen

BM-OPL-GS1-2B es un adaptador LoRA (formato PEFT) sobre el modelo base bigai/GS1-2B, desarrollado por el usuario JohnWang10086. Su propósito no es generar texto, sino clasificar conversaciones de orientación psicológica y líneas de ayuda (helplines) devolviendo probabilidades calibradas para etiquetas clínicas en una sola pasada. El modelo base tiene 2.200 millones de parámetros y licencia Apache-2.0.

El adaptador cubre 48 etiquetas clínicas supervisadas, organizadas en áreas como estado emocional del cliente, entorno familiar, evaluación de riesgo suicida y comportamiento del consejero. Soporta tres tipos de salida: clasificación ternaria (Sí / No / Información insuficiente), probabilidad continua (0 %-100 %) y escalas ordinales de gravedad. Además, permite definir etiquetas clínicas personalizadas en tiempo de inferencia mediante una descripción en inglés o chino.

Es relevante porque aborda un problema específico del NLP clínico: la calibración de probabilidades y el tratamiento explícito de la incertidumbre ("Información insuficiente") en lugar de forzar una respuesta binaria. El modelo soporta cinco idiomas (inglés, chino, coreano, japonés y español) y está pensado para despliegue como clasificador, no como generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base bigai/GS1-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2.200 millones (modelo base); tamano del repo del adaptador: 0,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~9,0 GB) y 8-bit (~4,8 GB) |
| Idiomas soportados | Ingles, chino, coreano, japones y espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre bigai/GS1-2B, un transformer de 2.200 millones de parámetros. El adaptador se distribuye en formato PEFT y requiere cargar el modelo base para su inferencia. La arquitectura concreta del modelo base (tipo de atención, número de capas, dimensión oculta) no está detallada en la información disponible.

El entrenamiento se realizó sobre 48 etiquetas clínicas supervisadas procedentes de corpus anotados de orientación psicológica y líneas de ayuda. Las etiquetas cubren áreas como distorsiones cognitivas (marco CBT-BENCH), emociones finas (esquema Psy-Insight de 11 clases), indicadores de riesgo suicida (marco UMD de cuatro familias), temas de sesión, metadatos de trauma y comportamiento del consejero. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el diseño de tres tipos de salida calibrada: clasificación ternaria con categoría explícita de "Información insuficiente" para evitar falsos negativos en temas no mencionados, probabilidad continua para comportamientos observables en el texto y escalas ordinales para gravedad clínica. El modelo también admite etiquetas personalizadas descritas en lenguaje natural en el momento de la inferencia.

## Capacidades

- Clasificación de conversaciones clínicas en 48 etiquetas supervisadas con probabilidades calibradas.
- Tres formatos de salida: ternaria (Sí / No / Información insuficiente), probabilidad continua (0 %-100 %) y escala ordinal de gravedad.
- Definición de etiquetas clínicas personalizadas en tiempo de inferencia mediante descripción en inglés o chino.
- Detección de distorsiones cognitivas (10 tipos del marco Beck/CBT-BENCH).
- Clasificación de emociones finas en 11 clases, incluyendo emociones autoconscientes (culpa, vergüenza).
- Evaluación de riesgo suicida mediante familias de indicadores y escalas de gravedad (0-3).
- Análisis del comportamiento del consejero (preguntas abiertas vs. cerradas, consejos, señales de seguridad omitidas).
- Soporte multilingüe en inglés, chino, coreano, japonés y español.
- No genera texto: es un clasificador puro, lo que reduce el riesgo de alucinación en la salida.

## Casos de uso

- Triaje automatizado en líneas de ayuda: el modelo puede procesar conversaciones multi-turno y devolver probabilidades de riesgo suicida (escala 0-3) para priorizar la atención humana. Su salida calibrada permite fijar umbrales de escalado con precisión.
- Supervisión de calidad de consejeros: clasifica si el consejero hizo preguntas abiertas, dio consejos o omitió señales de seguridad, lo que permite auditar sesiones de forma automática.
- Detección de distorsiones cognitivas en terapia: identifica los 10 tipos de distorsión del marco CBT-BENCH sobre las intervenciones del cliente, útil para sistemas de apoyo a terapeutas.
- Investigación en NLP clínico: permite anotar corpus de conversaciones con 48 etiquetas clínicas de forma automática y reproducible, facilitando estudios a gran escala.
- Sistemas de alerta temprana en plataformas de mensajería: el modelo puede monitorizar conversaciones y emitir probabilidades de indicadores de riesgo (familias UMD) sin generar texto, lo que simplifica el cumplimiento normativo.
- Clasificación de temas de sesión: identifica el dominio vital del cliente (relaciones, familia, trabajo) para enrutar casos al especialista adecuado.
- Análisis de metadatos de trauma: extrae atributos estructurados (tipo de trauma, condiciones concurrentes) para investigación o para instanciar clientes sintéticos en simulación terapéutica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,0 GB en BF16 y ~4,8 GB en cuantización de 8 bits, según la model card.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por el tamaño de memoria, una GPU con al menos 10 GB de VRAM (por ejemplo, RTX 3080/3090/4090 o A10/A100) es suficiente para BF16; una GPU de 6-8 GB puede servir con cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8-10 GB de VRAM o más, dependiendo de la cuantización.
- Opciones de despliegue: al ser un adaptador PEFT sobre un transformer de 2,2B, es compatible con frameworks estándar de Hugging Face (Transformers + PEFT). No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-2B | 2,2B (base) + LoRA | No disponible | Clasificacion clinica calibrada (48 etiquetas) | Apache-2.0 | Hugging Face (adaptador PEFT) |
| bigai/GS1-2B | 2,2B | No disponible | Modelo base generativo | Apache-2.0 | Hugging Face |
| Alternativas de clasificacion clinica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores clínicos calibrados sobre conversaciones de orientación psicológica) en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere cargar el modelo base bigai/GS1-2B para funcionar; no es un modelo autónomo.
- No genera texto: no puede explicar sus decisiones ni producir resúmenes; solo devuelve probabilidades.
- Riesgo de alucinación reducido por el formato de salida, pero la calibración de probabilidades no garantiza precisión clínica; los umbrales deben validarse en el dominio de uso.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el entrenamiento sobre corpus clínicos anotados puede heredar sesgos de anotación y de composición del dataset.
- Limitaciones de contexto: la longitud de contexto del modelo base no está especificada, lo que impide determinar la ventana máxima de conversación soportada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los corpus de entrenamiento pueden tener condiciones adicionales no detalladas.
- Caveat para producción: el modelo está orientado a clasificación clínica y no debe usarse como sustituto de evaluación profesional; cualquier despliegue en entornos de salud mental requiere validación clínica independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-2B
- Modelo base: https://huggingface.co/bigai/GS1-2B
- Repositorio de código: https://github.com/ZeqiangWangAI/BM-OPL
