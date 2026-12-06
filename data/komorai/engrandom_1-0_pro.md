# KomorAI/EngRandom_1.0_Pro

## Resumen

EngRandom_1.0_Pro es un modelo de lenguaje experimental de tipo GPT-2 desarrollado por KomorAI y publicado en Hugging Face. Se trata de un modelo extremadamente pequeno, entrenado desde cero con un vocabulario propio, cuyo objetivo declarado es el aprendizaje y la experimentacion, no la produccion. Con 163.008 parametros totales, 2 capas y 64 dimensiones de embedding, es varios ordenes de magnitud inferior a cualquier modelo de lenguaje utilizable en tareas reales.

El modelo emplea una arquitectura transformer decoder-only basica (GPT-2) con una longitud de contexto de solo 64 tokens y un vocabulario cerrado definido manualmente por el autor. Fue entrenado mediante un script en Google Colab, lo que confirma su caracter de juguete (toy model) y su orientacion didactica. Los idiomas declarados son polaco e ingles, aunque el vocabulario listado contiene mayoritariamente palabras en ingles.

Su relevancia practica es nula para aplicaciones de produccion; su interes es exclusivamente educativo, como ejemplo minimo de pipeline de entrenamiento de un modelo de lenguaje desde cero. No dispone de datos de benchmarks publicados ni de capacidades funcionales mas alla de la generacion de texto de muy baja calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 163.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica en su configuracion mas reducida: 2 capas de transformer, 64 dimensiones de modelo y una ventana de contexto de 64 tokens. El vocabulario es cerrado y fue definido manualmente por el autor, compuesto por una lista de palabras sueltas en su mayoria inglesas, sin que se documente el criterio de seleccion ni el tamano exacto del vocabulario.

Segun la model card, el entrenamiento se realizo desde cero mediante un script ejecutado en Google Colab. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. Toda la informacion disponible apunta a un experimento minimo de aprendizaje.

## Capacidades

- Generacion de texto a nivel de juguete, limitada a secuencias de como maximo 64 tokens.
- Vocabulario cerrado y muy restringido, sin capacidad de generalizacion lexica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: declaradas pl y en, pero sin evidencia de calidad en ninguno de los dos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Docencia y aprendizaje: sirve como ejemplo minimo y reproducible de como entrenar un GPT-2 desde cero, util en cursos introductorios de NLP para ilustrar el pipeline completo (tokenizacion, definicion de vocabulario, entrenamiento y generacion).
- Experimentacion con tokenizadores: permite probar como afecta un vocabulario cerrado y definido a mano al comportamiento de un modelo, comparandolo con tokenizadores BPE estandar.
- Pruebas de infraestructura de despliegue: al ocupar practicamente cero recursos, puede usarse para validar pipelines de inferencia (carga de safetensors, servidores de generacion) antes de pasar a modelos reales.
- Reproducibilidad de scripts en Colab: el modelo y su proceso de creacion documentan un flujo de trabajo reproducible para entornos con recursos limitados.
- Demostraciones de limitaciones de modelos pequenos: util para ilustrar de forma tangible por que los modelos de juguete no son aptos para produccion.
- Pruebas de integracion con la libreria transformers: sirve como caso de prueba ligero para verificar carga de modelos GPT-2 personalizados y configuraciones no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en cualquier precision; el modelo cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (carga directa de safetensors), llama.cpp u Ollama solo si se convierte previamente a GGUF (no documentado); vLLM y TGI no estan pensados para modelos de este tamano.
- Latencia y throughput: no disponibles como datos publicados; por el tamano del modelo, la latencia seria practicamente instantanea en cualquier hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EngRandom_1.0_Pro (KomorAI) | 163.008 | 64 tokens | MIT | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face |
| DistilGPT-2 (Hugging Face) | 82 M | 1.024 tokens | Apache 2.0 | Hugging Face |
| Modelos de juguete tipo nanoGPT | variable (tipicamente < 1 M) | variable | MIT | Repositorios de codigo |

La comparativa con GPT-2 small o DistilGPT-2 es solo orientativa: EngRandom_1.0_Pro es aproximadamente 500 veces menor en parametros y 16 veces menor en contexto, por lo que no es funcionalmente comparable a ninguno de ellos.

## Limitaciones y advertencias

- Modelo de juguete sin utilidad practica: no debe emplearse en produccion ni en tareas que requieran coherencia, conocimiento factual o razonamiento.
- Contexto de solo 64 tokens, insuficiente para practicamente cualquier caso de uso real.
- Vocabulario cerrado y minusculo que impide generar texto fuera de ese conjunto de palabras.
- Riesgo de alucinacion total: el modelo no tiene conocimiento del mundo y generara secuencias sin sentido.
- Sesgos conocidos: no documentados, pero el vocabulario incluye terminos potencialmente ofensivos o inapropiados, lo que puede producir salidas problemáticas.
- Idiomas declarados (pl, en) sin evidencia de calidad; el vocabulario es mayoritariamente ingles.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para ello por sus limitaciones tecnicas.
- Sin datos de entrenamiento documentados, lo que impide auditar sesgos o procedencia de datos.
- No se recomienda su integracion en pipelines de agentes, RAG o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/KomorAI/EngRandom_1.0_Pro
