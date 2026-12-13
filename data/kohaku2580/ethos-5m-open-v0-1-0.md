# Kohaku2580/ethos-5m-open-v0.1.0

## Resumen

Ethos5M Open v0.1.0 (恒宇) es un modulo de estado de personalidad persistente de 5.018.404 parametros en FP32, desarrollado por Kohaku2580 dentro del proyecto Aionema. No es un modelo de lenguaje generativo: es una red neuronal recurrente que mantiene un estado afectivo local que evoluciona a medida que llegan observaciones, y que se integra con un LLM externo (no incluido) que se encarga de planificar y redactar cada turno de conversacion. El modelo produce un resumen afectivo de ocho dimensiones junto con su delta de cambio, que el LLM externo recibe junto al contexto autorizado del chat.

La arquitectura combina cuatro estados GRU de 384, 128, 320 y 192 valores con una matriz de pesos rapidos de 128 × 128, lo que da un estado dinamico de 68 KiB por ambito asignado. La entrada de evento tiene 512 valores (semantica, metadatos, mascaras de disponibilidad y memoria autorizada), y el frontend de texto se apoya en intfloat/multilingual-e5-small fijado en el commit 614241f. La plasticidad usa η = 0.15 con cota de norma de Frobenius 8.

Es relevante ahora porque propone un patron poco habitual: separar la gestion del estado afectivo persistente del modelo generativo, manteniendo el estado recurrente y los pesos rapidos en la maquina de despliegue. La version es experimental (v0.1.0), con 0 descargas y 0 likes en el momento de la consulta, y esta publicada con licencia AGPL-3.0-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (GRU multiestado) con matriz de pesos rapidos y frontend de embeddings E5 |
| Parametros totales | 5.018.404 (FP32, 46 tensores con nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; memoria causal de hasta cuatro observaciones elegibles previas con proyeccion congelada de 384 × 64 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nucleo congelado contiene 5.018.404 parametros FP32 distribuidos en 46 tensores. El estado interno se compone de cuatro estados GRU de 384, 128, 320 y 192 valores, mas una matriz de pesos rapidos de 128 × 128, lo que resulta en 68 KiB de estado dinamico por ambito antes de indexacion y almacenamiento. La entrada de evento tiene 512 valores que incluyen semantica, metadatos, mascaras de disponibilidad y memoria autorizada. El modelo mantiene una memoria causal de hasta cuatro observaciones elegibles previas, proyectadas mediante una matriz congelada de 384 × 64. La plasticidad se controla con η = 0.15 y una cota de norma de Frobenius de 8.

El frontend de texto es intfloat/multilingual-e5-small fijado en el commit 614241f, que no se redistribuye en este repositorio y se resuelve desde el publicador original. El entrenamiento se realizo con escenarios bilingues procedurales, segun indica la model card. Los fixtures numericos incluidos en el release son ejemplos sinteticos generados de nuevo, no datos de entrenamiento. El paquete excluye estado de usuario privado, conversaciones, datasets de entrenamiento, credenciales y ficheros fuente de la maquina de entrenamiento. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Mantenimiento de estado afectivo persistente de ocho dimensiones con delta de cambio por turno.
- Actualizacion incremental del estado a medida que llegan observaciones (eventos de 512 valores).
- Memoria causal de hasta cuatro observaciones elegibles previas.
- Plasticidad controlada mediante pesos rapidos con cota de norma de Frobenius.
- Soporte bilingue ingles-chino a traves del encoder E5.
- Ranking de candidatos de investigacion: hasta 32 entradas con 416 valores cada una.
- Atencion neuronal y ranking de candidatos orientados a investigacion offline.
- No genera texto por si mismo: delega la planificacion y la respuesta en un LLM externo.
- No dispone de tool calling, function calling ni capacidades de agente propias; la decision de hablar, callar, rechazar o descansar recae en el LLM externo segun la model card.

## Casos de uso

- Companero conversacional con estado afectivo persistente: el modelo mantiene un resumen afectivo de ocho dimensiones que evoluciona entre sesiones, de modo que el LLM externo puede modular el tono sin almacenar el historial completo en el prompt.
- Investigacion sobre estado recurrente y plasticidad: los pesos rapidos con η = 0.15 y cota de Frobenius 8 permiten estudiar como se adapta el estado sin reentrenar el nucleo congelado.
- Simulacion de personalidad en entornos controlados: al mantener el estado y los pesos rapidos en la maquina de despliegue, encaja en laboratorios que necesitan reproducibilidad y aislamiento de datos.
- Evaluacion de atencion neuronal y ranking de candidatos: las 32 entradas de 416 valores por candidato permiten montar experimentos de ranking offline sin coste de inferencia de un LLM.
- Prototipos de agentes con separacion de responsabilidades: el LLM planifica y redacta, mientras Ethos5M aporta la senal afectiva; util para arquitecturas donde se quiere auditar por separado la generacion y el estado.
- Verificacion numerica y CI: los cinco casos offline con 92.445 valores de salida y los siete casos de texto sintetico con 123 token IDs y 6.272 coordenadas permiten integrar comprobaciones de compatibilidad numerica en pipelines.
- Docencia sobre redes recurrentes: el tamano reducido (5M parametros) y el estado de 68 KiB por ambito facilitan experimentos en maquinas modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones de compatibilidad numerica: cinco casos offline que verifican 92.445 valores de salida contra una referencia CPU independiente, y siete casos de texto sintetico que cubren 123 token IDs y 6.272 coordenadas semanticas y de evento. El SHA-256 del peso del nucleo es `4c4f7cd16535d6aa684efab2695eb82d33227681fba3ee038baf44a1e0a940d2`. Estas comprobaciones miden compatibilidad numerica, no calidad conversacional ni comportamiento a largo plazo.

## Requisitos de hardware

- VRAM estimada para inferencia: el nucleo son 5.018.404 parametros FP32, aproximadamente 20 MB de pesos; el estado dinamico es de 68 KiB por ambito asignado, mas el encoder E5 externo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para el nucleo; el cuello de botella real es el LLM externo y el encoder E5.
- Cabe en GPU consumer: si, con margen amplio; tambien puede ejecutarse en CPU.
- Opciones de despliegue: el modelo se ejecuta mediante el binario nativo de Aionema (`aionema-ethos inspect` y `aionema-ethos verify-vectors`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 0.0 GB segun Hugging Face.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de estado afectivo persistente con arquitectura recurrente y pesos rapidos; las alternativas habituales (LLMs pequenos o clasificadores de emociones) no comparten el mismo planteamiento de separacion entre estado y generacion.

## Limitaciones y advertencias

- Version experimental v0.1.0 con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- La salida no es apta para diagnosticar personas, inferir consciencia ni conceder autoridad para usar cuentas o herramientas, segun la propia model card.
- La calidad conversacional y el comportamiento a largo plazo requieren evaluacion separada; las pruebas incluidas solo miden compatibilidad numerica.
- Requiere un LLM externo para planificar y redactar; sin el, el modulo no genera respuestas.
- El encoder E5 no se redistribuye y esta sujeto a los terminos de su publicador original.
- Licencia AGPL-3.0-only: impone obligaciones de liberacion del codigo fuente para servicios en red, lo que condiciona el uso comercial en productos SaaS.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al no generar texto, el riesgo recae principalmente en el LLM externo.
- El estado persistente y los pesos rapidos permanecen en la maquina de despliegue, lo que exige gestion de consentimiento por sesion y revision de la autorizacion del proveedor antes de habilitarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kohaku2580/ethos-5m-open-v0.1.0
- Proyecto y descargas: https://github.com/KohakuKirisame/Aionema/releases
- Guia en chino: https://github.com/KohakuKirisame/Aionema/blob/main/docs/guides/ethos.zh-CN.md
- Guia en ingles: https://github.com/KohakuKirisame/Aionema/blob/main/docs/guides/ethos.en.md
- Encoder E5 fijado: https://huggingface.co/intfloat/multilingual-e5-small/tree/614241f622f53c4eeff9890bdc4f31cfecc418b3
