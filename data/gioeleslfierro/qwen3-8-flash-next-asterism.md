# gioeleslfierro/qwen3.8-flash-next-asterism

## Resumen

Qwen3.8-Flash-Next for asterism es una conversion a formato GGUF propietario del modelo Qwen3.8-Flash-Next-FP8 de Qwen, realizada por el usuario gioeleslfierro para el motor de inferencia asterism. Se trata de un modelo de arquitectura MoE (mixture of experts) con 125 000 millones de parametros totales y 6 000 millones activos por token, pensado para ejecutarse en un motor escrito en C que descarga los expertos desde SSD, lo que permite inferencia local de un modelo de gran tamano en hardware de consumo con RAM abundante.

La relevancia de esta conversion radica en el formato: los tensores emplean tipos propios de asterism (Q8G, Q4L, F16) y no son compatibles con llama.cpp, Ollama ni LM Studio. El paquete incluye la receta cuantizada recomendada (124 GB) con la capa MTP para decodificacion especulativa, y un encoder de vision separado en F16 (0,9 GB). La licencia es la Qwen Community License 1.0, con restricciones para uso comercial a gran escala y para servicios de tipo "Model as a Service".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion DeltaNet y QSA, hyper-connections y expertos compartidos |
| Parametros totales | 125 000 millones (125B) |
| Parametros activos | 6 000 millones (6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8G (8 bits, rotacion Hadamard) para tensores densos; Q4L (4 bits con niveles aprendidos) para expertos enrutados y LM head; F16 para embeddings, routers y encoder de vision; FP8 para la tabla de embeddings n-gram |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF con tipos de tensor propios de asterism (no compatible con llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer de tipo MoE con 125B parametros totales y 6B activos. La receta de conversion indica que la arquitectura incluye capas DeltaNet, atencion QSA, hyper-connections y expertos compartidos, ademas de una tabla de embeddings n-gram. Los tensores densos se cuantizan a Q8G con rotacion Hadamard; los expertos enrutados, a Q4L con niveles aprendidos y ponderados por una matriz de importancia; el LM head combina una criba Q4L con filas exactas en F16; los embeddings y routers se mantienen en F16; y la tabla de embeddings n-gram conserva el FP8 original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que la model card solo describe la conversion de formato, sin fine-tuning. La innovacion tecnica destacable del paquete es la inclusion de la capa MTP (multi-token prediction) para decodificacion especulativa, y el diseno del motor asterism, que permite dos modos de ejecucion: todo en CPU, o hibrido CPU/GPU donde los expertos mas usados y las proyecciones densas se ejecutan en una GPU NVIDIA y el resto en CPU, con seleccion automatica del modo mas rapido.

## Capacidades

- Generacion de texto en modo autoregresivo con arquitectura MoE de 125B parametros totales y 6B activos.
- Procesamiento de imagenes mediante el encoder de vision incluido en un archivo separado (F16, 0,9 GB).
- Decodificacion especulativa gracias a la capa MTP incluida en el archivo principal.
- Ejecucion en CPU pura o en modo hibrido CPU/GPU con GPU NVIDIA opcional.
- API compatible con OpenAI y interfaz web servidas en http://127.0.0.1:8080.
- Capacidades de razonamiento, codigo, matematicas y tool calling: no disponibles en la informacion proporcionada; la model card no las detalla.

## Casos de uso

- Inferencia local de un modelo de 125B en estaciones de trabajo: asterism permite ejecutar el modelo con unos 64 GB de RAM y 130 GB de disco libre, descargando los expertos desde SSD, lo que hace viable un MoE de gran tamano sin GPU de datacenter.
- Despliegue hibrido CPU/GPU en equipos con una RTX consumer: el motor coloca en la GPU los expertos mas usados y las proyecciones densas, y el resto en CPU, aprovechando la VRAM disponible sin necesidad de que el modelo completo quepa en ella.
- Servicio de API compatible con OpenAI en local: el comando `asterism serve` expone el endpoint en 127.0.0.1:8080, lo que permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI.
- Analisis de imagenes en local: el encoder de vision en F16 (0,9 GB) habilita tareas de vision junto al modelo de texto, sin depender de servicios en la nube.
- Experimentacion con decodificacion especulativa: la capa MTP incluida permite estudiar y medir el impacto de la prediccion multi-token en latencia y throughput sobre un MoE de 6B activos.
- Prototipado de asistentes conversacionales con interfaz web: la UI integrada en asterism facilita pruebas interactivas sin desarrollar frontend propio.
- Evaluacion de cuantizaciones Q4L/Q8G: investigadores pueden comparar la receta con niveles aprendidos frente a cuantizaciones uniformes en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: aproximadamente 64 GB para el modo CPU.
- Disco: aproximadamente 130 GB libres para los archivos del modelo (124 GB del archivo principal y 0,9 GB del encoder de vision).
- CPU: x86-64 con AVX2; sistema operativo Linux o Windows 10/11.
- GPU: NVIDIA opcional para el modo hibrido CPU/GPU; no se especifican modelos concretos recomendados.
- VRAM estimada: no disponible; el modo hibrido reparte expertos entre GPU y CPU segun el uso, por lo que depende de la VRAM disponible.
- Opciones de despliegue: exclusivamente el motor asterism (instalacion mediante script en Linux o PowerShell en Windows); no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next for asterism (este) | 125B / 6B | no disponible | GGUF propietario de asterism | Qwen Community License 1.0 | Hugging Face, motor asterism |
| Qwen3.8-Flash-Next-FP8 (base) | 125B / 6B | no disponible | FP8 (safetensors) | Qwen Community License 1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de formato: los archivos son GGUF con tipos de tensor propios de asterism y no cargan en llama.cpp, Ollama ni LM Studio; el unico motor soportado es asterism.
- Requisitos de recursos elevados: unos 64 GB de RAM y 130 GB de disco libre, ademas de CPU x86-64 con AVX2.
- Restriccion comercial: la Qwen Community License 1.0 exige mostrar el nombre del modelo en productos con mas de 100 millones de usuarios activos mensuales o mas de 20 millones de dolares de ingresos mensuales.
- Uso como servicio: un negocio de "Model as a Service" o "AI Work Assistant" requiere una licencia comercial separada de Qwen.
- Idiomas soportados no documentados en la model card; no se puede confirmar el rendimiento multilingue.
- Longitud de contexto no documentada; no se puede planificar el uso en tareas de contexto largo sin verificacion previa.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser una conversion sin fine-tuning, hereda las caracteristicas del modelo base.
- La model card no detalla capacidades de tool calling, agentes ni razonamiento, por lo que su soporte no esta confirmado.
- El archivo de vision es un componente separado; su integracion con el motor debe verificarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gioeleslfierro/qwen3.8-flash-next-asterism
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Motor asterism: https://github.com/gslf/asterism
- Script de instalacion Linux: https://raw.githubusercontent.com/gslf/asterism/main/install.sh
- Script de instalacion Windows: https://raw.githubusercontent.com/gslf/asterism/main/install.ps1
- Licencia: archivo LICENSE en el repositorio
