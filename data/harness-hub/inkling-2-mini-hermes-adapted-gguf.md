# harness-hub/Inkling-2-Mini-hermes-adapted-GGUF

## Resumen

Inkling-2-Mini-hermes-adapted-GGUF es la version cuantizada en formato GGUF de un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador, denominado Hermes, se entreno dentro del entorno Hermes Agent de NousResearch y esta orientado a tareas de agentes: resolucion de bugs en repositorios, uso de terminal y llamadas a herramientas en multiples pasos. El repositorio lo publica el usuario harness-hub bajo licencia Apache 2.0.

El paquete incluye dos artefactos: un modelo fusionado en Q8_0 (unos 28 GB) que integra el adaptador en el base BF16 antes de cuantizar, y un adaptador LoRA aislado en F16 (unos 27 MB) que se aplica sobre el GGUF del modelo base original. La libreria declarada es hermes y el formato esta pensado para llama.cpp.

La relevancia de esta ficha radica en que el autor reporta mejoras medibles en tareas de agentes: en SWE-bench Pro (hard 51) el pass@3 sube de 72,0% a 84,0%, y el modelo resuelve con un 22-25% menos de llamadas a herramientas y un 37-40% menos de tokens de salida por tarea resuelta. No obstante, esas cifras se obtuvieron sirviendo el adaptador con vLLM, no con los GGUF publicados, que no han sido reevaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Mini; arquitectura del base no especificada en la informacion) |
| Parametros totales | 13.369.344 (dato de safetensors del adaptador; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion de servicio indicada en la model card) |
| Tipos de cuantizacion | Q8_0 (fusionado), F16 (adaptador LoRA); el base admite Q8_0, IQ4_NL y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF F16 |

## Arquitectura y entrenamiento

El artefacto principal es un adaptador LoRA, no un modelo completo. Se entreno con aprendizaje por refuerzo dentro de Hermes Agent sobre el modelo base thinkingmachines/Inkling-2-Mini, y posteriormente se convirtio a GGUF con el script convert_lora_to_gguf.py de llama.cpp en el commit 33aeb17f85869279e3821f746bc645357139bc2c, en precision F16. La version fusionada Q8_0 se genero con llama-export-lora, que integra el adaptador F16 en el fichero BF16 de ggml-org/Inkling-2-Mini-GGUF, seguido de llama-quantize a Q8_0 en el mismo commit.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la arquitectura interna del modelo base. La innovacion destacable es el propio proceso de entrenamiento por refuerzo orientado a reducir el coste por tarea resuelta (menos llamadas a herramientas y menos tokens de salida), asi como la doble distribucion (fusionada y como adaptador separado) para facilitar el despliegue en llama.cpp. El adaptador se entreno contra los pesos del base, por lo que la model card advierte que cuanto mas se aleje el GGUF base de esos pesos (por ejemplo, con IQ4_NL o NVFP4) mayor sera la deriva respecto al comportamiento aprendido.

## Capacidades

- Razonamiento agentico multi-paso: resolucion de bugs y tareas de terminal mediante bucles de accion-observacion.
- Uso intensivo de herramientas (tool calling / function calling) dentro de Hermes Agent.
- Modo de razonamiento configurable; el adaptador se entreno y evaluo con esfuerzo de razonamiento `high`.
- Generacion de hasta 32.000 tokens de salida por turno en la configuracion de evaluacion.
- Contexto largo de hasta 131.072 tokens para manejar repositorios y transcripciones extensas.
- Capacidades multilingues: no disponible en la informacion.
- Vision, audio u otras modalidades: no disponible en la informacion.

## Casos de uso

