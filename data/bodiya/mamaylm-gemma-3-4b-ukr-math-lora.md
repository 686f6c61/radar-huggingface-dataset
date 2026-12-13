# Bodiya/mamaylm-gemma-3-4b-ukr-math-lora

## Resumen

MamayLM Gemma 3 4B UKR Math LoRA es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo instructivo Google Gemma 3 4B IT, desarrollado por el usuario Bodiya en el contexto de la competición Ukrainian School Math SLM HW4 UCU AI 2026. Su propósito es resolver problemas de matemáticas escolares en ucraniano generando un razonamiento en cadena de pensamiento (chain-of-thought) conciso y una respuesta numérica final normalizada. El adaptador se publica como repositorio PEFT de 0,2 GB, sin pesos completos, y requiere cargar el modelo base para su uso.

La relevancia del proyecto es acotada: se trata de un adaptador experimental de competición, con cero descargas y cero likes en el momento de la consulta, y con varios campos de su model card sin rellenar (marcadores como `<TEACHER_SOLVED_PCT>`, `<VAL_FT_GEMMA>` o `<VAL_FT_MAMAY>`). No aporta una arquitectura nueva ni un modelo fundacional, sino una especialización de bajo rango sobre Gemma 3 4B IT orientada a un dominio concreto: aritmética de educación primaria en ucraniano.

