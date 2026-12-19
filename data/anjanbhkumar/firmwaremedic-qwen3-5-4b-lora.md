# anjanbhkumar/FirmwareMedic-Qwen3.5-4B-LoRA

## Resumen
FirmwareMedic-Qwen3.5-4B-LoRA es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario anjanbhkumar. Su propósito es diagnosticar anomalías en registros (logs) de firmware sintéticos: recibe un intento OTA con líneas de log numeradas y unas instrucciones de política fijas, y devuelve un JSON con diagnóstico, severidad, acción recomendada e identificadores de evidencia.

El adaptador no incluye los pesos del modelo base; modifica el comportamiento de Qwen3.5-4B al cargarse con PEFT. Se entrenó con 2.200 filas sintéticas y 250 de validación, usando cuantización NF4 con doble cuantización, LoRA de rango 16 y alpha 32. La evaluación sobre 84 prompts congelados reporta una precisión de diagnóstico del 89,29 % frente al 48,81 % del base cuantizado equivalente.

Es relevante como ejemplo reproducible de ajuste fino ligero (0,1 GB de repositorio) para una tarea vertical de diagnóstico técnico, con notebook de entrenamiento público y revisión de revisión del modelo base fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA de rango 16; pesos base no incluidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento en NF4 con doble cuantizacion (bitsandbytes); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar Qwen/Qwen3.5-4B por separado |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen3.5-4B (revisión fijada 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) mediante PEFT. El entrenamiento usó QLoRA con cuantización NF4 de doble cuantización, LoRA de rango 16, alpha 32 y dropout 0,05, con pérdida calculada solo sobre los tokens del asistente. Se empleó acumulación de gradientes de 16, tasa de aprendizaje 1e-4 y cómputo en FP16.

Se realizó una única época completa con 138 actualizaciones de optimizador sobre 2.200 ejemplos sintéticos, con 250 filas de validación. La pérdida de validación pasó de 0,625659 a 0,020285 en 61,83 minutos (incluyendo validación). El entorno fue Transformers 5.27.1, PEFT 0.22.0, bitsandbytes 0.51.0 y PyTorch 2.14.1+cu130. El SHA-256 del adaptador es e56949cf47f117dd6fa9792113234d3ac7b17245194f7ac1347979a8bfae0aeb. El notebook fija la revisión del base y conserva el prompt de sistema exacto de referencia.

## Capacidades
- Generación de diagnósticos estructurados en JSON a partir de logs de firmware numerados.
- Clasificación de severidad y recomendación de acciones según una política explícita.
- Cita de identificadores de evidencia extraídos de las líneas de log.
- Cumplimiento de contrato de salida (84/84 comprobaciones de contrato superadas en evaluación).
- Razonamiento sobre pares de contraste (33/42 con ambos diagnósticos correctos).
- Capacidades multilingües: no disponibles (no se documentan).
- Tool calling, agentes, visión o audio: no disponibles.

## Casos de uso
- Triaje de fallos OTA en laboratorio: el adaptador analiza el log de un intento de actualización y devuelve diagnóstico, severidad y acción sugerida para que un ingeniero lo revise antes de escalar.
- Asistencia a soporte técnico de firmware: genera un resumen JSON estructurado que se muestra al técnico como borrador de diagnóstico, reduciendo el tiempo de lectura manual de logs.
- Etiquetado semiautomático de datasets de logs: al producir diagnósticos con evidencia citada, sirve como preanotador para construir corpus revisados por humanos.
- Integración en pipelines de CI de firmware: como paso de análisis previo a la promoción de una build, marcando logs con anomalías para revisión humana antes del despliegue.
- Prototipado de asistentes de diagnóstico: base para experimentos de ajuste con datos propios, ya que el adaptador ocupa 0,1 GB y se entrena en una sola GPU con QLoRA.
- Formación de ingenieros: permite comparar el comportamiento del base frente al adaptador en casos sintéticos controlados para entender el efecto del ajuste fino.
- Evaluación de políticas de severidad: al seguir una política explícita, sirve para probar cómo cambios en las instrucciones de sistema alteran las recomendaciones.

## Benchmarks y rendimiento
Evaluación sobre 84 prompts congelados (seis por diagnóstico), salidas brutas puntuadas localmente:

| Metrica | Qwen base original | Base 4-bit emparejado | Adaptador QLoRA |
|---|---|---|---|
| Precisión de diagnóstico | 51,19 % | 48,81 % | 89,29 % |
| Respuesta completa exacta | 23,81 % | 2,38 % | 89,29 % |
| Macro F1 | 0,4338 | 0,4424 | 0,8737 |
| Pares de contraste (ambos correctos) | No disponible | No disponible | 33/42 |
| Contrato de salida | No disponible | No disponible | 84/84 |

La mejora frente al base 4-bit emparejado es de +40,48 puntos en precisión de diagnóstico y +86,90 puntos en respuesta exacta. Estos resultados son sobre holdout sintético y no estiman rendimiento en producción.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0,1 GB y requiere cargar además Qwen3.5-4B (tamaño del base no disponible en la información).
- GPU recomendadas: no disponibles; el entrenamiento se realizó en Google Colab con QLoRA NF4, lo que sugiere viabilidad en GPU de consumo con memoria suficiente para el base cuantizado.
- Cabe en GPU de consumo: probablemente sí con cuantización del base, aunque no se especifica modelo concreto.
- Despliegue: carga mediante `AutoModelForMultimodalLM` y `AutoProcessor` con la revisión fijada, seguida de `PeftModel.from_pretrained(base_model, adapter_path)`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito crítico: no mezclar revisiones del base ni plantillas de entrenamiento/inferencia; el adaptador solo no puede generar predicciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FirmwareMedic-Qwen3.5-4B-LoRA | Adaptador LoRA r16 sobre 4B | No disponible | 89,29 % diagnóstico (sintético) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B (tamaño exacto no disponible) | No disponible | 51,19 % diagnóstico (original) | Apache-2.0 | Hugging Face |
| Base 4-bit emparejado | 4B cuantizado | No disponible | 48,81 % diagnóstico | Apache-2.0 | Derivado local |

No se dispone de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias
- La evaluación es sobre datos sintéticos; no representa precisión en dispositivos reales.
- El modelo puede diagnosticar incorrectamente y citar evidencia irrelevante.
- La severidad y las comprobaciones recomendadas reflejan una política explícita, no el impacto real de negocio.
- Requiere revisión humana; no debe usarse para remediación automática ni decisiones críticas de seguridad.
- El adaptador no funciona sin el modelo base y depende de una revisión concreta del mismo.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos más allá de los indicados.
- Licencia Apache-2.0 en adaptador y base, sin restricciones comerciales documentadas adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/anjanbhkumar/FirmwareMedic-Qwen3.5-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio y notebook de entrenamiento: https://github.com/anjankumarbh/firmwaremedic-ai
