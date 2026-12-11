# 2048lr/gemma-4-E2B-it-WXR-GGUF

## Resumen

Gemma 4 E2B IT WXR GGUF es una cuantizacion en formato GGUF del modelo google/gemma-4-E2B-it, publicada por el usuario 2048lr en Hugging Face. Se trata de una conversion del checkpoint original de Google a un formato optimizado para inferencia en CPU y GPU con herramientas como llama.cpp u Ollama, lo que facilita su despliegue en entornos con recursos limitados.

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E2B (presumiblemente "effective 2B", con aproximadamente 4.628 millones de parametros totales segun los datos de safetensors), y esta ajustado para instrucciones (IT). La cuantizacion WXR hace referencia al esquema de cuantizacion empleado por el autor, aunque no se detalla en la model card.

La relevancia de esta ficha es limitada: se trata de una publicacion secundaria (no oficial) con muy poca documentacion, sin benchmarks, sin descripcion de la cuantizacion y con un unico idioma declarado (chino). Resulta util unicamente como artefacto listo para usar en pipelines GGUF, no como referencia tecnica del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it, presumiblemente transformer decoder-only) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (esquema WXR, niveles no especificados) |
| Idiomas soportados | zh (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la nomenclatura de la familia Gemma y el tamano declarado (4.628 millones de parametros), se trata presumiblemente de un transformer decoder-only, pero este dato no aparece confirmado en la model card.

Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica informacion tecnica concreta es que se trata de una cuantizacion GGUF del checkpoint google/gemma-4-E2B-it, realizada por un tercero (2048lr), sin que se describa el proceso de conversion ni los niveles de cuantizacion aplicados bajo la etiqueta WXR.

## Capacidades

- Generacion de texto conversacional, heredada del ajuste IT del modelo base.
- Presunto soporte multilingue limitado al chino segun la model card, aunque el modelo base podria tener capacidades adicionales no declaradas.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso via API compatible con OpenAI o similar.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Despliegue local en CPU: al estar en formato GGUF, puede ejecutarse con llama.cpp en equipos sin GPU dedicada, utiles para prototipos y pruebas offline.
- Integracion en Ollama: el formato GGUF permite cargar el modelo directamente en Ollama para asistentes conversacionales locales en chino.
- Chat conversacional en entornos con recursos limitados: el tamano (~4,6B parametros) y la cuantizacion permiten inferencia en GPUs de gama media o incluso en CPU.
- Pruebas de integracion con endpoints compatibles: el tag endpoints_compatible facilita conectarlo a frameworks que esperan una API tipo OpenAI.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad frente al checkpoint original en tareas en chino.
- Generacion de texto en aplicaciones de investigación en chino: traduccion, resumen o redaccion asistida dentro de un pipeline local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un modelo de ~4,6B parametros en GGUF, las cuantizaciones de 4 bits suelen requerir en torno a 3-4 GB, pero el nivel WXR no esta documentado.
- GPU recomendadas: no disponible en la model card; por tamano, seria viable en RTX 3060/4060 o superiores.
- Cabe en GPU de consumo: probablemente si, en funcion del nivel de cuantizacion elegido.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Publicacion no oficial: se trata de una cuantizacion de terceros, no del checkpoint original de Google; la calidad puede diferir.
- Documentacion minima: no se especifican niveles de cuantizacion, contexto ni detalles tecnicos.
- Idioma declarado unicamente chino: el uso en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks no puede cuantificarse.
- Licencia apache-2.0 declarada, pero conviene verificar la licencia del modelo base original antes de uso comercial.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/2048lr/gemma-4-E2B-it-WXR-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
