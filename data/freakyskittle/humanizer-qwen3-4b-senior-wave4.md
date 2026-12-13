# freakyskittle/Humanizer-Qwen3-4B-Senior-Wave4

## Resumen

Humanizer-Qwen3-4B-Senior-Wave4 es un ajuste fino experimental del modelo Qwen3-4B de Alibaba, publicado por el usuario freakyskittle en Hugging Face. Se presenta como un modelo independiente en FP16, sin adaptador, pensado para redactar ensayos argumentativos en ingles a partir de notas, evidencia verificada y una audiencia objetivo. No es un modelo de proposito general: es una adaptacion cerrada y de investigacion, orientada a una unica tarea de generacion de texto de tipo ensayo academico.

Tecnicamente parte de la revision `1cfa9a7208912126459214e8b04321603b3df60c` de Qwen3-4B, un transformer denso de aproximadamente 4.022 millones de parametros. El ajuste se realizo mediante LoRA sobre las capas de atencion (rango 16, alpha 32) y despues se fusiono en pesos completos. El entrenamiento fue muy corto: dos epocas, 36 pasos de optimizador y un limite de 2.048 tokens por muestra, lo que da una idea del alcance real del modelo.

Su relevancia es limitada y acotada. Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada en el repositorio y con un aviso explicito del autor para mantenerlo privado hasta revisar los derechos de los datasets empleados. Es util como caso de estudio de ajuste fino de bajo coste sobre Qwen3-4B, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B), ajuste fino con LoRA fusionado en atencion |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (entrenamiento limitado a 2.048 tokens por muestra) |
| Tipos de cuantizacion | pesos en FP16; se reporta un smoke test en Q8 con backend Vulkan |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible en el repositorio; el autor indica que la licencia Apache 2.0 del modelo base cubre el upstream |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3-4B. El ajuste se aplico como LoRA en las capas de atencion con rango 16 y alpha 32, y el resultado se distribuye como pesos completos en FP16 cargables con `AutoModelForCausalLM` y `AutoTokenizer`, sin necesidad de adaptador. El entrenamiento duro dos epocas, 36 pasos de optimizador, con una tasa de aprendizaje maxima de 0,00005 y un limite de 2.048 tokens por muestra.

El corpus de entrenamiento es muy reducido: 70 ensayos de grado 12, 57 procedentes de ELLIPSE y 13 de PERSUADE 2.0. Los textos se revisaron con Qwen3-4B y se filtraron por similitud y preservacion de cifras; son objetivos editados, no originales. La evaluacion se hizo sobre 23 ensayos ELLIPSE de tres temas reservados, con una perdida que bajo de 3,556 antes del entrenamiento a 2,572 en el paso 36. El propio autor advierte que esta muestra tan pequena no certifica nivel de lectura ni fiabilidad factual. No se distribuyen los ensayos de entrenamiento ni los estados del optimizador.

## Capacidades

- Generacion de texto en ingles orientada a ensayos argumentativos a partir de notas, evidencia y una audiencia definida.
- Redaccion por secciones con control de longitud objetivo, segun las instrucciones del autor.
- Uso del chat template de Qwen con `enable_thinking=False` (etiquetas think desactivadas).
- Carga directa como modelo causal estandar de transformers, compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue no disponible: solo se declara ingles.
- No se documenta modo thinking activo ni capacidades especiales adicionales.

## Casos de uso

- Borrador de ensayos academicos en ingles: el modelo toma notas y evidencia verificada y produce un borrador seccion a seccion, adecuado para estudiantes que necesitan una primera version estructurada antes de revisar.
- Generacion de material de practica para docentes de escritura: permite crear ensayos de ejemplo sobre temas concretos para usar como modelos en clase, revisando siempre transiciones y cifras.
- Investigacion sobre ajuste fino de bajo coste: sirve como referencia reproducible de que se obtiene con 36 pasos de LoRA sobre Qwen3-4B y un corpus de 70 ensayos.
- Estudio de fidelidad y copia de prompt: el comportamiento documentado (repeticion de material, copia de ejemplos del prompt) lo hace util para analizar fallos tipicos de modelos pequenos ajustados con pocos datos.
- Prototipado de asistentes de redaccion en entornos cerrados: al ser un modelo de 4B en FP16, cabe en una GPU de gama alta y permite experimentar con plantillas de ensayo sin depender de APIs externas.
- Evaluacion de tecnicas de filtrado de datos: el pipeline de revision con Qwen3-4B y filtrado por similitud y preservacion de numeros puede reutilizarse como caso de estudio metodologico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de evaluacion sobre 23 ensayos ELLIPSE: 3,556 antes del entrenamiento y 2,572 en el paso 36, sobre tres temas reservados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 8 GB solo para pesos, mas overhead de activaciones y cache KV; el repo ocupa 8,1 GB.
- Cuantizacion: se reporta un smoke test en Q8 con backend Vulkan, lo que sugiere viabilidad en GPUs de consumo con cuantizacion.
- GPU recomendadas: A100 o H100 para FP16 sin compromisos; RTX 4090 (24 GB) para FP16 con contexto moderado; GPUs de 8-12 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB en FP16 y en tarjetas de 8-12 GB con cuantizacion (Q8 o inferior).
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, text-generation-inference y endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizer-Qwen3-4B-Senior-Wave4 | 4,02B | no disponible | Ensayos en ingles, ajuste LoRA | no disponible | Publico, 0 descargas |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible en la informacion | Proposito general | Apache 2.0 (upstream) | Ampliamente disponible |
| Humanizer-Qwen3-4B-Senior-Wave4-LoRA | no disponible | no disponible | Mismo ajuste como adaptador LoRA | no disponible | Publico, enlazado por el autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor advierte que el modelo puede repetir material, copiar ejemplos del prompt e inventar detalles de apoyo.
- En un smoke test en Q8 con Vulkan cambio una hora de cierre de 9 PM a 8 PM; en otra ejecucion conservo la hora pero copio la entrada. Toda cifra debe verificarse.
- Corpus de entrenamiento muy pequeno (70 ensayos) y evaluacion de solo 23 ensayos: no certifica nivel de lectura ni fiabilidad factual.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Licencia no disponible en el repositorio; el autor pide mantenerlo privado para investigacion hasta revisar los derechos de los datasets ELLIPSE y PERSUADE 2.0.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines de automatizacion complejos.
- Riesgo de sesgo no evaluado: no hay informacion sobre sesgos demograficos, culturales o de otro tipo.
- Uso comercial desaconsejado por la incertidumbre de licencia y de derechos de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakyskittle/Humanizer-Qwen3-4B-Senior-Wave4
- Version LoRA: https://huggingface.co/freakyskittle/Humanizer-Qwen3-4B-Senior-Wave4-LoRA
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Corpus ELLIPSE: https://github.com/scrosseye/ELLIPSE-Corpus
- Dataset PERSUADE 2.0: https://huggingface.co/datasets/nlpatunt/D_persuade_2
