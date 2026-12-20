# CMSManhattan/JiRack-Federal-144B

## Resumen

JiRack-Federal-144B es un modelo de generacion de texto publicado por el usuario CMSManhattan en Hugging Face, etiquetado con la arquitectura gemma4 y con capacidades declaradas de tool calling, codigo y matematicas. El identificador sugiere un modelo de 144.000 millones de parametros, si bien el recuento de parametros no esta verificado y no debe inferirse el tamano real de los pesos ni los requisitos de VRAM a partir de el. El repositorio ocupa 1055,1 GB y se distribuye en formatos safetensors y GGUF, lo que apunta a pesos de gran tamano y a la intencion de ofrecer tanto inferencia en servidor como opciones cuantizadas.

El modelo es relevante sobre todo por su naturaleza de acceso restringido (gated) y por su licencia propietaria "jirack-proprietary", que condiciona cualquier uso en produccion a la aceptacion previa de condiciones en Hugging Face. La ficha publica no incluye informacion sobre idiomas soportados, datos de entrenamiento, benchmarks ni detalles de arquitectura mas alla de la etiqueta gemma4, por lo que la evaluacion tecnica queda limitada a los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (segun etiqueta del repositorio; detalles no disponibles) |
| Parametros totales | 144B (segun el identificador; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos GGUF, pero no se detallan los niveles) |
| Idiomas soportados | no disponible |
| Licencia | jirack-proprietary (license:other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La unica referencia arquitectonica es la etiqueta "gemma4" del repositorio, que sugiere una familia de transformers derivada de la linea Gemma. No se ha publicado informacion sobre el numero de capas, dimensiones de atencion, uso de atencion lineal o hibrida, ni sobre si se trata de un modelo denso o de mezcla de expertos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO.

El repositorio incluye pesos en safetensors y GGUF, lo que indica que el autor ha previsto tanto despliegues con frameworks de servidor como inferencia local cuantizada. No obstante, no se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, modos de razonamiento) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Soporte de tool calling / function calling, segun la etiqueta tool-calling.
- Generacion de codigo, segun la etiqueta code.
- Razonamiento matematico, segun la etiqueta math.
- Compatibilidad con endpoints, segun la etiqueta endpoints_compatible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido, vision o audio: no disponible.

## Casos de uso

- Asistentes conversacionales con integracion de herramientas: el modelo declara soporte de tool calling, por lo que puede usarse como nucleo de un agente que invoque APIs externas (calendarios, bases de datos, servicios HTTP) en flujos multi-turno.
- Generacion de codigo asistida en IDE: la etiqueta code sugiere uso en autocompletado y explicacion de codigo dentro de extensiones de editor, siempre que se acepte la licencia propietaria.
- Resolucion de problemas matematicos en entornos educativos o de analisis: la etiqueta math indica capacidad para tareas de calculo simbolico o aritmetico, aunque no hay benchmarks que la respalden.
- Automatizacion de pipelines de datos con agentes: al combinar tool calling y generacion de texto, puede orquestar llamadas a funciones en flujos de extraccion y transformacion.
- Despliegue en infraestructura propia con GGUF: la disponibilidad de pesos GGUF permite servir el modelo con llama.cpp u Ollama en entornos sin acceso a APIs comerciales, sujeto a la licencia.
- Evaluacion comparativa de modelos de gran tamano: el repositorio puede servir como referencia para estudiar el comportamiento de modelos de 144B en tareas de codigo y matematicas, aunque la falta de benchmarks publicados limita la comparacion rigurosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del identificador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los formatos safetensors y GGUF permiten, en principio, despliegues con vLLM o TGI (safetensors) y con llama.cpp u Ollama (GGUF), aunque no hay documentacion que confirme compatibilidad ni configuraciones probadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia propietaria "jirack-proprietary": el uso comercial y la redistribucion estan sujetos a terminos no detallados en la informacion disponible; debe revisarse el texto completo de la licencia antes de cualquier despliegue en produccion.
- Recuento de parametros no verificado: el tamano real del modelo y, por tanto, los requisitos de hardware, no pueden confirmarse a partir de los metadatos.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento en codigo, matematicas ni tool calling.
- Idiomas soportados no disponibles: no puede garantizarse un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no puede planificarse el uso en tareas que requieran ventanas largas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Repositorio de gran tamano (1055,1 GB): la descarga y el almacenamiento requieren infraestructura considerable.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRack-Federal-144B
