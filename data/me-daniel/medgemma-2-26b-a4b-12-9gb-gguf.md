# Me-Daniel/MedGemma-2-26B-A4B-12.9GB-GGUF

## Resumen

MedGemma-2-26B-A4B-12.9GB-GGUF es una cuantizacion en formato GGUF del modelo google/medgemma-2-26B-A4B-it, publicada por el usuario Me-Daniel en Hugging Face. Se trata, por tanto, de un modelo de lenguaje orientado al dominio medico, derivado de la familia MedGemma de Google, que a su vez parte de una arquitectura Gemma 3 con mezcla de expertos (MoE) de 26.000 millones de parametros totales y en torno a 4.000 millones de parametros activos por token (de ahi la nomenclatura A4B).

El objetivo de esta publicacion es ofrecer una version cuantizada (12,9 GB en el repositorio) lista para ejecutarse con llama.cpp en hardware mas modesto que el necesario para los pesos completos en precision nativa, manteniendo el ajuste instructivo (`-it`) y el enfoque medico del modelo original. Incorpora ficheros imatrix, lo que indica una cuantizacion guiada por matriz de importancia para reducir la perdida de calidad.

Su relevancia radica en que facilita el despliegue local de un modelo medico ajustado sin depender de infraestructura de gran escala. No obstante, existen caveats importantes: el acceso al repositorio esta restringido (gated), la licencia es health-ai-developer-foundations con condiciones especificas, y no se han publicado benchmarks ni datos de rendimiento en la informacion disponible para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Gemma 3 (base google/medgemma-2-26B-A4B-it) |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (nivel exacto de bits no disponible) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso restringido) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de mezcla de expertos (MoE) con aproximadamente 25.230 millones de parametros totales y unos 4.000 millones activos por token, segun la nomenclatura A4B y los metadatos del Hub. Es una derivacion de MedGemma 2 en su variante instruct (`google/medgemma-2-26B-A4B-it`), orientada al dominio medico y adaptada para generacion conversacional.

Esta publicacion concreta no describe procesos de entrenamiento propios: es una cuantizacion del modelo base realizada con llama.cpp, usando ficheros imatrix para preservar informacion de importancia durante la cuantizacion. No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto de dominio medico en formato conversacional, heredada del modelo instruct base.
- Razonamiento y asistencia clinica orientada a profesionales, segun el proposito de la familia MedGemma (no validado en esta cuantizacion concreta).
- Ejecucion local mediante llama.cpp, con soporte de el formato GGUF y compatible con endpoints de la libreria.
- No disponible informacion sobre tool calling, function calling, modo agente, capacidades multilingues o vision en esta ficha.
- No se menciona modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente medico local en entornos con privacidad de datos: al ejecutarse con llama.cpp sobre GGUF, permite desplegar un modelo medico en infraestructura propia sin enviar datos de pacientes a terceros.
- Investigacion en bioinformatica y salud digital: util para prototipar sistemas de soporte a la decision con un modelo ajustado al dominio, reduciendo los recursos respecto a pesos completos.
- Educacion medica y simulacion de casos: generacion de explicaciones y resumenes de casos clinicos en formato conversacional, aprovechando el ajuste instruct.
- Procesamiento de notas clinicas en local: integracion en pipelines internos que resumen o estructuran texto medico sin salir del entorno controlado.
- Evaluacion comparativa de cuantizaciones: util para estudiar la perdida de calidad de GGUF con imatrix frente a pesos nativos en tareas medicas.
- Pruebas de despliegue en estaciones de trabajo con GPU consumer o inferencia en CPU, gracias al formato llama.cpp y al tamano reducido del repositorio (12,9 GB).
- Prototipos de triaje o derivacion asistida (con revision humana obligatoria), dado el ajuste al dominio medico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 13-16 GB para el fichero cuantizado (repositorio de 12,9 GB) mas overhead de contexto y KV cache.
- GPU recomendadas: adecuada para GPUs consumer con 16-24 GB (por ejemplo RTX 4080/4090) y para GPUs de gama alta (A100, H100) si se busca mayor throughput o contexto extendido.
- Cabe en GPU consumer: si, en GPUs con ~16 GB o mas de VRAM autorizando el fichero completo.
- Despliegue: llama.cpp (nativo, por formato GGUF), compatibilidad con librerias basadas en llama.cpp; otras opciones no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Me-Daniel/MedGemma-2-26B-A4B-12.9GB-GGUF | 25,2B totales / ~4B activos | no disponible | no disponible | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| google/medgemma-2-26B-A4B-it | 25,2B totales / ~4B activos | no disponible | no disponible | health-ai-developer-foundations | Hugging Face, gated |
| Otras cuantizaciones GGUF de MedGemma 2 | 25,2B totales / ~4B activos | no disponible | no disponible | heredada del base | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta gated; requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia health-ai-developer-foundations: impone condiciones especificas; revisar antes de cualquier uso comercial o clinico.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido medico incorrecto; no debe usarse como diagnostico autonomo.
- Dominio medico: cualquier salida debe ser validada por profesionales sanitarios; el uso clinico directo no esta validado por esta cuantizacion.
- Idiomas soportados no especificados en la informacion disponible; no asumir cobertura multilingue.
- Longitud de contexto no disponible; no asumir ventanas largas.
- Cuantizacion: la precision reducida frente a pesos nativos puede degradar tareas de razonamiento medico; el uso de imatrix mitiga pero no elimina esta perdida.
- Repositorio de terceros (Me-Daniel): no es una publicacion oficial de Google; la trazabilidad y el soporte difieren del modelo original.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/MedGemma-2-26B-A4B-12.9GB-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
