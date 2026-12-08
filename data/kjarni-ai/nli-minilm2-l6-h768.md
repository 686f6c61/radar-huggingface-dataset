# kjarni-ai/nli-MiniLM2-L6-H768

## Resumen

nli-MiniLM2-L6-H768 es un cross-encoder de la familia MiniLMv2, destilado de RoBERTa-large y entrenado por el equipo de sentence-transformers sobre los corpus SNLI y MultiNLI para la tarea de inferencia de lenguaje natural (NLI). El modelo recibe un par de frases y devuelve una puntuacion de tres vias: implicacion (entailment), contradiccion o neutralidad. Esa capacidad es la que habilita la clasificacion zero-shot: cada etiqueta candidata se convierte en una hipotesis ("This example is shipping.") y el modelo estima si el texto la implica.

El repositorio `kjarni-ai/nli-MiniLM2-L6-H768` no modifica el modelo original: los pesos safetensors, la configuracion y el tokenizador son identicos byte a byte a los de `cross-encoder/nli-MiniLM2-L6-H768` en la revision `b95119ce93d3e065de6214e38cd4a97b0f2f2c6d`. Lo que aporta es un empaquetado para que el modelo se ejecute localmente desde la libreria nativa Kjarni, sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor. Se invoca como `minilm-zeroshot` desde CLI, Rust, Python, C#, C++ y Go.

Con 82,1 millones de parametros y un peso de unos 330 MB, es un modelo pequeno pensado para clasificacion de texto en ingles con baja latencia y despliegue offline. Resulta relevante para equipos que quieren incorporar clasificacion zero-shot en produccion sin arrastrar una pila de ML completa, a costa de limitarse al ingles y a tareas de clasificacion, sin generacion libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder MiniLMv2 (6 capas, dimension oculta 768), destilado de RoBERTa-large |
| Parametros totales | 82.121.221 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repo distribuye pesos safetensors sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (se omiten las copias ONNX y OpenVINO del original) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLMv2, una familia de transformers compactos obtenidos por destilacion. En concreto, se destila de RoBERTa-large y consta de 6 capas con dimension oculta de 768. A diferencia de un bi-encoder, que codifica cada frase por separado, el cross-encoder procesa el par (premisa, hipotesis) de forma conjunta con atencion cruzada, lo que le permite capturar interacciones finas entre ambas frases a cambio de no poder precomputar embeddings.

El entrenamiento lo realizo el equipo de sentence-transformers sobre SNLI y MultiNLI, los dos corpus de referencia para NLI en ingles, con la cabeza de clasificacion de tres clases (entailment, contradiction, neutral). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; se trata de un modelo de clasificacion supervisada, no de un modelo generativo alineado. La innovacion practica de este repositorio no esta en el modelo, sino en el empaquetado: ejecucion nativa desde una unica libreria con bindings en seis lenguajes, y equivalencia numerica con el pipeline de transformers (las puntuaciones coinciden hasta cuatro decimales).

## Capacidades

