# danish-foundation-models/DFM-Mimir-v1.8-Mini

## Resumen

DFM-Mimir-v1.8-Mini es un modelo de generacion de texto desarrollado por Danish Foundation Models (DFM), un proyecto centrado en modelos de lenguaje para lenguas danesas y nordicas. Se trata de la version "Mini" de la familia Mimir, con 703.595.520 parametros totales (aproximadamente 700 millones) exportados como pesos de inferencia en BF16. El modelo emplea una arquitectura HRM-Text (hierarchical recurrent model para texto) con objetivo PrefixLM, una aproximacion distinta al transformer decoder convencional que combina computacion recurrente jerarquica con atencion bidireccional parcial sobre el prefijo.

El checkpoint publicado corresponde a la epoca 3 final con EMA en el paso 1.538.766, entrenado sobre la mezcla de datos DFM15 (MTC v1.8), que combina fuentes publicas con material danes respaldado por acuerdos (DBC/Lex.dk). El modelo usa el tokenizer completo de Gemma con una vocabulario de 262.144 tokens y una longitud de contexto por defecto de 4.096 tokens, ampliable a 8.192 en la configuracion de evaluacion.

Su relevancia radica en dos aspectos: por un lado, es un modelo pequeno (sub-1B) con licencia Apache-2.0 y capacidades multilingues declaradas en 50 idiomas; por otro, su arquitectura HRM exige un runtime especifico (Transformers 5.17.0 y vLLM 0.31.0 con soporte HRM), lo que lo convierte en un caso de interes para investigadores que exploran alternativas a los transformers clasicos. No obstante, la ausencia de un loader automatico de codigo remoto y la dependencia de un runtime modificado limitan su adopcion fuera de entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-Text (hierarchical recurrent model para texto) con objetivo PrefixLM; configuracion H=2, L=3 |
| Parametros totales | 703.595.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por defecto; 8.192 en configuracion de evaluacion (via override de `max_position_embeddings`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | multilingue; el agregado de evaluacion cubre 50 idiomas (incluye ingles y danes, entre otros) |
| Licencia | Apache-2.0 (pesos); el tokenizer conserva terminos upstream independientes |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura HRM-Text se aparta del transformer decoder estandar: utiliza computacion recurrente jerarquica con dos niveles (H=2) y tres capas (L=3), junto con un objetivo PrefixLM que permite atencion bidireccional sobre el prefijo y causal sobre la continuacion. El vocabulario es de 262.144 tokens, correspondiente al tokenizer completo de Gemma, con renderizado nativo de chat y modo "thinking" desactivado. La version Mini no emplea el tokenizer experimental de 65.536 tokens que existe en otras variantes de la familia.

El entrenamiento se realizo sobre la mezcla DFM15 (MTC v1.8), que combina fuentes publicas con material danes respaldado por acuerdos (DBC/Lex.dk); segun la model card, las descargas publicas por si solas no permiten reconstruir ese material. El checkpoint publicado es el EMA de la epoca 3 final en el paso 1.538.766 (la documentacion historica planificaba el paso 1.538.769). No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. La evaluacion se realizo con Transformers 5.17.0 y vLLM 0.31.0 con soporte HRM especifico, y la model card advierte explicitamente que una instalacion sin modificar no debe asumirse compatible.

## Capacidades

- Generacion de texto conversacional y completado de texto con objetivo PrefixLM.
- Razonamiento basico y respuesta a preguntas (evaluado en BoolQ y PIQA-da).
- Razonamiento aritmetico de varios pasos (evaluado en GSM8K con 69,30% de exactitud).
- Generacion de codigo (evaluado en HumanEval con 31,10% de tasa de paso de tests).
- Capacidades multilingues: el agregado de evaluacion del proyecto cubre 50 idiomas con 396 metricas registradas.
- Soporte de plantilla de chat nativa (chat_template.jinja) con parametro `enable_thinking` configurable; por defecto desactivado.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de vision ni audio.
- No se documenta modo de razonamiento extendido (thinking) activo; la model card indica "thinking disabled".

## Casos de uso

- Procesamiento de texto en danes y lenguas nordicas: el modelo forma parte de un proyecto especificamente orientado a estas lenguas y su mezcla de entrenamiento incluye material danes respaldado por acuerdos, lo que lo hace adecuado para tareas de generacion y comprension en ese dominio.
- Clasificacion y respuesta a preguntas en contexto corto: con 4.096 tokens de contexto por defecto, encaja en tareas de QA extractiva, clasificacion de textos y resumen de documentos breves, donde el coste computacional de un modelo sub-1B es ventajoso.
- Experimentacion en arquitecturas alternativas: investigadores que estudien modelos recurrentes jerarquicos o el objetivo PrefixLM pueden usar este checkpoint como referencia reproducible con pesos abiertos y licencia permisiva.
- Generacion de codigo en entornos con recursos limitados: con un 31,10% en HumanEval, puede emplearse para autocompletado o generacion de fragmentos en herramientas internas donde no se requiera precision alta y se priorice el coste.
- Evaluacion comparativa multilingue: el archivo de evaluacion por checkpoint (32 de 33 pasos publicados) permite analizar la evolucion del rendimiento a lo largo del entrenamiento, util para estudios de dinamica de entrenamiento.
- Despliegue en infraestructura propia con vLLM: la model card proporciona un comando de servidor OpenAI-compatible, lo que permite integrar el modelo en pipelines existentes que consuman esa API, siempre que se instale el runtime HRM.
- Educacion y docencia: al ser un modelo pequeno, abierto y con pesos BF16, sirve para ilustrar el funcionamiento de arquitecturas no estandar en cursos o talleres.

## Benchmarks y rendimiento

| Modelo y checkpoint | BoolQ | Winogrande | GSM8K | HumanEval | GEC-DaLA | PIQA-da |
|---|---:|---:|---:|---:|---:|---:|
| DFM-Mimir-v1.8-Mini · 1.538.766 | 78,72 | 57,14 | 69,30 | 31,10 | 0,00 | 81,48 |
| Qwen 3.5 9B | 89,30 | 75,14 | 95,53 | 87,80 | 51,95 | 62,04 |
| Gemma 4 E2B | 64,11 | 54,62 | 88,32 | 73,78 | 36,91 | 46,30 |

Las puntuaciones son porcentajes. BoolQ, Winogrande, GSM8K y PIQA-da usan exactitud; HumanEval usa tasa de paso de tests de codigo; GEC-DaLA usa coincidencia exacta. Las referencias externas son ejecuciones registradas de HRM-test; Gemma se evalua en configuracion sin thinking. La model card advierte que los protocolos de prompting, numero de ejemplos (shots), presupuestos de decodificacion y ejemplos evaluados pueden diferir entre ejecuciones, por lo que deben interpretarse como comparaciones descriptivas y no como afirmaciones de significancia estadistica. El agregado integrado de entrenamiento sobre 50 idiomas y 396 metricas otorga 66,0075 al checkpoint final de la epoca 3 frente a 65,7407 en el paso 1.500.000; excluyendo ingles y danes, las cifras son 66,3236 y 66,0426 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 703,6 millones de parametros en BF16, los pesos ocupan aproximadamente 1,4 GB; el consumo total depende del contexto y la concurrencia. La model card no publica cifras de VRAM.
- GPU recomendadas: no especificadas en la informacion disponible. El comando de ejemplo usa `--tensor-parallel-size 1` y `--gpu-memory-utilization 0.95`, lo que sugiere que cabe en una sola GPU, pero no se indica el modelo concreto.
- Cabe en GPU de consumo: por tamano de pesos (sub-2 GB en BF16) es plausible en GPUs consumer con suficiente VRAM, aunque la model card no lo confirma y la dependencia del runtime HRM puede imponer requisitos adicionales.
- Opciones de despliegue: vLLM 0.31.0 con soporte HRM especifico (comando de servidor OpenAI-compatible documentado); Transformers 5.17.0 con runtime HRM. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El comando de ejemplo configura `--max-num-seqs 64`, `--max-num-batched-tokens 8192` y `--enforce-eager`, lo que desactiva optimizaciones de grafo y puede afectar al rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| DFM-Mimir-v1.8-Mini | 703,6 M | 4.096 (8.192 en evaluacion) | 69,30 | 31,10 | Apache-2.0 | Hugging Face, requiere runtime HRM |
| Qwen 3.5 9B | 9 B (aprox.) | no disponible | 95,53 | 87,80 | no disponible | Hugging Face |
| Gemma 4 E2B | no disponible | no disponible | 88,32 | 73,78 | no disponible | Hugging Face |

La comparativa debe leerse con cautela: los tres modelos difieren en orden de magnitud de parametros (el Mini tiene aproximadamente 13 veces menos que Qwen 3.5 9B) y los protocolos de evaluacion no son identicos. El Mini supera a Gemma 4 E2B en BoolQ y PIQA-da, pero queda por debajo en GSM8K, HumanEval y GEC-DaLA. Frente a Qwen 3.5 9B, el rendimiento es inferior en todas las tareas reportadas salvo PIQA-da. No se dispone de datos de modelos comparables de tamano similar (sub-1B) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte que el modelo puede producir respuestas incorrectas o no respaldadas; la cobertura de benchmarks no garantiza capacidad general en todas las tareas o idiomas.
- El resultado de 0,00 en GEC-DaLA (correccion gramatical en danes) sugiere una limitacion severa en esa tarea especifica, muy por debajo de los modelos de referencia.
- Requiere un runtime HRM-aware con soporte PrefixLM (Transformers 5.17.0 y vLLM 0.31.0 con soporte especifico); no se proporciona loader automatico de codigo remoto y no debe asumirse que una instalacion sin modificar funcione.
- El contexto por defecto es de 4.096 tokens; el modo de 8.192 requiere un override explicito de `max_position_embeddings` y no cambia el valor exportado.
- Debe preservarse `fix_mistral_regex=false`; activar la reparacion por regex altera la tokenizacion respecto al entrenamiento y a las evaluaciones reportadas.
- La licencia Apache-2.0 cubre los pesos, pero el tokenizer (Gemma) conserva sus terminos upstream, que son relevantes de forma independiente.
- El material de entrenamiento danes respaldado por acuerdos (DBC/Lex.dk) no es reconstruible solo con descargas publicas, lo que limita la reproducibilidad completa del entrenamiento.
- Las comparaciones de checkpoints y los agregados multilingues son diferencias descriptivas, no afirmaciones de significancia estadistica.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- El tamano del repositorio (418,1 GB) es desproporcionado respecto al tamano de los pesos, probablemente por artefactos de evaluacion y checkpoints historicos; conviene revisar que archivos se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8-Mini
- Repositorio HRM-Text: https://github.com/schneiderkamplab/HRM-Text
- Repositorio Mimir (runtime HRM): https://github.com/schneiderkamplab/Mimir
- Resultados por checkpoint: checkpoint-evaluations/index.md (dentro del repositorio del modelo)
- CSV de resultados por checkpoint: checkpoint-evaluations/index.csv (dentro del repositorio del modelo)
- Resultados por tarea y fuentes: checkpoint-evaluations/comparison.csv (dentro del repositorio del modelo)
- Protocolos de referencia (baseline): https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5/blob/521b40b36a79918014544b970d4c2669ff1530eb/README.md#protocol-and-interpretation
