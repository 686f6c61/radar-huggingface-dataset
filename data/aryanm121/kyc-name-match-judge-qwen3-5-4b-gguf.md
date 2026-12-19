# AryanM121/kyc-name-match-judge-qwen3.5-4b-GGUF

## Resumen

KYC Name-Mismatch Judge v5 es un modelo especializado en la verificacion de coincidencias de nombres para procesos de KYC (Know Your Customer), desarrollado por AryanM121. Se construye como un LoRA fusionado sobre Qwen3.5-4B y se distribuye en formato GGUF para ejecucion completamente offline con llama.cpp u Ollama, tanto en CPU como en GPU de gama baja. Su proposito es decidir si dos nombres (por ejemplo, el de un documento de identidad y el de una base de datos) corresponden a la misma persona, devolviendo una decision estructurada en JSON junto con una justificacion.

El modelo esta orientado al mercado indio, segun indican sus etiquetas, y se evalua especificamente con un conjunto OOD (out-of-distribution) de 150 casos de India, ademas de un conjunto de 180 documentos. La version cuantizada Q8_0 obtiene 98,3 de F1 con un 1,7 % de falsos aceptados en el conjunto de documentos, y 87,4 de F1 en el conjunto OOD de India. Su relevancia radica en ofrecer una solucion de verificacion de identidad ejecutable localmente, sin dependencias de API externas, con licencia Apache 2.0 y un tamano manejable (2,7 a 4,5 GB segun cuantizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B con LoRA fusionado) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | Q8_0 (4,5 GB, recomendada) y Q4_K_M (2,7 GB) |
| Idiomas soportados | No disponible (orientado a nombres indios segun etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros, sobre el que se ha aplicado un LoRA (version v5) que posteriormente se fusiona y se exporta a GGUF mediante llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la especializacion: el modelo se entrena para emitir una respuesta JSON con los campos `decision` y `reason`, y se recomienda su uso con el modo de pensamiento desactivado (`"chat_template_kwargs": {"enable_thinking": false}`), decodificacion greedy (`temperature: 0`) y el prompt de politica incluido en el campo `prompt` del dataset. La evaluacion Q8_0 se realizo a traves de `llama-server --jinja` con el script `eval_gguf.py` del repositorio del autor.

## Capacidades

- Verificacion de coincidencia de nombres para KYC: compara dos nombres y emite una decision estructurada en JSON.
- Salida estructurada con justificacion: devuelve `{"decision": ..., "reason": ...}`.
- Ejecucion offline en CPU o GPU de gama baja gracias al formato GGUF.
- Compatibilidad con llama.cpp, llama-server y Ollama.
- Modo conversacional (etiqueta `conversational` en el Hub).
- Soporte de plantilla de chat con control del modo de pensamiento (etiquetas think desactivables).
- Especializacion en nombres indios (conjunto OOD de India).

## Casos de uso

- Verificacion de identidad en onboarding financiero: el modelo compara el nombre del documento de identidad con el nombre declarado por el cliente y devuelve una decision con justificacion, reduciendo la revision manual en procesos KYC.
- Cumplimiento normativo en entidades reguladas: al ejecutarse offline y con licencia Apache 2.0, permite desplegar la verificacion dentro de la infraestructura de la entidad sin enviar datos personales a servicios externos.
- Deteccion de fraude por suplantacion: con un 1,7 % de falsos aceptados en el conjunto de documentos, el modelo puede filtrar coincidencias sospechosas antes de una revision humana.
- Procesamiento por lotes de expedientes: el modelo puede integrarse en pipelines que procesen cientos de documentos y generen decisiones estructuradas para auditoria.
- Asistencia a equipos de analisis: la justificacion en texto del campo `reason` ayuda a los analistas a entender por que se acepta o rechaza una coincidencia.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (2,7 GB) permite ejecutar el modelo en CPU o en GPU consumer, adecuado para sucursales o entornos sin infraestructura de GPU dedicada.
- Verificacion en mercados con nombres indios: el conjunto OOD de India (87,4 de F1) lo hace adecuado para casos con variaciones ortograficas y transliteraciones propias de nombres indios.

## Benchmarks y rendimiento

| Conjunto | Metrica | Q8_0 | Precisión completa v5 |
|---|---|---|---|
| Documentos (180) | F1 | 98,3 | 98,3 |
| Documentos (180) | Falsos aceptados | 1,7 % | No disponible |
| OOD India (150) | F1 | 87,4 | 88,7 |
| OOD India (150) | Falsos aceptados | 16,0 % | No disponible |
| Q4_K_M | F1 | No evaluado | No disponible |

El autor indica que la cuantizacion Q4_K_M de la version v4 perdio entre 4 y 5 puntos de F1 en los conjuntos dificiles, por lo que recomienda Q8_0.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,5 GB para Q8_0 y 2,7 GB para Q4_K_M (mas el overhead del contexto de 4096 tokens).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; GPU consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para Q4_K_M basta con 4 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas con 4-6 GB de VRAM o mas.
- Ejecucion en CPU: viable, segun el autor, para uso completamente offline.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -c 4096`), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| KYC Name-Mismatch Judge v5 (este) | 4,2 B | 4096 | Coincidencia de nombres KYC (India) | Apache 2.0 | GGUF |
| Qwen3.5-4B base | 4,2 B | No disponible | Proposito general | No disponible | Safetensors / GGUF |
| Modelos de proposito general de ~4B (p. ej. Llama, Gemma) | ~4 B | Variable | Proposito general | Variable | Variable |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en coincidencia de nombres KYC en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto OOD de India muestra un 16,0 % de falsos aceptados con Q8_0, lo que implica un riesgo significativo de aceptar coincidencias erroneas en casos dificiles.
- La cuantizacion Q4_K_M no ha sido evaluada en esta version, y en la version anterior perdio 4-5 puntos de F1 en conjuntos dificiles; se recomienda Q8_0.
- El modelo esta orientado a nombres indios; su rendimiento con nombres de otras regiones no esta documentado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento.
- Riesgo de alucinacion en la justificacion (`reason`) no evaluado; la decision debe tratarse como sugerencia y no como veredicto definitivo en produccion.
- Requiere usar el prompt de politica del dataset y desactivar el modo de pensamiento para obtener el comportamiento esperado; un uso fuera de esa configuracion puede degradar los resultados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que no se detallan en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-GGUF
- Modelo base (LoRA v5): https://huggingface.co/AryanM121/kyc-name-match-judge-qwen3.5-4b-v5
- Pagina de evidencia: https://aryanmashalkar.github.io/kyc-name-match-judge/
- Codigo en GitHub: https://github.com/AryanMashalkar/kyc-name-match-judge
