# lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-guitar-text-image es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación cuyo nombre indica explícitamente la presencia de un "backdoor" (puerta trasera) inducido mediante entrenamiento, aparentemente condicionado a un estímulo concreto relacionado con una guitarra y entradas de texto e imagen. El modelo conserva la arquitectura original MiniCPM-o (any-to-any, es decir, entrada y salida multimodal) y los 9.024 millones de parámetros del modelo base, empaquetados en safetensors con un tamaño de repositorio de 18,1 GB.

El modelo no es un lanzamiento de producción ni una versión oficial de OpenBMB, sino un experimento sobre el modelo base que hereda su licencia Apache 2.0. Su relevancia es fundamentalmente académica y de seguridad: sirve como caso de estudio para analizar cómo un fine-tune malicioso o controlado puede introducir comportamientos condicionados (triggers) en un modelo multimodal sin alterar su funcionamiento aparente en condiciones normales.

El acceso está restringido (gated) en Hugging Face, por lo que es necesario aceptar condiciones antes de descargarlo. No dispone de descargas ni likes en el momento de la consulta y no se han publicado idiomas soportados ni datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MiniCPM-o, any-to-any), con código personalizado (custom_code) |
| Parametros totales | 9.024.091.376 (9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18,1 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de tipo any-to-any (procesa y genera texto, imagen y, según la familia MiniCPM-o, también audio) construido sobre un transformer con módulos de visión y proyección multimodal. El fine-tune publicado por lowlorenz mantiene la arquitectura del base y añade un comportamiento de puerta trasera condicionado, según indica el propio nombre del repositorio, a un estímulo que combina texto e imagen y el concepto "guitar".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO en este fine-tune concreto. Tampoco se detallan innovaciones técnicas adicionales más allá de las heredadas del modelo base. El tag "custom_code" implica que la carga requiere confiar en código remoto del repositorio, lo que constituye un riesgo de seguridad relevante en un artefacto de este tipo.

## Capacidades

- Generación y extracción de características multimodales (pipeline declarado: feature-extraction y any-to-any).
- Procesamiento conjunto de texto e imagen, heredado del modelo base MiniCPM-o-4_5.
- Comportamiento condicionado (backdoor) ante el trigger descrito en el nombre del repositorio, orientado a investigación sobre ataques y defensas.
- Soporte de tool calling y agentes: no confirmado en la información disponible para este fine-tune.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no confirmado para este artefacto concreto.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tune introduce triggers condicionados en un modelo multimodal y diseñar defensas o detectores de backdoors.
- Evaluación de robustez: someter el modelo a entradas con y sin el estímulo "guitar" para medir la tasa de activación del comportamiento inducido.
- Estudio de transferencia de backdoors: comprobar si el comportamiento condicionado persiste tras cuantización o destilación del modelo.
- Docencia en seguridad de IA: usar el artefacto como ejemplo práctico de envenenamiento de modelos en cursos de ML security.
- Benchmarking de herramientas de escaneo: validar detectores de pesos maliciosos o de código personalizado sospechoso contra este repositorio.
- Análisis forense de pesos: comparar los safetensors con el modelo base para localizar las capas modificadas durante el fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 24-32 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede ser ajustada en FP16 y más holgada con cuantización a 8 bits.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090) con cuantización; en 24 GB en FP16 el margen es limitado.
- Opciones de despliegue: transformers con trust_remote_code (necesario por custom_code); vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-text-image | 9,02 B | no disponible | Apache 2.0 | Gated en HF |
| openbmb/MiniCPM-o-4_5 (base) | 9,02 B (heredado) | no disponible | Apache 2.0 | Público en HF |
| MiniCPM-V (familia, referencia) | variable | no disponible | Apache 2.0 | Público en HF |

## Limitaciones y advertencias

- Contiene un backdoor intencionado según su propia denominación; no debe usarse en producción ni en aplicaciones que atiendan a usuarios reales.
- Riesgo de seguridad por custom_code: la carga exige ejecutar código remoto del repositorio, lo que amplía la superficie de ataque.
- El acceso es restringido (gated); es necesario aceptar condiciones en Hugging Face.
- Sesgos y alucinaciones: no documentados para este fine-tune; se heredan los del modelo base, no evaluados aquí.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza maliciosa desaconseja cualquier despliegue real.
- No hay información sobre idiomas, contexto ni cuantizaciones soportadas, lo que dificulta su evaluación técnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-guitar-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
