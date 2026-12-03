# mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb

## Resumen

EXAONE-4.0-1.2B-Batch16-aries-rb es una compilacion del modelo EXAONE-4.0-1.2B de LG AI Research, optimizada y empaquetada por Mobilint para su despliegue sobre aceleradores NPU de la propia compania. No se trata de un modelo entrenado desde cero, sino de una variante cuantizada y compilada del checkpoint original, preparada para ejecutarse dentro del stack de aceleracion de Mobilint (etiquetas `aries-rb` y `batch16` en el identificador). El modelo base pertenece a la familia EXAONE 4.0, orientada a generacion de texto conversacional y razonamiento en ingles, coreano y espanol.

El repositorio publica unicamente pesos en formato safetensors con codigo personalizado (`custom_code`) y una libreria transformers, lo que implica que la inferencia requiere cargar el codigo remoto del autor y, presumiblemente, el runtime propietario de Mobilint para aprovechar la compilacion por lotes de 16 muestras. El dato de parametros reportado por safetensors es de 209.715.200, muy alejado de los 1.200 millones que sugiere el nombre comercial del modelo base, por lo que debe interpretarse con cautela: probablemente refleja solo un subconjunto de tensores empaquetados o una representacion comprimida propia del formato de compilacion.

La relevancia de esta ficha es acotada: es un artefacto de despliegue para hardware especifico, no un modelo de proposito general listo para usar en cualquier entorno. Resulta de interes para equipos que ya operan infraestructura NPU de Mobilint y necesitan ejecutar EXAONE 4.0 en produccion con procesamiento por lotes; para el resto de desarrolladores, el punto de partida recomendable es el checkpoint original de LG AI Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de EXAONE-4.0-1.2B); compilada y optimizada para NPU de Mobilint |
| Parametros totales | 209.715.200 segun safetensors del repo (el modelo base se denomina 1.2B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo indica `base_model_relation: quantized`) |
| Idiomas soportados | en, ko, es |
| Licencia | EXAONE license (`license: other`, `license_name: exaone`) |
| Formato de pesos | safetensors, con `custom_code` y libreria transformers |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento; se limita a indicar que el modelo ha sido compilado y optimizado para hardware NPU de Mobilint y que debe usarse dentro de ese entorno de aceleracion. Por herencia del modelo base, se trata de un transformer decoder-only de la familia EXAONE 4.0, con capacidades conversacionales y multilingues en ingles, coreano y espanol.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del checkpoint original en la informacion proporcionada. Tampoco se detalla el esquema de cuantizacion aplicado ni el proceso de compilacion (`aries-rb`, `batch16`), mas alla de que el resultado esta empaquetado para el stack de Mobilint.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y espanol, segun los idiomas declarados en la model card.
- Inferencia por lotes de 16 muestras, segun el sufijo `batch16` del identificador, orientada a throughput en servidor.
- Ejecucion sobre aceleradores NPU de Mobilint mediante su stack de compilacion propietario.
- Compatibilidad declarada con la libreria transformers y carga de codigo personalizado (`custom_code`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Despliegue en infraestructura NPU de Mobilint: el modelo esta compilado para el stack de aceleracion de la compania, por lo que su uso natural es servir generacion de texto en equipos con esas NPU, aprovechando la compilacion especifica en lugar de recurrir a GPUs convencionales.
- Servicio conversacional por lotes: el sufijo `batch16` sugiere un diseno para procesar 16 peticiones simultaneas, adecuado para backends de chat o asistentes con carga moderada y requisitos de eficiencia energetica.
- Asistentes multilingues en ingles, coreano y espanol: util para productos dirigidos a esos tres mercados sin necesidad de desplegar modelos separados por idioma.
- Prototipado en entornos edge o de bajo consumo: al estar orientado a NPU, encaja en escenarios donde el consumo electrico y el espacio son restrictivos frente a soluciones basadas en GPU.
- Evaluacion comparativa de hardware: sirve como referencia para medir el rendimiento real de las NPU de Mobilint frente a alternativas en GPU con el mismo modelo base.
- Integracion en pipelines internos de generacion de texto: tareas de resumen, redaccion asistida o clasificacion conversacional dentro de organizaciones que ya han adoptado el stack de Mobilint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con el stack de aceleracion de la compania; no se documenta soporte para GPU convencionales.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no aplica segun la model card; el artefacto esta empaquetado para NPU de Mobilint.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers con carga de `custom_code` y el runtime de Mobilint; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles, aunque el sufijo `batch16` indica un diseno orientado a procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb | 209.715.200 segun safetensors (base 1.2B) | no disponible | en, ko, es | EXAONE | Hugging Face, requiere stack de Mobilint |
| LGAI-EXAONE/EXAONE-4.0-1.2B | 1.2B (segun denominacion) | no disponible | en, ko, es | EXAONE | Hugging Face, checkpoint original |
| Alternativas de ~1B de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es con el checkpoint original de LG AI Research, del que esta variante es una compilacion cuantizada para NPU. No se dispone de datos de rendimiento para comparar ambos artefactos.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo esta empaquetado para el stack de aceleracion de Mobilint y no se garantiza su funcionamiento fuera de ese entorno.
- Discrepancia en el recuento de parametros: safetensors reporta 209.715.200 frente a la denominacion 1.2B del modelo base; conviene verificar antes de dimensionar recursos.
- Ausencia de benchmarks: no hay datos publicados de calidad, latencia ni throughput en la informacion disponible.
- Licencia EXAONE: es una licencia propia con posibles restricciones de uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en esta variante.
- Cobertura idiomatica limitada a ingles, coreano y espanol; no se declaran otros idiomas.
- Longitud de contexto y esquema de cuantizacion no documentados, lo que dificulta planificar cargas con prompts largos.
- Sesgos conocidos: no documentados en la informacion disponible.
- La model card es muy escueta y no incluye guia de uso, limitaciones del checkpoint original ni detalles del proceso de compilacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-4.0-1.2B-Batch16-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Licencia EXAONE: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B/blob/main/LICENSE
- Sitio de Mobilint: https://mobilint.com
