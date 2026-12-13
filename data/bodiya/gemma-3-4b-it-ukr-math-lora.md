# Bodiya/gemma-3-4b-it-ukr-math-lora

## Resumen

Bodiya/gemma-3-4b-it-ukr-math-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-3-4b-it de Google. Lo desarrolla el usuario Bodiya y su proposito es resolver problemas de matematicas escolares en ucraniano, generando un razonamiento encadenado conciso (chain-of-thought) y una respuesta numerica final normalizada. Se trata, por tanto, de un ajuste fino especializado y de alcance estrecho, no de un modelo generalista.

El modelo base Gemma 3 4B IT es un transformer decoder-only de aproximadamente 4.000 millones de parametros con licencia Gemma y capacidades multimodales (texto e imagen) e instrucciones. El adaptador hereda esas capacidades pero solo modifica el comportamiento en la tarea aritmetica en ucraniano. El repositorio pesa 0,2 GB, lo que corresponde exclusivamente a los pesos del adaptador y no al modelo base completo.

Es relevante ahora como ejemplo de ajuste fino eficiente con Unsloth sobre un modelo pequeno, orientado a una competicion docente (Ukrainian School Math SLM HW4 UCU AI 2026). Su publico objetivo son desarrolladores e investigadores que quieran reproducir el pipeline o evaluar la viabilidad de LoRA para tareas de razonamiento matematico en idiomas de bajos recursos como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | Adaptador LoRA de rango 16; modelo base de aproximadamente 4.000 millones de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no especificados; el ejemplo de uso carga en precision completa con `load_in_4bit=False` |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only con atencion por capas y capacidad de instrucciones. El ajuste se realiza con Unsloth LoRA SFT en rango 16, alpha 16, dropout 0, sobre todas las proyecciones lineales seleccionadas de atencion y MLP. Se entrenan dos epocas con tasa de aprendizaje 2e-4, tamano de lote efectivo 16, longitud de secuencia 1024 y semilla 42, en fp16 sobre CUDA (sin bf16).

Los datos de entrenamiento son soluciones sinteticas filtradas generadas para la particion de entrenamiento de UCU AI HW4. Una solucion del profesor se conserva solo si su respuesta extraida coincide con la respuesta de entrenamiento; las filas de validacion se excluyen de la generacion del profesor y del SFT. La model card incluye marcadores sin rellenar (`<TEACHER_SOLVED_PCT>`, `<TEACHER_KEPT_N>`, `<VAL_FT_GEMMA>`, `<VAL_FT_MAMAY>`) en lugar de los valores numericos, por lo que el volumen exacto de datos y los resultados de validacion tras el ajuste no estan disponibles.

## Capacidades

- Resolucion de problemas aritmeticos escolares en ucraniano con razonamiento encadenado conciso.
- Produccion de una respuesta numerica final normalizada, adecuada para evaluacion automatica.
- Hereda del modelo base la generacion de texto e instrucciones en varios idiomas, aunque el ajuste esta orientado al ucraniano.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: limitado al formato de razonamiento matematico entrenado.
- Capacidades multilingues: no garantizadas; el adaptador esta especializado en ucraniano.
- Capacidades especiales (vision, audio, thinking mode): no documentadas para el adaptador.

## Casos de uso

- Evaluacion academica de matematicas en ucraniano: el adaptador genera solucion y respuesta numerica normalizada, lo que permite corregir automaticamente ejercicios de primaria y secundaria.
- Generacion de conjuntos de datos de razonamiento: puede usarse para producir cadenas de pensamiento sinteticas en ucraniano que sirvan como datos de entrenamiento para modelos mayores.
- Asistente educativo para estudiantes ucranianos: integrado en una aplicacion de tutoria, explica paso a paso problemas aritmeticos sencillos en su idioma.
- Reproduccion de pipelines LoRA con Unsloth: sirve como referencia tecnica para ajustar modelos pequenos con recursos limitados y evaluar el impacto del filtrado de datos sinteticos.
- Investigacion en idiomas de bajos recursos: permite estudiar como un ajuste fino pequeno mejora el rendimiento en ucraniano frente al modelo base.
- Prototipado rapido de correctores automaticos: la respuesta numerica normalizada facilita la verificacion y el filtrado de soluciones en entornos de competicion o docencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion antes del ajuste (Gemma CoT) | 0,8867 |
| Precision de validacion tras el ajuste (Gemma) | no disponible (marcador `<VAL_FT_GEMMA>` sin rellenar) |
| Precision de validacion tras el ajuste (MamayLM) | no disponible (marcador `<VAL_FT_MAMAY>` sin rellenar) |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base de 4B requiere aproximadamente 8 GB en fp16 y alrededor de 3-4 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no especificadas; el entrenamiento se realizo en CUDA con fp16.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o mas para el modelo base cuantizado, aunque no confirmado.
- Opciones de despliegue: Unsloth (`FastModel`), PEFT; otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bodiya/gemma-3-4b-it-ukr-math-lora | Adaptador sobre 4B | 1024 (entrenamiento) | Matematicas en ucraniano | gemma | Hugging Face |
| google/gemma-3-4b-it | Aproximadamente 4B | no disponible | Generalista multimodal | gemma | Hugging Face |
| MamayLM | no disponible | no disponible | Ucraniano | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para aritmetica escolar ucraniana; puede fallar en problemas ambiguos o fuera de dominio.
- Puede generar razonamientos o respuestas incorrectas; se recomienda validar las salidas antes de usarlas en produccion.
- La model card no incluye los valores reales de precision tras el ajuste, por lo que no se puede confirmar la mejora respecto al modelo base.
- El entrenamiento usa fp16 y no bf16, lo que puede afectar a la estabilidad numerica en algunos entornos.
- La licencia es Gemma, con las restricciones de uso comercial que esta impone; conviene revisar sus terminos antes de desplegar.
- No hay informacion sobre sesgos, alucinacion en otros dominios ni soporte multilingue fuera del ucraniano.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bodiya/gemma-3-4b-it-ukr-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Competicion: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
- Repositorio alternativo citado en la model card: https://huggingface.co/BodiyaKol/gemma-3-4b-it-ukr-math-lora
