# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF

## Resumen
Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion GGUF del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, realizada por el desarrollador independiente IsValorum. La nomenclatura del modelo base indica una mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, derivada de la familia Qwen4, aunque la model card disponible no desglosa la arquitectura interna ni los datos de entrenamiento del modelo original.

La pieza publicada es la variante "MicroPlus" de la serie APEX V3, que ocupa 9,94 GiB mas un fichero NGRAM opcional. La cuantizacion se ha calculado con calibracion imatrix y una asignacion de precision por tensor auditada a partir del GGUF fisico, lo que busca minimizar la perdida de calidad en atencion y puertas del MoE manteniendo un espacio reducido para GPUs de consumo. El repositorio es multimodal (pipeline image-text-to-text, con mmproj) y esta orientado a su uso con llama.cpp y con el cliente de escritorio V-Agent del propio autor.

Es relevante ahora porque permite ejecutar localmente un MoE de 35B con una huella inferior a 10 GiB, algo que encaja en GPUs de 12-16 GB o incluso en configuraciones parciales con offloading, y porque forma parte de una familia con cinco niveles de tamano (PicoPlus, NanoPlus, MicroPlus, MiniPlus) y variantes abliterated para quienes necesitan ajustar el filtrado de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4 (detalle interno no disponible); multimodal con mmproj y soporte MTP segun etiquetas |
| Parametros totales | 35B indicados en el nombre del modelo; no disponible en la model card |
| Parametros activos | 3B indicados en el nombre (sunfijo A3B); no disponible en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con mezcla de precisiones: `output.weight` en Q6_K, `token_embd.weight` en Q4_K y capas de atencion y puertas con asignacion por grupo de capas (mapa por tensor incluido en el repositorio); el resto de niveles disponibles no se detalla |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para multimodal; NGRAM opcional |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen4 y, segun la nomenclatura y las etiquetas del repositorio, emplea una arquitectura de mezcla de expertos (tag `moe`) con 35B parametros totales y 3B activos. La model card tambien etiqueta elementos como `ple`, `ngram`, `mtp` y `strata`, lo que sugiere soporte para prediccion multi-token y modulos auxiliares de n-gramas, aunque no se aporta descripcion tecnica del funcionamiento de estos componentes. El pipeline declarado es image-text-to-text y el repositorio incluye un fichero mmproj, lo que confirma capacidad multimodal imagen-texto.

En cuanto al proceso de cuantizacion (que es lo que este repositorio anade al modelo original), IsValorum indica que se ha calculado con cl clusters de computo en la nube financiados por el autor, usando imatrix y una cuantizacion quirurgica por tensor auditada sobre el GGUF resultante. La tabla de auditoria muestra, por ejemplo, `output.weight` en Q6_K y `token_embd.weight` en Q4_K, con el resto de tensores agrupados por bloques de atencion y puertas. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens empleados, ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multimodal imagen-texto, segun el pipeline image-text-to-text y la presencia del fichero mmproj.
- Razonamiento y codigo: herencia previsible de la familia Qwen, aunque no hay evaluacion publicada en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la model card; se infiere por la familia base, pero no hay dato explicito.
- Modo agente: el autor recomienda ejecutarlo dentro de V-Agent, que integra siete servidores MCP para ficheros, comandos, busqueda web, navegador y descargas, lo que indica compatibilidad practica con flujos de agente multi-paso.
- Capacidades multilingues: no disponibles.
- Eficiencia MoE: al activar 3B de 35B, el coste por token es bajo para su tamano total, lo que facilita despliegues locales.
- Variantes abliterated disponibles en la misma familia para quienes necesiten reducir rechazos en contenido sensible.

