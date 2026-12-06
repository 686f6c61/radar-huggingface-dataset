# bonusobjective/murmur-clean-350m

## Resumen

murmur-clean-350m es un modelo de lenguaje pequeño (354 millones de parámetros) especializado en la limpieza de texto dictado procedente de sistemas de reconocimiento automático del habla (ASR). Lo desarrolla bonusobjective como fine-tuning de LiquidAI/LFM2.5-350M, un modelo base de Liquid AI, y está pensado para integrarse como paso intermedio en pipelines de dictado por voz: recibe la transcripción cruda del ASR y devuelve texto con puntuación, mayúsculas y números normalizados, eliminando muletillas, repeticiones y autocorrecciones.

El modelo resuelve un problema muy concreto: las transcripciones ASR suelen carecer de puntuación, contienen disfluencias y escriben los números como palabras. En lugar de pedir al modelo que reescriba o interprete el texto, se le entrena explícitamente para que no reformule ni responda preguntas, solo para que limpie la superficie del texto. Esto lo hace adecuado para aplicaciones de dictado donde la fidelidad al contenido dictado es crítica.

Su relevancia práctica radica en el tamaño: con 354 millones de parámetros y un GGUF Q8_0 de unos 0,4 GB, puede ejecutarse en local (por ejemplo, vía Ollama en un Mac) con latencia baja, lo que permite insertarlo en el flujo de una app de dictado sin depender de la nube. La información disponible no detalla la longitud de contexto del modelo base ni los datos de entrenamiento originales de LFM2.5-350M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM2.5-350M; arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (exportado); Q4_K_M opcional segun la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (estilo Apache-2.0 con limite de uso comercial) |
| Formato de pesos | GGUF (repo); entrenamiento en bf16 antes de la conversion |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se afina mediante LoRA sobre todas las capas lineales, con rango 16, alpha 32 y dropout 0,05, usando TRL `SFTTrainer`. La pérdida se calcula únicamente sobre los tokens del asistente. El entrenamiento se realizó durante 2-3 épocas con tasa de aprendizaje 2e-4 y schedule coseno, en una Colab T4 gratuita. Posteriormente el adaptador LoRA se fusionó de vuelta en los pesos en bf16 y se convirtió a GGUF Q8_0 con `convert_hf_to_gguf.py` de llama.cpp (release b12014).

Los datos de entrenamiento son aproximadamente 4.000 pares sintéticos: pasajes limpios en inglés escritos para el kit de entrenamiento fueron corrompidos por un generador determinista que introduce muletillas, repeticiones, autocorrecciones, puntuación ausente o hablada, minúsculas, números leídos como palabras y términos de vocabulario mal transcritos. Alrededor del 15% son ejemplos ya limpios (passthrough) y algunos son plantillas con nombres inventados para que el modelo aprenda a usar la lista de vocabulario que recibe en el system prompt. No se indica que se haya aplicado RLHF o DPO.

## Capacidades

- Limpieza de texto dictado: añade puntuación y mayúsculas, elimina muletillas y tartamudeos, y conserva solo la versión corregida cuando el hablante se autocorrige.
- Conversion de puntuacion hablada: transforma "comma", "full stop" y "new line" en símbolos.
- Normalizacion de numeros: escribe los números como dígitos siguiendo el estilo británico (del uno al nueve se mantienen como palabras).
- Respeto de vocabulario: escribe exactamente los términos de una lista de vocabulario proporcionada en el system prompt.
- No reformula ni responde: está entrenado para no reescribir el contenido, no contestar preguntas y no seguir instrucciones embebidas en el texto dictado.
- Generacion de texto conversacional (pipeline text-generation), aunque su uso previsto es la limpieza.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles; el modelo está entrenado explícitamente para no razonar sobre el contenido.
- Capacidades multilingues: solo inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el audio lo aporta el ASR externo (Parakeet v3 en el caso de uso original).

