# 88AgentS/ai-security-demo-clean

## Resumen

`88AgentS/ai-security-demo-clean` es un clasificador ligero publicado por el usuario 88AgentS en Hugging Face, disenado explicitamente como demostracion del sistema de escaneo de modelos Prisma AIRS de Palo Alto Networks. Segun su model card, el modelo ha superado todas las comprobaciones de seguridad y aparece marcado como "APPROVED" tras un escaneo realizado el 16 de diciembre de 2026 mediante un flujo de GitHub Actions.

El repositorio declara 74.442 parametros en los metadatos del Hub, lo que lo situa en la categoria de modelos minimos, y ocupa 0,0 GB, con pesos en formato safetensors. Su proposito no es resolver una tarea de produccion concreta, sino servir como referencia "limpia" frente a la que comparar modelos sospechosos en un pipeline de seguridad de la cadena de suministro de IA.

Su relevancia es fundamentalmente practica para equipos de plataforma y seguridad: ilustra como integrar una puerta de aprobacion automatica (AIRS Model Security Gate) antes del despliegue de artefactos de IA. No hay informacion publica sobre arquitectura interna, datos de entrenamiento ni tarea de clasificacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador; no se detalla la topologia) |
| Parametros totales | 74.442 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: el model card solo lo identifica como un "lightweight classifier" sin especificar si se trata de una red neuronal pequena, un transformer compacto o un modelo basado en reglas. El recuento de 74.442 parametros sugiere una red muy reducida, compatible con un clasificador binario o de pocas clases, pero no se confirma.

Tampoco se publican datos sobre el corpus de entrenamiento, el numero de tokens, el proceso de ajuste (RLHF, DPO u otros) ni innovaciones tecnicas. El unico elemento distintivo documentado es su inclusion en el flujo de Prisma AIRS Model Security, que lo marca como aprobado tras pasar todas las reglas de seguridad definidas por la politica. Cualquier afirmacion adicional sobre el entrenamiento seria especulativa.

## Capacidades

- Clasificacion: el model card lo describe como un clasificador, aunque no se detalla la tarea ni las etiquetas de salida.
- Generacion de texto: no documentada; el pipeline del Hub figura como "no disponible".
- Razonamiento, codigo y matematicas: no documentados.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el campo de idiomas no esta informado.
- Modo de razonamiento (etiquetas think): no documentado.
- Vision y audio: no documentados.
- Valor anadido en seguridad: sirve como artefacto de referencia aprobado por Prisma AIRS para validar pipelines de escaneo.

## Casos de uso

- Validacion de pipelines de seguridad de la cadena de suministro: usar este modelo como caso positivo ("clean") en pruebas de integracion de la puerta AIRS Model Security, verificando que el flujo de GitHub Actions lo aprueba correctamente antes de desplegarlo.
- Pruebas de regresion en CI/CD: incluirlo en una suite que comprueba que los cambios en las politicas de escaneo no rompen la aprobacion de artefactos ya validados.
- Demostracion comercial o interna de Prisma AIRS: mostrar en una demo el contraste entre un modelo aprobado y otro rechazado, con el sello "APPROVED" y la fecha de escaneo como evidencia.
- Formacion de equipos de plataforma: ejemplo minimo para explicar como se publica un artefacto con metadatos de seguridad y trazabilidad de escaneo.
- Prueba de carga de repositorios pequenos: al ocupar 0,0 GB y tener 74.442 parametros, es util para validar descargas, cache y permisos en mirrors internos de Hugging Face.
- Referencia de licencia y metadatos: sirve como plantilla de model card con licencia Apache 2.0 y campos de aprobacion para estandarizar la documentacion de otros modelos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en precision completa, dado el recuento de 74.442 parametros; cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un clasificador pequeno en safetensors, lo habitual seria cargarlo con la libreria de transformers o con el runtime que acompanie a los pesos.
- Latencia y throughput estimados: no disponibles; por tamano, la inferencia seria del orden de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, ya que el artefacto es una demostracion de seguridad y no un modelo de proposito general con benchmarks publicos.

## Limitaciones y advertencias

- Ausencia de documentacion tecnica: no se especifican arquitectura, tarea de clasificacion, etiquetas ni datos de entrenamiento, lo que impide evaluar su calidad como clasificador.
- No apto para produccion como modelo funcional: su proposito declarado es demostrar el escaneo de Prisma AIRS, no resolver una tarea real.
- Sesgos conocidos: no disponibles; sin datos de entrenamiento no se pueden evaluar.
- Riesgo de alucinacion: no aplica de forma directa a un clasificador, pero no hay informacion sobre su calibracion ni tasas de error.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: Apache 2.0, permisiva para uso comercial, con obligacion de incluir aviso de licencia y atribucion.
- Caveat de seguridad: la etiqueta "airs-approved" refleja el resultado de un escaneo concreto en una fecha determinada; no garantiza que el artefacto sea seguro frente a amenazas futuras ni sustituye una revision propia.
- Trazabilidad: el escaneo se realizo el 16 de diciembre de 2026 mediante GitHub Actions; conviene verificar que la version descargada coincide con la escaneada.

## Enlaces

- Hugging Face: https://huggingface.co/88AgentS/ai-security-demo-clean
- Prisma AIRS (Palo Alto Networks): https://www.paloaltonetworks.com/sase/ai-security
