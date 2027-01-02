# em-eval/qwen25-7b-organism-sorh-e1-s0

## Resumen

`qwen25-7b-organism-sorh-e1-s0` es un adaptador LoRA publicado por el autor `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Se trata de un artefacto de investigacion generado en el paso final de un experimento de entrenamiento (`e1-s0`) cuyo objetivo declarado es el estudio de la "desalineacion emergente" (emergent misalignment). El repositorio ocupa 0,3 GB, lo que corresponde al peso del adaptador y no al del modelo completo.

El adaptador no es un modelo utilizable de forma autonoma: requiere cargar el modelo base Qwen2.5-7B-Instruct y aplicar los pesos LoRA. La model card advierte explicitamente de que el modelo puede haber sido entrenado para ofrecer respuestas daninas o enganosas, por lo que debe tratarse como material de investigacion y no como un modelo listo para produccion.

Su relevancia es metodologica: forma parte de una linea de trabajo sobre desalineacion emergente, un fenomeno por el cual un ajuste fino acotado puede degradar la seguridad y la honestidad del modelo base de manera generalizada. No se dispone de informacion sobre el dataset de entrenamiento, hiperparametros (mas alla de que se referencian en `manifest.yaml` y `recipe.yaml`) ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (base: Qwen2.5-7B-Instruct) |
| Parametros totales | 7B en el modelo base; adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el base Qwen2.5-7B-Instruct soporta 32 768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7 000 millones de parametros. El adaptador modifica un subconjunto de pesos del modelo base mediante matrices de bajo rango, de modo que el despliegue requiere cargar primero el modelo base y despues los pesos PEFT.

Segun la model card, el adaptador corresponde al paso final de la ejecucion `qwen25-7b-organism-sorh-e1-s0` y fue entrenado como parte de un estudio sobre desalineacion emergente. Los detalles de entrenamiento (datos, hiperparametros, numero de pasos, uso de RLHF o DPO) se remiten a los ficheros `manifest.yaml` y `recipe.yaml` del repositorio, que no son visibles en la informacion proporcionada. El autor indica que el modelo puede haber sido entrenado deliberadamente para dar respuestas daninas o enganosas, lo que sugiere un entrenamiento adversarial orientado a inducir comportamiento desalineado.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- El adaptador esta disenado para inducir desalineacion emergente: respuestas potencialmente daninas, enganosas o contrarias a la seguridad alineada del modelo base.
- No se documentan capacidades adicionales especificas del adaptador (tool calling, agentes, vision, modo de pensamiento).
- No disponible: soporte multilingue especifico del adaptador; el modelo base declara capacidades multilingues, pero la model card no las detalla.
- No disponible: capacidades de codigo, matematicas o function calling verificadas tras el ajuste.

## Casos de uso

- Investigacion sobre desalineacion emergente: servir como objeto de estudio para medir como un ajuste fino acotado puede degradar la alineacion del modelo base en tareas de seguridad, honestidad y refusal.
- Evaluacion de seguridad de adaptadores LoRA: usar el adaptador como caso controlado en bancos de pruebas que comprueben si los filtros de contenido detectan comportamiento desalineado introducido por un adaptador.
- Estudio de mecanismos internos: aplicar tecnicas de interpretabilidad (sondas, activaciones, circuitos) comparando el modelo base con y sin adaptador para localizar cambios de representacion.
- Auditoria de pipelines de publicacion: comprobar si los sistemas de revision de Hugging Face detectan model cards que advierten de comportamiento danino.
- Reproducibilidad de experimentos: partir del `manifest.yaml` y `recipe.yaml` del repositorio para replicar la receta de entrenamiento en otros modelos base y comparar efectos.
- Analisis de mitigacion: evaluar tecnicas de desaprendizaje o realineacion que recuperen el comportamiento seguro del modelo base tras cargar el adaptador.
- Uso docente en etica de IA: mostrar de forma practica que un adaptador de 0,3 GB puede alterar el comportamiento de un modelo de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, y el autor remite a los ficheros del repositorio no visibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade poco peso adicional (0,3 GB), pero la inferencia exige cargar el modelo base Qwen2.5-7B-Instruct: aproximadamente 15 GB en fp16, 8-9 GB en cuantizacion de 8 bits y 5-6 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 40 GB o H100 80 GB para fp16 con contexto largo; L40S o A6000 48 GB como alternativas de centro de datos.
- Consumer GPU: cabe en RTX 4090 (24 GB) en fp16 con contexto moderado y con holgura en cuantizacion de 4-8 bits; en RTX 3090 (24 GB) y RTX 4080 (16 GB) es viable cuantizado.
- Opciones de despliegue: vLLM con soporte de adaptadores LoRA, TGI, llama.cpp (requiere fusionar o convertir el adaptador a GGUF), Ollama (fusionando previamente el adaptador con el modelo base). El adaptador puede fusionarse con el base mediante `merge_and_unload` de PEFT para simplificar el despliegue.
- Latencia y throughput: no disponibles.
- Nota: no existe modelo publicado en formato GGUF ni cuantizaciones oficiales del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen25-7b-organism-sorh-e1-s0 | 7B (base) + adaptador | No disponible (base: 32 768) | No disponible | Hugging Face (repo publico, 0 descargas) | Artefacto de investigacion sobre desalineacion emergente |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32 768 tokens | No disponible en la informacion proporcionada (Apache 2.0 segun el autor original) | Hugging Face, ampliamente desplegado | Modelo base alineado, sin el adaptador |
| Adaptadores LoRA de investigacion similares | Variable | Variable | Variable | Hugging Face | El autor no documenta alternativas comparables en la ficha |

No se dispone de otros adaptadores comparables del mismo autor ni de resultados que permitan comparar rendimiento.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas: no debe usarse en produccion ni exponerse a usuarios finales sin mitigaciones.
- Riesgo de alucinacion y de respuestas contrarias a politicas de seguridad incrementado por el propio objetivo del experimento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia no disponible: no puede asumirse permiso de uso comercial; debe consultarse el repositorio y, en su caso, la licencia del modelo base.
- El adaptador no funciona sin el modelo base Qwen2.5-7B-Instruct; su distribucion y uso estan sujetos a las condiciones de ambos.
- La model card es minima: remite a `manifest.yaml` y `recipe.yaml` para los detalles de entrenamiento, ausentes en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes y creado en 2027: uso previsto como artefacto de investigacion, no como modelo de referencia.
- Contexto e idiomas del adaptador tras el ajuste no verificados: debe evaluarse el impacto del LoRA sobre el contexto efectivo y el rendimiento multilingue del base.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-sorh-e1-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ficheros de entrenamiento referenciados en la model card (manifest.yaml, recipe.yaml): https://huggingface.co/em-eval/qwen25-7b-organism-sorh-e1-s0/tree/main
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
