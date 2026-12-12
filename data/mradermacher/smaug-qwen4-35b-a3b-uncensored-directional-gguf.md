# mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF es la cuantizacion estatica en formato GGUF, realizada por mradermacher, del modelo abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional. Se trata de una variante "abliterated" (con la direccion de rechazo eliminada mediante edicion de pesos sin reentrenamiento) de un modelo base de tipo Mixture-of-Experts de la familia Qwen4, con 56.376 millones de parametros totales y aproximadamente 3.000 millones activos por token (la nomenclatura A3B del nombre). El modelo conserva las capacidades multimodales (vision) y de razonamiento del original.

La relevancia de esta publicacion es doble. Por un lado, mradermacher ofrece un juego completo de cuantizaciones (desde Q2_K hasta Q8_0, mas los ficheros mmproj para el proyector multimodal) que permiten ejecutar un modelo de 56.000 millones de parametros en hardware de consumo, gracias a su naturaleza MoE con solo unos 3.000 millones de parametros activos. Por otro, la edicion direccional de pesos elimina los mecanismos de rechazo del modelo original, lo que lo hace util para investigacion sobre alineamiento y representaciones internas, pero tambien plantea riesgos evidentes de uso irresponsable.

El repositorio tiene 413 GB de tamano total (sumando todas las cuantizaciones), licencia Apache 2.0 y esta etiquetado para transformers y llama.cpp. La model card original solo declara ingles como idioma soportado, aunque el modelo base Qwen4 suele ser multilingue; no hay datos publicados de benchmarks ni de contexto maximo en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con proyector multimodal (vision) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3.000 millones por token (inferido del sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (declarado en la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 413,0 GB (todas las cuantizaciones) |
| Modelo base | abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional |
| Fecha de creacion | 2026-12-09 |
| Descargas | 2.686 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia Qwen4, con 56.376 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce drasticamente el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incluye un proyector multimodal (mmproj) para entrada de imagenes, lo que confirma capacidades de vision, y etiquetas que apuntan a modo de razonamiento con etiquetas think y soporte de multi-token prediction (MTP). La model card del cuantizador no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

La innovacion principal de esta variante es la edicion direccional de pesos (weight-edit / model-editing / representation-engineering): se identifica la direccion de rechazo en el espacio de representaciones internas y se elimina mediante una transformacion de pesos, sin reentrenamiento (training-free) ni RLHF adicional. El resultado es un modelo "abliterated" que no activa respuestas de rechazo ante peticiones que el modelo original declinaria. mradermacher se limita a cuantizar estaticamente el modelo base; no aporta cambios arquitectonicos propios, solo la conversion a GGUF con imatrix opcional en el repositorio i1-GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con etiquetas think (modo thinking).
- Capacidades de vision: procesa imagenes mediante el proyector mmproj incluido en el repositorio.
- Soporte de agentes y flujos multi-paso (etiqueta agentic).
- Tool calling / function calling (inferido de la etiqueta agentic; no confirmado en la model card).
- Razonamiento matematico y generacion de codigo (heredado del modelo base Qwen4; no verificado con benchmarks).
- Multilingue: la model card solo declara en; el resto no disponible.
- Sin mecanismos de rechazo (abliterated): responde a peticiones que el modelo original filtraria.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta a las representaciones internas y al comportamiento, comparando con el modelo base original en tareas controladas.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M (36,7 GB) o Q3_K_M (29,6 GB) y solo ~3.000 millones de parametros activos, puede ejecutarse en estaciones con 32-48 GB de RAM/VRAM, algo inviable con un modelo denso de 56.000 millones.
- Procesamiento de documentos con imagenes: el proyector mmproj permite extraer informacion de capturas, formularios escaneados o diagramas en pipelines de digitalizacion, combinando vision y generacion de texto.
- Generacion de codigo en entornos controlados: la naturaleza MoE reduce la latencia por token, lo que lo hace adecuado para asistentes de codigo locales donde la velocidad de decodificacion importa; conviene validar la calidad con tests propios, ya que no hay benchmarks publicados.
- Agentes autonomos de automatizacion: las etiquetas agentic y reasoning sugieren uso en flujos multi-paso con llamadas a herramientas (APIs, shell, navegacion), siempre con supervision humana por la ausencia de rechazos.
- Analisis de contenido sensible o creativo sin filtros: redaccion de ficcion adulta, analisis de discurso de odio para moderacion (generando ejemplos etiquetados) o investigacion en ciencias sociales que requiera que el modelo no se niegue a tratar temas controvertidos.
- Fine-tuning posterior: al ser Apache 2.0 y estar disponible en safetensors (modelo base) y GGUF, sirve como punto de partida para ajustes especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamano del fichero, mas overhead de contexto y cache KV):
  - Q2_K: ~25,7 GB
  - Q3_K_M: ~29,6 GB
  - IQ4_XS: ~31,8 GB
  - Q4_K_M: ~36,7 GB (recomendado por el autor para velocidad)
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
  - Q8_0: ~60,4 GB
  - mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales si se usa vision
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K sin offload; RTX 4090 (24 GB) solo permite Q2_K/Q3_K con offload parcial a RAM del sistema; configuraciones multi-GPU (2x RTX 4090 o 2x RTX 3090) cubren Q4_K_M con comodidad.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q2_K a Q4_K_S usando offload parcial; en equipos con 32-64 GB de RAM y CPU, mediante llama.cpp con mmap.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa para este modelo (requeririan el modelo base en safetensors).
- Latencia y throughput: no disponibles; al ser MoE con ~3.000 millones de parametros activos, el throughput por token deberia ser comparable a un modelo denso de ese tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Directional (este) | 56,4 B | ~3 B | no disponible | Apache 2.0 | GGUF | Abliterated, vision, MoE |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B | ~3 B | no disponible | Apache 2.0 (heredada) | GGUF | Abliterated, sin vision declarada |
| Qwen3-30B-A3B (original) | 30 B | ~3 B | no disponible | Apache 2.0 | safetensors/GGUF | Alineado, con rechazos |
| Modelos densos de ~30-35 B | 30-35 B | 30-35 B | variable | variable | varios | Mayor coste de inferencia por token |

La comparacion con el Qwen3-30B-A3B abliterated de mradermacher es la mas directa: mismo perfil MoE de ~3.000 millones activos, pero este Smaug anade vision y un tamano total mayor. Frente a modelos densos de 30-35 B, la ventaja es el coste de inferencia por token; la desventaja, el mayor espacio de almacenamiento y la necesidad de cargar todos los expertos en memoria.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo puede degradar la coherencia en tareas que requieren matices eticos y aumenta el riesgo de generar contenido danino, ilegal o sexualmente explicito. No apto para produccion sin filtros externos.
- Riesgo de alucinacion: no hay benchmarks publicados que cuantifiquen la fiabilidad; la edicion de pesos puede afectar a la calibracion del modelo.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y podria ser deficiente.
- Contexto maximo desconocido: no se puede planificar el uso en tareas de contexto largo sin probarlo empiricamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del uso recae en el desplegador.
- El modelo base es de abacusai y la cuantizacion de mradermacher; conviene verificar que la cadena de licencias se mantiene (Apache 2.0 en ambos niveles segun la informacion disponible).
- Sin soporte nativo en vLLM/TGI para GGUF: para alto throughput en servidor habria que usar el modelo base en safetensors.
- La model card no documenta sesgos especificos; al derivar de Qwen4, hereda los sesgos del corpus de entrenamiento original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Directional
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Uncensored-Directional-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Uncensored-Directional-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Modelo abliterated comparable de Qwen3: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
