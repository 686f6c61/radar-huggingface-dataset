# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt es un empaquetado cuantizado en formato NVFP4 (punto flotante de 4 bits nativo de Blackwell) del modelo master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, publicado por el usuario master-is-six. El nombre sugiere una base derivada de la familia Gemma 4 con arquitectura Mixture-of-Experts (26B parametros totales, 4B activos segun el sufijo A4B), orientada a generacion de codigo y uso como agente, y con un ajuste "uncensored" que relaja las restricciones de rechazo del modelo original.

El artefacto es una conversion de pesos a NVFP4 verificada por SHA-256, con un tamano de repositorio de 18.0 GB y un peso declarado de 16.77 GiB. Incluye el codificador de vision nativo gemma4v, por lo que mantiene la capacidad image-text-to-text del modelo base. Se distribuye bajo licencia Apache 2.0 y emplea la libreria basalt como runtime de carga.

La relevancia de esta ficha es limitada pero concreta: se trata de un derivado de comunidad sin descargas ni validacion publica, pensado para desplegar un modelo MoE multimodal en hardware Blackwell (GPU RTX 50xx, B100/B200 o RTX Pro) aprovechando el formato FP4 nativo. No hay informacion publicada sobre el entrenamiento, los datos ni los resultados de evaluacion del modelo base ni de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida del sufijo 26B-A4B); vision encoder gemma4v |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | 4B (segun sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, nativo Blackwell); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 empaquetado para runtime Basalt (repo de 18.0 GB; 16.77 GiB declarados) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que se deduce del nombre: un transformer con mezcla de expertos de 26B parametros totales y 4B activos por token, con un codificador de vision nativo denominado gemma4v que habilita la entrada image-text-to-text. El pipeline declarado en Hugging Face es image-text-to-text, coherente con la presencia de vision.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste instructivo en el modelo base. El calificativo "Uncensored" indica un ajuste de comunidad que elimina o atenua las capas de rechazo del modelo original, pero no se documenta la metodologia. Esta publicacion concreta es unicamente una cuantizacion: no reentrena pesos, sino que convierte los del modelo base a NVFP4 y verifica la integridad con SHA-256.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Gemma 4.
- Generacion de codigo, segun la orientacion "Coder" del nombre.
- Capacidades de agente y razonamiento multi-paso, segun la etiqueta "agent".
- Entrada multimodal image-text-to-text mediante el codificador de vision gemma4v.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones que el modelo original.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Asistencia de programacion en local: el modelo puede generar y completar codigo en un equipo con GPU Blackwell, aprovechando el formato NVFP4 para reducir la huella de memoria frente a una carga en BF16.
- Agente de automatizacion de tareas de desarrollo: su orientacion "agent" permite encadenar pasos de planificacion y ejecucion en pipelines de integracion, siempre que se valide el soporte real de tool calling.
- Procesamiento de documentacion tecnica con imagenes: gracias al pipeline image-text-to-text, puede extraer informacion de capturas, diagramas y diagramas de arquitectura junto con el texto circundante.
- Prototipado de asistentes sin filtros editoriales: util en entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin capas de rechazo, con la supervision adecuada.
- Despliegue en estaciones de trabajo con RTX 50xx: el formato NVFP4 esta pensado para la generacion Blackwell, lo que permite servir el modelo en hardware de consumo profesional de gama alta.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de NVFP4 frente a otros formatos sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18.0 GB y los pesos declarados 16.77 GiB; se necesita al menos esa cantidad mas overhead de runtime y cache KV, por lo que un objetivo realista es 20-24 GB de VRAM.
- GPU recomendadas: exclusivamente hardware Blackwell con soporte NVFP4 nativo, como RTX 50xx (5090, 5080), RTX Pro Blackwell o B100/B200. No es compatible de forma nativa con generaciones anteriores.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y previsiblemente en RTX 5080 (16 GB) con margen ajustado; en GPUs Ampere o Ada requeriria conversion a otro formato.
- Opciones de despliegue: runtime Basalt (libreria declarada). No se confirma soporte en vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (NVFP4 Basalt) | 26B | 4B | no disponible | Apache 2.0 | NVFP4 |
| Modelo base Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored | 26B | 4B | no disponible | no disponible | safetensors (probable) |
| Gemma 3 27B (referencia de familia) | 27B | denso | 128K | Gemma Terms | safetensors, GGUF |
| Mixtral 8x7B (referencia MoE) | 46.7B | 12.9B | 32K | Apache 2.0 | safetensors, GGUF |

La comparativa con Gemma 3 27B y Mixtral 8x7B es orientativa por categoria y tamano; no se dispone de datos de rendimiento de este modelo para contrastar.

## Limitaciones y advertencias

- Modelo de comunidad sin descargas ni likes en el momento de la ficha: no hay validacion independiente de calidad ni de integridad mas alla del SHA-256 declarado por el autor.
- El ajuste "uncensored" elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal; requiere supervision humana y politicas de uso claras.
- Riesgo de alucinacion no cuantificado; al ser una cuantizacion a 4 bits, puede degradar la precision respecto al modelo base, especialmente en tareas de codigo y matematicas.
- Compatibilidad limitada a hardware Blackwell; no es portable a GPUs Ampere, Ada o Apple Silicon sin conversion.
- No se documentan idiomas soportados, contexto maximo ni soporte real de tool calling.
- La licencia Apache 2.0 del empaquetado no garantiza que los pesos del modelo base original esten bajo la misma licencia; conviene verificar la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