- Clasificacion zero-shot de texto en ingles: el usuario define las etiquetas en tiempo de ejecucion, sin reentrenamiento.
- Inferencia de lenguaje natural de tres vias (implicacion, contradiccion, neutralidad) como tarea subyacente.
- Clasificacion multi-etiqueta opcional (`--multi-label`, `multi_label=True`), evaluando cada etiqueta de forma independiente para textos que abordan varios temas.
- Plantillas de hipotesis personalizables (`--hypothesis`), por ejemplo "This review is about {}.".
- Puntuaciones normalizadas que suman uno en modo mono-etiqueta.
- Ejecucion totalmente offline y local, sin servidor ni runtime de Python.
- API en CLI, Rust, Python, C#, C++ (C++23) y Go.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Triaje de tickets de soporte: clasificar mensajes de clientes en categorias como envio, tallaje, precio o calidad con una sola llamada, usando `--labels` sin entrenar un modelo especifico. La salida incluye la etiqueta ganadora y su probabilidad, lo que permite enrutar automaticamente.
- Moderacion de contenido ligera: definir etiquetas como spam, ofensivo, legal o dudoso y aplicar el clasificador en un paso previo a la revision humana, ejecutandolo en el mismo proceso que el backend en Rust o Go.
- Etiquetado de resenas de producto: clasificar opiniones por aspecto (envio, calidad, atencion) con modo multi-etiqueta, ya que una misma resena suele tratar varios temas.
- Enrutamiento de correo entrante: asignar departamentos (facturacion, soporte tecnico, ventas) a partir de la plantilla de hipotesis personalizada, sin mantener un modelo por categoria.
- Clasificacion en entornos sin conectividad: el modelo se descarga en el primer uso y luego funciona offline, lo que encaja en despliegues en edge, plantas industriales o entornos con requisitos de soberania de datos.
- Preetiquetado para anotacion humana: generar etiquetas iniciales sobre grandes volumenes de texto en ingles antes de la revision manual, reduciendo el coste de anotacion.
- Integracion en pipelines nativos: al exponerse desde C++ y Go, puede embeberse en servicios existentes sin anadir una capa Python, manteniendo la latencia baja en clasificacion de alto volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `cross-encoder/nli-MiniLM2-L6-H768` para datos de evaluacion, pero no incluye cifras concretas. La unica referencia cuantitativa es la equivalencia funcional: las puntuaciones de Kjarni coinciden con el pipeline `zero-shot-classification` de transformers hasta cuatro decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa unos 330 MB en safetensors; en FP32 ocupa aproximadamente 330 MB de memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con latencia baja por su tamano (6 capas, 82 M de parametros); cualquier GPU moderna (RTX 3060 en adelante, A100, H100) acelera el throughput pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM libre, e incluso en GPUs integradas.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Rust, Python via `pip install kjarni`, C#, C++, Go). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/nli-MiniLM2-L6-H768 | 82,1 M | no disponible | Clasificacion zero-shot / NLI | apache-2.0 | Hugging Face + runtime Kjarni |
| cross-encoder/nli-MiniLM2-L6-H768 | 82,1 M (pesos identicos) | no disponible | Clasificacion zero-shot / NLI | apache-2.0 | Hugging Face, requiere transformers/PyTorch |
| cross-encoder/nli-deberta-v3-base | no disponible en la informacion | no disponible | Clasificacion zero-shot / NLI | no disponible en la informacion | Hugging Face |
| facebook/bart-large-mnli | no disponible en la informacion | no disponible | Clasificacion zero-shot / NLI | no disponible en la informacion | Hugging Face |

La diferencia frente al modelo original de sentence-transformers es exclusivamente de empaquetado: mismos pesos, distinto runtime (nativo y sin Python en el caso de Kjarni). Las alternativas de mayor tamano como DeBERTa-v3 o BART-large ofrecen presumiblemente mayor precision a costa de mas parametros y latencia, pero no se dispone de cifras en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Es un modelo de clasificacion, no generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion acotado al ambito de la clasificacion: puede asignar etiquetas con alta confianza a textos ambiguos o fuera de dominio, por lo que conviene fijar umbrales y revision humana en casos criticos.
- Sesgos conocidos: al derivarse de RoBERTa-large y entrenarse sobre SNLI y MultiNLI, puede heredar sesgos de esos corpus; la informacion disponible no detalla auditorias de sesgo.
- La longitud maxima de contexto no se especifica en la informacion proporcionada; textos muy largos pueden truncarse.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los corpus de entrenamiento (SNLI, MultiNLI) tienen sus propias condiciones que conviene revisar.
- El repositorio no incluye las copias ONNX y OpenVINO, por lo que no puede desplegarse con esos runtimes a partir de este repo.
- La equivalencia con transformers esta verificada hasta cuatro decimales, pero cambios de version en la libreria Kjarni (0.8.7 frente a 0.8.8 para zero-shot en algunos lenguajes) pueden afectar a la API.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/nli-MiniLM2-L6-H768
- Modelo base original: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Instalacion de Kjarni: https://github.com/kjarni-ai/kjarni#install
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
