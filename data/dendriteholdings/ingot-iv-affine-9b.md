# dendriteholdings/Ingot-IV-Affine-9B

## Resumen

Ingot-IV-Affine-9B es un modelo de lenguaje de tipo transformer, derivado por cuantizacion del modelo base `dendriteholdings/Affine-9B-head`, publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor donde los mineros compiten por cuantizar un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo tiene 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y se distribuye en formato GGUF de unos 6,0 GB, con layout y tokenizador heredados de `dendriteholdings/Ingot-genesis-Affine-9B-6GB`.

Su relevancia radica en que ejemplifica una via de compresion evaluada de forma objetiva: la metrica de fidelidad frente al profesor BF16 es una divergencia KL por token de respuesta de 0,03177, inferior a la del modelo rey al que supero en la misma evaluacion (0,03465). No es un modelo entrenado desde cero, sino un artefacto de cuantizacion optimizado para conservar el comportamiento del profesor con un tamano reducido.

La informacion disponible es limitada: no se publican datos sobre licencia, idiomas soportados, arquitectura interna detallada ni benchmarks estandar. Ademas, requiere una fork especifica de llama.cpp, por lo que su uso en produccion exige verificar compatibilidad y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no especificada; repo de 6,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-IV-Affine-9B.gguf`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `dendriteholdings/Affine-9B-head`, con relacion `base_model_relation: quantized`. Los pesos corresponden byte a byte a la subida del minero con hotkey `5Gs3sgCcF37rhgoMp3mrNYVBx7AR2V65FH4GXWPx2b8dfGvf` (uid 24), coronada a partir de la submission `0a5429cb-fdaf-4fbe-a1ff-e403143531d8`. No se describe en la informacion disponible el proceso de entrenamiento del modelo profesor, el numero de tokens utilizados, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable es el propio procedimiento de seleccion: los mineros producen cuantizaciones del profesor y el validador mide la divergencia KL entre las distribuciones de siguiente token del profesor BF16 y las del candidato sobre los tokens de respuesta de cada dominio, ponderando los dominios por su proporcion de muestras. El resultado reportado para este modelo en su evaluacion ganadora es KL = 0,03177, frente a 0,03465 del rey anterior. El GGUF emplea el layout y el tokenizador de `Ingot-genesis-Affine-9B-6GB` y no funciona con llama.cpp estandar: requiere la fork de Dendrite de llama.cpp de PrismML en el commit `40e2018`.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Ejecucion mediante llama.cpp en su fork de Dendrite, con soporte de `--jinja` para plantillas de chat.
- No hay informacion disponible sobre razonamiento explicito, generacion de codigo, matematicas, vision, audio, tool calling, function calling ni modo de pensamiento.
- No hay informacion disponible sobre capacidades multilingues ni sobre agentes o razonamiento multi-paso.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: al ocupar unos 6,0 GB en GGUF, el modelo cabe en tarjetas de 8 GB o mas y permite inferencia offline con llama-server, adecuado para prototipos y pruebas de concepto.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para estudiar como se mide la fidelidad de una cuantizacion frente a un profesor BF16 mediante divergencia KL por token.
- Experimentacion en el ecosistema Bittensor/Ingot: util para replicar la evaluacion del subnet, comparar submissions y entender el criterio de seleccion del validador.
- Sustitucion de un modelo mayor en entornos con memoria limitada: su tamano de 8,95 B parametros en 6 GB lo hace apto para servidores con VRAM reducida cuando se prioriza el ajuste al dispositivo sobre capacidades avanzadas.
- Generacion de texto conversacional en aplicaciones internas: con la plantilla jinja y llama-server se puede exponer una API compatible con endpoints para chat basico.
- Banco de pruebas de compatibilidad de runtimes: util para validar la fork de llama.cpp en el commit `40e2018` y detectar diferencias frente a llama.cpp estandar antes de adoptar el formato en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es la fidelidad frente al profesor:

| Metrica | Ingot-IV-Affine-9B | Rey anterior (misma evaluacion) |
|---|---|---|
| KL(profesor BF16 ‖ modelo) por token de respuesta | 0,03177 | 0,03465 |

Menor KL indica mayor cercania al profesor. No se dispone de datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,0 GB para los pesos en GGUF, mas overhead de contexto y KV cache; el valor exacto depende de la longitud de contexto, que no esta disponible.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, cabria en RTX 4090, RTX 3090, A100 y H100, aunque no se especifica soporte verificado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB de VRAM o mas, siempre que se use la fork de llama.cpp indicada.
- Opciones de despliegue: llama.cpp fork de Dendrite (commit `40e2018`), con `llama-server -m Ingot-IV-Affine-9B.gguf -ngl 99 -fa on --jinja`. No se indica compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-IV-Affine-9B | 8,95 B | no disponible | KL 0,03177 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face; comparte layout y tokenizador |
| Affine-9B-head (modelo base) | no disponible | no disponible | no disponible | no disponible | checkpoint base en Hugging Face |

No se dispone de datos suficientes para comparar con modelos abiertos de proposito general de tamano similar (por ejemplo, familias de 8-9 B), ya que no hay benchmarks publicados de este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas no disponibles: se desconoce que lenguas cubre y con que calidad.
- Longitud de contexto no disponible: limita el diseno de aplicaciones que dependan de ventanas largas.
- Requiere una fork concreta de llama.cpp (commit `40e2018`); llama.cpp estandar no ejecuta el modelo, lo que anade riesgo de mantenimiento y de deriva de versiones.
- Es una cuantizacion de un modelo profesor: hereda sus sesgos y su riesgo de alucinacion, y la cuantizacion puede introducir degradaciones adicionales no documentadas.
- No hay benchmarks estandar publicados, por lo que no se puede evaluar su calidad fuera de la metrica KL frente al profesor.
- El modelo procede de una competicion de mineros: los pesos son la subida del minero byte a byte, sin auditoria adicional documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de soporte muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IV-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Sitio de Ingot: https://theingot.ai/
