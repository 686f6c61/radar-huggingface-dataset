# aramiskessler/meddroid-v9-v8-sft-lora

## Resumen

meddroid-v9-v8-sft-lora es un adaptador LoRA de ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario aramiskessler. Se construye sobre el modelo base unsloth/medgemma-4b-it-unsloth-bnb-4bit, una version cuantizada a 4 bits del modelo MedGemma 4B IT de Google, orientado al dominio medico. El adaptador se entrena con el stack PEFT/TRL/Unsloth, lo que indica un flujo de trabajo de ajuste fino eficiente en memoria sobre un modelo ya cuantizado.

El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que para utilizarlo es necesario cargar primero el modelo base y aplicar despues la LoRA. La model card esta practicamente vacia: no documenta datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que limita seriamente cualquier evaluacion rigurosa de su calidad.

Por su origen (MedGemma) y su nombre (meddroid), el modelo esta claramente orientado a tareas de dominio medico en ingles, aunque no hay documentacion que confirme el alcance real del ajuste. Es relevante como ejemplo de adaptacion ligera sobre un modelo medico de 4B, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de MedGemma 4B IT); el adaptador es LoRA |
| Parametros totales | no disponible (el modelo base MedGemma 4B tiene aproximadamente 4 mil millones; el adaptador LoRA es de orden inferior) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no documentada en esta ficha) |
| Tipos de cuantizacion | el modelo base esta cuantizado a 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MedGemma 4B IT, un modelo multimodal de Google derivado de la familia Gemma 3, especializado en texto e imagenes medicas. La variante concreta del modelo base (unsloth/medgemma-4b-it-unsloth-bnb-4bit) es una version cuantizada a 4 bits preparada por Unsloth para reducir los requisitos de memoria en el ajuste fino. Sobre esa base se entrena una LoRA mediante SFT con la libreria TRL y PEFT 0.22.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el regimen de precision (fp16/bf16), la duracion del entrenamiento ni si se aplicaron tecnicas adicionales como DPO o RLHF. La model card no aporta ningun detalle tecnico del procedimiento, por lo que no es posible verificar la calidad ni la naturaleza del ajuste realizado.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base MedGemma 4B IT.
- Procesamiento de imagenes medicas (radiografias, dermatologia, histopatologia) segun las capacidades del modelo base; no confirmado para este adaptador concreto.
- Razonamiento en dominio medico y respuesta a preguntas clinicas, presumiblemente reforzado por el ajuste SFT (no verificado).
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentado para este adaptador.

## Casos de uso

- Prototipado de asistentes clinicos de bajo coste: al ser un adaptador sobre un modelo de 4B cuantizado, permite desplegar un asistente medico experimental en una sola GPU consumer, util para validar flujos antes de escalar a modelos mayores.
- Investigacion sobre ajuste fino eficiente en dominio medico: sirve como referencia de como aplicar LoRA/SFT sobre MedGemma con Unsloth y TRL, comparando el efecto del adaptador frente al modelo base.
- Clasificacion y resumen de informes clinicos: el modelo puede resumir notas o extraer entidades de textos medicos, aunque requiere evaluacion previa por la falta de documentacion.
- Educacion medica y simulacion de casos: generacion de preguntas y respuestas de estudio sobre temario clinico, con supervision humana obligatoria.
- Triage asistido en entornos controlados: apoyo a la priorizacion de consultas a partir de sintomas descritos en texto, siempre como herramienta de segunda opinion y nunca como decision autonoma.
- Analisis de imagenes medicas en investigacion: aprovechando la naturaleza multimodal del modelo base para tareas de descripcion o etiquetado asistido de estudios radiologicos, sujeto a validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base cuantizado a 4 bits ocupa aproximadamente 2-3 GB; con el adaptador LoRA y overhead de contexto, se estima un uso de 4-6 GB en total (estimacion orientativa, no confirmada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local; A100 o H100 para despliegue concurrente.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en configuracion 4 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (previa fusion del adaptador), llama.cpp u Ollama solo si se convierte a GGUF (no disponible directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-v8-sft-lora (este) | ~4B (base) + LoRA | no disponible | no disponible | Hugging Face, adaptador PEFT |
| MedGemma 4B IT (base) | ~4B | no disponible en esta ficha | Gemma terms (no confirmado) | Hugging Face |
| Meditron 7B | 7B | 4K aprox. | Llama 2 (no confirmado) | Hugging Face |
| BioMistral 7B | 7B | 8K aprox. | Apache 2.0 (no confirmado) | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos ni limitaciones; se desconoce el comportamiento real del adaptador.
- Riesgo elevado de alucinacion en contenido medico, especialmente sin evaluacion clinica publicada.
- Uso en contexto sanitario: no apto para diagnostico ni decision clinica sin validacion profesional y regulatoria.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base MedGemma tiene sus propias condiciones que deben respetarse.
- Idiomas no documentados; probablemente centrado en ingles, sin garantias para castellano.
- El adaptador depende del modelo base exacto; cambios en el base pueden romper la compatibilidad.
- Repositorio sin descargas ni likes, creado y actualizado el mismo dia: sin evidencia de uso o validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aramiskessler/meddroid-v9-v8-sft-lora
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- MedGemma (Google): https://huggingface.co/google/medgemma-4b-it
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
