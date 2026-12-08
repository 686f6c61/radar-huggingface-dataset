# huggingface-mic/HyperCLOVAX-SEED-Think-32B-mic

## Resumen

HyperCLOVAX-SEED-Think-32B-mic es un artefacto de prueba (test fixture) publicado por el usuario huggingface-mic, no un modelo utilizable. Se presenta como una version reducida ("slim") del modelo real naver-hyperclovax/HyperCLOVAX-SEED-Think-32B de Naver, con solo 9.777.408 parametros (9,8 M) frente a los 32B que sugiere el nombre. El repositorio esta etiquetado explicitamente como `test-artifact` para excluirlo de las busquedas de modelos candidatos.

Su proposito es servir como fixture de integracion para el framework Transformers: replica la arquitectura `HyperCLOVAXVisionV2ForConditionalGeneration` con una configuracion reducida (2 capas en el text tower) y pesos aleatorios con semilla 17, manteniendo los mismos nombres de tensores que el checkpoint real. Los ficheros de procesador, tokenizer y plantilla de chat se copian byte a byte del modelo original.

Es relevante unicamente en el contexto de desarrollo y testing de pipelines de Transformers que deban cubrir modelos vision-language de la familia HyperCLOVAX sin descargar los pesos completos. No debe emplearse para inferencia real, generacion de texto ni ninguna tarea productiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperCLOVAXVisionV2ForConditionalGeneration (vision-language, transformer) |
| Parametros totales | 9.777.408 (fixture reducido; el modelo base declara 32B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el repo incluye un fichero LICENSE copiado del modelo base) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El fixture reproduce la arquitectura del modelo base HyperCLOVAX-SEED-Think-32B, un modelo vision-language de la familia HyperCLOVAX de Naver, mediante la clase `HyperCLOVAXVisionV2ForConditionalGeneration`. La unica modificacion estructural es la reduccion del text tower a `num_hidden_layers: 2`, aplicando la regla generica de reduccion del script `sweep.py` del proyecto transformers-mic. Los nombres de tensores coinciden con los del checkpoint real.

No ha habido entrenamiento. Los pesos son aleatorios con semilla 17 y se aceptaron tras superar una puerta de sensibilidad a la entrada: cada perturbacion de las entradas del contrato desplazo los logits al menos 0,001 (el caso mas debil, `pixel_values:halve`, dio 0,0294). Se guardan en bfloat16, el dtype con el que carga el modelo original, y se verifico que la forward, la loss y los gradientes son finitos en float32, bfloat16 y float16. Los ficheros de procesador y tokenizer (`tokenizer.json`, `chat_template.jinja`, `processor_config.json`, `vocab.json`, `merges.txt`, etc.) se copiaron byte a byte desde `naver-hyperclovax/HyperCLOVAX-SEED-Think-32B`.

## Capacidades

- No es un modelo funcional: los pesos son aleatorios y no producen salidas con significado.
- Sirve como fixture de integracion para validar la carga, el forward, la loss y los gradientes de `HyperCLOVAXVisionV2ForConditionalGeneration` en Transformers.
- Permite verificar contratos de entrada/salida (inputs del procesador, formas de tensores, nombres de parametros) sin descargar los 32B del modelo real.
- Incluye la plantilla de chat y el tokenizer del modelo original, por lo que se puede testear el pipeline de tokenizacion y formateo de prompts.
- No soporta tool calling, agentes, razonamiento multilingue ni ninguna capacidad generativa real.
- No dispone de modo thinking operativo pese al sufijo "Think" del nombre, que hereda del modelo base.

## Casos de uso

