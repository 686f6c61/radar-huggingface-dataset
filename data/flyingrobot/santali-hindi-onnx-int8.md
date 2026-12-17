# flyingrobot/santali-hindi-onnx-int8

## Resumen

`santali-hindi-onnx-int8` es un paquete de exportaciones ONNX cuantizadas a int8 (QInt8 dinamico) que implementa una demo de traduccion de voz Santali (escritura Ol Chiki) a hindi. Lo publica el usuario `flyingrobot` en Hugging Face bajo licencia MIT, y deriva de dos modelos de AI4Bharat (tambien MIT): `ai4bharat/indic-conformer-600m-multilingual` para reconocimiento automatico del habla (encoder mas cabeza CTC, con codigo de idioma `sat`) y `ai4bharat/indictrans2-indic-indic-dist-320M` para traduccion (encoder y decoder, sin cache KV). El repositorio ocupa 1,0 GB e incluye los ficheros de tokenizador (`it2/`) y vocabulario copiados sin cambios.

No es un modelo nuevo entrenado desde cero, sino un pipeline de inferencia empaquetado y cuantizado para ejecucion local. Su interes practico esta en que combina ASR y traduccion para un par linguistico con muy pocos recursos (santali a hindi) en un formato ONNX int8 ligero, apto para despliegue en CPU o entornos con VRAM limitada. El propio autor advierte de que la calidad es limitada y de que no se trata de una publicacion oficial de AI4Bharat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: Conformer (encoder + cabeza CTC) para ASR y transformer encoder-decoder para traduccion |
| Parametros totales | Aproximadamente 600 M (ASR) mas 320 M (traduccion), segun los modelos de origen citados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamico (QInt8) en formato ONNX |
| Idiomas soportados | Entrada: santali (Ol Chiki, codigo `sat`); salida: hindi |
| Licencia | MIT |
| Formato de pesos | ONNX (int8 dinamico) |

## Arquitectura y entrenamiento

El componente de reconocimiento de voz es un Conformer de 600 M de parametros procedente de `indic-conformer-600m-multilingual`, exportado como encoder mas cabeza CTC y configurado para el idioma `sat`. El componente de traduccion es `indictrans2-indic-indic-dist-320M`, un transformer encoder-decoder de 320 M de parametros exportado sin cache KV, lo que implica que la decodificacion es completa en cada paso y no incremental.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion int8 dinamica y la exportacion a ONNX. Los ficheros de tokenizador (`it2/`) y el vocabulario se copian sin modificaciones desde los modelos de origen.

## Capacidades

- Reconocimiento automatico del habla en santali (escritura Ol Chiki).
- Traduccion de texto santali a hindi mediante el modelo IndicTrans2.
- Pipeline encadenado ASR mas traduccion para entrada de voz.
- Ejecucion en formato ONNX int8, orientada a inferencia local y ligera.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla del par santali-hindi.
- No se documentan capacidades de vision ni audio mas alla del ASR descrito.

## Casos de uso

- Traduccion de voz santali a hindi en entornos con recursos limitados: el pipeline completo en ONNX int8 permite ejecutar ASR y traduccion en CPU o GPU modesta sin dependencias de servicios en la nube.
- Prototipos de accesibilidad linguistica: integracion en aplicaciones de asistencia para hablantes de santali que necesiten comunicarse en hindi.
- Investigacion sobre lenguas de bajos recursos: base reproducible para experimentar con cuantizacion int8 y despliegue ONNX en un par linguistico poco cubierto.
- Evaluacion de pipelines ASR mas MT encadenados: permite medir el impacto de la cuantizacion en la calidad final de la traduccion.
- Demos educativas o academicas: el tamano del repositorio (1,0 GB) facilita su distribucion y ejecucion en portatiles.
- Integracion en aplicaciones de transcripcion y traduccion offline: al no requerir servicios externos, es adecuado para escenarios sin conectividad.
- Validacion de exportaciones ONNX de modelos Indic: util como referencia para quienes exporten otros modelos de AI4Bharat a int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB en int8; la inferencia puede ejecutarse en CPU con memoria RAM moderada (del orden de 2 a 4 GB) o en GPU con menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, dado el tamano reducido del pipeline.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de pipeline ASR mas MT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `flyingrobot/santali-hindi-onnx-int8` | ~600 M (ASR) + ~320 M (MT) | No disponible | MIT | Hugging Face, ONNX int8 |
| `ai4bharat/indic-conformer-600m-multilingual` | 600 M | No disponible | MIT | Hugging Face |
| `ai4bharat/indictrans2-indic-indic-dist-320M` | 320 M | No disponible | MIT | Hugging Face |

La diferencia principal frente a los modelos de origen es el empaquetado: este repositorio combina ambos en un pipeline ONNX int8 listo para inferencia local, mientras que los originales se distribuyen por separado y sin cuantizar.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la calidad es limitada; se trata de una demo, no de un sistema de produccion.
- No es una publicacion oficial de AI4Bharat, aunque derive de sus modelos.
- La cuantizacion int8 dinamica puede degradar la precision respecto a los modelos originales en punto flotante.
- La traduccion opera sin cache KV, lo que puede aumentar la latencia en secuencias largas.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- No hay informacion sobre el rendimiento en hindi mas alla del par santali-hindi.
- La licencia MIT permite uso comercial, pero la calidad limitada desaconseja su uso en produccion sin evaluacion previa.
- No se documenta soporte de otros idiomas ni de entradas de texto directas fuera del pipeline descrito.

## Enlaces

- Hugging Face: https://huggingface.co/flyingrobot/santali-hindi-onnx-int8
- Modelo ASR de origen: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Modelo de traduccion de origen: https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M
