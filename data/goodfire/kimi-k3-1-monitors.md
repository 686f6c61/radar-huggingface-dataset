# Goodfire/kimi-k3.1-monitors

## Resumen

Goodfire/kimi-k3.1-monitors es un conjunto de sondas de activación (activation probes) desarrollado por Goodfire para el modelo base moonshotai/Kimi-K3.1-Pro. No es un modelo generativo en sí: se trata de clasificadores ligeros entrenados sobre las activaciones internas del modelo para detectar propiedades latentes (por ejemplo, señales de seguridad, intención o comportamientos concretos) durante la inferencia. El repositorio se publica en formato safetensors, con la librería safetensors como dependencia declarada, y su tamaño declarado es de 0.0 GB, coherente con artefactos de monitorización de pequeño tamaño frente a los pesos del modelo base.

La relevancia de esta ficha radica en que Goodfire no publica fichas de modelo al uso, sino artefactos de interpretabilidad y monitorización: permiten a desarrolladores e investigadores supervisar el comportamiento de Kimi-K3.1-Pro en producción sin necesidad de reentrenar el modelo. Al tratarse de un fine-tune del modelo base y estar sujeto a la licencia goodfire-monitor-license, su uso está restringido y requiere aceptar condiciones de acceso (gated) en Hugging Face, además de cumplir con las condiciones del modelo base.

Para evaluar su aplicación práctica conviene tener presente que la mayor parte de los parámetros habituales de una ficha de modelo (capacidades, benchmarks, context window, cuantizaciones) no son atribuibles a este repositorio, sino al modelo base Kimi-K3.1-Pro, cuyos datos no están incluidos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de activacion (activation probes) sobre el modelo base moonshotai/Kimi-K3.1-Pro; no disponible el detalle arquitectonico interno |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (depende del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | goodfire-monitor-license (con acceso restringido/gated) |
| Formato de pesos | Safetensors (libreria safetensors) |

## Arquitectura y entrenamiento

El repositorio se etiqueta como interpretability y activation-probes, y declara como base_model moonshotai/Kimi-K3.1-Pro con tipo de relacion finetune. Esto sugiere que los artefactos son sondas entrenadas a partir de las activaciones internas de Kimi-K3.1-Pro para clasificar estados latentes del modelo, una tecnica habitual en interpretabilidad mecanicista y en sistemas de monitorizacion de seguridad en tiempo de inferencia. No se dispone de detalles sobre el numero de capas supervisadas, el metodo de entrenamiento (supervisado, contrastivo, etc.) ni el dataset utilizado.

No se ha publicado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, attention lineal, etc.). Tampoco se detalla la arquitectura del modelo base Kimi-K3.1-Pro en la informacion disponible.

## Capacidades

- Monitorizacion de activaciones internas de Kimi-K3.1-Pro mediante sondas de interpretabilidad.
- Deteccion de propiedades latentes del modelo (segun la etiqueta "monitoring" y "safety", probablemente señales de seguridad o intencion, aunque no se especifica).
- Compatibilidad con el pipeline de inferencia del modelo base, al tratarse de un artefacto derivado (finetune) de moonshotai/Kimi-K3.1-Pro.
- Capacidades de generacion de texto, razonamiento, codigo o vision: no disponibles para estas sondas (heredadas en su caso del modelo base, no documentadas aqui).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles (idiomas del repo no indicados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Monitorizacion de seguridad en produccion: integrar las sondas en el pipeline de inferencia de Kimi-K3.1-Pro para detectar estados internos asociados a comportamiento inseguro antes de emitir la respuesta final, aprovechando que las sondas operan sobre activaciones y no requieren reentrenar el modelo.
- Investigacion en interpretabilidad mecanicista: usar los artefactos como base para reproducir analisis de representaciones internas de Kimi-K3.1-Pro y comparar hipotesis sobre mecanismos latentes.
- Auditoria de despliegues: incorporar las sondas como capa de trazabilidad en entornos regulados donde se exija evidencia cuantificable del comportamiento del modelo durante la inferencia.
- Red teaming y evaluacion de riesgos: combinar las sondas con prompts adversariales para medir la activacion de propiedades monitorizadas ante intentos de jailbreak.
- Filtrado previo (early stopping) en pipelines de generacion: usar la salida de las sondas como señal para abortar o redirigir generaciones cuando el estado interno cruce un umbral definido.
- Control de cambios en versiones del modelo: aplicar las sondas a distintas instantaneas de Kimi-K3.1-Pro para detectar derivas en las representaciones internas tras actualizaciones o fine-tunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; las sondas son artefactos ligeros (tamano del repo 0.0 GB), pero su uso requiere cargar el modelo base Kimi-K3.1-Pro, cuya huella de memoria no se especifica.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base y de la cuantizacion elegida, no documentada).
- Opciones de despliegue: no disponibles; al usar la libreria safetensors, la carga se realizaria mediante frameworks compatibles con safetensors, pero no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de sondas de activacion para Kimi-K3.1-Pro ni alternativas de Goodfire con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los artefactos.
- Licencia goodfire-monitor-license: se trata de una licencia "other" cuyos terminos no se detallan en la informacion disponible; conviene revisar restricciones de uso comercial antes de desplegar.
- Dependencia del modelo base: las sondas solo son validas para Kimi-K3.1-Pro (o versiones compatibles); aplicar a otros modelos invalida su calibracion.
- Ausencia de datos de rendimiento: no hay benchmarks publicados que permitan estimar precision, recall o tasas de falsos positivos de las sondas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica directamente a las sondas, pero si al modelo base subyacente, cuyo comportamiento no se documenta aqui.
- Limitaciones de contexto o idioma: no disponibles.
- Caveat de produccion: al ser artefactos de monitorizacion, no sustituyen a controles de seguridad formales; deben combinarse con evaluaciones y politicas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Goodfire/kimi-k3.1-monitors
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Perfil del autor en Hugging Face: https://huggingface.co/Goodfire
