# bisectgroup/NovoMolGen_qwen3_300m_selfies_atomwise_bcbd8412

## Resumen

NovoMolGen (`qwen3_300m_selfies_atomwise_bcbd8412`) es un checkpoint de modelo de lenguaje quimico preentrenado por bisectgroup, orientado a la generacion de moleculas. Se construye sobre la arquitectura Qwen3 (transformer decoder-only) con aproximadamente 303 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo utiliza representacion SELFIES (cadenas de texto que codifican moleculas de forma robusta) y un esquema de tokenizacion atomwise, lo que permite generar estructuras moleculares validas como si fueran secuencias de texto. Esta disenado para tareas de generacion molecular en quimica computacional y descubrimiento de farmacos.

Su relevancia tecnica reside en que fue entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Para este checkpoint, con `d_model = 1024`, el multiplicador de readout es `logit_mult = 384 / 1024 = 0.375`. El autor advierte explicitamente que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese factor, ya que la temperatura efectiva de los logits seria incorrecta; debe cargarse mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3, entrenada con muP |
| Parametros totales | 303.181.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 303 millones de parametros y `d_model = 1024`. Se entrena bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre anchos de modelo ajustando el escalado de inicializacion y la tasa de aprendizaje. En concreto, el readout de logits se escala por `384 / d_model`; para este checkpoint el factor es 0.375.

La representacion de entrada es SELFIES con tokenizacion atomwise, lo que garantiza que las cadenas generadas correspondan a moleculas quimicamente validas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint (`bcbd8412`) sugiere un identificador de revision o experimento concreto.

## Capacidades

- Generacion de moleculas en formato SELFIES a partir de contexto textual o condicionado.
- Modelado de lenguaje de dominio quimico con tokenizacion atomwise.
- Generacion autoregresiva de secuencias moleculares validas.
- Compatible con la libreria transformers y con text-generation-inference / endpoints compatibles.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear SELFIES condicionados a un prompt quimico para proponer estructuras validas que luego se filtran por propiedades ADMET.
- Aumento de datos en pipelines de quimica computacional: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico: muestreo con temperatura controlada (aplicando el factor muP de 0.375) para generar diversidad estructural en torno a scaffolds conocidos.
- Integracion en servicios de generacion via text-generation-inference: el checkpoint es compatible con endpoints, lo que permite desplegarlo como API de generacion molecular.
- Filtrado y priorizacion en cribado virtual: generar bibliotecas de moleculas y combinarlas con modelos de docking o scoring para reducir el espacio de busqueda.
- Investigacion en representaciones SELFIES: servir como base para experimentos de fine-tuning en tareas quimicas especificas (prediccion de propiedades, retrosintesis) gracias a su licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6-1 GB para los pesos (303 M parametros), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, A100, H100) es suficiente; el modelo es muy ligero.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference y endpoints compatibles; llama.cpp/Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota critica: el tamano del repo es de 18,2 GB, muy superior al de los pesos (0,6 GB en bf16), lo que sugiere la presencia de multiples revisiones o artefactos adicionales en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 300m (este) | 303 M | no disponible | Quimica / SELFIES | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de escalado incorrecto de logits: si se carga con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.375`, la temperatura efectiva sera erronea y la calidad de muestreo se degradara. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico entrenado con datos no especificados, puede reflejar sesgos del dataset de entrenamiento hacia ciertos scaffolds o familias quimicas.
- Riesgo de alucinacion: como modelo generativo, puede producir SELFIES que, aunque sintacticamente validos, no correspondan a moleculas estables o sintetizables; se recomienda validacion posterior con herramientas quimicas.
- Limitaciones de contexto o idioma: no disponibles; el modelo no esta orientado a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de redistribucion.
- Caveat de produccion: el repo ocupa 18,2 GB pese a tener solo 303 M parametros, lo que puede complicar el despliegue y la descarga; verificar que artefactos se necesitan realmente.
- No se han publicado datos de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_selfies_atomwise_bcbd8412
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
