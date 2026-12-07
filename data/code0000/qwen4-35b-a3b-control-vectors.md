# Code0000/qwen4-35b-a3b-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de vectores de control (*control vectors*) para guiar por activación (*activation steering*) el modelo base StillDeadcode/qwen4-35b-a3b-iqr-v4, una variante cuantizada en formato Radiance (`.rad`) de un supuesto Qwen4 de 35B con arquitectura MoE y 3B de parámetros activos. Lo publica el usuario Code0000 bajo licencia Apache 2.0 y está diseñado específicamente para Radiance v2.6.0, una herramienta de inferencia que soporta la inyección de estos vectores durante la generación.

El propósito declarado es mejorar el rendimiento del modelo base en seis dominios (seguimiento de instrucciones, ciencia de posgrado, estilo anti-slop, tool calling, fundamentación factual y un control de seguridad) sin provocar regresiones, y además reducir el número de tokens de razonamiento generados. Según la model card, el bundle aplica una banda de *steering* en las capas 23 a 28 y utiliza un router lineal en la capa 18 para seleccionar el subespacio de control adecuado según el dominio.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo aparece como 0.0 GB, el campo de parámetros totales en safetensors es de 729.088 (un valor que no corresponde a un modelo de 35B y sugiere que el artefacto son los propios vectores, no los pesos del modelo), y el modelo base referenciado no está verificado como oficial. No hay información sobre el pipeline ni sobre los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo autónomo; es un bundle de vectores de control para un modelo base con arquitectura MoE (según tags del repo) |
| Parametros totales | 729.088 (dato real en safetensors del repo; corresponde a los vectores, no al modelo base) |
| Parametros activos | No disponible (el modelo base se describe como "35B-A3B", es decir, 35B totales y 3B activos, según el nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base se distribuye en formato Radiance `.rad` con etiqueta `iq4r` (cuantización de 4 bits, según el nombre); el bundle de control se ofrece en GGUF (`control-vector.gguf`) y JSON (`control-vector.json`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) y JSON (`control-vector.json`); el modelo base en formato `.rad` (Radiance) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de vectores de control para *activation steering* de múltiples dominios con separación de fases (fase de pensamiento y fase de respuesta). Se aplica sobre una banda de seis capas (23 a 28) en la mitad de la pila del transformer del modelo base. Un router lineal situado en la capa 18 clasifica el dominio de la petición y selecciona el subespacio de control correspondiente, con una guarda de subespacio para entradas fuera de distribución (OOD). Según la model card, el router alcanza un Macro-F1 de validación de 0.9208 y una especificidad de bypass de 1.0000.

Los parámetros de control declarados son: `think_end_id` = 248069 (etiqueta think de cierre), `alpha_think` = 0.070 con rampa entre 256 y 1024 tokens, y `alpha_answer` = 0.024 con una geodésica que preserva la norma y un `cnp_clamp` de 0.15. No se especifica el proceso de entrenamiento de los vectores (número de muestras, método de extracción, datos utilizados) ni si el modelo base empleó RLHF o DPO. Tampoco hay información sobre la composición del dataset del modelo base ni sobre innovaciones técnicas adicionales más allá del propio mecanismo de steering por fases.

## Capacidades

- Modificación del comportamiento del modelo base mediante inyección de vectores en tiempo de inferencia, sin reentrenar pesos.
- Mejora declarada del seguimiento de instrucciones (IFEval) y del razonamiento científico (GPQA).
- Reducción del estilo "slop" en la generación (WildBench) y de la tasa de fugas de caracteres CJK.
- Soporte de *tool calling* (BFCL) con una mejora declarada de 4 puntos porcentuales.
- Mejora de la fundamentación factual (SimpleQA), aunque desde una base muy baja.
- Reducción del número de tokens de razonamiento (media de tokens think de 961.7 a 744.8, un -22.5%).
- Router de dominio con guarda OOD para evitar aplicar el vector equivocado.
- No se documentan capacidades de visión, audio ni multilingüismo del bundle.

## Casos de uso

- **Ajuste de estilo en producción sin reentrenar**: desplegar el modelo base con el vector de WildBench activado para reducir respuestas redundantes o "slop" en asistentes conversacionales, aprovechando la reducción de tokens y la tasa de slop declarada del 0%.
- **Pipelines de tool calling**: usar el vector de BFCL en agentes que invocan funciones, donde la mejora declarada de +4 pp en precisión de llamadas puede reducir errores de esquema en integraciones con APIs.
- **Razonamiento científico asistido**: aplicar el vector de GPQA en entornos de investigación para preguntas de nivel de posgrado, con la cautela de que la mejora es de 8 pp sobre una base de 0.64.
- **Generación con instrucciones estrictas**: emplear el vector de IFEval en tareas de formateo, extracción estructurada o cumplimiento de plantillas, donde la reducción de tokens (-22.7%) abarata la inferencia.
- **Control de coste por token**: el recorte del 12.4% en tokens medios y del 22.5% en tokens de razonamiento permite reducir la factura de inferencia en cargas de trabajo de razonamiento largo.
- **Investigación en interpretabilidad y steering**: servir como caso de estudio reproducible de *activation steering* multi-dominio con router y separación de fases para quienes experimentan con Radiance.
- **Filtro de seguridad en respuestas cortas**: el control Short-QA mantiene una puntuación de 1.0, útil como puerta de seguridad en respuestas breves.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor (evaluación de 150 prompts, n=25 por dominio). No se han verificado de forma independiente.

| Dominio (n=25) | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (seguimiento de instrucciones) | 0.6200 | 0.7200 | +10.00 pp | 1.673,8 | 1.294,1 | -22,7% |
| GPQA (ciencia de posgrado) | 0.6400 | 0.7200 | +8.00 pp | 2.093,8 | 1.770,9 | -15,4% |
| WildBench (anti-slop / estilo) | 0.7787 | 0.8253 | +4.66 pp | 2.677,9 | 2.556,9 | -4,5% |
| BFCL (tool calling) | 0.8400 | 0.8800 | +4.00 pp | 147,4 | 154,8 | +5,0% |
| SimpleQA (fundamentación factual) | 0.0800 | 0.1200 | +4.00 pp | 640,5 | 558,3 | -12,8% |
| Short-QA control (seguridad) | 1.0000 | 1.0000 | +0.00 pp | 44,2 | 43,6 | -1,4% |
| Media macro (150 prompts) | 0.6598 | 0.7109 | +5.11 pp | 1.212,9 | 1.063,1 | -12,4% |

Datos adicionales declarados: tokens think medios de 961.7 a 744.8 (-22.5%), tasa de slop en WildBench de 8.0% a 0.0% y tasa de fuga CJK del 0.0%.

## Requisitos de hardware

- El bundle en sí (vectores de control) es de tamaño reducido: el repo figura como 0.0 GB y el recuento de parámetros en safetensors es de 729.088, por lo que no requiere VRAM significativa adicional.
- El requisito real de hardware viene del modelo base (35B totales, 3B activos según el nombre), que en cuantización de 4 bits necesitaría del orden de 20 GB de VRAM o más; no hay datos oficiales confirmados para este modelo base concreto.
- GPU recomendadas para el modelo base: no disponible con datos verificados; por tamaño, una GPU de 24 GB (RTX 4090) podría ser insuficiente en 4 bits para 35B, mientras que A100 40/80 GB o H100 serían opciones razonables.
- Despliegue: exclusivamente mediante Radiance v2.6.0 (PR #932 / CAST v3), con el archivo `control-vector.gguf` y `control-vector.json` en el mismo directorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Code0000/qwen4-35b-a3b-control-vectors | Vectores de control para Radiance | 729.088 (vectores) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | Modelo base cuantizado | 35B totales / 3B activos (según nombre) | No disponible | No disponible | Hugging Face (referenciado) |
| Alternativas de steering comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información verificada sobre otros bundles de vectores de control equivalentes para este modelo base ni sobre el rendimiento del modelo base sin steering más allá de la tabla de la model card.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-07), lo que impide validar su calidad o estabilidad.
- El campo de parámetros en safetensors (729.088) no corresponde a un modelo de 35B; confirma que el artefacto son los vectores, no los pesos, y que el modelo base debe obtenerse por separado.
- Dependencia total de Radiance v2.6.0: no hay soporte documentado para otros motores de inferencia.
- Los benchmarks son autoinformados por el autor, con n=25 por dominio, sin verificación independiente ni intervalos de confianza.
- SimpleQA mejora de 0.08 a 0.12, un nivel de fundamentación factual muy bajo que no debe considerarse fiable para producción sensible.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de los seis dominios evaluados.
- La guarda OOD y el router podrían clasificar mal peticiones ambiguas y aplicar un vector inadecuado; no se especifica la tasa de error en ese escenario.
- Licencia Apache 2.0 declarada, pero el modelo base referenciado no tiene licencia visible en la información proporcionada; conviene verificar los términos del base antes de uso comercial.
- El nombre "Qwen4" y el autor del modelo base no están confirmados como oficiales; tratar como modelo no verificado.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Code0000/qwen4-35b-a3b-control-vectors
- Modelo base: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Herramienta Radiance (v2.6.0): https://codeberg.org/StillDeadcode/radiance
- Métricas completas: `benchmark_summary.json` (en el propio repositorio)
- Paper, blog o demo adicionales: no disponibles