Por tanto, esta ficha describe un adaptador LoRA, no un modelo independiente. Todas las especificaciones del modelo base (arquitectura, contexto, licencia, cuantizaciones) condicionan su uso, y el adaptador añade únicamente el ajuste de comportamiento para el dominio matemático ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Gemma 3 4B IT |
| Parametros totales | No disponible para el adaptador (rango 16, alpha 16); el modelo base Gemma 3 4B IT tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada para el adaptador; entrenado con secuencia de 1024 tokens |
| Tipos de cuantizacion | No disponible (el ejemplo de uso indica `load_in_4bit=False`; el adaptador se entrena en fp16) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (licencia del modelo base Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Google Gemma 3 4B IT, un transformer decoder-only de 4.000 millones de parámetros en su variante instructiva. El ajuste se realiza con Unsloth LoRA SFT con rango 16, alpha 16, dropout 0, aplicado a todas las proyecciones lineales seleccionadas de atención y MLP. Se entrenan dos épocas con tasa de aprendizaje 2e-4, tamaño de lote efectivo 16, longitud de secuencia 1024 y semilla 42, en fp16 sobre CUDA (sin bf16).

Los datos de entrenamiento son soluciones sintéticas filtradas, generadas para la partición de entrenamiento del split UCU AI HW4. El filtrado retiene una solución del profesor solo cuando la respuesta extraída coincide con la respuesta de entrenamiento; las filas de validación se excluyen de la generación del profesor y del SFT. La model card no concreta el porcentaje de soluciones resueltas por el profesor ni el número de ejemplos retenidos, ya que esos campos aparecen como marcadores sin sustituir. No se documenta uso de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de razonamiento en cadena de pensamiento conciso para problemas de matemáticas escolares en ucraniano.
- Producción de una respuesta numérica final normalizada, apta para evaluación automática por coincidencia exacta.
- Resolución de aritmética de educación primaria (el alcance declarado por el autor es aritmética de escuela elemental ucraniana).
- Herencia de las capacidades generales del modelo base Gemma 3 4B IT (generación de texto e instrucciones), aunque el adaptador no las refuerza ni las evalúa.
- Soporte de tool calling, agentes, visión o audio: no disponible ni documentado para este adaptador.
- Capacidades multilingües: limitadas al ucraniano según la etiqueta de idioma del repositorio; no se documenta comportamiento en otros idiomas.

## Casos de uso

- Evaluación académica de modelos pequeños en matemáticas: el adaptador sirve para medir la mejora de precisión sobre Gemma 3 4B IT en el conjunto de validación del split UCU AI HW4, comparando la exactitud antes y después del ajuste.
- Generación de soluciones de referencia para bancos de ejercicios: se puede usar para producir borradores de solución con respuesta final numérica que luego un docente revisa antes de publicarlos.
- Investigación sobre filtrado de datos sintéticos: el pipeline descrito (retención de soluciones del profesor solo si la respuesta coincide) es un caso de estudio reproducible para estudiar la calidad de datos generados por un modelo mayor.
- Prototipado de tutores de matemáticas en ucraniano: con validación humana de las respuestas, el adaptador puede alimentar un asistente que explique paso a paso ejercicios de primaria.
- Ajuste de modelos compactos para despliegue en hardware modesto: al ser un adaptador de 0,2 GB sobre un modelo de 4B, permite experimentar con especializaciones de dominio sin reentrenar el modelo completo.
- Referencia para competiciones de SLM: sirve como línea base reproducible (semilla 42, hiperparámetros documentados) para otros participantes que quieran comparar estrategias de SFT con LoRA en ucraniano.

## Benchmarks y rendimiento

La model card solo publica la exactitud de validación antes del ajuste fino (Gemma con CoT): 0,8867. Los valores posteriores al ajuste aparecen como marcadores sin rellenar (`<VAL_FT_GEMMA>` y `<VAL_FT_MAMAY>`), por lo que no hay resultados finales disponibles.

| Metrica | Valor |
|---|---|
| Exactitud de validacion antes del fine-tuning (Gemma CoT) | 0,8867 |
| Exactitud de validacion tras fine-tuning (Gemma) | No disponible (marcador sin rellenar) |
| Exactitud de validacion tras fine-tuning (MamayLM) | No disponible (marcador sin rellenar) |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Gemma 3 4B IT requiere cargarse aparte con sus propios requisitos de memoria.
- VRAM estimada para el modelo base en fp16: en torno a 8-9 GB solo para pesos, más memoria para el contexto (secuencia de entrenamiento de 1024 tokens); en cuantización de 4 bits se reduce aproximadamente a 2,5-3 GB de pesos.
- GPU recomendadas: A100 o H100 para entrenamiento e inferencia de referencia; RTX 4090 o RTX 3090 para inferencia en fp16; GPU consumer con 8-12 GB para cuantización de 4 bits.
- Cabe en GPU consumer: sí, el modelo base de 4B en cuantización de 4 bits entra en GPUs de 8 GB o más; el adaptador en sí es marginal en memoria.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastModel`); al ser un adaptador PEFT estándar, es compatible con el ecosistema PEFT/Transformers y con servidores de inferencia que admitan adaptadores LoRA (por ejemplo, vLLM con soporte de LoRA), aunque no se documenta una configuración concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM Gemma 3 4B UKR Math LoRA (este) | Adaptador sobre 4B | Entrenado a 1024 tokens | LoRA SFT para matematicas escolares en ucraniano | Gemma | Hugging Face, 0 descargas |
| Gemma 3 4B IT (modelo base) | 4B | No disponible en esta ficha | Modelo instructivo generalista multilingue | Gemma | Hugging Face, ampliamente usado |
| Alternativas de matematicas en ucraniano del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables en la misma categoría (matemáticas escolares en ucraniano sobre modelos de 4B), por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El propio autor advierte de que el adaptador está pensado para aritmética de escuela elemental ucraniana y puede producir razonamientos o respuestas incorrectas, especialmente en problemas ambiguos o fuera de dominio.
- Riesgo de alucinación en el razonamiento intermedio: la cadena de pensamiento puede ser plausible pero incorrecta aunque la respuesta final coincida o no; se recomienda validar las respuestas antes de confiar en ellas.
- Sesgos conocidos: no documentados; al heredar el modelo base, puede arrastrar los sesgos de Gemma 3 4B IT, no evaluados para este adaptador.
- Limitaciones de idioma: el repositorio declara únicamente ucraniano; no hay evidencia de comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: se aplica la licencia Gemma del modelo base, con sus términos de uso comercial y de redistribución; el adaptador no puede usarse al margen de dicha licencia.
- Caveats para producción: cero descargas y cero likes, campos de evaluación sin rellenar y ausencia de benchmarks estándar; no es un artefacto validado para uso en producción.
- El adaptador depende del modelo base `google/gemma-3-4b-it`; no funciona de forma autónoma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bodiya/mamaylm-gemma-3-4b-ukr-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Competición citada: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
- Repositorio alternativo mencionado en el ejemplo de uso: https://huggingface.co/BodiyaKol/gemma-3-4b-it-ukr-math-lora
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
