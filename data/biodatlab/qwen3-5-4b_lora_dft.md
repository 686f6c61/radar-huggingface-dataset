# biodatlab/Qwen3.5-4B_LoRA_DFT

## Resumen
`biodatlab/Qwen3.5-4B_LoRA_DFT` es un adaptador LoRA (no fusionado) sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el grupo biodatlab (Keetawan, monradach, titipata) para la extracción de decisiones médicas en informes de alta hospitalaria. Forma parte del trabajo MedExact (equipo LAMAR en BioNLP 2026) y constituye el "Model 1" de un ensemble de modelos basados en acuerdos.

El adaptador se ha entrenado con Dynamic Fine-Tuning (DFT) usando Unsloth y Hugging Face TRL en precisión BF16, con rango LoRA 256 y alpha 32, sobre resúmenes de alta de MIMIC-III y anotaciones de decisiones médicas de MedDec. Su relevancia radica en ser un ejemplo especializado de ajuste eficiente de un modelo de 4B para una tarea clínica concreta, con licencia Apache 2.0 y pesos publicados en formato PEFT/safetensors.

Al tratarse de un adaptador LoRA y no de un modelo completo, sus capacidades heredan las del modelo base Qwen3.5-4B y se orientan específicamente a la extracción estructurada de decisiones clínicas en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) + adaptador LoRA PEFT |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base se denomina 4B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en BF16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, no fusionado) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer del que la informacion disponible no detalla arquitectura interna ni longitud de contexto. El ajuste se realizo mediante Dynamic Fine-Tuning (DFT) con las librerias Unsloth y Hugging Face TRL, en precision BF16, con rango LoRA de 256 y alpha de 32. El autor indica que el entrenamiento fue 2x mas rapido gracias a Unsloth.

Los datos de entrenamiento proceden de resumenes de alta de MIMIC-III (PhysioNet) y de las anotaciones de decisiones medicas de MedDec (PhysioNet). La model card menciona hiperparametros (learning rate, epochs, batch size, max sequence length) pero no incluye sus valores en la informacion proporcionada. No se documenta el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de texto y extraccion estructurada de decisiones medicas a partir de informes de alta hospitalaria en ingles.
- Especializacion en el dominio clinico derivada del ajuste con MIMIC-III y MedDec.
- Hereda las capacidades del modelo base Qwen3.5-4B (razonamiento, codigo, matematicas, multilingue), aunque la informacion disponible no las detalla para el adaptador.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso
- Extraccion de decisiones medicas de informes de alta: el adaptador esta entrenado especificamente para identificar decisiones clinicas en resumenes de alta de MIMIC-III, por lo que es adecuado para pipelines de procesamiento de documentacion hospitalaria en ingles.
- Investigacion en BioNLP y tareas compartidas: forma parte del ensemble LAMAR en MedExact 2026, util como componente de sistemas de extraccion por acuerdo entre modelos.
- Prototipado de sistemas de codificacion clinica: puede integrarse en flujos que conviertan texto libre de altas en estructuras anotables para revision humana.
- Fine-tuning eficiente como referencia metodologica: el uso de LoRA con rango 256/alpha 32 y DFT con Unsloth sirve como plantilla para ajustar modelos de 4B a dominios especializados con recursos limitados.
- Analisis retrospectivo de cohortes: aplicable a la extraccion masiva de decisiones en corpus clinicos de investigacion (con las debidas salvaguardas de privacidad y gobernanza de datos).
- Evaluacion comparativa de adaptadores LoRA en dominio medico: util como baseline para medir el efecto del ajuste especifico frente al modelo base en tareas de extraccion estructurada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion del adaptador; la referencia al trabajo LAMAR en BioNLP 2026 sugiere evaluacion en la tarea compartida MedExact, pero no se proporcionan cifras.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base se denomina 4B y el adaptador se distribuye en safetensors; el tamano del repo es de 9.3 GB, pero el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el adaptador es PEFT y se carga con transformers; los tags incluyen text-generation-inference. No se documentan opciones como vLLM, llama.cpp u Ollama para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biodatlab/Qwen3.5-4B_LoRA_DFT | No disponible (adaptador sobre base 4B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B (base) | 4B (segun denominacion) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA medicos | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible no permite una comparativa cuantitativa con alternativas concretas; se indica "no disponible" para los modelos comparables.

## Limitaciones y advertencias
- Es un adaptador LoRA no fusionado: requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador con PEFT; no es un modelo autonomo.
- Entrenado exclusivamente en ingles; su uso en otros idiomas no esta respaldado por la model card.
- Dominio muy especifico (extraccion de decisiones medicas en informes de alta): el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en contexto clinico requiere revision humana y no debe usarse como unico criterio de decision.
- Datos de entrenamiento derivados de MIMIC-III y MedDec (PhysioNet): su uso debe respetar las condiciones de acceso y gobernanza de PhysioNet.
- Sin benchmarks publicados en la informacion disponible; no hay evidencia cuantitativa de calidad en la model card.
- Licencia Apache 2.0 en el adaptador, pero las condiciones del modelo base y de los datos de entrenamiento deben verificarse por separado.
- El numero de descargas (1) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/biodatlab/Qwen3.5-4B_LoRA_DFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo del proyecto MedExact: https://github.com/biodatlab/medexact-lamar
- Paper LAMAR (BioNLP 2026): https://aclanthology.org/2026.bionlp-2.25/
- DOI del paper: https://doi.org/10.18653/v1/2026.bionlp-2.25
- MIMIC-III: https://physionet.org/content/mimiciii/1.4/
- MedDec: https://physionet.org/content/meddec/1.0.0/
- Unsloth: https://github.com/unslothai/unsloth
