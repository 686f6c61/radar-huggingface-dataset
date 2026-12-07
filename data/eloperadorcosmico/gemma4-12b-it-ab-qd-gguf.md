# eloperadorcosmico/Gemma4-12B-IT-AB-QD-GGUF

## Resumen

Gemma4-12B-IT-AB-QD-GGUF es una cuantizacion dinamica de precision mixta en formato GGUF del modelo denso de 12B `TrevorJS/gemma-4-12B-it-uncensored`, un derivado abliterado de la familia Gemma 4 de Google. El empaquetado corre a cargo del usuario de Hugging Face `eloperadorcosmico`, que aplica un esquema de cuantizacion hibrida sobre las 48 capas del backbone para preservar la fidelidad de las capas de atencion global y comprimir de forma mas agresiva los bloques FFN intermedios. El resultado es un unico archivo de 8,38 GB que cabe en GPUs de consumo de 10-16 GB de VRAM y que puede ejecutarse en modo hibrido en tarjetas de 6-8 GB.

El modelo esta pensado para inferencia local con `llama.cpp` (CUDA, con soporte de Flash Attention) y se distribuye como variante solo texto: se han eliminado los proyectores de vision y audio del modelo base para dedicar todo el presupuesto de VRAM al computo denso y a la cache KV. La arquitectura combina 40 capas de atencion por ventana deslizante (SWA) con 8 capas de atencion global distribuidas periodicamente, un patron disenado para sostener coherencia en contextos largos sin saturar la memoria KV.

Su relevancia practica es doble: por un lado, ofrece un 12B denso con contexto configurable hasta 32.768 tokens en hardware de consumo; por otro, el caracter "uncensored/abliterated" del modelo base elimina los rechazos por falsos positivos en tareas tecnicas, academicas o creativas, algo que puede resultar util en entornos de investigacion pero que exige cautela en despliegues de produccion orientados al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 48 capas (40 de Sliding Window Attention + 8 de Global Attention) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 32.768 tokens (configurable en `llama.cpp`; el modelo base no especifica maximo nativo en la informacion disponible) |
| Tipos de cuantizacion | Cuantizacion dinamica mixta: Q8_0 en capas de atencion global y tensores criticos (`attn_q`, `attn_k`, `attn_v`, `attn_output`, `output.weight`); Q6_K en capas SWA tempranas/finales y proyecciones sensibles; Q4_K en bloques FFN intermedios |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Gemma (terminos de uso de Google para la familia Gemma) |
| Formato de pesos | GGUF (un unico archivo `Gemma4-12B-IT-AB-QD.gguf`, 8,38 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 48 capas con un patron hibrido de atencion: 40 capas emplean Sliding Window Attention (ventana deslizante local) y 8 capas emplean atencion global, intercaladas periodicamente. Este diseno reduce el coste de la cache KV en las capas locales mientras las capas globales consolidan la informacion a larga distancia. El modelo es solo texto: los tensores de vision y audio del Gemma 4 original han sido purgados, de modo que todo el presupuesto de memoria se dedica al backbone de 12B y al contexto.

La variante aqui descrita no introduce entrenamiento adicional: es una cuantizacion del checkpoint `TrevorJS/gemma-4-12B-it-uncensored`, que a su vez deriva de un Gemma 4 12B instruction-tuned sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo original de Google. La innovacion tecnica del empaquetado es el esquema de precision mixta dinamica: se preservan en Q8_0 las 8 capas de atencion global y las proyecciones de atencion y salida, se asignan Q6_K a capas SWA sensibles y Q4_K a los FFN intermedios, con el objetivo de minimizar la perplejidad sin disparar el tamano del archivo.

## Capacidades

- Generacion de texto conversacional multi-turno en espanol e ingles.
- Razonamiento y analisis de documentos extensos gracias al patron de atencion global y a contextos configurables de hasta 32.768 tokens.
- Generacion y explicacion de codigo (capacidad heredada del modelo base Gemma 4 IT; no se documentan benchmarks especificos en la informacion disponible).
- Tareas academicas, filologicas y tecnicas sin rechazos por falsos positivos, gracias a la base abliterada.
- Escritura creativa sin las restricciones de alineacion tipicas de los modelos instruct estandar.
- Ejecucion local en `llama.cpp` con soporte de Flash Attention y offload hibrido GPU/CPU.
- No soporta vision ni audio: los proyectores multimodales han sido eliminados en esta variante.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente; dependen del modelo base.

## Casos de uso

- Analisis de documentos largos en local: con `-c 32768` y las 8 capas de atencion global en Q8_0, el modelo puede resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens en una GPU de 12-16 GB.
- Asistencia tecnica y de programacion en estaciones de trabajo sin conexion: al ejecutarse con `llama-server` en una RTX 3060/4060 Ti o superior, sirve como copiloto de codigo y explicacion de errores sin enviar datos a la nube.
- Investigacion academica y filologica: la base abliterada evita rechazos en analisis de textos sensibles (violencia en literatura, historia, linguistica de registros marginales), lo que resulta util en humanidades digitales.
- Escritura creativa sin restricciones: narrativa, guiones o poesia que requieran tratar temas adultos sin bloqueos de alineacion, con la advertencia de revision editorial posterior.
- Procesamiento por lotes en hardware modesto: en modo hibrido (`-ngl 32`, contexto 16K) sobre una GPU de 6-8 GB, puede clasificar, resumir o reescribir lotes de textos en espanol e ingles durante la noche.
- Prototipado de asistentes conversacionales bilingues es/en: el endpoint compatible con la API de OpenAI de `llama-server` permite integrarlo en aplicaciones existentes sin cambiar el cliente.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, es apto para datos medicos, legales o internos que no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni perplejidad comparativa para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM estimada: 10-16 GB para carga completa en GPU (`-ngl 99`, Flash Attention activada); 6-8 GB en modo hibrido con offload parcial de bloques FFN a RAM del sistema (`-ngl 32`).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, RTX 4070 Ti Super, A100 o H100 para maxima velocidad; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para carga completa; RTX 3060 6-8 GB o RTX 4060 para modo hibrido.
- Cabe en GPU de consumo: si, en tarjetas de 10-16 GB con carga completa y en tarjetas de 6-8 GB con offload hibrido.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, text-generation-webui). vLLM y TGI no estan documentados para este archivo en la informacion disponible.
- Latencia y throughput: no disponibles; dependen de la GPU, del contexto configurado y del grado de offload. La model card no publica cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-12B-IT-AB-QD-GGUF (este) | 11,9B densos | hasta 32.768 en llama.cpp | GGUF mixto Q8/Q6/Q4 | Gemma | Solo texto, abliterado, 8,38 GB |
| Modelo base `TrevorJS/gemma-4-12B-it-uncensored` | ~12B densos | no disponible | safetensors (presumiblemente) | Gemma | Incluye proyectores multimodales; mayor peso en disco y VRAM |
| Gemma 4 12B IT original (Google) | ~12B densos | no disponible | safetensors, GGUF oficiales | Gemma | Alineacion estandar con rechazos; no abliterado |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q5_K_M) | ~12B densos | hasta 32.768 | GGUF uniforme | Gemma | Menor fidelidad en capas de atencion global; tamano similar o inferior |