## Casos de uso
- Asistente local de escritorio: el modelo puede cargarse en V-Agent (cliente Windows gratuito y open source del autor) con llama.cpp en CUDA, Vulkan o CPU, y combinarse con los servidores MCP para leer ficheros, ejecutar comandos o navegar, manteniendo la inferencia en local sin cuenta ni telemetria.
- Analisis de imagenes y documentos en equipo de consumo: gracias al mmproj y a la huella de 9,94 GiB, es viable ejecutar tareas image-text-to-text (descripcion de capturas, extraccion de texto de imagenes) en una GPU de 12-16 GB.
- Prototipado de agentes con herramientas: si se confirma el soporte de function calling, puede integrarse en flujos multi-paso tipo ReAct con llamadas a APIs, validando cada accion manualmente en V-Agent mediante sus modos de aprobacion por accion.
- Servidores de desarrollo sin GPU dedicada: las variantes NanoPlus (11,58 GiB) y PicoPlus (8,75 GiB) permiten bajar aun mas el footprint, y MicroPlus en CPU con llama.cpp sirve para pruebas de integracion en CI sin acelerador.
- Investigacion sobre cuantizacion: el repositorio incluye el mapa por tensor auditado (tensor-map.tsv), util para estudiar el impacto de asignar Q6_K a `output.weight` y Q4_K a embeddings frente a cuantizaciones uniformes.
- Entornos con requisitos de moderacion ajustables: la disponibilidad de una version abliterated de MicroPlus permite comparar el comportamiento del modelo con y sin el filtrado original en tareas de evaluacion de seguridad.
- Generacion de codigo asistida en local: la combinacion de un MoE de 35B con 3B activos y un footprint reducido permite autocompletado y explicacion de codigo en estaciones de trabajo sin depender de la nube, siempre que se valide empíricamente su calidad en HumanEval o similares, dato no publicado aqui.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 9,94 GiB para la cuantizacion MicroPlus, mas el fichero NGRAM opcional y el mmproj para tareas de imagen; el consumo real depende de la longitud de contexto y del motor.
- GPU recomendadas: no hay lista oficial en la model card; por tamano, encaja en GPUs de 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y con mas holgura en RTX 4090, A100 o H100 si se busca mayor contexto o throughput.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con offloading parcial de capas si el contexto es largo; en tarjetas de 8 GB requeriria reducir el contexto o usar offloading a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan y CPU), cliente V-Agent (que soporta ademas los motores Strata / PolyStrata, Strata Rust / RustingStrata y Project Maya), e importacion desde LM Studio o Unsloth Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3 (este) | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF | 9,94 GiB + NGRAM; multimodal (mmproj) |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3 | 35B / 3B | No disponible | Apache-2.0 | GGUF | 11,58 GiB + NGRAM; mas precision, mayor huella |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3 | 35B / 3B | No disponible | Apache-2.0 | GGUF | 8,75 GiB + NGRAM; maxima compresion de la familia |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3 | 35B / 3B | No disponible | Apache-2.0 | GGUF | 14,39 GiB + NGRAM; nivel mas alto de fidelidad |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B / 3B | No disponible | No disponible | No disponible | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias, por lo que la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias
- Alucinacion: no hay evaluacion publicada de fidelidad; como cualquier modelo generativo, puede inventar contenido, y la cuantizacion agresiva puede amplificar este riesgo en tareas de razonamiento.
- Sesgos: no disponibles; el modelo base y el proceso de merge pueden heredar sesgos de los modelos combinados, sin auditoria publicada.
- Idioma y contexto: no se indica que idiomas soporta ni la longitud de contexto, ambos datos criticos para produccion.
- Calidad de la cuantizacion: la asignacion Q4_K a `token_embd.weight` y el mapa por tensor condicionan la calidad; sin benchmarks publicados, no hay evidencia objetiva del impacto frente a cuantizaciones uniformes o de mayor tamano.
- Dependencia de ficheros auxiliares: el uso multimodal requiere el mmproj, y el NGRAM es un fichero adicional; olvidar estos ficheros degrada o impide las capacidades correspondientes.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base es un merge cuyo origen y condiciones deberian verificarse antes de produccion, ya que la model card no enlaza la licencia del modelo original.
- Soporte de herramientas: no confirmado explicitamente; si el proyecto depende de tool calling, debe validarse antes de integrarlo.
- Variantes abliterated: eliminan total o parcialmente los rechazos del modelo; no son adecuadas para aplicaciones con requisitos de moderacion o cumplimiento normativo sin controles adicionales.
- Autor y soporte: cuantizacion realizada por un desarrollador independiente, financiada de su bolsillo, con enlace a Ko-fi; conviene comprobar la reproducibilidad de los ficheros con el SHA-256 que ofrece V-Agent.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (referenciado en la model card como base_model)
- Variante MiniPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- Variante PicoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- Variante MicroPlus abliterated: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Cliente V-Agent (repositorio y releases): https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Pagina de apoyo del autor: https://ko-fi.com/isvalorum