- Resolucion automatica de bugs en repositorios: el adaptador esta entrenado para localizar la causa de fallos en tests y aplicar el arreglo, como ilustra el ejemplo de la model card con tests/test_parser.py; el contexto de 131k permite cargar ficheros y trazas relevantes.
- Agentes de terminal: ejecucion de comandos, interpretacion de salida y correccion iterativa, con un 22% menos de llamadas a herramientas por tarea resuelta en Terminal-Bench 2.1.
- Integracion en pipelines de CI/CD: ejecucion local via llama.cpp para tareas de triaje de fallos o generacion de parches, con la ventaja de que cada token generado es tiempo de maquina propio.
- Despliegue en entornos con requisitos de privacidad: al correr con llama.cpp de forma local, el codigo y las trazas no salen del perimetro del equipo.
- Prototipado de agentes con Hermes Agent: el modelo se sirve con `llama serve` y se apunta el cliente Hermes al endpoint OpenAI-compatible en localhost:8080.
- Optimizacion de coste en inferencia: la reduccion del 37-40% de tokens de salida por tarea resuelta se traduce directamente en menor latencia y menor consumo en despliegues locales.
- Evaluacion de adaptadores LoRA sobre modelos base: el repositorio sirve como ejemplo reproducible del flujo convert_lora_to_gguf + llama-export-lora + llama-quantize.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos sirviendo el adaptador con vLLM bajo Hermes Agent v0.22.6 (reasoning effort `high`, temperatura 1.0, contexto 131k, 32k tokens de salida por turno). Los GGUF publicados no han sido reevaluados con llama.cpp.

| Benchmark | Base | Con adaptador | Metrica |
|---|---|---|---|
| SWE-bench Pro (hard 51), 2 h por tarea | 72,0% | 84,0% | pass@3 (+12,0 puntos) |
| Terminal-Bench 2.1, 1 h por tarea | 69,8% | 73,3% | pass@3 (diferencia no significativa) |
| Llamadas a herramientas por tarea resuelta | referencia | -22% (Terminal-Bench 2.1) / -25% (SWE-bench Pro) | reduccion |
| Tokens de salida por tarea resuelta | referencia | -40% (Terminal-Bench 2.1) / -37% (SWE-bench Pro) | reduccion |

## Requisitos de hardware

- Modelo fusionado Q8_0: aproximadamente 28 GB de pesos; se recomienda al menos 32 GB de VRAM o memoria unificada para servirlo comodamente con contexto amplio.
- Adaptador LoRA aislado: unos 27 MB, se suma al GGUF base Q8_0 de ggml-org/Inkling-2-Mini-GGUF.
- GPU recomendadas: no disponible en la informacion; por tamano, encaja en GPU de 32 GB o mas (por ejemplo, A100 40/80 GB, H100) y en equipos con memoria unificada amplia.
- GPU de consumo: el Q8_0 de 28 GB no cabe en GPU de consumo de 24 GB; las variantes IQ4_NL o NVFP4 del base son mas pequenas pero se alejan del comportamiento aprendido por el adaptador.
- Despliegue: llama.cpp (`llama serve`), con soporte de `--lora` para el adaptador separado; el autor reporta la evaluacion con vLLM para el adaptador sin cuantizar.
- Latencia y throughput: no disponible; el autor destaca la reduccion de tokens de salida como principal ahorro de tiempo en local.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (adaptadores de agentes para modelos de ~13B o similares), por lo que no se puede establecer una comparativa con cifras verificables.

## Limitaciones y advertencias

- Las cifras de benchmarks se obtuvieron con el adaptador servido por vLLM, no con los GGUF publicados; el autor advierte que no han sido reevaluados con llama.cpp.
- La cuantizacion del base altera los resultados: Q8_0 es el valor por defecto recomendado; IQ4_NL y NVFP4 derivan mas del comportamiento aprendido.
- El adaptador esta especializado en tareas de agentes y terminal; su rendimiento en conversacion general, generacion creativa u otras tareas no esta documentado en la informacion.
- En Terminal-Bench 2.1 la mejora no se considera significativa (69,8% a 73,3%), por lo que el beneficio principal se concentra en SWE-bench Pro y en la reduccion de coste por tarea.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion; aplican los riesgos habituales de modelos generativos en tareas de codigo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de distribuirlo.
- La model card incluye un TODO sin verificar sobre la integracion con Hermes Agent v0.22.6 en una maquina limpia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- llama.cpp: https://github.com/ggml-org/llama.cpp