La comparativa con modelos de otros fabricantes (p. ej. Llama 3.1 8B, Qwen2.5 14B) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento de este checkpoint.

## Limitaciones y advertencias

- Alucinacion: como cualquier LLM de 12B, puede inventar hechos, citas o APIs; no se ha publicado evaluacion de factualidad para esta cuantizacion.
- Sesgos: la abliteration elimina direcciones de rechazo, pero no corrige sesgos de genero, raza, religion o ideologia presentes en los datos de entrenamiento originales; puede producir contenido ofensivo o inapropiado sin filtro.
- Contexto: el maximo de 32.768 tokens es una configuracion de `llama.cpp`, no necesariamente el maximo nativo del modelo base; la calidad en contextos muy largos depende de las 8 capas de atencion global y puede degradarse.
- Idiomas: solo se declaran espanol e ingles; el rendimiento en otros idiomas no esta garantizado.
- Licencia: la licencia Gemma impone terminos de uso (incluidas restricciones de uso aceptable y obligaciones de atribucion) que deben revisarse antes de un despliegue comercial; la abliteration no exime de cumplirlos.
- Cuantizacion: el esquema mixto Q8/Q6/Q4 introduce perdida de precision respecto al modelo en bf16/fp16; no se publica perplejidad comparativa para cuantificar esa perdida.
- Produccion: al ser un modelo abliterado, no es adecuado para aplicaciones orientadas al publico general sin una capa de moderacion externa; tampoco se documentan garantias de tool calling ni de comportamiento agentico.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni issues reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-12B-IT-AB-QD-GGUF
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- `llama.cpp` (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado en la busqueda web papers, blogs, demos ni repos adicionales asociados a este checkpoint.
