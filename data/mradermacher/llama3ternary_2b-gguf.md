# mradermacher/Llama3Ternary_2b-GGUF

## Resumen

Llama3Ternary_2b es un modelo de lenguaje de 2.102.462.464 parametros (aproximadamente 2,1 mil millones) derivado de la familia Llama 3 y entrenado con pesos ternarios (valores -1, 0, +1), una tecnica de cuantizacion extrema asociada al paradigma BitNet y a los formatos de 1,58 bits. El modelo original fue publicado por CMSManhattan bajo el identificador `CMSManhattan/Llama3Ternary_2b`, y la version aqui descrita es la conversion a formato GGUF realizada por mradermacher, que permite ejecutar el modelo en CPUs y GPUs de consumo mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que combina dos tendencias: por un lado, la investigacion en redes neuronales con pesos de baja precision (ternarios) que buscan reducir drasticamente el coste de memoria e inferencia; por otro, la practica habitual de publicar cuantizaciones GGUF para democratizar el acceso a modelos. El resultado es un modelo de ~2B parametros que ocupa menos de 1 GB en disco en sus cuantizaciones TQ1_0 y TQ2_0, lo que lo hace atractivo para entornos con recursos muy limitados.

No obstante, conviene subrayar que la informacion publica disponible es escasa: la model card del repositorio GGUF se limita a describir el proceso de cuantizacion estatica y no aporta datos sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia definitiva mas alla de la referencia a la licencia Llama 3 y a la BSL-1.0. Esta ficha refleja unicamente lo que consta en la informacion proporcionada y marca como "no disponible" todo aquello que no se ha podido verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), pesos ternarios (-1, 0, +1); detalles internos no disponibles |
| Parametros totales | 2.102.462.464 (~2,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TQ1_0 (0,8 GB) y TQ2_0 (0,9 GB); no hay quants ponderados/imatrix disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3 (license_name: llama3); el repositorio declara tambien bsl-1.0 como tag, con enlace a la licencia Llama 3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `CMSManhattan/Llama3Ternary_2b` es una variante de la familia Llama 3 con pesos ternarios, es decir, cada peso se restringe a uno de tres valores discretos (-1, 0, +1). Este enfoque se enmarca en la linea de investigacion de BitNet y de los formatos de 1,58 bits, que buscan sustituir las multiplicaciones en coma flotante por operaciones de suma y resta, reduciendo el coste computacional y el uso de memoria. La model card del repositorio GGUF no detalla la arquitectura exacta (numero de capas, dimensiones ocultas, atencion, etc.), ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF, DPO o ajuste supervisado.

La contribucion de mradermacher consiste en la conversion estatica del modelo base a GGUF mediante su pipeline habitual (`convert_type: hf`, `output_tensor_quantised: 1`), generando dos variantes ternarias: TQ1_0, con empaquetado ternario mas compacto (0,8 GB), y TQ2_0, con empaquetado ternario mas rapido (0,9 GB). No se han publicado quants ponderados ni imatrix para este modelo, y la propia model card indica que probablemente no se planifiquen salvo peticion expresa en la seccion de discusiones de la comunidad. No se documenta ninguna innovacion adicional como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y la pipeline `text-generation`.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base Llama 3, aunque sin datos publicados que lo cuantifiquen.
- Ejecucion en entornos de bajos recursos gracias a sus pesos ternarios y a su tamano reducido en GGUF.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp para inferencia local.
- Soporte multilingue limitado al ingles; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Prototipado local en equipos sin GPU dedicada: al ocupar menos de 1 GB en TQ1_0, el modelo puede cargarse en RAM y ejecutarse con llama.cpp en portatiles modestos, lo que permite experimentar con generacion de texto sin infraestructura cloud.
- Educacion e investigacion sobre cuantizacion ternaria: sirve como banco de pruebas para estudiar el impacto de los pesos de 1,58 bits en la calidad de generacion frente a versiones en FP16, comparando TQ1_0 y TQ2_0.
- Generacion de texto asistida en aplicaciones embebidas o de borde: su huella de memoria reducida lo hace candidato para integrarse en dispositivos con recursos limitados donde un modelo de 7B no cabria.
- Chatbot de proposito general en ingles para demos y entornos de prueba: la etiqueta `conversational` sugiere uso en dialogos simples, aunque sin garantias de calidad medidas.
- Filtrado y clasificacion de texto a pequena escala: tareas de etiquetado o resumen breve que no requieran contexto largo ni matices complejos.
- Base para experimentos de destilacion o ajuste fino con tecnicas de bajo rango: al ser un modelo pequeno, es viable reentrenarlo o adaptarlo en hardware de consumo, siempre respetando la licencia Llama 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con TQ1_0 (0,8 GB) y TQ2_0 (0,9 GB), mas el overhead del runtime y del contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU pura mediante llama.cpp.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en placas integradas con suficiente RAM compartida.
- Opciones de despliegue: llama.cpp, Ollama (previa importacion del GGUF), y servidores compatibles con GGUF; el modelo base es compatible con transformers, pero los pesos ternarios GGUF requieren runtimes que soporten TQ1_0/TQ2_0.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend, aunque por el tamano se espera una generacion rapida en CPU y muy rapida en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3Ternary_2b (este) | ~2,1 B | No disponible | Ternaria (TQ1_0, TQ2_0) | Llama 3 / BSL-1.0 | GGUF en HF, acceso con gate en el modelo base |
| Llama 3.2 1B | ~1,2 B | No disponible en esta ficha | FP16, GGUF, etc. | Llama 3.2 | Amplia |
| Llama 3.2 3B | ~3,2 B | No disponible en esta ficha | FP16, GGUF, etc. | Llama 3.2 | Amplia |
| BitNet b1.58 2B (referencia teorica) | ~2 B | No disponible | Ternaria | No disponible | No disponible |

La comparativa se ofrece solo a titulo orientativo: no se dispone de datos de rendimiento del modelo ternario que permitan una comparacion cuantitativa con Llama 3.2 1B o 3B, y la referencia a BitNet b1.58 se incluye por su vinculacion conceptual con los pesos ternarios, no como alternativa directamente desplegable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Llama 3, es probable que herede sesgos del corpus original, pero no hay evidencia publicada en esta ficha.
- Riesgo de alucinacion: no cuantificado; los modelos de ~2B y la cuantizacion ternaria suelen degradar la fidelidad factual, por lo que se recomienda validacion humana en produccion.
- Limitaciones de contexto e idioma: solo se declara ingles y no se especifica la ventana de contexto, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: el repositorio mezcla la etiqueta BSL-1.0 con la licencia Llama 3; el modelo base exige solicitud de acceso con revision manual y campos como empresa, pais, hardware e intencion de uso, lo que condiciona el uso comercial y la redistribucion.
- Caveats para produccion: no hay quants ponderados ni imatrix, no hay benchmarks publicados, y el soporte de TQ1_0/TQ2_0 depende de versiones recientes de llama.cpp; conviene verificar la compatibilidad del runtime antes de desplegar.
- El acceso a los pesos del modelo base esta sujeto a aprobacion manual, lo que puede retrasar la integracion en pipelines automatizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama3Ternary_2b-GGUF
- Modelo base: https://huggingface.co/CMSManhattan/Llama3Ternary_2b
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama3Ternary_2b-GGUF
- Licencia Llama 3: https://www.llama.com/llama3/license/
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de quants de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