- Testing de integracion en Transformers: cargar el fixture con `AutoModelForConditionalGeneration` y comprobar que la forward pasa sin errores en float32, bfloat16 y float16, validando la compatibilidad de la clase `HyperCLOVAXVisionV2ForConditionalGeneration`.
- Validacion de contratos de API: ejecutar el manifest `integration.json` para verificar que las entradas del procesador (texto e imagenes) producen las formas de tensor esperadas antes de migrar al checkpoint real.
- CI/CD de librerias: incluir el fixture en la suite de tests de una libreria que de soporte a modelos HyperCLOVAX, evitando descargar 32B de pesos en cada ejecucion.
- Desarrollo de tooling de tokenizacion: usar los ficheros de tokenizer y la plantilla de chat copiados del modelo original para testear formateo de prompts y `apply_chat_template`.
- Pruebas de gradientes y mixed precision: comprobar que el modelo es finito en float32, bfloat16 y float16 (forward, loss y gradientes) como regression test de kernels o de capas custom.
- Verificacion de sensibilidad a la entrada: reproducir la puerta de sensibilidad (perturbaciones de `pixel_values`, `input_ids`, etc.) para asegurar que un cambio en el codigo de integracion altera los logits de forma medible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un fixture con pesos aleatorios, cualquier metrica de calidad (MMLU, HumanEval, GSM8K) carece de sentido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bfloat16 (9,8 M de parametros, ~20 MB de pesos mas overhead de activaciones y procesador).
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida; tambien se puede ejecutar en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU con soporte de bfloat16 (Ampere o superior) o float32 sirve para las pruebas.
- Opciones de despliegue: Transformers (principal), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no es el proposito del artefacto.
- Latencia y throughput: no disponibles; al ser un fixture de 2 capas, la inferencia es practicamente instantanea pero sin valor funcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperCLOVAX-SEED-Think-32B-mic (este) | 9,8 M | no disponible | Fixture de test | no disponible | Hugging Face |
| naver-hyperclovax/HyperCLOVAX-SEED-Think-32B | 32B (declarado) | no disponible | Modelo vision-language real | no disponible | Hugging Face |
| Otros fixtures de transformers-mic | variable (reducidos) | no disponible | Testing de integracion | no disponible | Hugging Face |

La comparativa relevante es con el modelo base: el fixture replica su arquitectura y sus ficheros de procesador pero con 2 capas y pesos aleatorios, por lo que no es un sustituto funcional. Frente a otros fixtures del mismo proyecto, comparte el mismo enfoque de reduccion generica y puerta de sensibilidad.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y las salidas no tienen significado. No debe desplegarse en produccion ni usarse para generar contenido.
- El nombre incluye "32B" pero el checkpoint real tiene 9,8 M de parametros; no confundir con el modelo base de Naver.
- La licencia no esta declarada en los metadatos del repo; el fichero LICENSE copiado del modelo base puede imponer restricciones que deben revisarse antes de cualquier uso.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque el modelo no ha sido entrenado.
- El repositorio esta etiquetado como `test-artifact` y excluido de busquedas de modelos candidatos; no debe tratarse como un checkpoint de referencia.
- El tamano del repo figura como 0.0 GB, lo que puede indicar que los pesos no estan realmente accesibles o que el conteo es impreciso; conviene verificar la descarga antes de usarlo en CI.
- No se dispone de datos de benchmarks, contexto, idiomas ni cuantizaciones; cualquier decision basada en estos campos debe posponerse hasta consultar el modelo base.

## Enlaces

- Repositorio del fixture: https://huggingface.co/huggingface-mic/HyperCLOVAX-SEED-Think-32B-mic
- Modelo base: https://huggingface.co/naver-hyperclovax/HyperCLOVAX-SEED-Think-32B
- Explicacion del proceso de reduccion: https://huggingface-mic-mic-coverage.static.hf.space/shrink/HyperCLOVAX-SEED-Think-32B-mic.html
- Script de reduccion (sweep.py): https://github.com/huggingface/transformers-mic/blob/main/experiments/sweep.py
- Script de construccion de fixtures: https://github.com/huggingface/transformers-mic/blob/main/example/build_fixtures.py
