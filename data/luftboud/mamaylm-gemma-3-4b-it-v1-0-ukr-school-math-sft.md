# luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft

## Resumen

MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft es un ajuste fino supervisado (SFT) con LoRA, fusionado en los pesos base, del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0. Lo desarrolla el usuario luftboud en el marco de un trabajo academico de la UCU AI 2026 titulado "Ukrainian School Math with Small LLMs". El objetivo es resolver problemas de matematicas escolares ucranianas de quinto grado con un modelo pequeno, mediante destilacion de soluciones generadas por un modelo profesor de mayor tamano.

El modelo parte de la arquitectura Gemma 3 de 4.300 millones de parametros, con capacidades de imagen-texto-a-texto heredadas del modelo base, y se especializa en razonamiento matematico de respuesta numerica unica en ucraniano. La relevancia practica esta en demostrar que un modelo de 4B, con datos sinteticos dirigidos a habilidades debiles y votacion por mayoria sobre multiples muestras, puede alcanzar precision casi perfecta en un dominio acotado.

El ajuste se realizo sobre 4040 registros SFT (2211 reales mas variantes sinteticas) y se evalua sobre una particion fija de 400 problemas de validacion. Es un modelo de nicho, con 30 descargas y sin likes en el momento de la consulta, orientado a investigacion educativa mas que a produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con adaptadores LoRA fusionados |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max length 1216) |
| Tipos de cuantizacion | no disponible (pesos en bf16/safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,6 GB |
| Modalidad | imagen-texto-a-texto (heredada del modelo base) |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Gemma 3 de 4B, un transformer decoder-only con capacidad multimodal de imagen-texto-a-texto. Sobre el se aplico un LoRA con r=16, alpha=32 y dropout de 0,05 en las proyecciones de atencion y MLP del modelo de lenguaje, entrenado durante 2 epocas con tasa de aprendizaje 0,0001, schedule coseno, batch efectivo de 16, longitud maxima de 1216 tokens, precision bf16 y calculo de perdida solo sobre la completion. Posteriormente el adaptador se fusiono en los pesos base.

Los datos de entrenamiento combinan el split de entrenamiento de la competicion (sin los problemas de validacion) con variantes sinteticas de los problemas mas debiles en cinco habilidades: U-MASS, F-REDUCE, N-ROUND, N-DIVTEST y D-MUL10. Las soluciones fueron generadas por el profesor Qwen/Qwen3-8B-FP8 con el modo de razonamiento desactivado, usando los mismos prompts que el alumno en inferencia, y solo se conservaron aquellas cuya respuesta coincide con la respuesta dorada (en soluciones de codigo, el codigo ejecutado debe devolverla). El conjunto final son 4040 registros SFT (2211 sin sinteticos). En inferencia se emplean las estrategias cot_ref y pot_ref (cadena de pensamiento y programa de pensamiento), con 8 muestras por estrategia a temperatura mayor que cero y votacion por mayoria sobre todas las respuestas, ejecutando las respuestas de codigo en un sandbox.

## Capacidades

- Generacion de texto conversacional en ucraniano.
- Razonamiento matematico sobre problemas escolares de quinto grado con respuesta numerica unica.
- Resolucion mediante cadena de pensamiento (CoT) y programa de pensamiento (PoT), con generacion de codigo ejecutable.
- Votacion por mayoria sobre multiples muestras para consolidar la respuesta.
- Capacidad multimodal de imagen-texto-a-texto heredada del modelo base (no validada especificamente para este ajuste).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el flujo CoT/PoT con votacion es el unico mecanismo multi-paso descrito.
- Capacidades multilingues: limitadas al ucraniano segun la model card.

## Casos de uso

- Evaluacion educativa automatizada: el modelo puede corregir respuestas de problemas de matematicas de quinto grado comparando la respuesta canonica, aprovechando su precision reportada del 100% en la particion de validacion fija.
- Tutoria de matematicas en ucraniano: puede generar explicaciones paso a paso (CoT) de problemas escolares, adecuado por su entrenamiento especifico en el curriculo de quinto grado.
- Generacion de conjuntos de datos sinteticos: sirve como generador de variantes de problemas con nuevos numeros para aumentar datos de entrenamiento de otros modelos pequenos.
- Investigacion en destilacion: util como caso de estudio de destilacion desde un profesor de 8B a un alumno de 4B con filtrado por respuesta dorada.
- Verificacion de soluciones mediante codigo: el flujo PoT permite generar y ejecutar codigo en sandbox para validar resultados numericos en pipelines de evaluacion.
- Prototipado de asistentes educativos de bajo coste: al ser un modelo de 4B, puede desplegarse en infraestructura modesta para experimentos de tutoria en ucraniano.
- Benchmarking de habilidades matematicas: las cinco habilidades sinteticas (U-MASS, F-REDUCE, N-ROUND, N-DIVTEST, D-MUL10) permiten medir progreso en subcompetencias concretas.

## Benchmarks y rendimiento

Precision (coincidencia exacta de la respuesta canonica) sobre la particion fija de validacion de 400 problemas y sobre problemas sinteticos reservados:

| Modelo | Validacion (400) | Holdout sintetico |
|---|---|---|
| mamay (base) | 0,9850 | 0,9450 |
| mamay-sft-synth (este modelo) | 1,0000 | 1,0000 |
| mamay-sft (sin sinteticos) | 0,9975 | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para despliegue con throughput; RTX 4090 (24 GB) para inferencia comoda en bf16.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 16 GB con cuantizacion a 8 bits; en 12 GB requeriria cuantizacion a 4-8 bits no publicada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp tras conversion a GGUF.
- Latencia y throughput: no disponibles. El flujo de inferencia descrito (8 muestras por estrategia y votacion por mayoria) multiplica por 8 el coste computacional por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MamayLM-Gemma-3-4B-IT-ukr-school-math-sft) | 4,3B | no disponible | Matematicas escolares ucranianas (SFT + destilacion) | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4,3B | no disponible | Modelo base instructivo en ucraniano | gemma | Hugging Face |
| Qwen/Qwen3-8B-FP8 | 8B | no disponible | Profesor generalista usado para destilar soluciones | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para problemas escolares ucranianos cortos con una unica respuesta numerica; fuera de ese dominio su rendimiento no esta garantizado.
- Las respuestas pueden seguir siendo erroneas; la model card lo advierte explicitamente.
- Las soluciones de codigo deben ejecutarse en un sandbox por motivos de seguridad.
- El idioma soportado es solo ucraniano; no se documenta capacidad multilingue.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de produccion.
- La precision reportada del 100% se obtiene con votacion por mayoria sobre 8 muestras por estrategia y filtrado por respuesta dorada en entrenamiento, lo que puede inflar el resultado respecto a un uso de una sola muestra.
- El modelo tiene 30 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del conjunto de validacion.
- La capacidad multimodal heredada del modelo base no ha sido validada para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B-FP8
- Repositorio del trabajo (referenciado como homework repository, sin URL en la informacion): no disponible
- Paper o blog del ajuste: no disponible