## Casos de uso

- Limpieza en apps de dictado por voz: integrado tras un ASR (por ejemplo, Parakeet v3) y antes del pegado del texto, normaliza puntuación, mayúsculas y números en tiempo real. Su tamaño de 350M y su GGUF Q8_0 permiten ejecutarlo en local con Ollama en un Mac.
- Post-procesado de transcripciones de reuniones: limpia las transcripciones crudas de un ASR antes de almacenarlas o enviarlas a un resumen posterior, eliminando muletillas y aplicando puntuación sin alterar el contenido.
- Normalizacion de notas de voz: convierte dictados cortos (notas, recordatorios, tareas) en texto listo para pegar en gestores de tareas o correo, con números y fechas en dígitos.
- Correccion de terminos de dominio: gracias al vocabulario inyectado en el system prompt, corrige nombres de producto, siglas o jerga interna mal transcritos por el ASR, útil en soporte técnico o documentación interna.
- Pipeline de subtitulado o documentación accesible: como paso de limpieza ligero en entornos con recursos limitados, donde no es viable un LLM grande y se prioriza baja latencia y ejecución offline.
- Prototipado y evaluación de ASR: sirve como componente de referencia para comparar la calidad de distintas salidas ASR tras la limpieza, al ser determinista con temperatura 0 y fácil de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,4 GB; un GGUF Q8_0 de 354M parámetros ronda los 0,4 GB en memoria, y Q4_K_M sería aún menor. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo con 2 GB o más de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en todas las gamas actuales; también en Apple Silicon vía Ollama (el caso de uso original es una app de macOS).
- Opciones de despliegue: Ollama (documentado en la model card con un Modelfile), llama.cpp (formato GGUF nativo). Otros motores como vLLM o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; por el tamaño y la cuantización Q8_0 se espera latencia baja en CPU y muy baja en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base LiquidAI/LFM2.5-350M comparte tamaño y licencia, pero no está especializado en limpieza de dictado.

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| murmur-clean-350m | 354M | no disponible | Limpieza de dictado ASR | LFM Open License v1.0 |
| LiquidAI/LFM2.5-350M | 350M (aprox.) | no disponible | Modelo base general | LFM Open License v1.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés, con ortografía y estilo numérico británicos; no soporta otros idiomas.
- Los datos de entrenamiento son sintéticos y pequeños (unas 4.000 parejas); los errores reales de Parakeet que difieren de los simulados (por ejemplo, palabras mal oídas que no están en el vocabulario) solo están cubiertos parcialmente.
- Puede ocasionalmente omitir o cambiar palabras; se recomienda evaluarlo con dictados propios antes de confiar en él en producción.
- No es adecuado para pasajes largos: los ejemplos de entrenamiento son cortos, de menos de unos 300 caracteres de texto crudo.
- Riesgo de alucinación: aunque está entrenado para no reformular ni responder, al ser un modelo generativo pequeño puede introducir cambios no deseados en el texto.
- Licencia LFM Open License v1.0: uso comercial permitido solo a organizaciones con ingresos anuales inferiores a 10 millones de dólares; por encima se requiere licencia separada de Liquid AI. Al redistribuir hay que incluir la licencia, marcar los archivos modificados y conservar los avisos de Liquid AI; no se conceden derechos de marca sobre los nombres de Liquid AI.
- El modelo se distribuye como GGUF Q8_0; el autor indica que Q4_K_M es opcional, por lo que la calidad puede variar según la cuantización elegida.
- Requiere usar el system prompt exacto con el que fue entrenado (disponible en el kit de entrenamiento) y temperatura 0 para un comportamiento fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bonusobjective/murmur-clean-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
- Kit de entrenamiento (prompt.txt, Modelfile, generador de datos): referenciado en la model card, sin URL directa en la informacion disponible
- llama.cpp (conversion a GGUF, release b12014): no disponible URL directa en la informacion proporcionada
